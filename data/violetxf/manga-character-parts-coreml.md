# VioletXF/manga-character-parts-coreml

## Resumen

VioletXF/manga-character-parts-coreml es un paquete de inferencia móvil que agrupa varios modelos independientes para segmentación de personajes de manga. No se trata de un modelo único, sino de una integración experimental de cinco componentes: detección de cabeza (DeepGHS head_detect_v2.0_s), segmentación de primer plano (SkyTNT ISNetIS), un parser de anime (StyleAnime convertido a Core ML), un generador de colorización de tamaño fijo (derivado de Faridzar manga-colorization-v2) y una extensión de piel corporal (AnimeSeg v3). El paquete está orientado a despliegue en dispositivos Apple mediante Core ML, aunque también incluye los grafos ONNX originales.

El propósito es proporcionar guías de referencia de color por partes (pelo, piel de la cabeza, piel del cuerpo) para aplicaciones de coloreado asistido de cómics. El autor lo describe explícitamente como "una integración de investigación multi-modelo, no un segmentador de manga universalmente preciso ni un colorizador autónomo". El tamaño total del paquete es de 864.790.464 bytes antes de la compilación específica para dispositivo.

La relevancia es limitada pero concreta: demuestra un patrón de empaquetado reproducible con checksums inmutables, contratos de entrada documentados y comparativas de precisión FP32 frente a FP16 medidas localmente en Apple Silicon. La licencia de la colección no está disponible y varios pesos subyacentes tienen términos de redistribución sin resolver.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Integración multi-modelo: detector de cabeza, ISNetIS (segmentación), parser tipo Mask2Former (StyleAnime), generador de colorización, AnimeSeg v3 (Mask2Former) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, sin contexto textual) |
| Tipos de cuantización | FP32 y FP16 (ONNX); FP16 Core ML para el parser |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible para la colección; componentes individuales: MIT (head detection), Apache-2.0 (foreground), sin licencia explícita (parser StyleAnime, generador, body-skin) |
| Formato de pesos | ONNX (opset 17), Core ML (.mlpackage), safetensors (checkpoint origen de AnimeSeg v3) |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo propio: compone checkpoints de terceros y los convierte a formatos desplegables. `head.onnx` es el detector DeepGHS head_detect_v2.0_s con entrada RGB bicúbica de 640×640. `foreground.onnx` es ISNetIS original en FP32 (176.069.933 bytes) que segmenta primer plano a 1024; su derivado FP16 (88.070.593 bytes) se generó con onnx 1.17.0 y onnxconverter-common 1.16.0 usando `keep_io_types=True`, `min_positive_val=0` y `max_finite_val=65504`. `Parts.mlpackage` es el parser StyleAnime convertido a FP16 Core ML con entrada float32 RGB normalizada ImageNet `[1,3,512,512]` y salida int32 de etiquetas `[1,512,512]` con 19 clases.

`generator512.onnx` es un derivado de forma fija `[1,5,512,512]` del export FP16 de Faridzar manga-colorization-v2, conservando todos los pesos y nodos; su salida RGB ya está en rango 0–1. `body-skin.onnx` añade AnimeSeg v3 (Mask2Former, checkpoint `anime_seg_mask2former_v3.safetensors`, SHA-256 `f6764a379496712a92d1a85f852a81155cd79132a3e050b77c972be7e1cec394`) con entrada normalizada `[1,3,768,768]` y salida de etiquetas `[1,768,768]`; la interpolación de máscara se procesa en franjas de 64 filas con coordenadas bilineales de centro de píxel y bordes replicados para coincidir con el kernel GridSample nativo de ORT. No se documentan volúmenes de entrenamiento, composición de dataset ni etapas de RLHF/DPO, ya que son pesos preentrenados de terceros.

## Capacidades

- Detección de cabeza de personaje en recortes cuadrados de 640 píxeles.
- Segmentación de primer plano (personaje frente a fondo) a resolución 1024.
- Parsing semántico de regiones de anime en 19 clases sobre parches de 512×512.
- Colorización de parche fijo 512×512 con salida RGB normalizada 0–1.
- Segmentación de piel corporal (clase 1) en recortes de personaje y recortes de torso anclados a la cabeza para personajes altos.
- Unión de máscaras de cabeza y cuerpo antes de la transferencia de color, con paletas de referencia separadas.
- Protección de diálogo y composición de partes a resolución nativa en la aplicación de referencia.
- Conmutación entre precisión Fast (FP16) y Full (FP32) para el primer plano, con cachés de máscara, paleta y página renderizada independientes por precisión.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Coloreado asistido de páginas de manga en aplicaciones iOS/iPadOS: el paquete se compila a Core ML y se ejecuta en el dispositivo, permitiendo transferir paletas de referencia por partes (pelo, piel de cabeza, piel corporal) sin enviar la imagen a un servidor.
- Herramienta de rotulación y limpieza de scans: la máscara de primer plano a 1024 permite separar personaje de fondo para sustituir tramas o fondos antes de la publicación.
- Pipeline de preprocesado para datasets de investigación: los grafos ONNX con contratos de entrada documentados (formas, normalización, dtypes) permiten generar máscaras por partes de forma reproducible con checksums verificables.
- Editor de fan-art con capas separadas: el parser de 19 clases posibilita aislar pelo, ropa y piel para recolorear selectivamente sin repintar el rostro ni el diálogo.
- Prototipado de transferencia de color por referencia: el generador de 512×512 acepta una referencia de paleta y un line-art para producir un parche coloreado, útil en flujos de prueba antes de integrar un modelo de página completa variable.
- Aplicación de accesibilidad o visualización en tiempo real: la variante FP16 del primer plano reduce el tiempo de llamada en caliente a 0,215–0,225 s frente a 0,34–0,35 s en FP32 sobre Apple Silicon, adecuada para previsualizaciones interactivas.
- Evaluación comparativa de precisión FP16 frente a FP32 en dispositivos Apple: el paquete incluye scripts de conversión y fixtures públicas que permiten reproducir las mediciones de RSS y error de probabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque no es un modelo de lenguaje. Las únicas mediciones disponibles son locales sobre Apple Silicon nativo con ORT/Core ML, sobre ocho recortes de cabeza públicos:

