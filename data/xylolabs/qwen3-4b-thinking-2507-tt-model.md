# Xylolabs/Qwen3-4B-Thinking-2507-tt-model

## Resumen

Qwen3-4B-Thinking-2507-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-4B-Thinking-2507 en hardware Tenstorrent Blackhole (chip P150, 32 GB de GDDR6) mediante los proyectos tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es un paquete de scripts, kernels y configuracion que carga los pesos cuantizados en bfp8 del repositorio Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (5,43 GB, revision 748cf92775bb) y los sirve en el acelerador.

El objetivo es llevar un modelo de razonamiento de 4.000 millones de parametros a un acelerador no-GPU con soporte de tool calling y un flujo de instalacion reproducible mediante tt-model-manager. La relevancia actual radica en que Tenstorrent Blackhole empieza a tener soporte real de inferencia de LLM de terceros con cuantizacion bfp8 y metricas publicadas de TTFT y throughput por token.

El bundle esta orientado a un unico usuario (max_num_seqs: 1) con 4.224 tokens de contexto por defecto, por lo que su nicho es la inferencia local de baja concurrencia en escritorio o servidor de laboratorio, no el servicio multi-tenant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Thinking-2507); el bundle aporta kernels TT-NN para Tenstorrent Blackhole |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (configuracion de servicio) |
| Tipos de cuantizacion | bfp8-packed (formato de pesos del bundle, 5,43 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream Apache-2.0) |
| Formato de pesos | bfp8-packed (carpeta `bfp8-packed/`), cargados desde Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Thinking-2507, un transformer denso de 4.000 millones de parametros de la familia Qwen3 en su variante "Thinking", orientada a razonamiento extendido con etiquetas think. La model card del bundle no documenta el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La contribucion tecnica del bundle es de infraestructura: tensix-runner y tensix-kernels implementan la ejecucion del transformer sobre el chip Blackhole usando ttnn 0.83.0 y pesos bfp8-packed. El servidor es compatible con OpenAI y soporta tool calling (`tt-model check --tools`). La decodificacion es "plain decode without MTP" (sin prediccion multi-token) segun las notas de rendimiento, y la primera ejecucion compila kernels TT-NN por longitud de prompt en la cache `.tt-cache`. Se documenta ademas un cambio del 2026-12-27 que anade errores claros para peticiones invalidas y conserva las etiquetas de herramienta en las respuestas.

## Capacidades

- Generacion de texto y razonamiento extendido con etiquetas think (heredado de Qwen3-4B-Thinking-2507).
- Tool calling / function calling, verificado con `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI en el puerto configurable (ejemplo: 20000).
- Ejecucion sobre acelerador Tenstorrent Blackhole (P150, 32 GB GDDR6) con cuantizacion bfp8-packed.
- Gestion del ciclo de vida via tt-model-manager (`pull`, `serve`, `check`, `stop`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de razonamiento en escritorio o laboratorio: ejecutar Qwen3-4B-Thinking-2507 sobre una TT-QuietBox 2 o un chip Blackhole P150 sin GPU, con un endpoint OpenAI-compatible para prototipos de agentes.
- Evaluacion de hardware Tenstorrent: usar el bundle como referencia reproducible para medir TTFT, tokens por segundo y consumo (W, J/tok) en perfiles p150, p300 y p300x2.
- Automatizacion con tool calling: integrar el servidor en un pipeline interno que invoque funciones mediante las etiquetas de herramienta soportadas, con un unico usuario concurrente.
- Desarrollo de kernels y compilacion TT-NN: servir de caso de prueba para el equipo que trabaja en tensix-runner y tensix-kernels, con cache `.tt-cache` por longitud de prompt.
- Prototipos de asistentes de codigo de un solo usuario: el modelo base Qwen3-4B-Thinking-2507 esta orientado a tareas de razonamiento y codigo, y el servidor expone la API estandar que consumen editores y plugins.
- Experimentacion con cuantizacion bfp8: comparar calidad y rendimiento del formato bfp8-packed frente a otras cuantizaciones del mismo modelo base en entornos de investigacion.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en Blackhole p300c / TT-QuietBox 2, 180 W TDP, batch 1, decodificacion sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz; ISL 512, OSL 128, 1 usuario):

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | d4096 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 119,9 | 4.269,6 | 78,79 | 71,0 | 0,853 | 69,69 |
| p300 | 2 | 77,9 | 6.576,3 | 123,18 | 134,1 | 0,998 | 106,53 |
| p300x2 | 4 | 65,0 | 7.873,7 | 132,62 | 218,2 | 1,517 | 114,67 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole (32 GB GDDR6). El bundle se documenta para P150; los perfiles p300 y p300x2 usan 2 y 4 chips respectivamente.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11; SFPI 7.96.0 se instala en el venv del bundle si es necesario.
- Software: `tt-model` (tt-model-manager), ttnn 0.83.0, tensix-runner y tensix-kernels con commits fijados en `install.sh`.
- VRAM: no aplica GPU; los pesos bfp8-packed ocupan 5,43 GB en el chip Blackhole de 32 GB.
- No cabe en GPU consumer ni en GPU de datacenter: el formato bfp8-packed y los kernels TT-NN son especificos de Tenstorrent.
- Opciones de despliegue: `tt-model pull ... --with-weights` y `tt-model serve ... --port 20000` (servidor HTTP compatible con OpenAI).
- Rendimiento esperado (1 usuario, ISL 512 / OSL 128): 78,79 tok/s en p150, 123,18 tok/s en p300 y 132,62 tok/s en p300x2; TTFT de 119,9 / 77,9 / 65,0 ms respectivamente.
- Consumo: 71,0 W (p150), 134,1 W (p300) y 218,2 W (p300x2), con 0,853 / 0,998 / 1,517 J por token.
- Compilacion inicial: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acelerador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-tt-model (este bundle) | 4B | 4.224 tokens por defecto | Tenstorrent Blackhole P150 | Apache-2.0 | Hugging Face (0 descargas, 0 likes a fecha de la ficha) |
| Qwen/Qwen3-4B-Thinking-2507 | 4B | no disponible en la informacion proporcionada | GPU (formato original) | Apache-2.0 (upstream) | Hugging Face |
| Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix | 4B | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (repositorio de pesos) |

La comparativa con alternativas fuera del ecosistema Tenstorrent no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`): no apto para cargas concurrentes o multi-tenant.
- Contexto limitado a 4.224 tokens por defecto en este bundle, muy por debajo del contexto que suele soportar la familia Qwen3.
- Requiere Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no funciona en GPU ni en CPU.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.
- Decodificacion sin MTP: el throughput por token publicado corresponde a decodificacion plana, sin aceleracion especulativa.
- Riesgo de alucinacion y sesgos: no documentados en la model card; son los inherentes al modelo base Qwen3-4B-Thinking-2507, no evaluados aqui.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 en scripts, servidor y pesos (upstream), permisiva para uso comercial; conservar avisos de copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: madurez y soporte limitados.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-tt-model
- Repositorio de pesos: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
