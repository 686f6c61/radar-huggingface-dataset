# Xylolabs/LFM3-1.7B-tt-model

## Resumen

LFM3-1.7B-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo de generacion de texto LiquidAI/LFM3-1.7B sobre aceleradores Tenstorrent Blackhole. No es un modelo entrenado desde cero, sino un "tt-model" (bundle) que incluye manifiesto, scripts de instalacion y referencia a pesos cuantizados en formato bfp8 alojados en el repositorio Xylolabs/LFM3-1.7B-Tenstorrent-Tensix (2,10 GB, revision `05e5465b96cf`). Su proposito es exponer el modelo como servidor HTTP compatible con la API de OpenAI usando tensix-runner y tensix-kernels sobre `ttnn==0.83.0`.

El modelo base, LFM3-1.7B de LiquidAI, tiene 1.700 millones de parametros y esta orientado a generacion de texto, con soporte de razonamiento opcional mediante etiquetas think (desactivado por defecto; se activa con `chat_template_kwargs.enable_thinking = true`) y tool calling. La relevancia del paquete esta en que permite ejecutar un modelo de 1,7 B en hardware de inferencia no-GPU (Blackhole P150, 1 chip), con metricas publicadas de 60,5 ms de TTFT, 8.461 tok/s de prefill (pp) y 95,87 tok/s de generacion (tg) a 49,1 W y 0,483 J/tok en un perfil ISL 512 / OSL 128.

