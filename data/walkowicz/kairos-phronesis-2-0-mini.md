# Walkowicz/kairos-phronesis-2.0-mini

## Resumen

Kairos Phronesis 2.0 Mini es un ajuste fino del modelo LiquidAI/d1-2B, un transformer de 1.920 millones de parametros con arquitectura de atencion tipo set y ventana de contexto de 128K. Lo desarrolla el usuario independiente Walkowicz y esta disenado especificamente como modelo de decision: en lugar de generar texto libre, emite una decision estructurada (aceptar, rechazar o abstenerse) a partir de una entrada multimodal (texto e imagen). Se distribuye principalmente en formato GGUF para su uso con llama.cpp.

La propuesta del modelo es el "System One decision making": un unico paso de inferencia que produce un indice de decision calibrado, con abstencion activa cuando la confianza es insuficiente. El autor reporta un ECE de calibracion de 0.0175 y una latencia mediana de 75,9 ms, lo que lo situa en el terreno de los modelos ligeros orientados a produccion con requisitos de baja latencia.

El modelo es bilingue ingles y portugues de Brasil, con licencia Apache 2.0, y esta entrenado mediante SFT sobre slot_logits, GRPO con RLVR y calibracion de temperatura por bucket sobre datos held-out. Es relevante para quienes necesitan un clasificador de decision calibrado y multimodal que quepa en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion tipo set (System One), basado en LiquidAI/d1-2B |
| Parametros totales | 1.728.801.600 (1,92B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GGUF (variantes no detalladas en la informacion disponible) |
| Idiomas soportados | Ingles (en) y portugues de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,1 GB); safetensors referenciados en metadatos |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, un transformer de 1,92B parametros con atencion tipo set y contexto de 128K. El ajuste fino se realizo en tres fases segun la model card: SFT nativo sobre slot_logits (entrenamiento supervisado orientado a la cabeza de decision en lugar de a la generacion de texto), GRPO con RLVR (aprendizaje por refuerzo con recompensa verificable) sobre la politica de decision, y calibracion de temperatura por bucket sobre un conjunto held-out. El dataset de entrenamiento se describe como 50% ingles y 50% portugues de Brasil con "zero leakage" entre splits.

La innovacion principal es el enfoque de decision en un solo paso: el modelo no genera una cadena de razonamiento larga, sino que produce directamente una decision con una confianza calibrada. La cabeza slot_logits sustituye la decodificacion autoregresiva convencional por una clasificacion estructurada, lo que explica la baja latencia reportada (p50 de 75,9 ms). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Decision estructurada en un solo paso con salida calibrada (aceptar, rechazar o abstenerse).
- Abstencion activa: el modelo puede declinar responder cuando la confianza es baja, con cero falsos positivos reportados en el conjunto de abstencion (14/14).
- Entrada multimodal texto e imagen (pipeline image-text-to-text).
- Bilinguismo nativo ingles y portugues de Brasil.
- Calibracion de confianza por bucket (ECE 0.0175).
- Inferencia de baja latencia (p50 de 75,9 ms).
- Compatible con endpoints y con llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el diseno es de un solo paso).
- Modo thinking: no disponible.

## Casos de uso

- Moderacion de contenido con abstencion: el modelo puede clasificar si un texto o imagen cumple una politica y abstenerse cuando el caso es ambiguo, derivando a revision humana gracias a su calibracion (ECE 0.0175) y a la abstencion activa.
- Triaje de tickets de soporte en portugues e ingles: al ser bilingue nativo y de baja latencia (75,9 ms p50), puede etiquetar y enrutar tickets en tiempo real dentro de un pipeline de atencion al cliente.
- Verificacion de pares imagen-texto: con entrada multimodal, puede decidir si una imagen y su descripcion son consistentes, util en catalogos de producto o control de calidad.
- Filtrado previo en pipelines RAG: decidir si un documento recuperado es relevante para la consulta antes de pasarlo a un modelo generativo mayor, reduciendo coste y latencia.
- Clasificacion de riesgo en formularios: decidir si una solicitud cumple criterios de aceptacion en procesos de onboarding o credito, con umbral de confianza configurable.
- Deteccion de duplicados o twins: el modelo reporta 7/7 en el conjunto de pares twins, adecuado para deduplicacion de registros.
- Evaluacion automatizada de respuestas: decidir si la salida de otro modelo cumple criterios de calidad, como juez ligero en pipelines de evaluacion.
- Despliegue en edge: al ser un modelo de 1,92B en GGUF, puede ejecutarse en dispositivos con recursos limitados para decisiones en local.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark | Resultado | Referencia |
|---|---|---|
| 14-Task DI Public Probe | 71,41 | Base 71,73 |
| 5-Task DI | 61,68 | no disponible |
| Unseen DI | 59,31 | no disponible |
| Hanno DecisionBench (23.900 filas) | 76,92% | no disponible |
| 43-Task Macro | 70,16% | Frozen 68,91% |
| Gauntlet 2.0 (80 casos) | 97,50% | Base 75,00% |
| Twins | 7/7 | no disponible |
| Abstain | 14/14 (FP=0) | no disponible |
| Holdout | 91,67% | no disponible |
| Calibracion ECE | 0,0175 | no disponible |
| Latencia p50 | 75,9 ms | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas propias del autor sobre sus conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantizacion Q4, 2-3 GB en Q8 y 4-5 GB en FP16, segun el tamano de 1,92B parametros (estimacion, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); tambien A100 o H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas, e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y endpoints compatibles. vLLM y TGI: no confirmado en la informacion disponible.
- Latencia y throughput: latencia mediana de 75,9 ms reportada por el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Mini | 1,92B | 128K | Decision calibrada multimodal | Apache 2.0 | Hugging Face (GGUF) |
| LiquidAI/d1-2B (base) | 1,92B | 128K | Generacion multimodal | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Generacion de texto | Apache 2.0 | Hugging Face |
| SmolVLM-2B | 2B | no disponible | Vision-lenguaje | Apache 2.0 | Hugging Face |

La comparativa con modelos de decision especificos no esta disponible, ya que Kairos Phronesis se posiciona como un ajuste de nicho sin equivalentes directos publicos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: no es un modelo generativo de proposito general; su salida esta restringida a decisiones estructuradas.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de LiquidAI/d1-2B hereda los sesgos del modelo base y de los datos de ajuste.
- Riesgo de alucinacion: reducido por el diseno de decision cerrada, pero la calibracion reportada es sobre conjuntos propios del autor y puede no transferirse a dominios nuevos.
- Cobertura linguistica limitada a ingles y portugues de Brasil; no se garantiza rendimiento en castellano.
- Los benchmarks son autoinformados por el autor sobre conjuntos propios (DecisionBench, Gauntlet), sin validacion externa independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base LiquidAI/d1-2B.
- El modelo tiene 0 likes y 2.148 descargas en el momento de la consulta; la adopcion es limitada y el soporte comunitario puede ser escaso.
- No hay informacion sobre tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- BENCHMARK.md (referenciado en la model card): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini/blob/main/BENCHMARK.md
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