| Métrica | FP32 | FP16 |
|---|---|---|
| Tiempo de llamada en caliente (primer plano) | 0,34–0,35 s | 0,215–0,225 s |
| RSS pico de proceso | 629–635 MB | 466 MB |
| Píxeles que cruzan el umbral 0,5 (8 máscaras 512²) | — | 1 |
| Error máximo de probabilidad | — | 0,00854 |
| Inferencia solo CPU | 3,94 s | 4,02 s |
| Memoria de proceso solo CPU | 745 MB | 1,01 GB |

En dos páginas públicas de extremo a extremo se mantuvieron resultados idénticos de revisión de personajes; una tuvo píxeles renderizados exactamente idénticos y la otra un error absoluto medio por canal de 0,001267/255 con máximo de 3/255. El autor advierte que la concordancia de conversión no equivale a precisión semántica y que la calidad en dispositivo físico y la puntuación humana independiente no se han medido.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo ocupa 864.790.464 bytes en disco; el RSS pico medido en Apple Silicon es de 466 MB (FP16) a 635 MB (FP32) para el primer plano, y de 745 MB a 1,01 GB en modo solo CPU.
- GPU recomendadas: no se documentan GPU discretas; el objetivo es Apple Silicon (Core ML) con ejecución nativa ORT. La inferencia solo CPU también está soportada.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon y en CPU convencionales; las mediciones de iPhone/iPad están pendientes según el autor.
- Opciones de despliegue: Core ML (.mlpackage), ONNX Runtime (opsets 17), conversión reproducible con onnx 1.17.0 y onnxconverter-common 1.16.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión.
- Latencia y throughput: 0,215–0,225 s por llamada FP16 y 0,34–0,35 s FP32 en Apple Silicon; en solo CPU, aproximadamente 4 s por llamada. El autor recomienda FP32 para uso exclusivo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| VioletXF/manga-character-parts-coreml | Paquete multi-modelo (detección, segmentación, parsing, colorización) | 640², 1024, 512², 768² | no disponible (componentes mixtos) | Hugging Face, 4 descargas |
| skytnt/anime-seg (ISNetIS) | Segmentación de primer plano | variable | Apache-2.0 | Hugging Face |
| suzukimain/AnimeSeg v3 | Segmentación semántica de anime (Mask2Former) | 768² | sin términos de redistribución declarados | Hugging Face |
| StyleAnime (parser original) | Parsing de anime en 19 clases | 512² | arquitectura MIT, checkpoint sin licencia explícita | fuente original |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un segmentador universalmente preciso ni un colorizador autónomo; el propio autor lo califica de integración experimental.
- Las máscaras por sí solas no establecen una propiedad fiable del personaje: perfiles, ojos cerrados, personas solapadas y pelo fuera del recorte de cabeza pueden quedar sin asignar.
- La extensión de piel corporal puede producir derrame ocasional en muñequeras o ropa y omisiones de piel.
- La licencia de la colección no está disponible y varios pesos subyacentes (parser StyleAnime, generador de colorización, AnimeSeg v3) no tienen términos de redistribución explícitos; no hay autorización comercial declarada.
- La concordancia de conversión no garantiza precisión semántica; la calidad en dispositivo físico y la evaluación humana independiente no se han medido.
- FP16 no es más rápido ni más ligero en modo solo CPU (4,02 s y 1,01 GB frente a 3,94 s y 745 MB en FP32); se recomienda FP32 en ese escenario.
- El generador de 512×512 es de forma fija y no sustituye al modelo de página completa de tamaño variable.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí de errores de segmentación y coloración no detectables sin revisión humana.
- No hay soporte multilingüe ni de texto; el paquete no procesa diálogo más allá de la protección de regiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VioletXF/manga-character-parts-coreml
- Fuente del primer plano (skytnt/anime-seg, revisión 493cb60893f47441b26ec4fb9a306bce9e342982): https://huggingface.co/skytnt/anime-seg
- Fuente de la extensión de piel corporal (suzukimain/AnimeSeg, revisión c96402281c15e7761392012ec04f171ec884866f): https://huggingface.co/suzukimain/AnimeSeg
- Repositorio de AnimeSeg v3: https://huggingface.co/suzukimain/AnimeSeg
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos ni repositorios adicionales.
