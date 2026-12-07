# singletonstudio/DDColor-Large-CoreML

## Resumen

DDColor-Large-CoreML es una conversión a Core ML del modelo DDColor, un sistema de colorización automática de fotografías en blanco y negro presentado en el paper "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders" (ICCV 2023) por Xiaoyang Kang, Tao Yang, Wenqi Ouyang, Peiran Ren, Lingzhi Li y Xuansong Xie. La conversión la publica el usuario singletonstudio y emplea los pesos large por defecto `piddnad/ddcolor_modelscope`, con un encoder ConvNeXt-L preentrenado en ImageNet.

El modelo resuelve una tarea de image-to-image muy concreta: dado un input RGB de 512 × 512 convertido a escala de grises en espacio CIELAB (canales a y b a cero), predice los canales de cromaticidad a y b que, combinados con la luminancia original, producen una fotografía coloreada. No es un modelo de lenguaje ni un transformer generativo de texto: es una red de visión especializada en colorización fotorrealista.

Su relevancia actual es práctica: está empaquetado como `mlprogram` de Core ML con deployment target iOS 18, lo que permite ejecutarlo en dispositivo dentro de aplicaciones iPhone (el autor lo usa en la app Halo, herramienta "Colorize"). El repositorio ocupa 0,9 GB y la licencia Apache-2.0 cubre tanto código como pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDColor con doble decodificador y encoder ConvNeXt-L (large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 512 × 512) |
| Tipos de cuantizacion | float32 (única precisión publicada) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `mlpackage` (`mlprogram`), deployment target iOS 18 |

## Arquitectura y entrenamiento

DDColor emplea una arquitectura de doble decodificador sobre un encoder ConvNeXt-L. El encoder extrae características de la imagen de entrada; los decodificadores predicen los canales a y b de CIELAB. En esta conversión, los hooks del encoder del código original se sustituyen por paso explícito de características para permitir el trazado del grafo, sin modificar la red. El input es un tensor Float32 `[1, 3, 512, 512]` con RGB planar en rango 0…1, imagen redimensionada a 512 × 512 y convertida a gris en CIELAB; la normalización ImageNet se aplica dentro del modelo. El output es `ab_channels`: Float32 `[1, 2, 512, 512]` con los canales a y b que se combinan con la luminosidad de la foto original.

Los pesos provienen de `piddnad/ddcolor_modelscope` (commit `060f67494e31883a4b13cb27f889f3154847ada4`), con encoder ConvNeXt-L entrenado en ImageNet. La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento de DDColor, ni si hubo RLHF/DPO (no aplica en un modelo de visión). La precisión de la conversión es float32; frente a PyTorch en dos fotos, la diferencia máxima en canales a/b es 0,0125 y la media 0,0003 en unidades Lab.

## Capacidades

- Colorización automática de fotografías en blanco y negro: predice cromaticidad a/b en CIELAB a partir de una imagen de entrada de 512 × 512.
- Salida determinista de canales a/b que se combinan con la luminancia original para reconstruir la imagen coloreada.
- Ejecución en dispositivo en iOS 18 o superior mediante Core ML (`mlprogram`).
- Integración en apps iPhone (uso declarado en la herramienta "Colorize" de la app Halo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Restauración de fotografías familiares antiguas: el usuario carga una foto en blanco y negro en una app iOS y el modelo devuelve los canales a/b para colorearla en el dispositivo, sin enviar la imagen a un servidor.
- Herramienta de edición fotográfica integrada: un editor de imágenes en iPhone puede ofrecer un botón "Colorize" que ejecuta el `mlpackage` localmente con Core ML y compone el resultado con la luminancia original.
- Digitalización de archivos históricos: digitalizadores o apps de patrimonio pueden colorear lotes de imágenes escaneadas en 512 × 512 para previsualización, con procesamiento local y licencia Apache-2.0 que permite uso comercial.
- Funcionalidad offline en dispositivos Apple: al ejecutarse en Core ML, funciona sin conexión, útil en entornos sin red o con requisitos de privacidad estrictos.
- Prototipado rápido de pipelines de colorización: investigadores pueden usar el `mlpackage` como referencia float32 y comparar su salida (diferencia máxima 0,0125 en Lab) con implementaciones PyTorch.
- Aplicaciones de accesibilidad o previsualización: generar versiones coloreadas de imágenes monocromas para revisión rápida en apps de iOS 18+, dado el tamaño manejable del repo (0,9 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la fidelidad de la conversión frente a PyTorch en dos fotos: diferencia máxima en canales a/b de 0,0125 y media de 0,0003 en unidades Lab, con precisión float32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,9 GB y la inferencia es float32 sobre entrada 512 × 512, por lo que el consumo de memoria es moderado pero no cuantificado en la model card.
- GPU recomendadas: no disponible; el destino declarado es ejecución en dispositivo Apple (iPhone con iOS 18+) mediante Core ML, no GPU de servidor.
- ¿Cabe en GPU consumer? No se especifica; el formato Core ML está orientado a hardware Apple (Neural Engine/GPU integrada), no a GPUs NVIDIA.
- Opciones de despliegue: Core ML en iOS 18 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DDColor-Large-CoreML (este) | no disponible (ConvNeXt-L) | 512 × 512 fijo | Diferencia máx. 0,0125 vs PyTorch en Lab (2 fotos) | Apache-2.0 | Core ML, iOS 18+ |
| DDColor original (piddnad/ddcolor_modelscope) | no disponible (ConvNeXt-L) | 512 × 512 | Referencia PyTorch del que deriva esta conversión | Apache-2.0 | Pesos en Hugging Face |
| Otras alternativas de colorización | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en colorización; no sirve para generación de texto, código, razonamiento ni tareas de lenguaje.
- Entrada fija de 512 × 512: imágenes de otra resolución deben redimensionarse, lo que puede degradar el detalle en fotos grandes.
- La colorización es una predicción probabilística: puede producir colores plausibles pero incorrectos respecto a la realidad histórica de la foto (riesgo análogo a la alucinación en visión).
- Solo se publica precisión float32; no hay versiones cuantizadas (int8, fp16) en la información disponible.
- Requiere iOS 18 o superior como deployment target, lo que limita su uso a dispositivos Apple relativamente recientes.
- No se documentan sesgos demográficos ni de otro tipo en la model card; al entrenarse con datasets de imágenes, puede heredar sesgos de color y contexto de esos datos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos originales y del dataset de entrenamiento de DDColor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente y poco validada por la comunidad.
- La fidelidad de la conversión solo se verificó en dos fotos, por lo que la robustez en dominios diversos no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/singletonstudio/DDColor-Large-CoreML
- Pesos originales: https://huggingface.co/piddnad/ddcolor_modelscope
- Código fuente DDColor: https://github.com/piddnad/DDColor
- Paper (ICCV 2023): "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders", Xiaoyang Kang, Tao Yang, Wenqi Ouyang, Peiran Ren, Lingzhi Li, Xuansong Xie
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Script de conversión: `Tools/ModelConversion/convert_ddcolor.py` en el repositorio de la app Halo (no se proporciona URL directa)
