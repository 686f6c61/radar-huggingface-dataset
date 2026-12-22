# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un ajuste fino del modelo Liquid LFM2.5-1.2B-Instruct, publicado por el usuario reaperdoesntknow (Reaperdoesntrun / Convergent Intelligence LLC, Research Division) bajo licencia Apache 2.0. El modelo base es una arquitectura hibrida LFM2.5 que combina capas SSM (State Space Model, de tipo "liquid") con capas de atencion, con 1.304.558.336 parametros y un contexto de entrenamiento de 1024 tokens. El ajuste anade dos etapas de entrenamiento: destilacion de conocimiento desde un profesor MoE de 24B (LFM2-24B-A2B) sobre datos de chain-of-thought de STEM, y una fase posterior de SFT sobre inferencia logica formal.

El modelo resuelve el problema de dotar de razonamiento estructurado (derivaciones matematicas, fisica, ecuaciones diferenciales e inferencia logica) a un modelo de 1,2B disenado para ejecucion en dispositivos de borde. Su relevancia actual reside en que demuestra un pipeline de destilacion con ponderacion por peso de demostracion sobre una arquitectura no-transformer, manteniendo las cifras de eficiencia del modelo base: 239 tokens por segundo en CPU AMD y uso inferior a 1 GB de RAM, lo que lo hace viable en movil, NPU y IoT.

