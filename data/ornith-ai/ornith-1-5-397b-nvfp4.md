# ornith-ai/Ornith-1.5-397B-NVFP4

## Resumen

Ornith-1.5-397B-NVFP4 es la variante cuantizada en NVFP4 (8 bits) del modelo insignia de la familia Ornith-1.5, desarrollada por ornith-ai. Se trata de un modelo de mezcla de expertos (MoE) orientado a tareas de codificacion agentica, construido sobre Qwen3.5 y Gemma4 mediante preentrenamiento continuado, mid-training y post-entrenamiento, y posteriormente refinado con un bucle de auto-mejora que optimiza conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo.

El modelo declara 397B parametros en su denominacion comercial, aunque los pesos reales en safetensors suman 202.642.785.776 parametros, lo que sugiere un desajuste entre el nombre del repositorio y el contenido efectivo de los ficheros. El repositorio ocupa 557,5 GB y utiliza el formato NVFP4 de NVIDIA ModelOpt, lo que reduce el peso respecto a una version BF16 y facilita el despliegue en infraestructura con GPUs Blackwell o con soporte para FP4.

Su relevancia actual radica en el rendimiento declarado en tareas de ingenieria de software: 86,1 en Terminal-Bench 2.1 y 56,0 en DeepSWE, cifras que el autor situa a la par de Claude Opus 4.8 y por encima de modelos abiertos de escala similar como GLM-5.2 o DeepSeek-V4-Flash-0731. La licencia MIT y la compatibilidad con endpoints de transformers lo convierten en una opcion atractiva para equipos que necesitan un modelo abierto de gran escala para automatizacion de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), multimodal image-text-to-text |
| Parametros totales | 202.642.785.776 (segun safetensors); la denominacion comercial indica 397B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (8 bits) mediante NVIDIA ModelOpt; existen variantes FP8 y NVFP4 en la coleccion del autor |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizacion NVFP4), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con capacidad multimodal (image-text-to-text), identificado en los tags como `qwen3_5_moe`, lo que indica una base derivada de Qwen3.5 MoE. El modelo parte de Ornith-1.0, que a su vez se desarrollo sobre Qwen3.5 y Gemma4 con preentrenamiento continuado adicional, mid-training y post-entrenamiento. Sobre esa base, Ornith-1.5 amplia el bucle de auto-mejora: en lugar de depender de un conjunto fijo de tareas curadas por humanos y harnesses disenados manualmente, el sistema genera continuamente nuevas tareas de entrenamiento, descubre estrategias efectivas para resolverlas y mejora la politica mediante aprendizaje por refuerzo. El diseno de recompensas abarca conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones.

La innovacion tecnica destacable es precisamente ese bucle de auto-mejora end-to-end, que el autor presenta como un paso hacia modelos fundacionales construidos mediante automejora. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO de forma separada al RL sobre rollouts. La cuantizacion NVFP4 se aplica sobre los pesos publicados, lo que afecta al despliegue pero no a la arquitectura subyacente.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato `conversational`.
- Razonamiento y resolucion de tareas de codificacion agentica, con enfasis en entornos de terminal y repositorios reales.
- Ingenieria de software automatizada: parcheo de repositorios, resolucion de issues y ejecucion de comandos en terminal (evaluado en Terminal-Bench 2.1, SWE-bench Verified, SWE-bench Pro y SWE-bench Multilingual).
- Capacidad multimodal image-text-to-text, segun el tag del repositorio.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el pipeline agentico y la compatibilidad con endpoints sugieren integracion con harnesses tipo Claude Code.
- Razonamiento multi-paso y uso de scaffolds propios, dado que el entrenamiento optimiza la construccion de harnesses.
- Capacidades multilingues: no disponible; existe un benchmark SWE-bench Multilingual en la model card, pero no se detalla la lista de idiomas soportados.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de resolucion de issues en repositorios: el modelo puede recibir un issue y un checkout del repositorio, generar un parche y validarlo ejecutando tests, aprovechando su rendimiento de 86 en SWE-bench Verified para tareas de parcheo realista.
- Agente de terminal para operaciones de DevOps: con 80,8 en Terminal-Bench 2.1 en harness Claude Code, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos shell.
- Asistente de codificacion en IDE o CLI: integrable mediante endpoints compatibles y transformers para autocompletado, refactorizacion y explicacion de codigo en flujos de desarrollo diarios.
- Migracion y modernizacion de codebases multilingues: su evaluacion en SWE-bench Multilingual lo hace util para tareas de traduccion entre lenguajes y actualizacion de dependencias en proyectos con varios lenguajes.
- Generacion de tests y cobertura: el modelo puede analizar un modulo, proponer casos de prueba y ejecutarlos en un pipeline de CI/CD, reduciendo el trabajo manual de cobertura.
- Revision de codigo automatizada en pull requests: con contexto suficiente y capacidad de razonamiento multi-paso, puede detectar regresiones, sugerir cambios y comentar en el PR mediante integracion con la API de la plataforma.
- Agente de investigacion y prototipado sobre documentacion tecnica: su naturaleza multimodal permite incorporar capturas de diagramas o interfaces junto a texto para generar esqueletos de codigo.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card. La columna de Ornith-1.5-397B corresponde a la version sin cuantizar; el repositorio NVFP4 puede presentar variaciones no publicadas.

