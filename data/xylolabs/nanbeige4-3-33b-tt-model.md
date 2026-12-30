# Xylolabs/Nanbeige4.3-33B-tt-model

## Resumen

Nanbeige4.3-33B-tt-model es un paquete de despliegue y una conversión de pesos (en formato bfp4 empaquetado) del modelo base Nanbeige/Nanbeige4.3-33B, publicada por Xylolabs para ejecutarse sobre hardware Tenstorrent Blackhole (chip P150 y configuraciones p300/p300x2). No se trata de un modelo reentrenado desde cero, sino de un artefacto de ejecución que incluye scripts de instalación, manifiesto y pesos cuantizados que cargan desde el repositorio Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix (22,09 GB en `bfp4-packed/`).

Su relevancia es de infraestructura: permite servir un modelo de 33B parámetros vía pila TT-NN (`ttnn==0.83.0`) con `tensix-runner` y `tensix-kernels`, exponiendo un servidor HTTP compatible con la API de OpenAI a través de `tt-model-manager`. La model card reporta métricas de rendimiento concretas (TTFT, throughput de prefill y de generación, potencia y energía por token) sobre QuietBox 2, lo que lo convierte en una referencia operativa para evaluar inferencia en aceleradores Tenstorrent en lugar de GPU.

El modelo base pertenece a la familia Nanbeige 4.3 de 33B parámetros con licencia Apache-2.0. El bundle admite modo de razonamiento opcional (activado mediante `chat_template_kwargs` con `enable_thinking: true`) y soporte de tool calling, aunque el servidor está limitado a una sola secuencia concurrente (`max_num_seqs = 1`) y una longitud máxima de modelo de 4224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Nanbeige/Nanbeige4.3-33B; el bundle no describe la arquitectura interna) |
| Parametros totales | 33B (segun el nombre del modelo y el base model) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens en el servidor de referencia (`max_model_len = 4224`); la ventana nativa del modelo base no se indica |
| Tipos de cuantizacion | bfp4 (bfp4-packed empaquetado para Tensix/Blackhole); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y manifiesto del bundle Apache-2.0; pesos siguen la licencia del modelo base Nanbeige/Nanbeige4.3-33B, apache-2.0) |
| Formato de pesos | bfp4 empaquetado (`bfp4-packed/`, 22,09 GB) cargado desde Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix, revision `d82e6179e1fb` |
| Canal de distribucion | `tt-model` (tenstorrent/tt-model-manager) |
| Runtime | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels` |
| Servidor | HTTP compatible con OpenAI, `max_num_seqs = 1` |
| Hardware objetivo | Blackhole P150 (1 chip), p300 (2 chips), p300x2 (4 chips) |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisionado por `install.sh`) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura del modelo (tipo de transformer, atencion, posibles componentes MoE o hibridos), ni los datos de entrenamiento del base model Nanbeige4.3-33B (tokens, composicion del dataset, etapas de RLHF/DPO). Lo que si se detalla es la capa de despliegue: los pesos se almacenan en un formato bfp4 empaquetado ("bfp4-packed") especifico para el bloque aritmetico Tensix de Blackhole, y se ejecutan mediante los kernels de Xylolabs sobre TT-NN.

El artefacto funciona como un bundle reproducible: `install.sh` fija commits concretos de `tensix-runner` y `tensix-kernels`, provisiona SFPI 7.96.0 en el entorno virtual del bundle si hace falta, y el arranque compila los kernels TT-NN para cada longitud de prompt en la cache `.tt-cache`. El servidor levanta con una unica secuencia concurrente y 4224 tokens de contexto maximo, y el modo thinking esta desactivado por defecto (se activa con `enable_thinking: true` en `chat_template_kwargs`). El modelo es una finetune/variante derivada del base model, segun los tags `base_model:finetune:Nanbeige/Nanbeige4.3-33B`.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Modo de razonamiento opcional (thinking), desactivado por defecto y activable por peticion con `enable_thinking: true`.
- Tool calling / function calling: se verifica con `tt-model check --tools`; el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas con soporte de listas y ocultacion de cadenas de parada (corregido en el changelog del 2026-12-30).
- Integracion mediante API HTTP compatible con OpenAI, lo que facilita el uso con clientes y agentes existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Servicio de chat autohospedado en hardware Tenstorrent: desplegar un 33B con `tt-model serve` en un P150 o en un QuietBox 2 y exponer un endpoint compatible con OpenAI para aplicaciones internas, evitando el coste y la disponibilidad de GPU NVIDIA.
- Agentes de codigo y asistentes de desarrollo: el soporte de tool calling y el modo thinking permiten encadenar llamadas a herramientas (lectura de ficheros, ejecucion de comandos) en flujos de asistencia al programador, con el limite de una peticion concurrente por instancia.
- Prototipos de razonamiento paso a paso: activar `enable_thinking` para tareas de analisis, planificacion o resolucion de problemas donde interesa una traza intermedia, y desactivarlo en produccion para reducir latencia y tokens generados.
- Evaluacion comparativa de hardware alternativo: utilizar las metricas publicadas (TTFT, pp, tg, W, J/tok) como linea base para medir eficiencia energetica por token frente a despliegues en GPU.
- Inferencia en entornos con restricciones de consumo electrico: la model card reporta 91,1 W en P150 y 281,1 W en p300x2 con 3,976 y 5,913 J/tok respectivamente, lo que resulta util en despliegues edge o en rack con presupuesto termico ajustado.
- Canalizacion de cargas ligeras de generacion de texto en lote: con `max_num_seqs = 1`, el caso realista es un unico usuario o un flujo secuencial; sirve para demos, pruebas de integracion y servicios de baja concurrencia.
- Investigacion sobre cuantizacion bfp4 en Tensix: el repositorio hermano Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix publica divergencia KL y precision de comprobacion de respuestas, lo que permite estudiar el impacto de bfp4 en la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con ISL 512 y OSL 128:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | Energia (J/tok) | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 719,3 | 711,8 | 22,62 | 91,1 | 3,976 | 1 chip bfp4-packed (d4096: 21,18) |
| p300 | 512 | 128 | 1 | 729,1 | 702,2 | 37,48 | 167,5 | 4,350 | 2 chips bfp4-packed (d4096: 34,59) |
| p300x2 | 512 | 128 | 1 | 217,6 | 2.353,2 | 46,19 | 281,1 | 5,913 | 4 chips bfp4-packed (d4096: 42,49) |

Para divergencia KL y precision de comprobacion de respuestas, la model card remite al repositorio Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre sobre aceleradores Tenstorrent Blackhole, no sobre GPU. Los pesos en `bfp4-packed/` ocupan 22,09 GB.
- Hardware soportado: 1 chip Blackhole P150, o configuraciones p300 (2 chips) y p300x2 (4 chips) en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP).
- Consumo: 91,1 W en p150, 167,5 W en p300 y 281,1 W en p300x2 segun las mediciones publicadas.
- Sistemas operativos: Linux x86_64.
- Software: TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0 (lo provisiona `install.sh`), `tt-model-manager`, `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`).
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`, `tt-model stop`. Tambien aparece en la Model Zoo de Xylolabs.
- Latencia y throughput: TTFT de 217,6 a 729,1 ms segun configuracion; generacion de 22,62 tok/s (p150) hasta 46,19 tok/s (p300x2) para OSL 128. El primer arranque compila kernels por longitud de prompt en `.tt-cache`, con la penalizacion inicial que eso implica.
- Concurrencia: `max_num_seqs = 1`, por lo que no hay escalado por lotes dentro de una instancia.
- No cabe en GPU de consumo (RTX 4090, etc.); no hay pesos GGUF, safetensors ni version para llama.cpp, vLLM en GPU u Ollama indicadas en la informacion disponible.

