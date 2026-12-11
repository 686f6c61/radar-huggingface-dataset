# Renesas/ConvNeXt-Base-ONNX

## Resumen

ConvNeXt-Base-ONNX es la exportación a formato ONNX del modelo ConvNeXt-Base de Facebook AI (originalmente publicado en el repositorio timm), empaquetada por Renesas para su despliegue sobre el acelerador NPU NPX6-48K integrado en el SoC R-Car X5H. El modelo resuelve clasificación de imágenes sobre ImageNet-1k, partiendo de un checkpoint preentrenado en ImageNet-21k y afinado posteriormente en ImageNet-1k. La relevancia de este repositorio no reside en el modelo en sí —es un ConvNeXt-Base estándar de 88,6 millones de parámetros— sino en el flujo de despliegue: un ONNX FP32 que la cadena de herramientas MWMX de Renesas convierte automáticamente a INT8 en tiempo de compilación para ejecutarse en la NPU.

El autor advierte explícitamente en la model card de que el repositorio fue renombrado: anteriormente se llamaba `ConvNext-OD` y se presentaba como detector de objetos, pero el grafo solo contiene una cabeza de clasificación ImageNet-21k→1k con un único tensor de salida, sin cabeza de detección. El nombre actual refleja el contenido real. La resolución de entrada es 448×448, inferida del sufijo `_448` del checkpoint de origen.

Se trata de un artefacto orientado a hardware embebido automoción, no a inferencia en servidor. Su utilidad práctica está limitada a quien disponga de una placa R-Car X5H con NPU NPX6 y del runtime MWMX; para el resto de usuarios, el ONNX puede servir como referencia de exportación o para validar el propio modelo ConvNeXt-Base en frameworks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Base (CNN pura con bloques tipo transformer) |
| Parametros totales | 88,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión; entrada 448×448×3) |
| Tipos de cuantizacion | FP32 en el artefacto publicado; INT8 auto-cast por la toolchain MWMX en tiempo de compilación |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32); no se distribuye fichero INT8 separado |
| Tarea | Clasificación de imágenes (ImageNet-1k) |
| Modelo base | timm/convnext_base.fb_in22k_ft_in1k (config OpenMMLab `convnext_base_in21k_pre_3rdparty_in1k`) |
| Resolución de entrada | 448 × 448 |
| Plataforma objetivo | Renesas R-Car X5H, NPU NPX6-48K |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

ConvNeXt-Base es una red convolucional pura que adopta decisiones de diseño propias de los transformers de visión: convoluciones depthwise de 7×7, normalización LayerNorm en lugar de BatchNorm, activación GELU, menos capas de activación por bloque y una proporción invertida de canales (4×) en el bloque MLP. El checkpoint de origen sigue el pipeline de entrenamiento de Facebook AI: preentrenamiento en ImageNet-21k y ajuste fino posterior en ImageNet-1k, tal como indica el sufijo `fb_in22k_ft_in1k` del identificador de timm.

La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset más allá de ImageNet-21k/1k, ni sobre el uso de técnicas de alineación. No hay información sobre innovaciones de inferencia (decodificación especulativa, atención lineal, etc.), algo esperable en un modelo puramente convolucional de clasificación. La única particularidad técnica documentada es el flujo de despliegue: el ONNX FP32 se compila con MWMX y la propia herramienta inserta la cuantización INT8, sin que el usuario tenga que generar un modelo cuantizado por separado.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales de propósito general (el backbone ConvNeXt-Base es reutilizable para tareas aguas abajo, aunque este repositorio solo incluye la cabeza de clasificación).
- Inferencia en hardware embebido de automoción mediante la NPU NPX6-48K del R-Car X5H.
- Ejecución en INT8 sobre NPU tras la auto-cast de la toolchain MWMX, con entrada ONNX FP32.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de razonamiento (thinking mode).
- No incluye visión generativa, audio ni detección de objetos (pese al nombre histórico del repositorio).

## Casos de uso

- Clasificación de imágenes en cabina o dominio del vehículo: el modelo puede etiquetar fotogramas capturados por cámaras a bordo sobre el SoC R-Car X5H, aprovechando la inferencia INT8 en NPU con latencia de milisegundos y sin depender de conectividad a la nube.
- Preprocesado de pipelines de percepción automoción: usar la salida de 1000 clases como señal auxiliar de contexto (tipo de escena, presencia de objetos genéricos) antes de etapas más específicas, siempre que se acepte que no es un detector.
- Validación de la toolchain MWMX: el artefacto sirve como caso de prueba reproducible para verificar que la cadena de compilación ONNX→INT8→NPU funciona correctamente en una placa X5H antes de portar modelos propios.
- Clasificación de imágenes industriales o de inspección: con un ajuste fino adicional sobre el backbone (fuera del alcance de este repo), podría adaptarse a control de calidad visual en líneas de producción embebidas.
- Referencia de exportación ONNX: desarrolladores que necesiten comparar su propia exportación de ConvNeXt-Base contra una versión validada por un fabricante de silicio pueden usar este grafo como baseline.
- Prototipado en entornos sin GPU: al ser un ONNX de 0,7 GB, puede ejecutarse en CPU con ONNX Runtime para pruebas funcionales de la cabeza de clasificación antes de pasar al hardware objetivo.