| Benchmark | Ornith-1.5-397B | DeepSeek-V4-Flash-0731 (284B) | GLM-5.2 (753B) | Claude Opus 4.8 | Kimi K3 (2.8T) | Ornith-1.0-397B |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Claude Code) | 80,8 | 78,5 | 81 | 78,9 | - | 78,2 |
| SWE-bench Verified | 86 | 81,6 | 83 | 85,8 | 86,2 | 82,4 |
| SWE-bench Pro | 65,1 | 64,4 | 62,1 | 68 | - | 62,2 |
| SWE-bench Multilingual | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible |
| DeepSWE | 56,0 | no disponible | no disponible | 59,0 | no disponible | no disponible |

El autor declara ademas 86,1 en Terminal-Bench 2.1 y 56,0 en DeepSWE en el texto de la model card, cifras ligeramente distintas de las de la tabla (80,8 en Terminal-Bench); la discrepancia no se explica en la informacion disponible. No se han publicado resultados de benchmarks especificos para la variante NVFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 557,5 GB en NVFP4, por lo que se necesita un pool de GPUs con al menos ~560 GB de memoria agregada solo para los pesos, mas overhead de KV cache y activaciones.
- GPU recomendadas: GPUs con soporte nativo de FP4, como NVIDIA Blackwell (B200, GB200); tambien posible en H100/H200 mediante kernels compatibles con ModelOpt, aunque sin la ventaja de rendimiento FP4.
- No cabe en GPUs de consumo (RTX 4090, 5090) ni en configuraciones de una sola GPU de 80 GB; requiere despliegue multi-GPU o multi-nodo.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible, y llama.cpp/Ollama resultan inviables por tamano.
- Latencia y throughput estimados: no disponibles. La cuantizacion NVFP4 deberia mejorar el throughput frente a BF16 en hardware Blackwell, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-397B-NVFP4 | 202,6B reales (397B nominales) | no disponible | 80,8 (version sin cuantizar) | 86 (version sin cuantizar) | MIT | Hugging Face, abierto |
| DeepSeek-V4-Flash-0731 | 284B | no disponible | 78,5 | 81,6 | no disponible | no disponible |
| GLM-5.2 | 753B | no disponible | 81 | 83 | no disponible | no disponible |
| Claude Opus 4.8 | no disponible | no disponible | 78,9 | 85,8 | propietaria | API comercial |
| Kimi K3 | 2,8T | no disponible | - | 86,2 | no disponible | no disponible |

Ornith-1.5-397B se posiciona en el rango de modelos abiertos de gran escala y de modelos propietarios de primera linea en tareas de codificacion agentica, con la ventaja de una licencia MIT permisiva y pesos descargables. La comparacion con Kimi K3 (2,8T) resulta especialmente favorable en eficiencia de parametros, aunque no se dispone de datos de contexto ni de coste de inferencia para ninguno de los competidores.

## Limitaciones y advertencias

- Desajuste entre la denominacion comercial (397B) y los parametros reales en safetensors (202,6B): conviene verificar la configuracion antes de dimensionar infraestructura.
- Discrepancia interna en los benchmarks declarados (Terminal-Bench 2.1: 80,8 en tabla frente a 86,1 en texto), sin aclaracion del autor.
- No se han publicado resultados de la variante NVFP4; el rendimiento puede degradarse respecto a la version sin cuantizar.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde puede inventar APIs o dependencias inexistentes; se recomienda validacion con tests.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni la lista de idiomas soportados, lo que dificulta evaluar su idoneidad para casos multilingues o de contexto largo.
- Requisitos de hardware muy elevados: 557,5 GB de pesos impiden su uso en entornos de consumo o en una sola GPU, lo que limita su adopcion a infraestructura de datacenter.
- Aunque la licencia es MIT, conviene revisar el fichero LICENSE del repositorio y las condiciones de los modelos base (Qwen3.5, Gemma4) sobre los que se construyo, ya que podrian imponer restricciones adicionales no reflejadas en el tag.
- El bucle de auto-mejora y la generacion automatica de tareas pueden introducir sesgos hacia los dominios cubiertos por el generador de tareas, con posible infrarepresentacion de otros ambitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ornith-ai/Ornith-1.5-397B-NVFP4
- Modelo base sin cuantizar: https://huggingface.co/ornith-ai/Ornith-1.5-397B
- Coleccion Ornith-1.5: https://huggingface.co/collections/ornith-ai/ornith-15
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Blog de Ornith-1.0: https://ornith.ai/ornith_1_0.html
- Sitio oficial de Ornith AI: https://ornith.ai/
- Guia de Ornith AI: https://ornith.online/
- Articulo de prensa sobre Ornith-1.0: https://www.it-connect.fr/ornith-1-0-ia-open-source-qui-depasse-claude-opus-4-7/
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-397B/blob/main/LICENSE
