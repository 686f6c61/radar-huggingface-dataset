# Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF

## Resumen

Qwen3-Next-80B-A3B-Instruct-ReBF es un paquete de pesos del modelo Qwen3-Next-80B-A3B-Instruct de Alibaba Qwen, reempaquetado por el usuario Rin1101 en un formato propio denominado ReBF (Reversible BF16). No es un modelo nuevo ni un ajuste fino: los pesos BF16 originales se conservan sin pérdida (los 75.264 matrices de expertos se verifican contra sus bytes originales) y se codifican en un formato que el motor ReBF puede computar directamente, leyendo expertos del disco a medida que los tokens los necesitan. El objetivo es ejecutar el modelo completo, sin cuantización, con una huella de memoria física muy inferior a su tamano en disco.

El modelo base es un transformer de mezcla de expertos (MoE) con 80.000 millones de parametros totales y unos 3.000 millones activos por token (A3B), desarrollado por Qwen. El paquete ReBF ocupa 120,16 GB en disco frente a los 162,68 GB de los pesos BF16 originales, y el autor demuestra su ejecución en un Mac mini de 16 GB (relación de 10,17x entre tamano del modelo y memoria física), con 32K de contexto probado y velocidades de 1,98 a 2,38 tokens por segundo en esa máquina.

La relevancia de este paquete es fundamentalmente de infraestructura: propone una vía intermedia entre la cuantización (que pierde bits) y la ejecución convencional en memoria (que exige VRAM/RAM equivalente al modelo). Su utilidad práctica está limitada a quienes dispongan del motor ReBF y de hardware Apple Silicon (o, experimentalmente, CUDA), y su rendimiento es bajo en comparación con builds cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), modelo base Qwen3-Next-80B-A3B-Instruct |
| Parametros totales | 2.364.979.968 (dato de safetensors del repo; el modelo base se describe como 80B-A3B) |
| Parametros activos | no disponible en la informacion proporcionada (el nombre A3B sugiere ~3B activos) |
| Longitud de contexto | 32K probado por el autor (32.128 tokens leidos en 69 s); maximo nativo del modelo base no disponible |
| Tipos de cuantizacion | ninguno; el paquete es BF16 sin perdida (no es cuantizacion). Codificacion ReBF de 11,2 a 11,4 bits por peso (variante de 10,515 bits disponible con decodificacion valor a valor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en formato ReBF propio (no GGUF; no cargable con transformers ni mlx-lm estandar) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Next-80B-A3B-Instruct, un transformer MoE de Qwen con enrutador y expertos; el paquete ReBF no modifica ni reentrena ningun peso, ni el enrutador ni los expertos. La innovacion del paquete es de codificacion: segun el autor, un peso BF16 en estos checkpoints no transporta 16 bits de informacion sino 10,48 bits, de modo que los mismos valores caben en 11,2 a 11,4 bits sin perdida; el codigo de 10,515 bits queda un 0,3% por encima de la entropia medida. Los pesos vecinos aportan como maximo 0,009 bits de informacion mutua, lo que justifica el esquema de compresion sin perdida.

La ejecucion se apoya en dos ideas: la aritmetica se mantiene identica a la de mlx-lm sobre los pesos originales (modo `--exact`), y los expertos que un token no necesita permanecen en disco, de modo que la memoria fisica requerida es una fraccion del modelo. El paquete se genero el 2026-12-12 en una maquina Linux alquilada (RTX 5090) con el conversor publico ReBF-Converter, que descargo el checkpoint original del Hub archivo a archivo (64 minutos, nunca mas de 12 GB del original en disco) y verifico cada matriz de expertos contra el SHA-256 original. El motor ReBF existe para Apple Silicon (mlx 0.32.3, mlx-lm en el commit 3c5fda5c) y hay un backend CUDA en vista previa que no es bit-identico al motor de Apple.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, modelo Instruct).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-Next-80B-A3B-Instruct.
- Capacidades de codigo y matematicas del modelo base (no detalladas en la informacion proporcionada).
- Servidor local compatible con la API de Ollama y la API de chat de OpenAI (via `serve.py`), lo que permite apuntar programas existentes a su direccion.
- Ejecucion con contexto largo: 32.128 tokens probados, con recuperacion de una frase oculta en el prompt.
- Modos de ejecucion `--exact` (bit a bit respecto a mlx-lm) y rapido (puede divergir donde dos tokens estan casi empatados).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion de un modelo de 80B en hardware de gama baja: un Mac mini de 16 GB ejecuta el modelo completo con presupuesto de memoria de 9,5 GB y 1,98 tok/s en modo exacto, sin swap; util para experimentacion y validacion en equipos que no pueden alojar los 162,68 GB de pesos.
- Investigacion sobre compresion sin perdida: el paquete y su conversor permiten reproducir la codificacion ReBF (11,2 a 11,4 bits por peso, 10,515 bits en la variante de decodificacion) y verificar la conformance de cada matriz de expertos contra los bytes originales.
- Servicio local compatible con OpenAI y Ollama: `serve.py` expone ambas APIs en el puerto 11434, de modo que herramientas y clientes existentes pueden apuntarse a ese servidor para pruebas de integracion sin reescribir codigo.
- Procesamiento de documentos largos en Apple Silicon: con 32K de contexto probado y recuperacion de informacion oculta en el prompt, sirve para tareas de lectura y extraccion sobre textos extensos en un Mac de 64 GB (M5 Pro: 32.128 tokens leidos en 69 s con 44 GB de presupuesto).
- Comparacion de fidelidad entre motores: el modo exacto produce tokens identicos a mlx-lm sobre los pesos originales (digest `7c0bd4ea2bfca112`), lo que permite auditar diferencias de implementacion entre el motor ReBF y la pila estandar.
- Evaluacion en GPU NVIDIA con el backend CUDA en vista previa: RTX 5090 (32 GB) a 15,6 tok/s y RTX 5070 Ti Laptop (12 GB) a 4,6 tok/s, para prototipos que requieran mayor throughput que Apple Silicon, asumiendo que no es bit-identico.
- Despliegue de referencia para verificar la integridad de un checkpoint: la comprobacion de los 75.264 matrices de expertos contra SHA-256 sirve como paso de validacion en pipelines de distribucion de modelos.