## Benchmarks y rendimiento

La model card solo publica una medida de latencia en hardware, no resultados de precisión (accuracy marcada como TBD).

| Runtime | Precisión | Dispositivo | Latencia | Tipo |
|---|---|---|---|---|
| MWMX Runtime | INT8 (auto) | X5H · 1× NPU · 12 núcleos · 850 MHz | 6,490 ms | Medida (HIL) |

Condiciones: batch size 1, entrada 3×448×448, hardware-in-the-loop sobre silicio físico R-Car X5H, pipeline CI `metawaremx_runtime` (objetivo APM80). Solo está disponible el resultado con 12 núcleos de IA; la compilación para 1 núcleo falló en el pipeline y seguía fallando en la ejecución del 2026-09-16.

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el destino; el modelo se ejecuta en NPU. En GPU/CPU con ONNX Runtime, el grafo FP32 de 88,6 M de parámetros ocupa aproximadamente 0,35 GB en FP32 y unos 0,09 GB en INT8, más activaciones.
- GPU recomendadas: no disponible para el flujo objetivo; cualquier GPU con soporte ONNX Runtime puede ejecutar el grafo FP32 para pruebas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna para inferencia ONNX FP32; el destino real es la NPU NPX6-48K del R-Car X5H.
- Opciones de despliegue: runtime MWMX nativo de Renesas (obligatorio para la NPU); ONNX Runtime para validación en CPU/GPU.
- Latencia y throughput: 6,490 ms por imagen con batch 1 en la configuración de 12 núcleos a 850 MHz; no se publica throughput agregado.
- Prerrequisitos: placa R-Car X5H con NPU NPX6, runtime MWMX y Hugging Face CLI para descargar los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Despliegue objetivo |
|---|---|---|---|---|---|
| Renesas/ConvNeXt-Base-ONNX | 88,6 M | 448×448 | Clasificación ImageNet-1k | Apache 2.0 | NPU NPX6 (R-Car X5H) |
| timm/convnext_base.fb_in22k_ft_in1k | 88,6 M | 224×224 (por defecto) | Clasificación ImageNet-1k | Apache 2.0 | GPU/CPU (PyTorch) |
| ConvNeXt-Tiny (timm) | 28,6 M | 224×224 | Clasificación ImageNet-1k | Apache 2.0 | GPU/CPU |
| ResNet-50 (torchvision) | 25,6 M | 224×224 | Clasificación ImageNet-1k | BSD-3 | GPU/CPU |

La comparación con alternativas de la misma categoría en hardware embebido de Renesas no está disponible en la información proporcionada. Frente al checkpoint original de timm, la diferencia principal es la resolución de entrada (448 frente a 224) y el empaquetado ONNX para NPU.

## Limitaciones y advertencias

- El nombre histórico `ConvNext-OD` sugería detección de objetos, pero el grafo no contiene cabeza de detección; usarlo para localización de objetos produciría resultados incorrectos.
- La precisión (accuracy) no está medida ni publicada para este repositorio; no hay garantía documentada de que la auto-cast INT8 preserve la precisión del modelo FP32 original.
- Solo se ha validado la compilación para 12 núcleos de IA; la configuración de 1 núcleo falla de forma reproducible.
- Requiere hardware propietario (R-Car X5H con NPU NPX6) y el runtime MWMX; no es desplegable en infraestructura estándar sin conversión adicional.
- Modelo de visión sin capacidades de lenguaje, razonamiento o agentes; no admite tool calling.
- Riesgo de sesgo heredado de ImageNet-21k/1k: las 1000 clases son genéricas y no cubren dominios específicos de automoción, lo que puede provocar clasificaciones erróneas en escenas de conducción.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del checkpoint base de timm y de los datos de entrenamiento debe verificarse por separado según el caso de uso.
- El repositorio figura con 0 descargas y 0 likes, y la model card está marcada como recién renombrada; conviene confirmar con el autor qué checkpoint se pretendía publicar si el objetivo real era detección.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/ConvNeXt-Base-ONNX
- Modelo base en timm: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k
- Configuración OpenMMLab de referencia: https://github.com/open-mmlab/mmpretrain/blob/main/configs/convnext/metafile.yml
- Renesas Electronics (sitio corporativo): https://www.renesas.com/en
- Renesas, página de productos: https://www.renesas.com/en/products
- Renesas, información corporativa: https://www.renesas.com/en/about
