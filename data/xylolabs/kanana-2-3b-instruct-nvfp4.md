# Xylolabs/kanana-2-3b-instruct-NVFP4

## Resumen
`Xylolabs/kanana-2-3b-instruct-NVFP4` es una version cuantizada en formato NVFP4 (W4A16, 4 bits en pesos y 16 bits en activaciones) del modelo `kakaocorp/kanana-2-3b-instruct`, un small language model de 3.000 millones de parametros desarrollado por Kakao como parte de su segunda generacion de SLM (Kanana-2 SLM).

La relevancia de esta ficha reside en que el checkpoint base se ha comprimido a 2,92 GB mediante el pipeline de cuantizacion de Xylolabs (modelopt_fp4), manteniendo una fidelidad medible frente al original en BF16: KL media de 0,07047 y acuerdo top-1 del 87,65% sobre ventanas de 512 tokens. El modelo base fue preentrenado desde cero en clusters de TPU y ajustado con SFT y RL, con soporte nativo de contexto de hasta 32.768 tokens y una arquitectura híbrida con atencion de ventana deslizante en los modelos de 1.3B (el 3B actua como punto de partida de esa cascada).

Es relevante ahora porque demuestra que es viable servir modelos coreanos de alto rendimiento en hardware con memoria limitada (por ejemplo, un unico NVIDIA DGX Spark) mediante vLLM con el backend `modelopt_fp4`, sin recurrir a cuantizaciones de 8 bits o formatos legacy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3` en la ficha de Hugging Face; el modelo base es un transformer denso con atencion, segun la nomenclatura de la serie Kanana-2 SLM) |
| Parametros totales | ~3.000 millones (3B, segun la denominacion del modelo base); el recuento exacto no esta verificado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens nativos (32K) |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos en 4 bits, activaciones en 16 bits); archivos sin escalas de activacion |
| Idiomas soportados | No disponible en la informacion proporcionada; el modelo base Kanana-2 incluye un tokenizer optimizado para coreano |
| Licencia | Kanana Open License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Safetensors (formato NVFP4 compatible con vLLM `modelopt_fp4`) |

## Arquitectura y entrenamiento
El modelo base `kanana-2-3b-instruct` pertenece a la segunda generacion de Small Language Models de Kakao (Kanana-2 SLM). Fue preentrenado desde cero en clusters de TPU y posteriormente ajustado con supervised fine-tuning y aprendizaje por refuerzo (RL), lo que le confiere capacidades de seguimiento de instrucciones y razonamiento. La serie Kanana-2 usa un tokenizer propio (Kanana-2 tokenizer) que mejora la eficiencia de tokenizacion en coreano en mas de un 30% respecto a la generacion anterior.

La version de 3B es la base de la cascada de compresion y destilacion que produce los modelos de 1.3B y 0.9B; estos ultimos adoptan un esquema hibrido de atencion con ventana deslizante (SWA) en proporcion 3:1 respecto a capas de atencion completa, con ventana de 1024 tokens y YaRN en las capas completas, lo que reduce el uso de KV-cache hasta un ~72,7% a 32K de contexto. La version cuantizada que nos ocupa aplica NVFP4 con el pipeline `tensix-bfp-gptq` de Xylolabs: se cuantizan pesos en 4 bits agrupados con escalas compartidas por capas fusionadas en vLLM y se sirven con `--quantization modelopt_fp4`, sin escalas de activacion. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, composicion del dataset ni detalles concretos del proceso RL.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`, formato conversacional/chat).
- Seguimiento de instrucciones mejorado mediante SFT y RL sobre el checkpoint base.
- Razonamiento multi-paso y tareas de conocimiento general.
- Soporte de contexto largo de hasta 32.768 tokens, adecuado para dialogos extensos y documentos largos.
- Capacidades multilingues: no disponibles como lista explicita; el modelo base esta optimizado para coreano y, presumiblemente, para ingles, pero no se confirma en la informacion proporcionada.
- Comptibilidad con Hugging Face Transformers y Text Generation Inference (tags `text-generation-inference` y `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso
- Chat de atencion al cliente en coreano: el modelo soporta conversaciones multi-turno con ventana de 32K tokens, lo que permite mantener el historial completo de una sesion extensa; la cuantizacion NVFP4 reduce los requisitos de memoria y facilita despliegue en servidores modestos.
- Asistentes en dispositivos con memoria limitada: el checkpoint ocupa 2,92 GB, por lo que puede servirse en un unico NVIDIA DGX Spark o en GPUs de gama media con vLLM y `--quantization modelopt_fp4`.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre textos de hasta 32K tokens nativamente, util en pipelines de analisis documental.
- Generacion de texto en produccion con requisitos de coste: al ser una cuantizacion W4A16, se reduce el ancho de banda de memoria por token decodificado, con una perdida medida de calidad (KL media 0,07047; top-1 87,65%) que puede ser aceptable para tareas de clasificacion, resumen o chat no critico.
- Integracion en endpoints compatibles con Hugging Face: el tag `endpoints_compatible` permite desplegar el modelo en infraestructura gestionada que sirva pesos safetensors a traves de transformers.
- Desarrollo y evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles como referencia para medir el impacto de NVFP4 frente a BF16 en modelos de 3B.
- Investigacion academica sobre SLM coreanos: permite reproducir evaluaciones del modelo Kanana-2 SLM serializado en entornos que no disponen de BF16 por limitaciones de memoria.

## Benchmarks y rendimiento

| Metrica | NVFP4 (W4A16) | BF16 (referencia) |
|---|---|---|
| Tamano | 2,92 GB | No disponible |
| KL WikiText-2 | 0,05636 | 0 (referencia) |
| KL Chat | 0,08108 | 0 (referencia) |
| KL Held-out | 0,07397 | 0 (referencia) |
| KL medio | 0,07047 | 0 |
| Acuerdo top-1 | 87,65% | - |
| Perplejidad WikiText-2 (DGX Spark) | 18,1 | 17,2 |
| Perplejidad Held-out (DGX Spark) | 27,6 | 26,0 |
| Perplejidad con activaciones 4 bits | 30,2 / 46,5 | - |
| Respuestas correctas | 6/7 | 7/7 |

Evaluacion realizada sobre 80 ventanas de WikiText-2, 35 de chat y 39 held-out de 512 tokens, con las escalas que aplica vLLM. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los archivos `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio contienen numeros brutos y de otras cuantizaciones.

## Requisitos de hardware
- VRAM estimada: los pesos ocupan 2,92 GB en disco; en inference con vLLM se recomienda al menos 4-6 GB de VRAM considerando KV-cache y overhead. La longitud de contexto de 32K incrementa el uso de KV-cache, que puede mitigarse si se aplica el esquema SWA del ecosistema Kanana-2 (no confirmado en este checkpoint de 3B).
- GPU recomendadas: NVIDIA DGX Spark (probado por el autor), GPUs con soporte de FP4 (por ejemplo generaciones Hopper/Blackwell para kernels modelopt). A100, H100 o RTX 4090 deberian ser compatibles via vLLM con emulacion o conversion, aunque no estan validadas en la informacion disponible.
- Compatibilidad con GPU de consumo: el tamano (2,92 GB) permite teoricamente cargar en RTX 3060/4060 de 8 GB, pero el soporte de NVFP4 en vLLM depende de la generacion de GPU; no consta validacion en consumer GPU.
- Opciones de despliegue: vLLM `0.35.0rc1.dev499` o superior con `vllm serve Xylolabs/kanana-2-3b-instruct-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-3b-instruct-NVFP4 | ~3B | 32K | Kanana Open License | Hugging Face, 138 descargas | Cuantizado NVFP4 (2,92 GB) |
| kakaocorp/kanana-2-3b-instruct | ~3B | 32K | Kanana Open License | Hugging Face (upstream) | Original en BF16, mayor fidelidad |
| kakaocorp/kanana-2-1.3b-instruct | ~1,3B | 32K | Kanana Open License | Hugging Face | Cascada de poda/destilacion; SWA |
| Otros SLM de ~3B | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativa con otras familias en la informacion dada |

## Limitaciones y advertencias
- La cuantizacion introduce perdida de calidad medible: KL medio 0,07047 y acuerdo top-1 87,65%; la perplejidad en WikiText-2 sube de 17,2 (BF16) a 18,1 (NVFP4), y si se cuantizan tambien las activaciones a 4 bits el deterioro es severo (30,2 / 46,5). Solo se recomienda el modo W4A16 provisto.
- La evaluacion de calidad del autor cubre unicamente 154 ventanas de 512 tokens; no hay benchmarks estandar de dominio (razonamiento, codigo, matematicas) publicados.
- Riesgo de alucinacion inherente a un SLM de 3B; no se documentan controles adicionales de factibilidad.
- Idiomas soportados no disponibles en la informacion proporcionada; el upstream esta optimizado para coreano y, presumiblemente, ingles.
- Licencia: Kanana Open License, etiquetada como `other`. Es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no se garantiza que el uso comercial este permitido sin condiciones adicionales.
- Restricciones de despliegue: `modelopt_fp4` es un formato reciente y depende de vLLM >= 0.35.0rc1.dev499; la compatibilidad con otros motores de inferencia (llama.cpp, TensorRT-LLM, TGI) no esta documentada.
- La ficha advierte que el recuento de parametros no esta verificado; no se debe inferir tamano de pesos o VRAM a partir del recuento publico.
- El checkpoint se actualizo el 2026-12-23 (reemplazo de pesos para compartir escalas entre capas fusionadas y eliminar escalas de activacion); conviene fijar un commit concreto en produccion.
- No se documenta soporte de tool calling, agentes ni funciones multimodal, por lo que no es adecuado para flujos que dependan de esas capacidades sin validacion adicional.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao: https://tech.kakao.com/posts/826
- Ficheros de evaluacion en el repositorio: `BENCHMARKS.md` y `accuracy-by-size.csv` (disponibles en la raiz del repositorio de Hugging Face)
