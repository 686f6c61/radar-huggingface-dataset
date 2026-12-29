# Xylolabs/Qwen3-VL-2B-Vision-DEEPX

## Resumen

Qwen3-VL-2B-Vision-DEEPX es una exportación cuantizada en INT8 del torre de visión (vision tower) de Qwen/Qwen3-VL-2B-Instruct, empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime dx-open-runtime. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con DEEPX Co., Ltd., y su propósito es llevar la codificación de imagen de un modelo visión-lenguaje de 2B parámetros a hardware de borde con NPU.

El repositorio contiene únicamente el encoder visual: la NPU ejecuta las capas lineales y el host ejecuta LayerNorm, RoPE, atención y GELU. El decodificador de texto se distribuye por separado en Xylolabs/Qwen3-VL-2B-DEEPX. La torre funciona como encoder autónomo para entradas de 448 x 448 píxeles y devuelve los tokens de imagen junto con las tres características DeepStack.

Su relevancia actual es práctica: demuestra un flujo reproducible de despliegue de un VLM de 2B en una NPU de borde con cuantización INT8, 105 grafos, 408,5 MB de memoria de dispositivo y una similitud coseno media de 0,9939 frente a PyTorch en float64, con el código C++ y el runtime publicados en abierto bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (torre visual de Qwen3-VL-2B-Instruct) con características DeepStack; grafos DXNN para NPU DX-M1 |
| Parametros totales | No disponible de forma explícita (derivado de Qwen3-VL-2B-Instruct, 2B en el modelo completo; el subconjunto de la torre visual no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; entrada de imagen fija de 448 x 448 píxeles, salida de 196 tokens de 2048 dimensiones más tres bloques DeepStack |
| Tipos de cuantizacion | INT8 (pesos y grafos DXNN) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | Grafos DXNN (formato propio de DEEPX), empaquetado con el runtime dx-open-runtime; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión de la torre visual de Qwen/Qwen3-VL-2B-Instruct (revisión 89644892e4d8) a 105 grafos DXNN en INT8 para la NPU DX-M1. La partición de cómputo es explícita: la NPU ejecuta las capas lineales y el host asume LayerNorm, RoPE, atención y GELU. El runtime es dx-open-runtime (etiqueta cpp-runtime-3.2.2) con el driver dxm1-open 3.1.0 sobre Linux, y el punto de entrada es src/vit.cpp compilado con g++ -O3 -std=c++20 -fopenmp.

No se ha realizado entrenamiento adicional: se trata de una cuantización y exportación del modelo base. El preprocesado debe replicarse fielmente con el image processor de Qwen/Qwen3-VL-2B-Instruct: redimensionado bicúbico a 448 x 448, conversión a parches y volcado a float32 little-endian. La salida son cuatro bloques float32 de 196 x 2048: los tokens de imagen y las tres características DeepStack. El decodificador de texto, necesario para generar respuestas, está en el repositorio Qwen3-VL-2B-DEEPX.

## Capacidades

- Extracción de características de imagen: codifica una imagen de 448 x 448 en 196 tokens de 2048 dimensiones.
- Generación de características DeepStack: devuelve tres bloques adicionales (DeepStack 1-3) para fusión multiescala con el decodificador.
- Ejecución en NPU de borde: descarga las capas lineales a la DX-M1 mediante grafos DXNN compilados.
- Integración con VLM: al combinarse con Qwen3-VL-2B-DEEPX permite el ciclo imagen-texto completo (preguntas visuales, descripción, OCR), siempre que el decodificador se despliegue aparte.
- Pipeline declarado: image-feature-extraction.
- No incluye generación de texto, tool calling, razonamiento ni capacidades de agente por sí mismo: esas funciones residen en el decodificador de texto separado.

## Casos de uso

- Inspección visual en dispositivos de borde: cámaras o equipos industriales con una DX-M1 codifican cada captura a 196 tokens en local y envían solo el vector al servidor, reduciendo el ancho de banda frente a transmitir la imagen completa.
- Búsqueda y recuperación de imágenes: indexar embeddings de 196 x 2048 para búsqueda por similitud en catálogos, archivos o inventarios sin GPU en el punto de captura.
- Preprocesado de pipelines VLM: usar el encoder como etapa previa que alimenta al decodificador Qwen3-VL-2B-DEEPX en la misma placa, repartiendo el cómputo entre NPU y CPU.
- Control de calidad en línea de producción: clasificación y detección de anomalías A/B contra embeddings de referencia con una latencia de codificación de 2,24 s por imagen en el hardware medido.
- Sistemas de accesibilidad o lectura de documentos: captura con móvil o cámara IP, extracción de tokens y envío al decodificador para OCR o descripción de escena.
- Prototipado de robótica y vehículos autónomos ligeros: uso de características DeepStack para fusión multimodal en plataformas con presupuesto térmico y de memoria reducido (408,5 MB en dispositivo).
- Evaluación comparativa de cuantización: emplear los ficheros out/image.out.f32 para medir el error de la cuantización INT8 frente a PyTorch en float64.

## Benchmarks y rendimiento

Mediciones publicadas por el autor. Entorno: DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, dxm1-open 3.1.0; imágenes de 448 x 448; mediana de 80 codificaciones (8 imágenes de COCO val2017, 10 repeticiones cada una); referencia PyTorch en float64.

| Metrica | Valor |
|---|---:|
| Tiempo de codificacion (1 imagen) | 2,24 s |
| Tiempo de firmware en NPU | 0,205 s (1.336 llamadas) |
| Memoria de dispositivo | 408,5 MB (105 grafos) |
| Memoria de host para valores atipicos | 808 MB |
| Coseno medio (196 tokens) | 0,9939 |
| Coseno DeepStack 1-3 | 0,9997 / 0,9967 / 0,9958 |

No se publican resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El desglose completo está en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Acelerador: NPU DEEPX DX-M1 (factoría M.2, PCIe 3.0 x4), con firmware 2.7.6 validado.
- Memoria de dispositivo: 408,5 MB para los 105 grafos DXNN.
- Memoria del host: 808 MB adicionales para manejar valores atípicos; más el espacio de trabajo del proceso y del runtime.
- CPU de referencia: Ryzen 5 9600X; el host ejecuta LayerNorm, RoPE, atención y GELU, por lo que el rendimiento depende del núcleo y de OpenMP.
- GPU dedicada: no se requiere ni se soporta en esta exportación; el formato DXNN es específico de DEEPX.
- Despliegue: dx-open-runtime (cpp-runtime-3.2.2) y driver dxm1-open 3.1.0 sobre Linux; compilación con g++ -O3 -std=c++20 -march=native -fopenmp. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,24 s por imagen de extremo a extremo en el host de referencia, de los cuales 0,205 s corresponden a la NPU; es decir, el cuello de botella está en el host.
- No cabe en GPU de consumo ni en CPU convencional sin el hardware DEEPX, por el formato de grafos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Vision-DEEPX (este) | Torre visual de un modelo de 2B | Imagen 448 x 448, 196 tokens | Grafos DXNN INT8 | Apache 2.0 | 72 descargas, 0 likes; repo de 1,2 GB |
| Qwen/Qwen3-VL-2B-Instruct | 2B (VLM completo) | Contexto de texto de Qwen3-VL y entrada de imagen variable | Safetensors (PyTorch) | Apache 2.0 | Modelo oficial de Qwen en Hugging Face |
| Qwen3-VL-2B-DEEPX | Decodificador de texto del mismo modelo base | No disponible | Grafos DXNN | Apache 2.0 | Publicado por Xylolabs; necesario para generar texto |
| Alternativas de encoder INT8 para NPU de terceros | No disponible | No disponible | No disponible | No disponible | No se identifican en la información proporcionada |

La comparación directa solo es válida frente al modelo base de Qwen: este repositorio no genera texto, solo la etapa visual. No hay datos de rendimiento publicados de Qwen3-VL-2B-Instruct en la ficha para comparar resultados de tareas.

## Limitaciones y advertencias

- No es un modelo completo: sin el decodificador Qwen3-VL-2B-DEEPX no puede responder preguntas ni generar descripciones; su salida son tensores float32.
- Resolución fija de 448 x 448 con 196 tokens: las imágenes se redimensionan con bicúbico, con pérdida de detalle en escenas de alta resolución o texto fino.
- Dependencia de hardware propietario: requiere una NPU DEEPX DX-M1 y el driver dxm1-open sobre Linux; el formato DXNN no es portable a GPU o CPU genéricas.
- Rendimiento dominado por el host: 2,24 s por imagen frente a 0,205 s en NPU; el reparto de capas (atención y LayerNorm en CPU) limita el throughput.
- Error de cuantización: coseno medio de 0,9939 y 0,9958-0,9997 en las características DeepStack; puede degradar tareas que dependan de matices finos de la imagen.
- Riesgo de alucinación: aplicable en última instancia a la combinación con el decodificador de texto Qwen3-VL-2B, no evaluado en esta ficha.
- Sesgos: no se documentan en la model card; se heredan los del modelo base de Qwen, no disponibles en la información proporcionada.
- Idiomas soportados: no disponible; no hay evaluación multilingüe del encoder.
- Licencia Apache 2.0 heredada de Qwen; debe conservarse el NOTICE y cumplir las obligaciones de atribución. DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX; soporte y mantenimiento no garantizados.
- Repositorio joven (creado el 15 de diciembre de 2026, 72 descargas) con validación limitada a 8 imágenes de COCO val2017.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct (revisión 89644892e4d85e24eaac8bacfd4f463576704203)
- Decodificador de texto: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (recursos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE y NOTICE dentro del repositorio del modelo
