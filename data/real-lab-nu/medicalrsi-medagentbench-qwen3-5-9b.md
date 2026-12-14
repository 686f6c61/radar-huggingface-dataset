# REAL-LAB-NU/MedicalRSI-MedAgentBench-Qwen3.5-9B

## Resumen

MedicalRSI-MedAgentBench-Qwen3.5-9B es un adaptador LoRA publicado por REAL-LAB-NU sobre el modelo base Qwen/Qwen3.5-9B, entrenado para resolver tareas de agente clinico en el benchmark MedAgentBench. No se trata de un modelo de pesos completos, sino de un adaptador PEFT (0,7 GB en el repositorio) que se aplica sobre el modelo base y se complementa con una memoria de flujos de trabajo (workflow memory) que almacena una habilidad o skill por cada uno de los 21 flujos de entrenamiento.

El modelo acompana al articulo *MedicalRSI: Medical Recursive Self-Improving Agents via Clinical Model-Harness Co-Evolution* (arXiv:2611.26806), que propone un bucle de auto-mejora recursiva en el que el mismo adaptador actua como Solver (ejecutor) y como Improver (generador de nuevos harnesses). Tras diez rondas de co-evolucion modelo-harness, el sistema alcanza un 85,1 % de tareas resueltas en el conjunto completo de MedAgentBench, con un 89,5 % en flujos vistos y un 66,1 % en flujos no vistos.

Es relevante para investigadores que trabajen en agentes sanitarios sobre FHIR y en tecnicas de auto-mejora con memoria externa, porque demuestra que un modelo de 9B parametros con un adaptador LoRA y una memoria estructurada de skills puede competir en tareas de agente clinico sin reentrenar los pesos completos. La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; muchos datos tecnicos del modelo base no se detallan en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-9B; el sistema completo anade un bucle Solver/Improver con memoria de workflows |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen3.5-9B (9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); memoria en JSON (`memory.json` y un fichero por workflow) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante PEFT/LoRA sobre Qwen/Qwen3.5-9B y se usa dentro de un pipeline de agente con dos roles: un Solver que sigue la skill almacenada en memoria para los flujos conocidos y un Improver que, ante un flujo no visto, genera 16 harnesses candidatos a partir de los intentos del Solver y de la memoria de los tres flujos mas similares. El proceso de "Clinical Model-Harness Co-Evolution" se ejecuta durante diez rondas, en las que el modelo y el harness se refinan mutuamente.

La memoria de workflows contiene 21 skills de entrenamiento, cada una con su fichero asociado y un `memory.json` global. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el bucle de auto-mejora recursiva con memoria externa y generacion de harnesses, no una modificacion arquitectonica del transformer subyacente.

## Capacidades

- Razonamiento de agente multi-paso sobre tareas clinicas estructuradas en MedAgentBench.
- Interaccion con un servidor FHIR para consultar y manipular recursos de historia clinica.
- Recuperacion y aplicacion de skills almacenadas en memoria para flujos de trabajo conocidos.
- Generacion de harnesses candidatos (16 por flujo no visto) para resolver tareas fuera de la distribucion de entrenamiento.
- Auto-mejora recursiva: el mismo adaptador actua como Solver e Improver.
- Soporte de ejecucion mediante el paquete `medicalrsi` con configuracion YAML.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: implicito en el uso con FHIR, aunque no se detalla el formato exacto.
- Vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de agentes clinicos en MedAgentBench: el adaptador permite reproducir el resultado del paper (85,1 % de tareas resueltas) levantando el servidor FHIR y ejecutando `medicalrsi evaluate` con la configuracion proporcionada.
- Investigacion en auto-mejora de agentes: sirve como punto de partida para estudiar el bucle Solver/Improver y la generacion de harnesses candidatos en dominios distintos del clinico.
- Automatizacion de consultas FHIR: el agente puede resolver tareas de recuperacion y actualizacion de recursos clinicos siguiendo las skills almacenadas en memoria.
- Prototipado de asistentes clinicos con contexto estructurado: util para validar flujos de trabajo sobre registros electronicos de salud antes de escalar a modelos mayores.
- Benchmarking de adaptadores LoRA en dominios especializados: permite comparar el rendimiento de un adaptador de 0,7 GB frente a fine-tuning completo sobre el mismo modelo base.
- Docencia y reproduccion de experimentos: el repositorio incluye codigo, configuracion y memoria, lo que facilita replicar el articulo en entornos academicos.
- Extension a nuevos dominios mediante memoria: el mecanismo de skills y harnesses puede adaptarse a otros benchmarks de agentes con herramientas externas.

## Benchmarks y rendimiento

| Metrica | Flujos vistos | Flujos no vistos | Total |
|---|---|---|---|
| Tareas resueltas (%) | 89,5 | 66,1 | 85,1 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- El adaptador ocupa 0,7 GB; requiere cargar ademas el modelo base Qwen3.5-9B completo para inferencia.
- VRAM estimada: no disponible de forma explicita; para un modelo de 9B en precision completa se necesitan del orden de 18-20 GB, y menos con cuantizacion (no se detallan los tipos soportados).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, encaja en A100, H100 o RTX 4090 con cuantizacion.
- Cabe en GPU de consumo: probable con cuantizacion, aunque no se confirma en la model card.
- Opciones de despliegue: el repositorio indica el uso del paquete `medicalrsi` junto con un servidor FHIR; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedicalRSI-MedAgentBench-Qwen3.5-9B | Adaptador sobre 9B | No disponible | 85,1 % en MedAgentBench | MIT | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Alternativas de agente clinico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros adaptadores o modelos de agente clinico en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en MedAgentBench y en los 21 flujos de entrenamiento; el rendimiento cae del 89,5 % al 66,1 % en flujos no vistos.
- No es un modelo de pesos completos: requiere descargar y cargar Qwen3.5-9B, ademas de la memoria de workflows.
- Depende de un servidor FHIR en ejecucion y del paquete `medicalrsi`; no funciona como un modelo de chat generico.
- No se detallan sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad clinica.
- Uso en produccion sanitaria: el propio benchmark es una simulacion; no hay validacion regulatoria ni clinica indicada.
- La licencia MIT permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B antes de desplegarlo.
- Idiomas soportados y contexto maximo no estan documentados en el repositorio.
- El repositorio no incluye informacion sobre cuantizaciones ni formatos de despliegue alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/REAL-LAB-NU/MedicalRSI-MedAgentBench-Qwen3.5-9B
- Paper: https://arxiv.org/abs/2611.26806
- Codigo: https://github.com/REAL-Lab-NU/MedicalRSI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
