# Xylolabs/Nanbeige4.3-33B-tt-model

## Resumen

Nanbeige4.3-33B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje Nanbeige/Nanbeige4.3-33B (33 000 millones de parametros, licencia Apache-2.0) sobre hardware Tenstorrent Blackhole, concretamente en una unica chip P150 o en configuraciones multichip p300 y p300x2 (hasta 4 chips Blackhole p300c en una QuietBox 2). El paquete incluye scripts de instalacion, manifiesto y un servidor HTTP compatible con la API de OpenAI, construido sobre `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, gestionado con la herramienta `tt-model` de Tenstorrent.

El problema que resuelve es la portabilidad de un modelo denso de 33B a aceleradores no-GPU mediante cuantizacion `bfp4-packed` (block floating point de 4 bits), que reduce los pesos a 22,09 GB y permite inferencia en un entorno de bajo consumo (180 W TDP por p300c). Es relevante ahora porque demuestra un flujo completo de despliegue en silicio Blackhole con plantilla de chat, soporte de tool calling y un modo de razonamiento opcional activable por peticion, algo poco habitual fuera del ecosistema CUDA.

No se dispone de datos publicados sobre arquitectura interna, longitud de contexto nativa del modelo base ni composicion del entrenamiento en la informacion proporcionada; la ficha refleja unicamente lo documentado en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Nanbeige/Nanbeige4.3-33B; el paquete documenta cuantizacion bfp4-packed sobre Tensor Cores Tensix) |
| Parametros totales | 33B (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens en el servidor (`max_model_len = 4224`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp4-packed (block floating point 4 bits empaquetado); pesos en 22,09 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos heredan la licencia de Nanbeige/Nanbeige4.3-33B, Apache-2.0) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/` en Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix, commit `d82e6179e1fb`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Nanbeige4.3-33B ni los datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion (RLHF/DPO). Lo que si se documenta es la capa de ejecucion: la inferencia corre sobre `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`) con `ttnn==0.83.0`, usando pesos cuantizados en `bfp4-packed`. La cuantizacion block floating point de 4 bits agrupa valores en bloques con exponente compartido, lo que reduce el peso a 22,09 GB manteniendo precision relativa suficiente para el modelo de 33B.

El paquete expone un servidor HTTP compatible con OpenAI con `max_num_seqs = 1` (una peticion concurrente) y compilacion JIT de kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque. El modo de razonamiento (etiquetas think) esta desactivado por defecto y se activa por peticion con `"chat_template_kwargs": {"enable_thinking": true}`. La version del 27 de diciembre de 2026 incorpora devolucion de resultados de herramientas en el formato propio del modelo, errores claros ante peticiones invalidas y conservacion de etiquetas de herramienta en las respuestas.

## Capacidades

- Generacion de texto en modo chat mediante plantilla de chat y servidor OpenAI-compatible.
- Modo de razonamiento opcional con etiquetas think, activable por peticion.
- Tool calling / function calling: la verificacion `tt-model check --tools` valida el flujo, y el changelog confirma manejo de resultados de herramientas en el formato del modelo.
- Razonamiento multi-paso implicito a traves del modo thinking y del bucle de herramientas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; el pipeline declarado es `text-generation`.
- Ejecucion en hardware Tenstorrent Blackhole (P150 de una chip; p300 de 2 chips; p300x2 de 4 chips).

## Casos de uso

