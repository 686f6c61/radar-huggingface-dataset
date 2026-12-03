# VGribAI/Tensor-agent-60M

## Resumen

Tensor-agent-60M es un modelo de lenguaje compacto desarrollado por VGribAI, entrenado desde cero para una tarea muy concreta: convertir peticiones en lenguaje natural sobre ficheros y carpetas en un único comando bash ejecutable. No es un asistente generalista, sino un generador de comandos de shell de un solo paso, pensado para integrarse en herramientas de terminal y agentes que operen sobre el sistema de ficheros del host. Se publica con pesos abiertos bajo licencia Apache 2.0.

Arquitectonicamente es un transformer decoder-only de 12 capas al estilo Qwen2, con grouped-query attention (8 cabezas de consulta y 2 de clave-valor) y feed-forward SwiGLU. El checkpoint real en safetensors contiene 58.190.720 parametros (la model card declara 50,26M con embeddings atados, diferencia atribuible al recuento de parametros atados). Su ventana de contexto es de solo 512 tokens y la longitud de respuesta por defecto es de 32 tokens, coherente con su tarea de emitir una sola linea de comando.

Su relevancia actual radica en el nicho: demuestra que un modelo de ~58M de parametros puede resolver con precision tareas de navegacion e inspeccion del sistema de ficheros, ejecutandose en CPU o en una placa de un solo board. Es util como componente especializado dentro de pipelines agenticos mas grandes, no como sustituto de un LLM generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2, 12 capas, GQA (8 Q / 2 KV), SwiGLU, embeddings atados |
| Parametros totales | 58.190.720 (safetensors); la model card declara 50,26M con embeddings atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF cuantizado (p. ej. Q4_K_M); checkpoint completo en fp32 |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo decoder-only de 12 capas con atencion de consultas agrupadas (8 cabezas de consulta, 2 de clave-valor) y capas feed-forward SwiGLU, siguiendo el diseno de Qwen2. Los embeddings de entrada y salida estan atados, lo que reduce el recuento de parametros efectivos. Se entrena desde cero ("from-scratch") y se ajusta como generador de comandos de un solo turno, con un formato de chat del tipo etiquetas im_start/im_end (heredado de Qwen) y tokens de fin de secuencia 0 y 2.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron fases de RLHF o DPO. La model card describe el entrenamiento como orientado a un "corpus estrecho de sistema de ficheros", lo que explica su alta especializacion y su degradacion fuera de dominio. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de un unico comando bash a partir de una peticion en lenguaje natural sobre ficheros y carpetas.
- Navegacion entre directorios (por ejemplo, abrir la carpeta Downloads o Videos).
- Creacion de ficheros y carpetas.
- Inspeccion del sistema: `pwd`, `date`, `df`, `whoami` se resuelven de forma exacta.
- Operaciones sobre ficheros (copiar, mover, listar, entre otras).
- Copia literal de los nombres de fichero y carpeta mencionados en la peticion, sin inventarlos.
- Formato de chat compatible con plantillas tipo Qwen (im_start/im_end).
- No soporta tool calling generico, agentes multi-paso, razonamiento encadenado, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Automatizacion de terminal en asistentes de linea de comandos: el modelo traduce una peticion como "abre la carpeta de descargas" en `cd ~/Downloads`, lo que permite construir un front-end conversacional sobre una shell sin que el usuario escriba comandos.
- Componente de enrutamiento en agentes mas grandes: un LLM mayor decide la intencion y delega en Tensor-agent la generacion del comando concreto de sistema de ficheros, reduciendo coste y latencia frente a usar el modelo grande para todo.
- Herramientas de administracion de ficheros para usuarios no tecnicos: interfaces graficas o de chat que convierten instrucciones en acciones sobre el sistema, siempre con validacion previa del comando.
- Entornos con recursos muy limitados: al ejecutarse en CPU o en una placa de un solo board, encaja en dispositivos embebidos, Raspberry Pi o contenedores ligeros donde no cabe un modelo mayor.
- Educacion y demostracion de nl2bash: sirve como ejemplo reproducible de modelo pequeno entrenado desde cero para una tarea acotada, util en docencia e investigacion sobre especializacion.
- Base para fine-tuning: sus pesos abiertos y su tamano permiten reentrenar o adaptar el modelo a dominios de ficheros especificos (por ejemplo, convenciones de un sistema concreto) con coste bajo.
- Preprocesado en pipelines de CI/CD o scripts: generar comandos de inspeccion del entorno (`df`, `whoami`) de forma programatica, con validacion por lista blanca antes de ejecutar.

## Benchmarks y rendimiento

La model card publica una evaluacion propia sobre tareas retenidas, con decodificacion greedy y contando como correcto un comando valido:

| Suite | Tareas | Aciertos |
|---|---|---|
| Navegacion | 10 | 8/10 |
| Creacion de ficheros | 5 | 4/5 |
| Inspeccion | 7 | 7/7 |
| Operaciones con ficheros | 4 | 3/4 |
| Informacion del sistema | 3 | 3/3 |
| Total | 29 | 25/29 (86%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion es interna del autor y de muestra reducida (29 tareas), por lo que debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el checkpoint completo pesa 222 MB en fp32 y las builds GGUF cuantizadas son aun menores.
- GPU recomendadas: cualquier GPU moderna; no requiere VRAM minima. Funciona en CPU y en placas de un solo board.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) e incluso en CPU.
- Opciones de despliegue: Transformers con safetensors, llama.cpp con GGUF y Ollama mediante Modelfile. Tambien es compatible con text-generation-inference y endpoints segun los tags del repositorio.
- Latencia y throughput: no disponibles de forma medida; con 12 capas y 58M de parametros la inferencia es de milisegundos por comando en hardware moderno, aunque el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada. Como referencia cualitativa de la misma categoria (modelos pequenos especializados en generacion de comandos o tareas acotadas):

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tensor-agent-60M | 58,19M | 512 | Apache 2.0 | nl2bash de un solo comando |
| Modelos nl2bash genericos (p. ej. basados en CodeT5) | Variable | Variable | Variable | Traduccion lenguaje natural a shell |
| LLMs generalistas pequenos (1-3B) | 1.000M-3.000M | 4K-32K | Variable | Multitarea, incluida shell |

La comparacion cuantitativa de rendimiento no esta disponible. Frente a un LLM generalista, Tensor-agent ofrece un coste de inferencia mucho menor a cambio de una especializacion estricta y sin capacidades fuera del dominio de ficheros.

## Limitaciones y advertencias

- Un solo comando: no maneja pipelines multi-paso ni logica condicional.
- Riesgo de ejecucion: la salida es un comando ejecutable; una fraccion pequena de comandos es incorrecta y algunos tienen forma destructiva. El modelo no pide confirmacion ni explica nada.
- Modelo muy pequeno: el conocimiento se limita a su contexto de entrenamiento y su rendimiento fuera del dominio de ficheros cae bruscamente.
- Solo ingles: las entradas en otros idiomas, incluido el castellano, no estan soportadas y deben evaluarse antes de desplegar.
- Contexto de 512 tokens sin memoria mas alla de la ventana.
- Riesgo de alucinacion e incumplimiento de instrucciones, comun en modelos pequenos.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue debe acompanarse de validacion de los comandos generados.
- Recomendaciones del autor: filtrar los comandos por lista blanca de binarios, no ejecutar nunca `rm`, `mv`, `dd`, `curl | sh` u otras formas destructivas sin confirmacion, y ejecutar en sandbox cuando la salida se vaya a ejecutar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VGribAI/Tensor-agent-60M
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com/