El repositorio ocupa 2,6 GB y contiene pesos en safetensors en precision fp32, con versiones cuantizadas en GGUF publicadas en un repositorio separado. Solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 hibrida (SSM + atencion) |
| Parametros totales | 1.304.558.336 (~1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | GGUF (repositorio separado); pesos publicados en fp32 y bf16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio derivado |
| Modelo base | liquid/LFM2.5-1.2B-Instruct |
| Modelo profesor | liquid/LFM2-24B-A2B (MoE hibrido, 2B activos) |
| Desarrollador | Reaperdoesntrun / Convergent Intelligence LLC (Research Division) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura LFM2.5 es hibrida: intercala componentes SSM (State Space Model de tipo liquid) con capas de atencion, en lugar de usar un transformer puro. El entrenamiento se realizo en dos etapas sobre el modelo base LFM2.5-1.2B-Instruct. La primera etapa es una destilacion de conocimiento desde el profesor LFM2-24B-A2B (24B totales, 2B activos por token), que comparte la arquitectura hibrida LFM, lo que permite transferir patrones de razonamiento mediante divergencia KL entre modelos arquitectonicamente compatibles. Los datos son 2.802 muestras de chain-of-thought STEM de cinco dominios: algebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matematicas (576) y mecanica clasica (343), todas procedentes del usuario 0xZee.

La funcion de perdida combina Cross-Entropy ponderada por prueba (55% del peso, con factor 2,5x a 1,5x sobre los tokens de derivacion) y divergencia KL de destilacion (45%, temperatura 2,0 escalada por T²). Se entreno 1 epoca con batch efectivo de 8, learning rate 1,5e-5 a 1e-6 con decaimiento coseno, en bf16. La segunda etapa es un SFT sobre KK04/LogicInference_OA (reproduccion del dataset LogicInference de Santiago Ontanon, Google Research), con 5.491 problemas de inferencia unicos expandidos a unos 54.607 pares instruccion-respuesta en formato LOGICINFERENCEe (inferencia primero, respuesta al final). Se entreno 1 epoca con batch efectivo de 8, learning rate 5e-6 (conservador para preservar el backbone), gradient checkpointing activado y bf16. La justificacion del autor es que los componentes SSM sobresalen en propagacion secuencial de estado, alineandose con cadenas de logica proposicional.

## Capacidades

- Generacion de texto en ingles con modo conversacional.
- Razonamiento matematico con derivaciones paso a paso (formato "Proof" con cadena de razonamiento).
- Resolucion de problemas de algebra lineal, ecuaciones diferenciales, electromagnetismo, matematicas y mecanica clasica.
- Inferencia logica formal: deduccion a partir de premisas en logica proposicional, con formato de instruccion y respuesta.
- Razonamiento multi-paso mediante chain-of-thought explicito.
- Ejecucion en dispositivos de borde: 239 tokens/s en CPU AMD, 82 tokens/s en NPU movil, menos de 1 GB de RAM.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Tutoria STEM en dispositivo: el modelo genera derivaciones paso a paso de problemas de fisica y matematicas en un movil o portatil sin GPU, gracias a su huella inferior a 1 GB de RAM y 239 tokens/s en CPU.
- Asistente de algebra y ecuaciones diferenciales en entornos educativos offline: se integra en aplicaciones de aula sin conexion usando el formato "Problem / Proof / Final Answer".
- Verificacion de inferencias logicas en pipelines de datos: se usa para comprobar consistencia de reglas y premisas en conjuntos estructurados, aprovechando el SFT sobre LogicInference.
- Preprocesado de razonamiento en sistemas IoT: el modelo cabe en NPU movil (82 tokens/s) y puede generar explicaciones cortas de calculos de sensores o mecanica basica en el propio dispositivo.
- Generacion de explicaciones de fisica para contenido educativo: produce derivaciones de electromagnetismo y mecanica clasica que pueden revisarse y publicarse como material didactico.
- Prototipado rapido de asistentes de razonamiento en CPU: al ejecutarse en CPU AMD a 239 tokens/s, sirve para validar ideas de producto de razonamiento estructurado antes de escalar a modelos mayores.
- Evaluacion de tecnicas de destilacion: el modelo sirve como referencia reproducible para investigar destilacion con ponderacion por prueba sobre arquitecturas SSM hibridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta cifras de eficiencia de inferencia (239 tokens/s en CPU AMD, 82 tokens/s en NPU movil, menos de 1 GB de RAM) y no incluye MMLU, GSM8K, HumanEval ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en fp32 (tamano del repositorio); unos 1,3 GB en bf16; menos de 1 GB con cuantizacion GGUF segun la model card.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y NPU. Cualquier GPU con 4 GB o mas puede ejecutarlo en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo RTX 3050, RTX 4060, RTX 4090) y en cuantizacion GGUF en equipos con menos memoria.
- Opciones de despliegue: transformers (libreria principal), llama.cpp/Ollama mediante los GGUF del repositorio reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF, y endpoints compatibles segun los tags del Hub. No se documenta soporte explicito de vLLM ni TGI.
- Latencia y throughput: 239 tokens/s en CPU AMD y 82 tokens/s en NPU movil, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | 1,2B | 1024 tokens | Hibrida SSM + atencion | Apache 2.0 | Destilado de 24B MoE sobre STEM y logica |
| liquid/LFM2.5-1.2B-Instruct | 1,2B | no disponible | Hibrida SSM + atencion | Apache 2.0 | Modelo base, sin destilacion STEM/logica |
| liquid/LFM2-24B-A2B | 24B (2B activos) | no disponible | MoE hibrida SSM + atencion | Apache 2.0 | Profesor de la destilacion, mucho mayor |
| Modelos transformer de ~1B (p. ej. familia Llama/Qwen) | ~1B | no disponible | Transformer | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto de entrenamiento de 1024 tokens: insuficiente para conversaciones largas o documentos extensos.
- Riesgo de alucinacion en derivaciones matematicas y logicas, especialmente fuera de los dominios de entrenamiento (algebra lineal, ecuaciones diferenciales, electromagnetismo, matematicas, mecanica clasica, logica proposicional).
- El ajuste se realizo sobre un subconjunto pequeno (2.802 muestras STEM y unos 54.607 pares de logica), por lo que la generalizacion a otros dominios STEM o a logica de primer orden no esta garantizada.
- No se documentan evaluaciones de sesgo ni de seguridad; el modelo hereda los sesgos del modelo base y del profesor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (0xZee, KK04/LogicInference_OA) antes de redistribuir derivados.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines agenticos.
- Los pesos se publican en fp32; para despliegue en produccion conviene usar la version GGUF cuantizada o convertir a bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Version GGUF: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Modelo profesor: https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset LogicInference (KK04): https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- Datasets STEM de 0xZee: https://huggingface.co/0xZee
- Sitio del desarrollador: https://convergentintel.com