- Despliegue de un LLM de 33B en entornos sin GPU NVIDIA: el paquete permite servir el modelo en una Blackhole P150 o en una QuietBox 2 con 4 chips p300c, con un consumo documentado de 180 W TDP por chip, lo que encaja en racks con restricciones termicas o de suministro electrico.
- Asistentes de codigo con tool calling: el servidor OpenAI-compatible y la verificacion `--tools` permiten integrar el modelo en clientes que hablan el protocolo OpenAI (por ejemplo, agentes de edicion o pipelines de CI/CD) con llamadas a herramientas en un unico hilo de peticiones.
- Prototipado de agentes con razonamiento activable: al poder alternar `enable_thinking` por peticion, se puede reservar el modo razonamiento para tareas complejas y desactivarlo para consultas rapidas sin cambiar de despliegue.
- Evaluacion de silicio Tenstorrent en investigacion: util para equipos que quieran medir throughput y latencia de un 33B cuantizado a bfp4 sobre Blackhole antes de comprometer infraestructura; las cifras de la propia card sirven de linea base.
- Servicio interno de baja concurrencia: con `max_num_seqs = 1`, es adecuado para entornos de un solo usuario o tareas batch secuenciales donde la prioridad es la eficiencia energetica y no la concurrencia.
- Reproducibilidad en entornos aislados: los commits fijados de `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, junto con el commit de pesos `d82e6179e1fb`, permiten reconstruir el entorno exacto para auditoria o replicacion de resultados.
- Integracion con `tt-model-manager`: el flujo `tt-model pull/serve/check/stop` facilita automatizar el ciclo de vida del servicio desde scripts de infraestructura.

## Benchmarks y rendimiento

Los datos publicados son mediciones de rendimiento de inferencia sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con entradas de 512 tokens (ISL) y salidas de 128 tokens (OSL), un usuario concurrente:

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 719.3 | 711.8 | 22.62 | 91.1 | 3.976 | 1 chip, bfp4-packed (d4096: 21.18 tok/s) |
| p300 | 512 | 128 | 1 | 729.1 | 702.2 | 37.48 | 167.5 | 4.350 | 2 chips, bfp4-packed (d4096: 34.59 tok/s) |
| p300x2 | 512 | 128 | 1 | 217.6 | 2353.2 | 46.19 | 281.1 | 5.913 | 4 chips, bfp4-packed (d4096: 42.49 tok/s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La card remite a Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix para divergencia KL y precision de verificacion de respuestas.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: P150 (1 chip) para el perfil `p150`, dos chips para `p300` y cuatro chips `p300c` en QuietBox 2 para `p300x2`. No se documenta soporte en GPU NVIDIA, AMD ni CPU.
- Memoria de pesos: 22,09 GB en formato `bfp4-packed`; requiere capacidad de memoria del dispositivo Blackhole suficiente, no especificada en la card.
- Sistema: Linux x86_64 y TT-KMD >= 2.11; `install.sh` provisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Software: `tt-model` (tt-model-manager), `tensix-runner`, `tensix-kernels` (commits fijados) y `ttnn==0.83.0`.
- Despliegue: servidor HTTP compatible con OpenAI en el puerto indicado (`--port 20000` en el ejemplo) con `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia y throughput estimados (ISL 512 / OSL 128, 1 usuario): TTFT de 719,3 ms en p150, 729,1 ms en p300 y 217,6 ms en p300x2; generacion de 22,62, 37,48 y 46,19 tok/s respectivamente; 3,976, 4,350 y 5,913 J/tok.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-tt-model | 33B | 4224 tokens en servidor | Tenstorrent Blackhole (P150, p300, p300x2) | Apache-2.0 | Hugging Face (Xylolabs) |
| Nanbeige/Nanbeige4.3-33B | 33B | No disponible | No disponible (modelo base) | Apache-2.0 | Hugging Face |
| Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix | 33B (bfp4-packed) | No disponible | Tenstorrent (pesos) | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos equivalentes (mismo tamano y misma plataforma) en la informacion proporcionada, ni de resultados de calidad que permitan una comparacion objetiva.

## Limitaciones y advertencias

- Concurrencia limitada: el servidor impone `max_num_seqs = 1`, por lo que no soporta peticiones paralelas; apto solo para cargas secuenciales o de baja demanda.
- Ventana de contexto recortada a 4224 tokens en el servidor, por debajo de lo habitual en modelos de 33B; las tareas que requieran contexto largo no son viables en este despliegue.
- Compilacion JIT al primer arranque por longitud de prompt en `.tt-cache`: introduce latencia y consumo de disco adicionales no cuantificados.
- Dependencia estricta de versiones fijadas (`ttnn==0.83.0`, commits concretos de `tensix-runner` y `tensix-kernels`, TT-KMD >= 2.11, SFPI 7.96.0); desviarse de ellas puede romper la ejecucion.
- Hardware exclusivo Blackhole; no hay soporte documentado para otros aceleradores, lo que reduce la portabilidad del bundle.
- Riesgo de alucinacion y sesgos: no documentados en la card; al desconocerse los datos de entrenamiento del modelo base, no es posible evaluarlos.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del idioma principal de entrenamiento del modelo base.
- Licencia: scripts y manifiesto bajo Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos heredan la licencia Apache-2.0 de Nanbeige/Nanbeige4.3-33B. Verificar obligaciones de atribucion al redistribuir.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Modelo publicado recientemente (20 de diciembre de 2026) sin descargas ni likes en el momento de esta ficha, lo que implica escasa validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-tt-model
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