## Benchmarks y rendimiento

Rendimiento medido por el autor (ocho prompts, 160 tokens cada uno, token mas probable, 2026-12-11):

| Maquina | Presupuesto de memoria | Modo exacto (tok/s) | Modo rapido (tok/s) | Expertos leidos de disco por token |
|---|---|---|---|---|
| Apple M6, 16 GB (Mac mini) | 9,5 GB | 1,98 | 2,38 | 189 |
| Apple M5 Pro, 64 GB | 10 GB | 5,46 | 6,77 | 180 |
| Apple M5 Pro, 64 GB | 20 GB | 7,62 | 10,16 | 88 |
| Apple M5 Pro, 64 GB | 30 GB | 9,11 | 13,12 | 52 |
| Apple M5 Pro, 64 GB | 40 GB | 10,07 | 15,27 | 35 |
| Apple M5 Pro, 64 GB | 50 GB | 10,70 | 16,79 | 24 |
| RTX 5090, 32 GB (ReBF-CUDA, vista previa) | no disponible | 15,6 | no disponible | no disponible |
| RTX 5070 Ti Laptop, 12 GB (ReBF-CUDA, vista previa) | no disponible | 4,6 | no disponible | no disponible |

Los 1.280 tokens generados son identicos en las seis filas de Apple Silicon, modo a modo (digest exacto `7c0bd4ea2bfca112`, rapido `5313327eb322484d`), sin swap. En prompts largos con M5 Pro: 32.128 tokens leidos en 69 s con 44 GB de presupuesto y 16.121 tokens en 86 s con 10 GB. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria fisica: el paquete demuestra ejecucion con 9,5 GB en un Mac de 16 GB; el presupuesto configurable (`--memory-gb`) va de 10 a 50 GB en las pruebas del autor, con mas memoria traduciendose en mas velocidad.
- Disco: 121 GB libres para el paquete (120,16 GB) mas el motor ReBF.
- Apple Silicon: Mac mini M6 de 16 GB (1,98 tok/s exacto) y Mac con M5 Pro de 64 GB (hasta 10,70 tok/s exacto con 50 GB).
- GPU NVIDIA: backend ReBF-CUDA en vista previa; RTX 5090 de 32 GB (15,6 tok/s) y RTX 5070 Ti Laptop de 12 GB (4,6 tok/s), no bit-identico al motor de Apple.
- No cabe en GPU de consumo de gama media por VRAM en el sentido convencional; el diseno evita mantener todos los pesos en memoria, pero exige el motor ReBF y disco rapido.
- Despliegue: exclusivamente mediante el motor ReBF (`run_resident.py` para CLI, `serve.py` para servidor con APIs de Ollama y OpenAI en el puerto 11434). No es compatible con llama.cpp, Ollama (`ollama create` no funciona), vLLM ni TGI.
- Software: Python 3.11 o superior, mlx 0.32.3, mlx-lm en el commit 3c5fda5c.
- Latencia: la lectura de expertos desde disco domina el rendimiento (189 expertos por token con 9,5 GB frente a 24 con 50 GB); con presupuestos mayores el cuello de botella se desplaza a computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / ejecucion | Licencia | Rendimiento observado |
|---|---|---|---|---|---|
| Qwen3-Next-80B-A3B-Instruct-ReBF | 80B-A3B (MoE) | 32K probado | ReBF, motor propio | Apache-2.0 | 1,98-16,79 tok/s segun maquina y memoria |
| Qwen3-Next-80B-A3B-Instruct (original) | 80B-A3B (MoE) | no disponible | BF16 safetensors, transformers/mlx-lm | Apache-2.0 | requiere ~162,68 GB de pesos en memoria o cuantizacion |
| Qwen4-35B-A3B-ReBF (mismo autor) | 35B-A3B (MoE) | no disponible | ReBF, motor propio | no disponible | no disponible |
| Builds cuantizados del modelo base (GGUF, MLX) | 80B-A3B (MoE) | no disponible | GGUF / MLX cuantizado | Apache-2.0 (del base) | no disponible en la informacion; el autor indica que son mas rapidos que este paquete |

