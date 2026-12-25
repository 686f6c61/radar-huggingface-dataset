# rikai-translate/Rikai-Chinese-English-Translation-0.5B

## Resumen

Rikai Chinese-English Translation 0.5B es un modelo de traduccion bidireccional chino-ingles desarrollado por rikai-translate, afinado a partir del modelo base NiuTrans/LMT-60-0.6B-Base. Con 507,5 millones de parametros, esta disenado para ejecutarse completamente offline en dispositivos locales, incluyendo Apple Silicon mediante MLX y entornos con llama.cpp a traves de GGUF. Su propuesta principal es ofrecer calidad de traduccion competitiva con modelos mucho mas grandes (de 0,8B a 2B de parametros) en un paquete de menos de 350 MB cuantizado a 4 bits.

El modelo emplea una arquitectura basada en Qwen3 (segun los tags del repositorio) y se distribuye en multiples formatos: safetensors en fp16, MLX en 8 y 4 bits, y GGUF en Q8_0 y Q4_K_M. Soporta exclusivamente chino e ingles como idiomas de traduccion, con una licencia comunitaria propia (rikai-community-license) que restringe el uso gratuito a determinados casos.

Su relevancia actual radica en la combinacion de tamano reducido, calidad de traduccion equiparable a modelos mas grandes y capacidad de despliegue en hardware muy limitado, lo que lo hace adecuado para aplicaciones de traduccion en dispositivo, entornos sin conexion y escenarios con restricciones de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (segun tags del repositorio) |
| Parametros totales | 507.576.320 (~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (safetensors), MLX 8-bit affine (group size 64), MLX 4-bit affine (group size 64), GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | rikai-community-license (licencia comunitaria con restricciones) |
| Formato de pesos | safetensors, MLX, GGUF |
| Modelo base | NiuTrans/LMT-60-0.6B-Base |
| Tamano del repo | 2,7 GB |
| Pipeline | translation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del modelo base NiuTrans/LMT-60-0.6B-Base, que a su vez presenta una arquitectura de tipo Qwen3 segun los metadatos del repositorio. Con 507,5 millones de parametros, se trata de un transformer denso (no MoE) orientado especificamente a la tarea de traduccion bidireccional chino-ingles.

Los detalles concretos sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning y el uso de tecnicas como RLHF o DPO no estan disponibles en la informacion proporcionada. La model card menciona que el modelo base LMT-60 incluye en sus datos de fine-tuning los conjuntos NTREX-128 y WMT14-23, lo que motivo que la evaluacion del modelo Rikai se realizara sobre conjuntos alternativos (FLORES-200 devtest, WMT24++, WMT25 y BOUQuET) para evitar contaminacion. El prompt de inferencia sigue el formato de Hy-MT en una plantilla ChatML, con instrucciones en chino que especifican el idioma destino y solicitan unicamente la traduccion sin explicaciones adicionales.

## Capacidades

- Traduccion bidireccional chino-ingles (zh→en y en→zh) con un unico modelo.
- Ejecucion completamente offline en dispositivo, sin dependencia de servicios en la nube.
- Soporte de multiples formatos de despliegue: transformers (safetensors), MLX (Apple Silicon) y llama.cpp (GGUF).
- Compatibilidad con cuantizacion agresiva (4 bits) manteniendo calidad de traduccion competitiva.
- Traduccion de pasajes completos (no limitado a frases sueltas), segun la evaluacion sobre conjuntos como FLORES-200 y WMT.
- Capacidad conversacional mediante plantilla ChatML, aunque orientada principalmente a la tarea de traduccion.
- No se mencionan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion en dispositivo para aplicaciones moviles y de escritorio: el modelo puede integrarse en apps nativas que necesiten traducir texto chino-ingles sin conexion a internet, gracias a su tamano reducido (321 MB en GGUF Q4_K_M) y su capacidad de ejecucion en CPU o GPU integrada.
- Traduccion de documentacion tecnica en entornos air-gapped: organizaciones con requisitos de privacidad estrictos pueden desplegar el modelo localmente para traducir manuales, especificaciones o documentacion interna entre chino e ingles sin enviar datos a servicios externos.
- Procesamiento por lotes de contenido multilingue: el modelo puede integrarse en pipelines de traduccion masiva (articulos, correos, registros) ejecutandose en hardware modesto, con la ventaja de que el formato GGUF permite desplegarlo en servidores sin GPU dedicada.
- Traduccion integrada en herramientas de desarrollo: editores de codigo, sistemas de documentacion o plataformas de soporte pueden incorporar el modelo para traducir comentarios, issues o documentacion entre ambos idiomas de forma local.
- Aplicaciones de traduccion en tiempo real en Apple Silicon: la disponibilidad de builds MLX en 8 y 4 bits permite ejecutar el modelo en Macs con chip Apple, habilitando traduccion instantanea en aplicaciones de mensajeria o lectura.
- Traduccion de contenido para comercio electronico: fichas de producto, resenas y comunicaciones con clientes entre chino e ingles pueden traducirse localmente, reduciendo costes de API y latencia en entornos de produccion.
- Evaluacion y prototipado de sistemas de traduccion: investigadores pueden usar el modelo como linea base ligera en experimentos de traduccion automatica, aprovechando su licencia comunitaria y su facil despliegue en multiples frameworks.

## Benchmarks y rendimiento

Los resultados publicados en la model card provienen de evaluaciones realizadas por el autor con un juez LLM (GPT-6 Sol) sobre 300 pasajes no vistos en entrenamiento (150 zh→en y 150 en→zh), asi como metricas clasicas (BLEU, chrF++, CometKiwi y MetricX-24) sobre multiples conjuntos de prueba.

| Metrica | Rikai 0.5B | Haidass-Translate-2.0-143M | T5-en-ru-zh-base | SMaLL-100 | LMT-60-0.6B | PLaMo-3-0.8B | LMT-60-1.7B | Hy-MT2-1.8B | Index-Translate-2B |
|---|---|---|---|---|---|---|---|---|---|
| Juez LLM (0-100) ↑ | 70,5 | 37,4 | 32,0 | 37,3 | 57,9 | 67,7 | 64,9 | 68,6 | 69,3 |
| 4 conjuntos, BLEU ↑ | 37,59 | 24,13 | 23,29 | 21,80 | 34,26 | 35,29 | 37,59 | 34,88 | 36,10 |
| 4 conjuntos, chrF++ ↑ | 38,31 | 30,90 | 27,42 | 26,77 | 36,32 | 37,23 | 39,04 | 36,75 | 37,57 |
| FLORES-200 devtest, BLEU ↑ | 37,36 | 27,47 | 25,15 | 23,55 | 35,47 | 35,81 | 38,73 | 33,69 | 35,62 |
| FLORES-200 devtest, chrF++ ↑ | 43,26 | 37,31 | 34,46 | 33,21 | 43,38 | 42,32 | 45,76 | 40,99 | 42,47 |
| 7 conjuntos, CometKiwi ↑ | 82,08 | 79,53 | 73,76 | 72,27 | 81,34 | 81,48 | 82,35 | 82,63 | 82,38 |
| FLORES-200 devtest, CometKiwi ↑ | 84,79 | 83,02 | 78,63 | 77,55 | 84,23 | 84,52 | 84,83 | 84,94 | 84,95 |
| FLORES-200 devtest, MetricX-24 ↓ | 1,61 | 2,24 | 4,06 | 4,82 | 1,97 | 1,70 | 1,55 | 1,42 | 1,49 |

Los conjuntos de evaluacion empleados fueron: FLORES-200 devtest, WMT24++, WMT25 y BOUQuET (4 conjuntos, 5.486 elementos) para BLEU y chrF++; y 7 conjuntos con referencias humanas (12.538 elementos) para CometKiwi y MetricX-24, con 8.191 elementos en direccion en→zh y 4.347 en zh→en. Todos los modelos se decodificaron de forma greedy a 8 bits (MLX) con su prompt recomendado; los modelos sin build MLX se ejecutaron en PyTorch a precision completa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (safetensors), 539 MB en MLX 8-bit, 286 MB en MLX 4-bit, 542 MB en GGUF Q8_0 y 321 MB en GGUF Q4_K_M.
- GPU recomendadas: no se especifican modelos concretos, pero por su tamano el modelo puede ejecutarse en GPUs de consumo general, Apple Silicon (via MLX) y CPUs modernas mediante llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM disponible, y en CPU mediante llama.cpp.
- Opciones de despliegue: transformers, llama.cpp, MLX (Apple Silicon), text-generation-inference (segun tags de endpoints compatibles).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (juez LLM) | Licencia | Formatos |
|---|---|---|---|---|---|
| Rikai 0.5B | ~0,5B | No disponible | 70,5 | rikai-community-license | safetensors, MLX, GGUF |
| PLaMo-3-Translate-0.8B | 0,8B | No disponible | 67,7 | No disponible | No disponible |
| Index-Translate-2B | 2B | No disponible | 69,3 | No disponible | No disponible |
| Hy-MT2-1.8B | 1,8B | No disponible | 68,6 | No disponible | No disponible |
| LMT-60-0.6B | 0,6B | No disponible | 57,9 | No disponible | No disponible |

Rikai 0.5B supera en la evaluacion con juez LLM a modelos de hasta 2B de parametros como Index-Translate-2B (69,3) y Hy-MT2-1.8B (68,6), y supera a PLaMo-3-Translate-0.8B (67,7) en todas las metricas reportadas. En MetricX-24 (error, menor es mejor) y CometKiwi, los modelos mas grandes mantienen ligeras ventajas (Hy-MT2-1.8B obtiene 1,42 en MetricX-24 frente a 1,61 de Rikai), lo que indica que la brecha se reduce pero no desaparece en metricas de calidad semantica.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no cubre otros idiomas.
- La licencia rikai-community-license restringe el uso gratuito a determinados casos; es necesario revisar el archivo LICENSE del repositorio antes de usar el modelo comercialmente.
- El modelo esta orientado exclusivamente a traduccion; no se documentan capacidades de razonamiento general, generacion de codigo, matematicas o vision.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos extensos.
- Al ser un modelo de 0,5B, existe riesgo de alucinacion y errores en traducciones de textos muy tecnicos, ambiguos o con terminologia especializada.
- Los benchmarks publicados han sido generados por el propio autor con un juez LLM propietario (GPT-6 Sol); no se dispone de evaluaciones independientes.
- No se documentan sesgos conocidos ni limitaciones especificas de dominio.
- El modelo base LMT-60 incluye NTREX-128 y WMT14-23 en sus datos de fine-tuning, por lo que los resultados en esos conjuntos no serian representativos; las metricas publicadas evitan esos conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/rikai-translate/Rikai-Chinese-English-Translation-0.5B
- Repositorio del modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B-Base
- Paper de referencia (arxiv:2511.07003): https://arxiv.org/abs/2511.07003
- Repositorio alternativo del mismo modelo (ShoulderPress 155): https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B
