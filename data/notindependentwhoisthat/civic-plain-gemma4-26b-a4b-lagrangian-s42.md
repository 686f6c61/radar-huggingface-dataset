# notindependentwhoisthat/civic-plain-gemma4-26b-a4b-lagrangian-s42

## Resumen

`notindependentwhoisthat/civic-plain-gemma4-26b-a4b-lagrangian-s42` es un adaptador LoRA (PEFT) construido sobre el modelo base `google/gemma-4-26B-A4B-it`. Su proposito es reescribir paginas web civicas en ingles estadounidense a lenguaje llano en espanol y chino simplificado, manteniendo la fidelidad al contenido original y cumpliendo restricciones de politica. El autor lo presenta como una submission para la White Circle Halo Competition, un certamen centrado en la optimizacion de politicas con GRPO (Group Relative Policy Optimization) offline.

El adaptador se entrena con la variante "lagrangian" de Halo offline GRPO, semilla 42, una epoca y 112 pasos de optimizacion, con LoRA de rango 32 aplicado a las capas de atencion. El modelo base es un Gemma 4 de 26B de parametros totales con arquitectura MoE (4B activos, segun el sufijo A4B) y capacidad de instruccion (sufijo -it). El repositorio pesa solo 0,1 GB, coherente con un adaptador y no con pesos completos.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy concreto (simplificacion de lenguaje administrativo para poblaciones hispanohablantes y sinohablantes en EE. UU.); por otro, ilustra el uso de RL (GRPO con formulacion lagrangiana) para equilibrar objetivos en conflicto (fidelidad, legibilidad y cumplimiento de politica) sobre un modelo de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB; el base es 26B) |
| Parametros activos | no disponible (el sufijo A4B del base sugiere ~4B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, zh, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors/GGUF segun distribucion de Google |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo Mixture-of-Experts de 26B parametros totales con aproximadamente 4B activos por token, en su variante instruida. El adaptador LoRA tiene rango 32 y se inserta en las capas de atencion. El entrenamiento usa Halo offline GRPO con formulacion lagrangiana (arm `lagrangian`, seed 42), una sola epoca y 112 pasos de optimizacion. La formulacion lagrangiana convierte un problema multiobjetivo (fidelidad, legibilidad, politica) en una recompensa escalarizada con multiplicadores de Lagrange, de modo que el modelo aprende a satisfacer simultaneamente restricciones que de otro modo se compensarian entre si.

Los datos de entrenamiento provienen del dataset `notindependentwhoisthat/civic-plain-qa`, fichero `offline_grpo_lagrangian.jsonl`. No se especifica el numero de tokens ni la composicion exacta del dataset. El autor compara en la model card varias variantes (base, `fixed-s42`, `fixed-s43`, `ptn-s42`, `ptn-s43`, `lagrangian-s42`, `lagrangian-s43`), lo que sugiere un diseno experimental con semillas y formulaciones de recompensa distintas.

## Capacidades

- Reescritura de texto civico/administrativo en ingles a lenguaje llano en espanol y chino simplificado.
- Generacion de texto multilingue (es, zh, en) heredada del modelo base.
- Razonamiento y comprension de instrucciones propias de un modelo -it de 26B.
- Control de fidelidad al original y de cumplimiento de politica, reforzado mediante GRPO.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del base, no verificado).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion y simplificacion de paginas de servicios publicos: el adaptador convierte guias de agencias estadounidenses (beneficios, permisos, tramites) en espanol y chino llano, reduciendo la barrera linguistica para comunidades migrantes.
- Atencion al ciudadano en oficinas publicas: se puede integrar en un chatbot que reciba el texto oficial y devuelva una version simplificada en el idioma del usuario, con la fidelidad como metrica de control.
- Generacion de materiales de alfabetizacion civica: producir resumenes de leyes o normativas en lenguaje accesible para programas de educacion civica.
- Localizacion de contenido web institucional: pipelines de traduccion asistida donde el adaptador actua como post-procesador de un traductor generico para mejorar legibilidad.
- Evaluacion de accesibilidad linguistica: usar el adaptador como referencia para medir la brecha entre el texto original y su version simplificada en auditorias de accesibilidad.
- Investigacion en RL multiobjetivo: el adaptador y sus variantes sirven como caso de estudio reproducible de GRPO lagrangiano con restricciones de fidelidad y politica.
- Prototipado de asistentes para servicios sociales: combinado con el base Gemma 4, permite desplegar un asistente que responde sobre tramites con contexto largo (sujeto a la ventana del base).