La comparacion relevante es de formato, no de calidad: el paquete ReBF produce el mismo texto que mlx-lm sobre los pesos originales en modo exacto, mientras que las builds cuantizadas sacrifican bits a cambio de velocidad y menor huella. No hay datos de benchmarks que permitan comparar calidad frente a alternativas.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: cualquier sesgo, riesgo de alucinacion o limitacion linguistica es el del modelo base Qwen3-Next-80B-A3B-Instruct, no documentado en la informacion proporcionada.
- El rendimiento es bajo frente a builds cuantizadas: 1,98 tok/s en un Mac de 16 GB y 10,70 tok/s como maximo en M5 Pro con 50 GB; el autor lo reconoce explicitamente.
- Dependencia total del motor ReBF: no se puede cargar con transformers, mlx-lm estandar, llama.cpp, Ollama ni vLLM; `ollama create` no funciona y los programas para Ollama deben apuntarse a la direccion del servidor ReBF.
- El backend CUDA es una vista previa y no es bit-identico al motor de Apple; el modo rapido puede divergir del texto de mlx-lm cuando dos tokens estan casi empatados.
- El contexto maximo verificado es de 32K; no se probaron prompts mas largos ni prompts largos en la maquina de 16 GB.
- Requiere 121 GB de disco y lectura intensiva de expertos desde disco (hasta 189 por token con presupuesto bajo), lo que exige almacenamiento rapido.
- El dato de parametros totales de safetensors (2.364.979.968) no concuerda con la denominacion 80B del modelo base; conviene tratarlo con cautela.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones adicionales conocidas para uso comercial; verificar los terminos del modelo original de Qwen.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en 2026-12-12: madurez y soporte comunitario muy limitados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF
- Repositorio principal del motor ReBF: https://huggingface.co/Rin1101/ReBF
- Backend CUDA en vista previa: https://huggingface.co/Rin1101/ReBF-CUDA
- Conversor ReBF: https://huggingface.co/Rin1101/ReBF-Converter
- Otro paquete del mismo autor: https://huggingface.co/Rin1101/Qwen4-35B-A3B-ReBF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
