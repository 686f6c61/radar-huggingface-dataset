# ornith-ai/Ornith-1.5-397B-GGUF

## Resumen

Ornith-1.5-397B es un modelo de lenguaje de tipo mixtura de expertos (MoE) desarrollado por ornith-ai (vinculado a la empresa DeepReinforce), orientado especificamente a tareas de codigo agentico. Forma parte de la familia Ornith-1.5, que amplia el bucle de auto-mejora de Ornith-1.0 —construido a su vez sobre Qwen3.5 y Gemma4 con preentrenamiento continuado y post-entrenamiento adicional— incorporando la generacion automatica de tareas, la construccion de scaffolds (arneses de ejecucion) y la optimizacion conjunta de los rollouts de soluciones mediante aprendizaje por refuerzo.

El modelo cuenta con 402.941.918.464 parametros totales segun los pesos en safetensors, aunque la model card lo describe como un MoE de 397B. Su relevancia actual radica en que, segun los datos publicados por el autor, alcanza resultados en Terminal-Bench 2.1 y SWE-bench Verified comparables a Claude Opus 4.8 y supera a otros modelos abiertos de escala similar como GLM-5.2 y DeepSeek-V4-Flash-0731, lo que lo situa en la frontera de los modelos abiertos para ingenieria de software automatizada.

Esta ficha documenta la variante GGUF del modelo, publicada bajo licencia MIT, con un repositorio de 2.561,4 GB que incluye cuantizaciones generadas con imatrix y compatible con endpoints de Hugging Face. La longitud de contexto, los idiomas soportados y los detalles de cuantizacion no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) basada en transformer; construida sobre Qwen3.5 y Gemma4 con preentrenamiento continuado y post-entrenamiento |
| Parametros totales | 402.941.918.464 (402,9B); la model card lo denomina 397B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion asistida por imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio derivado); el modelo base publica pesos en safetensors |

## Arquitectura y entrenamiento

Ornith-1.5-397B es un modelo de mixtura de expertos derivado de la linea Ornith-1.0, que a su vez se desarrollo sobre Qwen3.5 y Gemma4 mediante preentrenamiento continuado, mid-training y post-entrenamiento. La innovacion central de la version 1.5 es la ampliacion del bucle de auto-mejora: en lugar de depender de un conjunto fijo de tareas curadas por humanos y de arneses disenados manualmente, el sistema genera continuamente nuevas tareas de entrenamiento, descubre estrategias eficaces para resolverlas y mejora la politica mediante aprendizaje por refuerzo. Este proceso optimiza de forma conjunta la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones.

