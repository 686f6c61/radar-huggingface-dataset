# Xylolabs/Cosmos3-Nano-tt-model

## Resumen

Xylolabs/Cosmos3-Nano-tt-model es un paquete de despliegue (no un modelo entrenado desde cero) que permite ejecutar el modelo nvidia/Cosmos3-Nano sobre hardware Tenstorrent Blackhole, concretamente en un chip Blackhole P150 y en configuraciones de 2 y 4 chips (p300 y p300x2). Lo desarrolla Xylolabs Inc. y se distribuye como bundle gestionado por tt-model-manager, con scripts de instalación y servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la portabilidad de un modelo NVIDIA a aceleradores Tensix de Tenstorrent: los pesos se empaquetan en formato bfp8 (text-bfp8-packed, 9,88 GB) y se ejecutan mediante los proyectos tensix-runner y tensix-kernels sobre ttnn 0.83.0. Los pesos reales se alojan en el repositorio hermano Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix y el bundle actúa como manifiesto y capa de servicio.

Es relevante porque demuestra inferencia de texto de un Cosmos3-Nano en una única tarjeta PCIe Blackhole con 80 W de consumo y 51 tokens/s de generación, y porque estandariza el despliegue con órdenes tt-model pull/serve/check. La arquitectura interna del modelo base y su tamaño no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base nvidia/Cosmos3-Nano; ejecución en aceleradores Tenstorrent Tensix/Blackhole mediante ttnn 0.83.0, tensix-runner y tensix-kernels |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4224 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp8 (pesos text-bfp8-packed); el bundle no declara otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (hereda de nvidia/Cosmos3-Nano); scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | Paquete bfp8 propietario del stack Tensix (directorio text-bfp8-packed, 9,88 GB), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es nvidia/Cosmos3-Nano, sobre el que Xylolabs realiza un port a hardware Tenstorrent. El bundle no entrena ni afina el modelo: su aportación es el empaquetado de pesos en bfp8, los kernels Tensix (tensix-kernels) y el runner (tensix-runner) que implementan las operaciones necesarias sobre el chip Blackhole, además de un servidor HTTP compatible con OpenAI con soporte de tool calling.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de entrenamiento del modelo base. Los únicos recursos técnicos documentados son: el perfil de ejecución sobre 1, 2 y 4 chips, la caché de kernels TT-NN generada por longitud de prompt (.tt-cache) y los commits fijados en install.sh. El bundle también provisiona SFPI 7.96.0 en el entorno virtual.

## Capacidades

- Generación de texto mediante servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling / function calling; el comando tt-model check --tools valida esta capacidad y, desde el 2026-12-27, las etiquetas de herramienta se conservan en las respuestas.
- Ejecución en aceleradores Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) y p300x2 (4 chips).
- Despliegue reproducible con tt-model pull, tt-model serve, tt-model check y tt-model stop.
- Ejecución verificable en cliente automatizado: se ofrece un prompt en inglés ("Run https://huggingface.co/Xylolabs/Cosmos3-Nano-tt-model in tt-model. Follow 'Slowstart for humans' on its card.") para agentes de codificación.
- Capacidades de razonamiento, matemáticas, visión, audio o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en hardware de bajo consumo: el perfil p150 ejecuta el modelo con 80,1 W de potencia y 51,16 tokens/s de generación (ISL 512, OSL 128), lo que lo hace adecuado para nodos periféricos o entornos con límite térmico donde una GPU dedicada no es viable.
- Evaluación de portabilidad de modelos NVIDIA en aceleradores Tenstorrent: permite medir TTFT, pp y tg del mismo modelo base en 1, 2 y 4 chips y extrapolar escalado antes de comprometer hardware.
- Servicio de texto monohilo para prototipos: el servidor OpenAI single-request (max_num_seqs = 1) sirve para demos internas, pruebas de integración y validación de clientes que hablen esa API.
- Pruebas de tool calling en entornos integrados: el servidor expone tool tags y la validación tt-model check --tools permite comprobar el contrato de funciones antes de conectar agentes.
- Generación de texto con ventana acotada: con max_model_len = 4224 y OSL 128 probado, encaja en tareas de resúmenes cortos, reescritura, clasificación o extracción sobre prompts de hasta unos 4.000 tokens.
- Sistemas de agentes automatizados que operan sobre el host: la combinación de tt-model-manager y el check integrado permite que un agente de código provisione, arranque, valide y detenga el servicio sin intervención manual.
- Gestión de la caché de compilación: dado que la primera ejecución compila kernels TT-NN por longitud de prompt en .tt-cache, el caso de uso de benchmarking debe precalentar longitudes típicas antes de medir latencia real de servicio.

