# Xylolabs/granite-4.2-8b-tt-model

## Resumen

Xylolabs/granite-4.2-8b-tt-model es un paquete de despliegue que permite ejecutar el modelo de lenguaje ibm-granite/granite-4.2-8b sobre hardware acelerador de Tenstorrent, concretamente una Blackhole P150 (un chip), mediante el runtime tensix-runner y la pila TT-NN (ttnn 0.83.0). No es un modelo entrenado desde cero: es un bundle de artefactos (scripts, manifiesto y pesos cuantizados) que expone el modelo base como servidor HTTP compatible con la API de OpenAI.

El modelo base es un transformer de 8.000 millones de parametros con licencia Apache 2.0, orientado a generacion de texto. La contribucion de este repositorio es la cuantizacion a bfp8-packed (10,12 GB de pesos) y la integracion con tt-model para descargar, servir y verificar el modelo en una maquina con Linux x86_64, driver TT-KMD 2.11 o superior y Tenstorrent Blackhole.

Es relevante ahora porque permite evaluar modelos abiertos de 8B en aceleradores alternativos a GPU (ASIC Tensix), con datos medidos de latencia y throughput en QuietBox 2 (4x Blackhole p300c, 180 W TDP). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-8b); despliegue en Tenstorrent Blackhole via tensix-runner (TT-NN) |
| Parametros totales | 8B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no hay indicio de MoE) |
| Longitud de contexto | Limitada a 4224 tokens en el servidor incluido (max_model_len = 4224); la longitud nativa del modelo base no se indica |
| Tipos de cuantizacion | bfp8-packed (formato block floating point 8 bits de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y manifiesto: Apache-2.0, copyright 2026 Jiyong Youn y Xylolabs Inc.; pesos sujetos a la licencia de ibm-granite/granite-4.2-8b) |
| Formato de pesos | bfp8-packed (10,12 GB), cargados desde Xylolabs/granite-4.2-8b-Tenstorrent-Tensix (revision 6eb00f978d72); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base ibm-granite/granite-4.2-8b sigue una arquitectura transformer de 8.000 millones de parametros, segun el identificador del modelo. La model card de este repositorio no describe la arquitectura interna, los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplicaron tecnicas de RLHF, DPO u otras. No hay informacion sobre innovaciones tecnicas del modelo base en la informacion proporcionada.

