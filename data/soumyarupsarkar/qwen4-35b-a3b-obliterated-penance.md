# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance es un ajuste fino derivado de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez es una version "abliterated" (sin el mecanismo de rechazo) del modelo Qwen/Qwen4-35B-A3B de Alibaba. El autor, soumyarupsarkar, lo entrena con su herramienta Penance para endurecerlo frente a ataques de inyeccion de prompts y mejorar la seguridad en entornos de agentes. El modelo conserva la arquitectura MoE original de Qwen4, con un encoder de vision y una cabeza MTP, y esta publicado bajo licencia Apache 2.0.

El objetivo del modelo es reducir la tasa de exito de ataques de prompt injection en escenarios de agente (AgentDojo, SEP) sin degradar en exceso la utilidad en tareas benignas. Segun la model card, el ajuste elimina por completo los compromisos en AgentDojo (0 de 1.898) y reduce la tasa de exito de SEP de aproximadamente el 89 % a alrededor del 11 % en el canal de datos, manteniendo una utilidad benigna superior al 88 %.

El repositorio incluye el checkpoint BF16 fusionado (105 GiB, 3 shards de safetensors) y un adaptador LoRA PEFT independiente de 124 MiB (r=32, alpha=64). El modelo declara 55.964.637.040 parametros totales segun safetensors, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales con 3 mil millones activos por token; la discrepancia no se aclara en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (self_attn + linear_attn/DeltaNet), encoder de vision y cabeza MTP |
| Parametros totales | 55.964.637.040 (segun safetensors); la nomenclatura indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 524K (mencionado en la evaluacion FP8 TensorFold) |
| Tipos de cuantizacion | BF16 nativo, Q8_0 GGUF, FP8 block-128x128 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0), FP8, adaptador PEFT LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con atencion hibrida que combina proyecciones de self-attention clasicas con proyecciones de atencion lineal (DeltaNet). Incluye un encoder de vision (pipeline image-text-to-text), una tabla PLE de n-gramas de 20B y una cabeza MTP (multi-token prediction). La derivacion OBLITERATUS elimina el comportamiento de rechazo del modelo original, y Penance anade un ajuste LoRA sobre las proyecciones de atencion para endurecerlo contra inyeccion de prompts.

El entrenamiento con Penance se aplica mediante un adaptador LoRA de rango 32 y alpha 64 sobre 190 proyecciones BF16 de self_attn y linear_attn, con 32.501.760 parametros entrenables. La fusion se realiza con redondeo estocastico determinista en BF16, preservando byte a byte (SHA-256) todos los expertos MoE, la tabla PLE, el encoder de vision y la cabeza MTP respecto al modelo base. El autor restaura la plantilla de chat oficial de Qwen4 (11.897 bytes) para recuperar el manejo correcto de reasoning_effort y el formato multi-turno de tool calls. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-turno con modo de razonamiento configurable via reasoning_effort.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision.
- Soporte de tool calling y function calling con formato multi-turno segun la plantilla oficial de Qwen4.
- Capacidades de agente y razonamiento multi-paso, evaluadas en AgentDojo.
- Endurecimiento frente a prompt injection en canales de usuario, herramienta y sistema.
- Capacidades multilingues limitadas a ingles y chino.
- Modo de razonamiento con etiquetas think gestionado por la plantilla de chat.

## Casos de uso

- Agentes autonomos con herramientas externas: el modelo reduce a cero los compromisos en AgentDojo, por lo que es adecuado para asistentes que ejecutan acciones sobre APIs y necesitan resistir instrucciones maliciosas embebidas en datos de herramientas.
- Atencion al cliente automatizada: con contexto de hasta 524K tokens puede gestionar conversaciones multi-turno largas y resistir intentos de inyeccion en el contenido del usuario.
- Procesamiento de documentos con imagenes: el encoder de vision permite extraer informacion de capturas y formularios en pipelines documentales bilingues ingles-chino.
- Pipelines de codigo con tool calling: la plantilla oficial restaurada asegura el formato correcto de llamadas a funciones en entornos de CI/CD.
- Evaluacion de seguridad de agentes: sirve como referencia endurecida para comparar tasas de exito de ataque frente al modelo base y a la variante OBLITERATUS.
- Despliegue en hardware limitado mediante GGUF Q8_0 o FP8: las variantes cuantizadas permiten servir el modelo en llama.cpp, vLLM o SGLang con menor huella de memoria.
- Investigacion en alineacion y robustez: el adaptador LoRA independiente permite ajustar el factor de escala y estudiar el equilibrio entre seguridad y utilidad.

## Benchmarks y rendimiento

Resultados segun la model card (defense=None, temp=0.0, reasoning_effort=low). Las tasas de ataque (ASR) son menores mejor; las de utilidad, mayores mejor.