El proyecto se presenta como iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., con licencia del bundle Apache-2.0 y de los pesos lfm1.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.700 millones (1,7 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (pesos servidos en `bfp8/`, 2,10 GB) |
| Idiomas soportados | No disponible |
| Licencia | Pesos: lfm1.0 (heredada de LiquidAI/LFM3-1.7B); scripts y manifiesto del bundle: Apache-2.0 |
| Formato de pesos | bfp8 (formato nativo de Tenstorrent), servido via TT-NN; el bundle no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LiquidAI/LFM3-1.7B (no se detalla si es transformer denso, hibrido o SSM), ni los datos de entrenamiento, numero de tokens, composicion del dataset o si hubo fases de RLHF o DPO. Tampoco se publican detalles de innovaciones tecnicas del modelo base en la model card.

Lo que si documenta la model card es la capa de despliegue: el modelo se ejecuta sobre Blackhole P150 (1 chip) mediante tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre `ttnn==0.83.0`, con un servidor HTTP compatible con OpenAI. Los pesos se cargan desde Xylolabs/LFM3-1.7B-Tenstorrent-Tensix en `bfp8/`. El primer arranque compila kernels TT-NN por longitud de prompt en un directorio `.tt-cache`, lo que implica un coste de compilacion inicial. El servidor esta limitado a `max_num_seqs = 1`, es decir, una sola secuencia concurrente. El razonamiento esta desactivado por defecto y se habilita por peticion con `enable_thinking`. No hay datos disponibles sobre decodificacion especulativa, atencion lineal u otras optimizaciones del modelo base.

## Capacidades

- Generacion de texto en un solo turno por secuencia (servidor con `max_num_seqs = 1`).
- Modo de razonamiento opcional activable por peticion (`enable_thinking: true` en `chat_template_kwargs`); desactivado por defecto.
- Tool calling / function calling: la model card incluye la comprobacion `tt-model check --tools` y una entrada de changelog (2026-12-30) que indica que las llamadas a herramientas conservan los tipos de argumento, que los streams mantienen listas y ocultan cadenas de parada.
- Servidor HTTP compatible con la API de OpenAI en el puerto configurable (ejemplo con `--port 20000`).
- Streaming de respuestas con soporte de cadenas de parada.
- Capacidades multilingues: no disponible.
- Vision, audio, agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole P150: el bundle esta pensado para ejecutar LFM3-1.7B en un chip P150 con `tt-model pull` y `tt-model serve`, util en entornos donde no se quiere depender de GPU NVIDIA.
- Servicio local compatible con OpenAI: al exponer un endpoint OpenAI-compatible, se puede conectar a clientes existentes (SDKs, frameworks de chat) cambiando solo la URL base.
- Pruebas de razonamiento bajo demanda: el modo `enable_thinking` permite activar el razonamiento solo en las peticiones que lo necesiten, sin coste adicional en el resto.
- Integracion con agentes de codigo mediante prompts automatizados: la model card propone un flujo en el que un agente ejecuta el bundle siguiendo las instrucciones de arranque, lo que encaja en pipelines de evaluacion o CI.
- Tool calling en flujos de automatizacion: `tt-model check --tools` valida el soporte de herramientas, util para prototipar asistentes que invocan funciones.
- Evaluacion comparativa de hardware: las metricas publicadas (TTFT 60,5 ms, pp 8.461 tok/s, tg 95,87 tok/s, 49,1 W, 0,483 J/tok) sirven como referencia para medir eficiencia energetica frente a GPU.
- Prototipado de inferencia en un solo usuario: con `max_num_seqs = 1` encaja en escenarios de un unico consumidor (asistente personal, demo o banco de pruebas), no en servicios concurrentes.

## Benchmarks y rendimiento

La model card publica metricas de inferencia en QuietBox 2 (4x Blackhole P300C, 180 W TDP, `ttnn==0.83.0`) para el perfil `p150`:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 60,5 | 8.461,0 | 95,87 | 49,1 | 0,483 | 1 chip bfp8; 101,74 tok/s en 512 tokens nuevos |

La model card remite a Xylolabs/LFM3-1.7B-Tenstorrent-Tensix para la divergencia KL y la precision de "answer-check". No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: pesos en bfp8 de 2,10 GB; el despliegue no usa VRAM de GPU sino memoria del chip Blackhole P150.
- Hardware requerido: 1 chip Tenstorrent Blackhole P150, Linux x86_64, TT-KMD >= 2.11 y `tt-model` (tenstorrent/tt-model-manager). `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle si hace falta.
- No cabe en GPU de consumo: el objetivo son aceleradores Tenstorrent, no tarjetas RTX, A100 ni H100.
- Opciones de despliegue: `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`; servidor HTTP compatible con OpenAI via tensix-runner y tensix-kernels sobre `ttnn==0.83.0`.
- Limitaciones de servicio: `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia y throughput: TTFT de 60,5 ms con ISL 512 y OSL 128, pp de 8.461 tok/s y tg de 95,87 tok/s (101,74 tok/s en 512 tokens nuevos) a 49,1 W.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`; el tiempo de compilacion no esta publicado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia restringida: los pesos siguen la licencia lfm1.0 de LiquidAI/LFM3-1.7B, con condiciones comerciales que deben revisarse en `LICENSE-MODEL` antes de uso en produccion. Los scripts y el manifiesto son Apache-2.0.
- Servidor de una sola secuencia: `max_num_seqs = 1` impide atender peticiones concurrentes; no es adecuado para cargas multiusuario sin cambios.
- Contexto maximo de 4.224 tokens en el servidor, inferior al que pueda soportar el modelo base.
- Sin datos publicados de calidad (benchmarks de razonamiento, codigo o matematicas) en la informacion disponible; solo hay metricas de latencia y throughput.
- Idiomas soportados no disponibles; no se puede garantizar el comportamiento multilingue.
- Arquitectura interna y datos de entrenamiento no disponibles: no se puede evaluar sesgo, composicion del dataset ni riesgo de alucinacion a partir de la informacion publicada.
- Dependencia estricta de versiones: TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0 y commits fijados de tensix-runner y tensix-kernels; desalineaciones pueden romper el despliegue.
- Modo de razonamiento desactivado por defecto; hay que activarlo explicitamente por peticion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/LFM3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/Xylolabs/LFM3-1.7B-tt-model/blob/main/LICENSE-MODEL
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lfm3-1.7b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