## Benchmarks y rendimiento

Resultados de la model card (fidelidad, legibilidad, politica y metrica primaria; n = 114 en validacion, n = 624 en test):

| Split | Modelo | n | Fidelidad | Legibilidad | Politica | Ambas restricciones | Primaria |
|---|---|---|---|---|---|---|---|
| val | base | 114 | 0,941 | 0,161 | 0,974 | 0,754 | 0,128 |
| val | fixed-s42 | 114 | 0,929 | 0,161 | 0,982 | 0,781 | 0,128 |
| val | fixed-s43 | 114 | 0,945 | 0,168 | 0,969 | 0,693 | 0,119 |
| val | ptn-s42 | 114 | 0,927 | 0,170 | 0,965 | 0,754 | 0,128 |
| val | ptn-s43 | 114 | 0,949 | 0,182 | 0,969 | 0,746 | 0,146 |
| val | lagrangian-s42 | 114 | 0,936 | 0,170 | 0,972 | 0,763 | 0,139 |
| val | lagrangian-s43 | 114 | 0,938 | 0,188 | 0,977 | 0,754 | 0,137 |
| test | base | 624 | 0,902 | 0,205 | 0,985 | 0,760 | 0,156 |
| test | base2 | 624 | 0,903 | 0,192 | 0,984 | 0,760 | 0,147 |
| test | lagrangian-s42 | 624 | 0,908 | 0,205 | 0,985 | 0,771 | 0,157 |
| test | lagrangian-s43 | 624 | 0,901 | 0,207 | 0,987 | 0,752 | 0,152 |

Observaciones: en test, `lagrangian-s42` mejora ligeramente al base en fidelidad (0,908 vs 0,902) y en la metrica primaria (0,157 vs 0,156), con legibilidad identica (0,205) y politica igual (0,985). En validacion, `ptn-s43` obtiene la mejor metrica primaria (0,146) y la mejor legibilidad (0,182), mientras que `fixed-s42` logra el mayor porcentaje de ambas restricciones cumplidas (0,781). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; requiere cargar el modelo base `google/gemma-4-26B-A4B-it` (26B totales, ~4B activos).
- VRAM estimada para inferencia del base: no disponible en la informacion proporcionada; con 26B totales, en fp16/bf16 no cabe en GPU de consumo (se estima >50 GB), y en cuantizacion 4-bit podria requerir del orden de 14-16 GB, aunque este dato no esta confirmado.
- GPU recomendadas: A100 80GB, H100 80GB o multiples GPU para el base sin cuantizar; RTX 4090 (24 GB) solo viable con cuantizacion agresiva del base.
- Opciones de despliegue: PEFT sobre transformers; vLLM, TGI y llama.cpp/Ollama son compatibles con el base pero no se confirma soporte del adaptador en todos ellos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| civic-plain-gemma4-26b-a4b-lagrangian-s42 | 26B totales / ~4B activos (base) | no disponible | LoRA + GRPO lagrangiano para lenguaje llano civico | gemma | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | Modelo general instruido | gemma | Hugging Face (Google) |
| Alternativas de simplificacion de lenguaje llano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estandar ni de modelos directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La legibilidad se evalua de forma automatica (machine-judged), no por lectores humanos.
- La fidelidad se mide con un lector LLM, lo que introduce sesgo del evaluador.
- Las salidas no constituyen asesoramiento legal; el autor recomienda verificar contra la pagina oficial.
- El adaptador esta especializado en un dominio estrecho (paginas civicas de EE. UU.) y puede degradar el rendimiento general del base fuera de ese ambito.
- No se documentan sesgos conocidos ni evaluaciones de seguridad mas alla de la metrica de politica.
- Licencia `gemma`: uso comercial sujeto a los Gemma Terms of Use; revisar restricciones antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes; sin validacion externa de la comunidad.
- No se especifican requisitos de contexto, cuantizacion ni latencia, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/notindependentwhoisthat/civic-plain-gemma4-26b-a4b-lagrangian-s42
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/notindependentwhoisthat/civic-plain-qa
- Codigo: https://github.com/ltong4867/halo/tree/ft-gemma
