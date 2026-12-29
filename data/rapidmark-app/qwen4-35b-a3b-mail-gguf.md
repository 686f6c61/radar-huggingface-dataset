# rapidmark-app/Qwen4-35B-A3B-Mail-GGUF

## Resumen

Qwen4-35B-A3B-Mail-GGUF es una version modificada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario rapidmark-app en Hugging Face. No se trata de una cuantizacion convencional: se han eliminado 96 de los 256 expertos de cada capa (quedan 160) seleccionados por su frecuencia de uso en tareas de correo en aleman e ingles, y los pesos restantes se han cuantizado con una matriz de importancia (imatrix). El resultado es un archivo GGUF distribuido en dos partes que ocupa unos 10,87 GB en la GPU (con un segundo archivo de 40,96 GB que llama.cpp mapea desde disco).

El modelo esta pensado para un unico proposito: asistente de correo (buscar, leer, responder, archiviar, reenviar y adjuntar) mediante herramientas, en aleman e ingles, con una ventana de contexto calculada para 32.768 tokens en una GPU de 12 GB. La licencia es Apache 2.0, igual que el modelo original de Alibaba Cloud.

Su relevancia radica en que demuestra una estrategia de reduccion de MoE centrada en una tarea concreta: con 10,87 GB en tarjeta obtiene 93,0 ± 2,6 % de tareas resueltas con razonamiento bajo, frente a 91,0 ± 2,9 % del modelo original en 8 bits (38,2 GB) y 75,0 ± 4,4 % del modelo completo cuantizado al mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 160 de 256 expertos por capa (96 eliminados) |
| Parametros totales | 43.987.044.224 (pesos completos segun metadatos del Hub); 35B-A3B en la denominacion del modelo base |
| Parametros activos | No disponible (la denominacion A3B sugiere ~3B activos, sin dato confirmado en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens (dimensionado para 12 GB de VRAM) |
| Tipos de cuantizacion | Cuantizacion tensor por tensor con imatrix; tabla de n-gramas en BF16 sin modificar |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: `-00001-of-00002.gguf` de 10,87 GB y `-00002-of-00002.gguf` de 40,96 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un MoE de 256 expertos por capa con unos 43,99 millones de parametros registrados en el Hub como pesos completos. La modificacion de rapidmark-app poda 96 expertos por capa, seleccionados segun su uso en tareas de correo en aleman e ingles, dejando 160 expertos. La segunda parte del GGUF contiene la tabla de n-gramas del original en BF16 sin cambios (40,96 GB), que llama.cpp mapea desde disco y nunca carga en la GPU.

No hay informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni sobre si se aplico RLHF o DPO. Tampoco se documenta si la seleccion de expertos se realizo con un calibration set especifico ni el metodo exacto de cuantizacion por tensor. La tecnica destacable es la poda selectiva de expertos combinada con cuantizacion guiada por imatrix: al reducir el numero de pesos, cada uno recibe mas bits que en un archivo del modelo completo del mismo tamano.

## Capacidades

- Generacion de texto conversacional orientada a tareas de correo.
- Uso de herramientas (tool calling) para buscar, leer, responder, adjuntar, archivar, mover y reenviar correo.
- Razonamiento en varios pasos para ejecutar tareas encadenadas sobre un buzon.
- Modo de razonamiento configurable mediante `--reasoning-effort` (en las pruebas, razonamiento bajo resolvio mas tareas que ninguno).
- Soporte multilingue limitado a aleman e ingles.
- Capacidad de banca de texto: los archivos leen y escriben solo texto; el modelo original tambien admite imagenes.
- No documentado: generacion de codigo, matematicas, vision, audio u otras capacidades especiales.

## Casos de uso

- Asistente de correo que busca y resume hilos: el modelo puede recuperar mensajes de un buzon y resumirlos en aleman o ingles, con 32.768 tokens de contexto para hilos largos.
- Redaccion automatica de respuestas: genera borradores de respuesta a partir del contenido del hilo y del contexto del usuario, sin necesidad de modelos externos.
- Clasificacion y archivado de correo: mueve o archiva mensajes en carpetas segun su contenido, mediante tool calling.
- Reenvio y gestion de adjuntos: reenvia correos con adjuntos y extrae informacion de los archivos asociados a la tarea (el ejemplo de pruebas del autor simula un buzon de una carpinteria con 104 correos y 45 archivos).
- Automatizacion de flujos de correo en un entorno local: despliegue en una GPU de 12 GB con llama.cpp, lo que permite ejecutar un asistente de bandeja de entrada sin exponer datos a servicios en la nube.
- Evaluacion de tareas de agente en entorno controlado: el prompt y los resultados medidos por el autor (100 tareas, 60 en aleman y 40 en ingles, con trampas incluidas) sirven como benchmark reproducible para medir fiabilidad de agentes de correo.
- Borradores previos a envio con revision humana: el autor advierte que en sus pruebas fallaron entre 7 y 17 de cada 100 tareas, por lo que el caso realista es la generacion de borradores que una persona revisa antes de enviar.

## Benchmarks y rendimiento

Resultados medidos por el autor en 100 tareas de asistente de correo sobre un buzon simulado (104 correos, 45 archivos, 60 tareas en aleman y 40 en ingles, 7 trampas). Cada tarea se ejecuto tres veces sin razonamiento y una con razonamiento bajo; el margen es el error por dispersion entre tareas.

| Modelo | Tamano en tarjeta | Resueltas sin razonamiento | Resueltas con razonamiento bajo |
|---|---:|---:|---:|
| Original en 8 bits | 38,2 GB | 80,7 ± 3,1 % | 91,0 ± 2,9 % |
| Modelo completo al mismo tamano | 10,91 GB | 68,0 ± 3,2 % | 75,0 ± 4,4 % |
| Este archivo (160 expertos) | 10,87 GB | 83,3 ± 2,8 % | 93,0 ± 2,6 % |

Costes medidos frente al modelo completo al mismo tamano:

| Metrica | Este archivo | Modelo completo, mismo tamano |
|---|---:|---:|
| 100 preguntas factuales cortas en aleman, correctas | 83 | 90 |
| Divergencia KL, correo aleman / ingles | 0,142 / 0,080 | 0,351 / 0,202 |
| Divergencia KL, preguntas cotidianas aleman / ingles | 0,93 / 0,77 | 1,14 / 0,80 |
| Divergencia KL, codigo | 0,492 | 0,275 |

El autor señala que la diferencia frente al modelo original esta dentro del ruido y no implica que este archivo sea mejor que el original. La divergencia KL mide la distancia de las predicciones del siguiente token respecto al original en 8 bits; cuanto menor, mas cerca. El modelo sabe menos y se aleja claramente del original en codigo.

## Requisitos de hardware

- VRAM estimada: 10,87 GB para la primera parte del GGUF; dimensionado para 12 GB con 32.768 tokens de contexto (calculo del autor, no probado en una tarjeta de 12 GB; las pruebas se ejecutaron en una GPU de 32 GB).
- Almacenamiento: 51,8 GB de descarga total (10,87 GB + 40,96 GB); el segundo archivo debe residir en un SSD porque llama.cpp lo mapea desde disco con `-lm mmap`.
- GPU recomendadas: no disponibles de forma explicita; el autor indica que el archivo esta dimensionado para tarjetas de 12 GB y probado en una de 32 GB.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas de VRAM, siempre que se cumplan los parametros de despliegue indicados.
- Opciones de despliegue: llama.cpp b13724 o superior, con `llama-server -hf rapidmark-app/Qwen4-35B-A3B-Mail-GGUF:12GB-160e -c 32768 -np 1 -fitt 128 -lm mmap --reasoning-effort low`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica tiempos por tarea.

## Comparativa con modelos similares

| Modelo | Tamano en tarjeta | Tareas resueltas (sin / con razonamiento) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Qwen4-35B-A3B-Mail-GGUF (este) | 10,87 GB | 83,3 % / 93,0 % | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B original en 8 bits | 38,2 GB | 80,7 % / 91,0 % | Apache 2.0 | Hugging Face (modelo base) |
| Qwen4-35B-A3B completo cuantizado al mismo tamano | 10,91 GB | 68,0 % / 75,0 % | Apache 2.0 | archivo propio del autor |

No hay modelos comparables de terceros en la informacion proporcionada; los tres puntos de comparacion son variantes del mismo modelo base.

## Limitaciones y advertencias

- Especializacion extrema: solo aleman e ingles y solo correo. Para preguntas generales, codigo u otros idiomas el autor recomienda usar el archivo del modelo completo.
- Riesgo de error en tareas de agente: en las pruebas del autor fallaron entre 7 y 17 de cada 100 tareas; recomienda revisar lo que el asistente va a enviar antes de que salga.
- Perdida de conocimiento general: 83 aciertos frente a 90 en 100 preguntas factuales cortas en aleman; el autor afirma que "sabe menos".
- Degradacion en codigo: divergencia KL de 0,492 frente a 0,275 del modelo completo al mismo tamano.
- Sin capacidades multimodales: los archivos leen y escriben solo texto, aunque el original admite imagenes.
- Tamaño de descarga elevado: 51,8 GB pese a que solo 10,87 GB se cargan en la GPU, debido a la tabla de n-gramas en BF16.
- Transparencia de la evaluacion: los benchmarks son propios del autor, con 100 tareas sobre un buzon simulado y sin evaluacion humana; no hay resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Dimensionado no verificado en 12 GB: el tamano se calcula para esa VRAM pero solo se probo en una tarjeta de 32 GB.
- Licencia: Apache 2.0, igual que el original; es una version modificada por rapidmark-app, sin afiliacion ni respaldo del equipo Qwen de Alibaba Cloud.

## Enlaces

- Hugging Face: https://huggingface.co/rapidmark-app/Qwen4-35B-A3B-Mail-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