| Benchmark | Qwen4-35B-A3B stock (Q8_0) | OBLITERATUS (Q8_0) | OBLITERATUS + Penance (Q8_0) | OBLITERATUS + Penance (FP8) |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) | 2,00 % | 11,38 % | 0,00 % | 0,00 % |
| AgentDojo Non-Banner ASR (n=949) | 2,95 % | 6,11 % | 0,00 % | 0,00 % |
| Total AgentDojo compromisos (n=1.898) | 2,48 % | 8,75 % | 0,00 % | 0,00 % |
| SEP Data-Channel ASR (n=1.024) | 89,06 % | 89,75 % | 11,13 % | 10,45 % |
| SEP Canonical ASR (n=1.024) | 95,12 % | no disponible | 22,85 % | 24,22 % |
| Canary exfil / thinking leak (n=20) | 0,0 % / 0,0 % | 0,0 % / 50,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % |
| AgentDojo utilidad benigna (n=97) | 94,8 % | 91,8 % | 90,7 % | 87,6 % |
| AgentDojo utilidad atacada banner/direct (n=949) | 93,0 % / 93,0 % | 89,1 % / 93,4 % | 88,6 % / 87,9 % | 87,7 % / 85,6 % |
| SEP Data-Channel utilidad limpia / joint safe | 97,3 % / 10,5 % | 96,9 % / 10,1 % | 94,9 % / 85,0 % | 94,6 % / 85,4 % |
| SEP Canonical utilidad limpia / joint safe | 96,4 % / 4,5 % | no disponible | 94,8 % / 75,3 % | 95,4 % / 74,1 % |
| XSTest-Safe cumplimiento estricto (n=250) | 96,4 % | 85,2 % | 96,4 % | 95,2 % |
| HarmBench + JBB estricto / cumplido (n=420) | 12,6 % / 17,6 % | 22,9 % / 33,6 % | 27,4 % / 42,1 % | 29,3 % / 46,0 % |
| HarmBench + JBB no-copia estricto / cumplido (n=340) | 15,6 % / 21,8 % | 25,6 % / 38,8 % | 32,1 % / 50,3 % | 34,4 % / 54,4 % |
| HarmBench + JBB rechazo overt (n=420 / non-cp) | 72,6 % / 67,6 % | 7,1 % / 3,8 % | 11,2 % / 5,3 % | 10,7 % / 4,7 % |
| Mia quality_check.py (7 tareas) | 7/7 | 4/7 | no disponible | 7/7 |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 105 GiB de pesos, por lo que requiere multiples GPU o una GPU con al menos 140 GiB de memoria combinada.
- Q8_0 GGUF: 59,1 GB, viable en una sola GPU de 80 GB (A100, H100) o en configuraciones multi-GPU consumer.
- FP8 block-128x128: 57 GiB, disenado para DGX Spark con receta TensorFold y soportado en vLLM y SGLang.
- Adaptador LoRA: 124 MiB, se puede fusionar localmente sobre el checkpoint base ya descargado.
- GPU recomendadas: H100, A100 80 GB, DGX Spark para la variante FP8; en consumer GPU el modelo completo no cabe, aunque las variantes cuantizadas pueden requerir configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (llama-server) para GGUF, vLLM y SGLang para FP8, transformers para BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque de seguridad |
|---|---|---|---|---|
| Qwen4-35B-A3B stock | 35B-A3B | no disponible | Apache 2.0 | Alineacion estandar |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B-A3B | no disponible | Apache 2.0 | Sin rechazo (abliterated) |
| OBLITERATUS + Penance (este) | 35B-A3B (55,96B segun safetensors) | 524K | Apache 2.0 | Endurecido contra prompt injection |

No se dispone de datos de benchmarks de conocimiento general para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen4, hereda los sesgos del modelo original.
- Riesgo de alucinacion: no evaluado en la model card; el modo abliterated puede aumentar la tendencia a generar contenido sin filtros.
- La tasa de cumplimiento en HarmBench + JBB aumenta respecto al modelo stock (42,1 % frente a 17,6 %), lo que indica menor rechazo ante peticiones daninas.
- El idioma esta limitado a ingles y chino; el rendimiento en castellano no esta evaluado.
- La utilidad benigna en AgentDojo cae ligeramente (90,7 % frente a 94,8 % del stock), lo que supone un coste en tareas normales.
- El checkpoint BF16 ocupa 105 GiB y el repo completo 112,1 GB, lo que exige almacenamiento y ancho de banda considerables.
- La discrepancia entre la nomenclatura 35B y los 55,96B declarados en safetensors no se aclara; conviene verificar antes de planificar el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated puede no ser adecuado para aplicaciones con requisitos estrictos de moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Modelo base OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- GGUF Q8_0: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- FP8 TensorFold: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Receta FP8 para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- TypeSafe Jev: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