El autor remite a su blog para los detalles sobre el diseno de tareas, arneses y recompensas de rollout. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas concretas como RLHF o DPO mas alla del aprendizaje por refuerzo mencionado. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general en el marco de un modelo de proposito general orientado a codigo.
- Codigo agentico: resolucion de tareas de ingenieria de software en entornos de terminal y repositorios reales (Terminal-Bench, SWE-bench).
- Razonamiento multi-paso y ejecucion de tareas con scaffolds propios, fruto del entrenamiento con auto-mejora de arneses.
- Integracion con entornos de agente tipo Claude Code, segun la evaluacion reportada en Terminal-Bench 2.1.
- Capacidades multilingues en tareas de codigo (evaluado en SWE-bench Multilingual), aunque los idiomas naturales soportados no se detallan.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de ingenieria de software en terminal: el modelo esta entrenado y evaluado especificamente en Terminal-Bench 2.1, por lo que encaja en pipelines donde un agente debe ejecutar comandos, inspeccionar repositorios y aplicar parches de forma autonoma.
- Resolucion de issues en repositorios reales: con un 86,0 en SWE-bench Verified segun el autor, es adecuado para sistemas que reciben un issue y deben producir un parche verificable, integrándose en flujos de CI/CD con validacion automatica de tests.
- Revision y refactorizacion de codigo a gran escala: su naturaleza MoE y su entrenamiento en tareas agenticas permiten abordar cambios que afectan a multiples ficheros y requieren razonamiento multi-paso sobre el arbol del proyecto.
- Agentes de codigo en produccion con arneses personalizados: al haberse entrenado con optimizacion conjunta de scaffolds, puede adaptarse a harness propios de una organizacion (herramientas, permisos, formato de salida) mediante prompting y ajuste del arnés.
- Migraciones y tareas multilingues de codigo: su evaluacion en SWE-bench Multilingual lo hace util para equipos que trabajan con bases de codigo en varios lenguajes de programacion.
- Despliegue local o privado mediante GGUF: la variante GGUF permite ejecutar el modelo en infraestructura propia con llama.cpp u otros runners compatibles, util para entornos con requisitos de confidencialidad que no pueden enviar codigo a APIs externas.
- Evaluacion comparativa de agentes de codigo: sirve como referencia abierta para medir el rendimiento de arneses y politicas propias frente a modelos propietarios como Claude Opus 4.8.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Ornith-1.5-397B | DeepSeek-V4-Flash-0731 (284B) | GLM-5.2 (753B) | Claude Opus 4.8 | Kimi K3 (2,8T) | Ornith-1.0-397B |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Claude Code) | 80,8 | 78,5 | 81,0 | 78,9 | no disponible | 78,2 |
| SWE-bench Verified | 86,0 | 81,6 | 83,0 | 85,8 | 86,2 | 82,4 |
| SWE-bench Pro | 65,1 | 64,4 | 62,1 | 68,0 | no disponible | 62,2 |
| SWE-bench Multilingual | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: el texto de la model card menciona 86,1 en Terminal-Bench 2.1 y 56,0 en DeepSWE, cifras que no coinciden con la tabla anterior (80,8 en Terminal-Bench 2.1); se reproducen ambos datos tal como aparecen en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 402,9B parametros totales, incluso en cuantizaciones agresivas de 4 bits el modelo requiere del orden de 200 GB o mas de memoria, lo que excede cualquier GPU de consumo individual; se trata de una estimacion basada en el tamano, no de un dato del autor.
- GPU recomendadas: no especificadas por el autor. Por escala, el despliegue requiere multiples aceleradores de clase centro de datos (A100, H100, H200) o configuraciones multi-GPU; no cabe en una RTX 4090 ni en GPUs de consumo.
- Cabe en GPU de consumo: no, segun el tamano del modelo.
- Opciones de despliegue: llama.cpp y otros runners compatibles con GGUF para la variante cuantizada; vLLM o TGI para los pesos en safetensors del modelo base (no confirmado en la informacion disponible). El repositorio esta marcado como compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-397B | 402,9B (MoE) | no disponible | 80,8 | 86,0 | MIT | Pesos abiertos (safetensors y GGUF) |
| GLM-5.2 | 753B | no disponible | 81,0 | 83,0 | no disponible | no disponible |
| DeepSeek-V4-Flash-0731 | 284B | no disponible | 78,5 | 81,6 | no disponible | no disponible |
| Claude Opus 4.8 | no disponible | no disponible | 78,9 | 85,8 | propietaria | solo API |

Ornith-1.5-397B ofrece resultados en el rango de modelos abiertos de mayor escala y de modelos propietarios de frontera, con la ventaja de una licencia MIT permisiva y publicacion de pesos. La comparacion con Kimi K3 (2,8T) solo esta disponible para SWE-bench Verified (86,2 frente a 86,0).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.5 y Gemma4 puede heredar sesgos de esos modelos base.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en tareas de codigo agentico el riesgo se manifiesta como parches plausibles pero incorrectos, por lo que se recomienda validacion con tests.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar un comportamiento adecuado en conversaciones largas o en castellano.
- Restricciones de licencia: la licencia es MIT, permisiva para uso comercial; debe verificarse el cumplimiento de las licencias de los modelos base (Qwen3.5 y Gemma4) si estas imponen condiciones adicionales.
- Cifras de benchmarks inconsistentes: la model card presenta valores distintos para Terminal-Bench 2.1 en el texto (86,1) y en la tabla (80,8), y no se han verificado de forma independiente.
- Tamano del repositorio: 2.561,4 GB dificultan la descarga y el almacenamiento; conviene seleccionar una unica cuantizacion GGUF.
- Despliegue: el modelo no es viable en hardware de consumo y requiere infraestructura multi-GPU, lo que limita su uso a organizaciones con recursos de computo importantes.
- Datos de entrenamiento: no se detallan la composicion del dataset ni el numero de tokens, lo que dificulta evaluar riesgos de contaminacion en benchmarks.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/ornith-ai/Ornith-1.5-397B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-397B
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-397B/blob/main/LICENSE
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Blog de Ornith-1.0: https://ornith.ai/ornith_1_0.html
- Sitio web de Ornith AI: https://ornith.ai/
- Guia de Ornith AI: https://ornith.online/
- Coleccion Ornith-1.5 en Hugging Face: https://huggingface.co/collections/ornith-ai/ornith-15
- Articulo sobre Ornith-1.0 (IT-Connect): https://www.it-connect.fr/ornith-1-0-ia-open-source-qui-depasse-claude-opus-4-7/