La parte especifica de este repositorio es la capa de despliegue: los pesos se cuantizan a formato bfp8-packed (10,12 GB) y se ejecutan sobre la ruta estandar TT-NN usando tensix-runner, que expone un servidor HTTP compatible con OpenAI. La integracion con tt-model-manager permite descargar el bundle con `tt-model pull`, arrancarlo con `tt-model serve` y validarlo con `tt-model check` (incluida una comprobacion de tool calling con `--with-tools`). El primer arranque compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`. El instalador provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation) en una ventana de hasta 4224 tokens en la configuracion servida.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Compatibilidad con la API de OpenAI mediante el servidor HTTP incluido en tensix-runner, lo que facilita integraciones con clientes existentes.
- Ejecucion en hardware Tenstorrent Blackhole P150 (1 chip) y configuraciones multi-chip p300 (2 chips) y p300x2 (4 chips), segun los perfiles de rendimiento publicados.
- Capacidades multilingues: no disponible.
- Vision, audio, modo thinking o razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos abiertos en aceleradores Tenstorrent: permite comparar el rendimiento real de un 8B en Blackhole P150 frente a GPU, con metricas publicadas de TTFT (117,7 ms), throughput de prefill (4348,2 pp/s) y decodificacion (28,00 tg/s) con ISL 512 y OSL 128.
- Prototipos de asistentes con tool calling: el servidor expone la API de OpenAI y `tt-model check --tools` valida llamadas a herramientas, por lo que se puede integrar en un agente sencillo de un paso o dos que consulte APIs externas.
- Inferencia de baja potencia en entornos de borde: una Blackhole P150 con 69,7 W y 2,497 J/token permite desplegar un 8B en equipos con restricciones termicas o de consumo, como sistemas embebidos industriales o laboratorios.
- Servicio de chat secuencial monousuario: con `max_num_seqs = 1`, el servidor es adecuado para demos, laboratorios o asistentes personales de un solo usuario donde no se requiere concurrencia.
- Generacion de texto batch de prompts cortos a medios (hasta 4224 tokens): gracias a un prefill de 4348 pp/s en P150, es viable procesar documentos medianos o resumenes en pipelines offline.
- Pruebas de una arquitectura de IA abierta con cuantizacion bfp8: permite validar la precision del formato bfp8-packed frente al modelo original en tareas de generacion, usando las metricas de divergencia KL y precision en respuestas publicadas en el repositorio de pesos.
- Integracion en pipelines CI/CD para validar prompts: `tt-model check` permite ejecutar comprobaciones automaticas de calidad y de tool calling tras cada actualizacion del bundle o del runtime TT-NN.

## Benchmarks y rendimiento

Rendimiento medido por el autor en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512, OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 117,7 | 4.348,2 | 28,00 | 69,7 | 2,497 | 1 chip bfp8-packed (d4096: 26,38) |
| p300 | 512 | 128 | 1 | 94,6 | 5.411,9 | 30,92 | 101,4 | 3,309 | 2 chips bfp8-packed (d4096: 28,82) |
| p300x2 | 512 | 128 | 1 | 95,6 | 5.357,1 | 34,31 | 180,9 | 5,307 | 4 chips bfp8-packed (d4096: 31,75) |

No se han publicado en la informacion disponible resultados de benchmarks de calidad tipicos (MMLU, HumanEval, GSM8K). La model card remite a Xylolabs/granite-4.2-8b-Tenstorrent-Tensix para las metricas de divergencia KL y precision en respuestas, que no se reproducen aqui.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole P150 (1 chip) como minimo; configuraciones p300 (2 chips) y p300x2 (4 chips) tambien soportadas. No es una solucion para GPU ni CPU convencionales.
- Memoria requerida: pesos bfp8-packed de 10,12 GB, que residen en la memoria del chip Blackhole; no se detalla la memoria total necesaria, pero debe ser al menos suficiente para alojar esos 10,12 GB mas las estructuras de ejecucion.
- Consumo: 69,7 W en P150 para 1 usuario; 101,4 W en p300; 180,9 W en p300x2, medidos en QuietBox 2.
- Software: Linux x86_64, driver TT-KMD >= 2.11, ttnn 0.83.0 y tt-model-manager (`tt-model`). El instalador provisiona SFPI 7.96.0 en el entorno virtual.
- Despliegue: `tt-model pull Xylolabs/granite-4.2-8b-tt-model --with-weights`, `tt-model serve Xylolabs/granite-4.2-8b-tt-model --port 20000`, `tt-model check "Say hello in one sentence."`, `tt-model check --tools`, `tt-model stop Xylolabs/granite-4.2-8b-tt-model`. Servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT de 94,6 a 117,7 ms, prefill de 4348 a 5412 tokens/s y decodificacion de 28 a 34,3 tokens/s para ISL 512 / OSL 128 con un usuario.
- Cabe en GPU de consumo: no aplica; el formato de pesos y el runtime son especificos de Tenstorrent.
- Primera ejecucion: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade tiempo de arranque.

## Comparativa con modelos similares

| Aspecto | granite-4.2-8b-tt-model (Xylolabs) | ibm-granite/granite-4.2-8b (base) | Modelo clasico de 8B en GPU (referencia generica) |
|---|---|---|---|
| Parametros | 8B (heredados del base) | 8B | 7-8B |
| Cuantizacion | bfp8-packed (10,12 GB) | Pesos originales (formato no indicado) | 4-bit / 8-bit / fp16 |
| Contexto en despliegue | 4224 tokens (limite del servidor) | No disponible | Depende del runtime |
| Hardware | Tenstorrent Blackhole P150/p300/p300x2 | GPU/CPU habitual | GPU RTX / A100 / H100 |
| API | HTTP compatible con OpenAI | No aplica | vLLM, llama.cpp, TGI, etc. |
| Licencia | Apache-2.0 (scripts) y licencia del base | Apache-2.0 | Variable |
| Disponibilidad | 0 descargas, 0 likes en el momento de la consulta | Modelo publicado en Hugging Face | Amplia |

No se dispone en la informacion proporcionada de modelos comparables concretos ejecutados en Blackhole con los que contrastar rendimiento; los datos de la tabla de comparativa para terceros no estan disponibles.

## Limitaciones y advertencias

- Servidor monousuario: `max_num_seqs = 1`, por lo que no soporta concurrencia real; cualquier carga multipeticion se serializa o se rechaza segun la configuracion.
- Ventana de contexto reducida en el servidor: `max_model_len = 4224` tokens, inferior a la longitud nativa del modelo base (no disponible). Los prompts largos deben truncarse o dividirse.
- Arranque lento en la primera ejecucion por la compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia estricta de versiones: TT-KMD >= 2.11, ttnn 0.83.0, Linux x86_64 y SFPI 7.96.0. Cualquier cambio de version puede romper la compatibilidad.
- Dependencia de hardware propietario: no es ejecutable en GPU ni CPU; requiere Blackhole P150 o configuraciones p300.
- Licencia: scripts y manifiesto son Apache-2.0; los pesos heredan la licencia de ibm-granite/granite-4.2-8b (Apache-2.0), que debe revisarse para uso comercial o redistribucion.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al tratarse de una cuantizacion bfp8, puede haber degradacion de precision respecto al modelo original, que el autor remite a medir en el repositorio de pesos.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Idioma: no disponible; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Repositorio muy reciente y sin traccion (0 descargas, 0 likes): menor evidencia de uso en produccion que otros despliegues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-tt-model
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Pesos cuantizados (bfp8-packed): https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos tt-model-manager: https://github.com/tenstorrent/tt-model-manager