## Comparativa con modelos similares

La informacion disponible no incluye modelos comparables del mismo fabricante ni mediciones frente a otras pilas de ejecucion. Las unicas alternativas referenciadas son otros modelos del catalogo `tt-model` (no detallados) y el propio modelo base Nanbeige/Nanbeige4.3-33B en formato original.

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-tt-model (Xylolabs) | 33B | 4224 tokens en el servidor de referencia | apache-2.0 | Blackhole P150 / p300 / p300x2 | Hugging Face + `tt-model` |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | no disponible | apache-2.0 | no especificado (implica GPU/host) | Hugging Face |
| Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix | 33B | no disponible | apache-2.0 (pesos base) | Tensix / Blackhole | Hugging Face |
| Modelos de ~30B en GPU (p. ej. cuantizaciones de la misma familia) | 33B | no disponible | apache-2.0 | GPU NVIDIA/AMD | no disponible en la informacion |

## Limitaciones y advertencias

- Restriccion de plataforma: requiere Linux x86_64, Blackhole P150 (o p300/p300x2) y TT-KMD >= 2.11; no es ejecutable en GPU convencional ni en CPU.
- Concurrencia limitada a `max_num_seqs = 1`: no apto para cargas de muchos usuarios simultaneos sin desplegar varias instancias.
- Contexto maximo fijado en 4224 tokens en el servidor de referencia, muy por debajo de las ventanas habituales de modelos de 33B; conviene verificar la ventana nativa del base model antes de disenar flujos largos.
- Pensamiento desactivado por defecto: cualquier evaluacion de razonamiento debe activar `enable_thinking` explicitamente; las metricas de calidad sin ese flag pueden ser inferiores.
- Cuantizacion bfp4: la precision puede degradarse respecto a pesos en FP16/BF16; la documentacion remite a divergencia KL y precision de comprobacion, pero no se ofrecen numeros en esta ficha.
- Latencia de arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade tiempo de preparacion y consumo de disco.
- Idiomas no documentados: no se indica que idiomas cubre el modelo, por lo que la calidad multilingue no puede garantizarse.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como en cualquier LLM generativo, requiere verificacion en produccion.
- Sesgos: no se documentan analisis de sesgo.
- Licencia: scripts y manifiesto del bundle Apache-2.0; los pesos heredan la licencia del base model (apache-2.0). Hay que revisar `LICENSE` y `NOTICE` del repositorio para el cumplimiento de atribucion.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Repositorio de bajo uso: 0 descargas y 0 likes en el momento de la consulta; primera publicacion el 2026-12-20 y ultima actualizacion el 2026-12-29, por lo que la madurez del ecosistema de soporte es limitada.
- El cambio del 2026-12-30 exige volver a descargar el bundle para obtener las correcciones de tool calls y streaming.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-tt-model
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Guia de ejecucion en la Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-tt-model/
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
