# selfnify/linxrn-v3-gguf

## Resumen

linxrn v3 es un asistente conversacional especializado en ayuda sobre Linux, desarrollado por Selfnify. Cubre comandos, depuracion, configuracion del sistema y generacion de scripts de shell, y se distribuye como un unico archivo GGUF cuantizado a 8 bits de aproximadamente 1,6 GB, pensado para ejecutarse en local con Ollama.

El modelo deriva de un ajuste fino (fine-tuning) sobre Qwen2.5-Coder-1.5B-Instruct, por lo que hereda su arquitectura transformer decoder-only de 1.543.714.304 parametros y su licencia Apache 2.0. La model card no especifica la longitud de contexto soportada, los hiperparametros de entrenamiento ni la composicion exacta del dataset en tokens; solo enumera las fuentes de datos utilizadas.

Su relevancia es acotada pero clara: es un modelo pequeno, de ejecucion local sin GPU dedicada obligatoria, orientado a un dominio muy concreto (soporte tecnico de Linux en ingles). El autor publica una evaluacion propia muy limitada (30 preguntas, 6 por categoria, puntuadas por otro modelo local) que arroja 6,7 sobre 10 en la version v3, con mejoras en Bash (8,0) y comandos (6,0) pero retrocesos en depuracion de foros (Ask Ubuntu 5,7 y Unix 4,0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tuning de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 8 bits (unica variante publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros, y se ajusta mediante fine-tuning supervisado (SFT) sobre un corpus de contenido tecnico de Linux. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, atencion, uso de GQA) ni indica si se aplico RLHF o DPO; tampoco especifica el numero total de tokens de entrenamiento.

El conjunto de entrenamiento documentado por el autor incluye: `stack-exchange-preferences` (contenido de Ask Ubuntu y Unix & Linux, CC BY-SA 4.0), `bash-instruct-55k` (Apache 2.0), `command-linux-bash-balanced-sft` (sin licencia declarada), `linux-man-pages-tldr-summarized` (sin licencia declarada), `databricks-dolly-15k` (CC BY-SA 3.0) y pequenos conjuntos escritos a mano para identidad, saludos y peticiones fuera de dominio. Dos de las fuentes no tienen licencia declarada, lo que supone una incertidumbre sobre el regimen de redistribucion de esos datos.

## Capacidades

- Generacion de texto conversacional en ingles orientada a soporte tecnico.
- Sugerencia de comandos de shell (bash), opciones de linea de comandos y utilidades de Linux.
- Generacion y depuracion basica de scripts de shell.
- Ayuda sobre configuracion de sistema (ficheros de configuracion, servicios, permisos).
- Responder preguntas generales (la categoria "General" obtiene 10,0 en la evaluacion propia del autor).
- Conversacion multiturno basica (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).

No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think). El modelo esta entrenado unicamente en ingles.

## Casos de uso

- Consulta rapida de comandos en local: un desarrollador pregunta por la sintaxis de `tar`, `find`, `systemctl` o `ss` y recibe una respuesta sin salir a la nube, con un modelo de 1,6 GB ejecutable en CPU.
- Generacion de scripts de mantenimiento: elaboracion de scripts bash para copias de seguridad, rotacion de logs o limpieza de directorios, que el usuario revisa antes de ejecutar.
- Soporte a principiantes en Linux en entornos educativos: respuestas en ingles sobre permisos, usuarios y directorios, con la ventaja de no requerir conexion externa.
- Integracion en un asistente de terminal (chatbot embebido): el modelo cabe en un portatil sin GPU y responde en Ollama con latencia baja para un modelo de 1,5B en 8 bits.
- Apoyo en tareas de administracion repetitiva: redactar entradas de crontab, unidades systemd basicas o reglas de firewall sencillas que el administrador valida.
- Explicacion de paginas de manual: gracias al dataset de man pages y tldr resumidas, puede aclarar la finalidad de utilidades y flags en formato conversacional.
- Procesado por lotes de preguntas sobre linux en pipelines internos, mediante la API compatible de endpoints o el servidor local de Ollama.

## Benchmarks y rendimiento

Evaluacion propia del autor: 30 preguntas muestreadas de datos fuera de entrenamiento, puntuadas de 0 a 10 por otro modelo local. Solo hay 6 preguntas por categoria, por lo que las diferencias deben interpretarse con cautela.

| Categoria | v2 | v3 |
|---|---|---|
| Ask Ubuntu | 6,3 | 5,7 |
| Unix | 5,7 | 4,0 |
| Bash | 6,5 | 8,0 |
| Commands | 4,2 | 6,0 |
| General | 6,0 | 10,0 |
| Overall | 5,7 | 6,7 |

No se reportan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF 8 bits ocupa aproximadamente 1,6 GB; en inferencia se necesita ese espacio mas el contexto y la KV cache, por lo que en torno a 2-2,5 GB de memoria total para contextos moderados (estimacion; la longitud de contexto no esta publicada).
- Cabe con holgura en GPUs de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB son ampliamente suficientes; tambien en GPUs de 4 GB con contexto reducido.
- Es viable en CPU unicamente, con el formato GGUF y Ollama o llama.cpp, siendo un modelo de 1,5B.
- Opciones de despliegue: Ollama (referencia directa de la model card, con `Modelfile`) y llama.cpp por el formato GGUF; no se documenta soporte de vLLM ni TGI para esta distribucion GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| linxrn v3 | 1,5B | no disponible | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | 32K (segun model card del modelo base; no verificado en esta ficha) | Apache 2.0 | Peso completo y cuantizaciones GGUF |
| Modelos Linux asistente genericos pequenos | no disponible | no disponible | no disponible | no disponible |

La comparacion con el modelo base no esta verificada con datos de la informacion proporcionada mas alla del numero de parametros y la licencia; no se dispone de comparativas de rendimiento frente a alternativas de la misma tarea.

## Limitaciones y advertencias

- El autor reconoce debilidad en problemas de depuracion complejos: las categorias de foros (Ask Ubuntu y Unix) empeoran respecto a v2.
- Riesgo alto de comandos incorrectos o scripts rotos: la model card advierte explicitamente de leer cada comando antes de ejecutarlo, en especial con `sudo`, `rm`, `dd` o `mkfs`. No debe usarse para ejecucion automatica sin validacion humana.
- Solo ingles: no es adecuado para interacciones en castellano u otros idiomas.
- Sin datos de longitud de contexto, lo que impide conocer el comportamiento en conversaciones largas.
- La evaluacion del autor es muy reducida (30 preguntas, 6 por categoria, juez modelo) y no comparable con benchmarks estandar; la nota de 6,7 sobre 10 no debe extrapolarse.
- Dos de los datasets de entrenamiento no tienen licencia declarada, aunque el modelo se publica bajo Apache 2.0; conviene revisar la procedencia si se usa comercialmente.
- Repositorio sin descargas ni likes en el momento de la consulta y sin pipeline declarado: es un proyecto muy reciente y poco validado por la comunidad.
- Riesgo de alucinacion en sintaxis de comandos y opciones no cubiertas por los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/selfnify/linxrn-v3-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset stack-exchange-preferences: https://huggingface.co/datasets/HuggingFaceH4/stack-exchange-preferences
- Dataset bash-instruct-55k: https://huggingface.co/datasets/F-A-I-L/bash-instruct-55k
- Dataset command-linux-bash-balanced-sft: https://huggingface.co/datasets/Jawajawa/command-linux-bash-balanced-sft
- Dataset linux-man-pages-tldr-summarized: https://huggingface.co/datasets/tmskss/linux-man-pages-tldr-summarized
- Dataset databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