## Benchmarks y rendimiento

Datos de rendimiento medidos en QuietBox 2 (4x Blackhole p300c, TDP 180 W, ttnn 0.83.0) con ISL 512, OSL 128 y 1 usuario concurrente:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 146,6 | 3492,8 | 51,16 | 80,1 | 1,483 | text-bfp8-packed (d4096: 44,94) |
| p300 | 2 | 104,1 | 4918,8 | 83,99 | 154,5 | 1,727 | text-bfp8-packed (d4096: 74,93) |
| p300x2 | 4 | 72,9 | 7020,4 | 97,80 | 249,6 | 2,435 | text-bfp8-packed (d4096: 87,86) |

El autor remite al repositorio Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix para divergencia KL y precisión de comprobación de respuestas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Accelerator: Tenstorrent Blackhole obligatorio. Perfil mínimo: una tarjeta P150 (1 chip). Escalado a p300 (2 chips) y p300x2 (4 chips); medido sobre QuietBox 2 con 4x p300c y TDP de 180 W.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0; el instalador provisiona SFPI 7.96.0 en el entorno virtual si no está presente.
- Almacenamiento: pesos text-bfp8-packed de 9,88 GB (revisión 71c04192441a) más el espacio de la caché .tt-cache para kernels compilados por longitud de prompt.
- Consumo: 80,1 W en p150, 154,5 W en p300 y 249,6 W en p300x2 con la carga medida.
- No aplica VRAM de GPU convencional (A100, H100, RTX 4090): el modelo está portado a Tensix y el bundle no documenta ejecución en CUDA.
- Despliegue: flujo oficial con tt-model pull --with-weights, tt-model serve --port 20000 y clientes OpenAI-compatibles; los tags mencionan vllm, pero el README describe el servidor HTTP propio sobre ttnn.
- Latencia y throughput: 146,6 ms de TTFT y 51,16 tok/s en 1 chip; 104,1 ms y 83,99 tok/s en 2; 72,9 ms y 97,80 tok/s en 4. La primera ejecución penaliza por compilación de kernels.

## Comparativa con modelos similares

| Modelo | Hardware | Contexto | Rendimiento (tg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-tt-model (p150) | 1x Blackhole P150 | 4224 tok | 51,16 tok/s, 80,1 W | openmdw-1.1 (pesos), Apache-2.0 (scripts) | HF, en fecha de creación con 0 descargas |
| Xylolabs/Cosmos3-Nano-tt-model (p300x2) | 4x Blackhole | 4224 tok | 97,80 tok/s, 249,6 W | openmdw-1.1 / Apache-2.0 | Mismo bundle |
| nvidia/Cosmos3-Nano | Plataforma NVIDIA (no detallada) | No disponible | No disponible | openmdw-1.1 | HF |
| Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix | Blackhole, pesos bfp8 | No disponible | Métricas KL y answer-check | openmdw-1.1 | HF |

No hay comparación de calidad con otros modelos del mismo tamaño porque los parámetros y los benchmarks del modelo base no están disponibles.

## Limitaciones y advertencias

- Servidor OpenAI de una sola petición simultánea: max_num_seqs = 1 y max_model_len = 4224; no apto para cargas de alta concurrencia sin rediseño.
- Primera ejecución lenta: los kernels TT-NN se compilan por longitud de prompt en .tt-cache, lo que produce picos de latencia tras cada cambio de tamaño de entrada.
- Dependencia de hardware exclusivo: requiere Linux x86_64, TT-KMD >= 2.11 y tarjetas Blackhole; no hay soporte documentado en CUDA, ROCm ni CPU.
- Contexto reducido (4224 tokens) frente a modelos actuales con ventanas de decenas de miles de tokens.
- Licencia de pesos: openmdw-1.1 heredada de nvidia/Cosmos3-Nano, con condiciones propias; verificar su compatibilidad con el uso comercial previsto antes de producción.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de calidad, sesgos ni tasas de alucinación en la información disponible.
- Idiomas soportados no documentados; las pruebas del bundle emplean prompts en inglés.
- Proyecto comunitario independiente, sin afiliación ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio recién publicado (20/12/2026) con 0 descargas y 0 likes: madurez y soporte desconocidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-tt-model
- Pesos: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
