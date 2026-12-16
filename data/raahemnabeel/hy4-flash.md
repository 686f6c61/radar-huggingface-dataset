# raahemnabeel/hy4-flash

## Resumen

hy4-flash es un paquete de despliegue derivado de tencent/Hy4-flash, un modelo de mezcla de expertos (MoE) de 220.000 millones de parametros con unos 11.300 millones activos por token, publicado por Tencent y empaquetado por raahemnabeel para ejecutarse sobre hardware Tenstorrent p300x2. El paquete no contiene pesos nuevos: reproduce el checkpoint oficial de Tencent convertido a bfp4 para los expertos y a FP8 para las tablas Engram en el primer arranque, y lo sirve mediante vLLM con una API compatible con OpenAI.

El modelo combina 42 capas de atencion MLA dispersa y de ventana deslizante, 512 expertos enrutados (top-16) mas un experto compartido, una memoria n-gram Engram de 63.500 millones de parametros, un codificador de vision y un drafter especulativo. Es un modelo de razonamiento con entrada de texto, imagen y video, soporte de tool calling y una ventana de contexto de 202.752 tokens compartida entre hasta 8 usuarios concurrentes.

Su relevancia radica en ser una de las primeras integraciones de un modelo fronterizo de codigo abierto de Tencent en aceleradores Tenstorrent, con un perfil de servicio unico (p300x2) y resultados de evaluacion publicados junto al paquete, lo que permite evaluar la fidelidad numerica frente a la referencia en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion MLA dispersa y de ventana deslizante, 42 capas, memoria n-gram Engram, codificador de vision y drafter especulativo |
| Parametros totales | 220.000 millones (220B), mas 63.500 millones adicionales en las tablas Engram |
| Parametros activos | Aproximadamente 11.300 millones por token |
| Longitud de contexto | 202.752 tokens (pool compartido entre hasta 8 secuencias concurrentes) |
| Tipos de cuantizacion | bfp4 para los expertos, FP8 para las tablas Engram (convertidos desde el checkpoint BF16 oficial) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | Checkpoint oficial de tencent/Hy4-flash descargado aparte; caches bfp4 y FP8 construidas en el primer arranque; servido con vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 42 capas con 512 expertos enrutados (top-16) y un experto compartido, sobre atencion MLA (multi-head latent attention) combinando patrones dispersos y de ventana deslizante. Incorpora una memoria n-gram Engram de 63.500 millones de parametros, un codificador de vision para imagen y video, y un drafter especulativo que acelera la decodificacion. El paquete de raahemnabeel no reentrena el modelo: convierte el checkpoint BF16 oficial a bfp4 (expertos) y FP8 (tablas Engram) en el primer arranque, generando unos 165 GB de caches.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a la del modelo original de Tencent para esos datos. La innovacion tecnica destacable del paquete es la conversion de precision mixta (bfp4/FP8) con verificacion de fidelidad frente a la referencia BF16: se reporta un 93,8% de acuerdo top-1 y un 100% top-5/top-100 en respuestas greedy con 8 usuarios concurrentes, y un 86,5% de acuerdo top-1 con KL de 0,223 sobre texto de retencion.

## Capacidades

- Generacion de texto, razonamiento y modo de pensamiento (thinking) configurable via `reasoning_effort` (`high` por defecto, `no_think` para respuestas directas).
- Generacion de codigo y resolucion de problemas matematicos (HumanEval pass@1 del 97,0%, MATH-500 del 95,6%).
- Entrada multimodal: hasta 4 imagenes por peticion (`image_url`, redimensionadas a 2048x2048 como maximo) y un video por peticion (`video_url`, muestreado a 2 fps, maximo 64 fotogramas).
- Tool calling / function calling mediante el parser `hy_v4`, con `tool_calls` y `finish_reason: tool_calls`.
- Razonamiento multi-paso y uso de agentes, con salida de razonamiento separada en el campo `reasoning`.
- Soporte de logprobs, salidas estructuradas, `logit_bias` y penalizaciones.
- Reutilizacion de cache de prefijo para prompts que comparten 2.048 tokens o mas con una peticion previa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 202.752 tokens de contexto compartido y reutiliza la cache de prefijo entre turnos, lo que reduce el coste de reprocesar el historial en cada interaccion.
- Generacion de codigo en produccion: con HumanEval del 97,0% y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision, generacion de tests o correccion automatica de parches.
- Analisis de documentos largos: la ventana de 202.752 tokens permite procesar informes, contratos o bases de codigo completas en una sola peticion, con recuperacion tipo needle verificada entre 2K y 11K tokens.
- Razonamiento matematico y cientifico asistido: el modo thinking eleva GPQA-Diamond del 77,8% (sin pensar) al 87,4%, adecuado para tutoria o resolucion de problemas de nivel avanzado.
- Inspeccion de imagenes y video corto: el codificador de vision admite hasta 4 imagenes por peticion y videos de hasta 64 fotogramas a 2 fps, util para clasificacion visual, extraccion de informacion de capturas o analisis de clips breves.
- Agentes autonomos con herramientas: el soporte de tool calling y razonamiento multi-paso permite orquestar flujos que consultan APIs externas y encadenan decisiones.
- Evaluacion comparativa de hardware: el paquete incluye metricas de fidelidad frente a la referencia BF16, util para validar la precision de la cuantizacion bfp4/FP8 en despliegues Tenstorrent.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Error estandar | Prompts | Configuracion |
|---|---:|---:|---:|---|
| GSM8K (8-shot CoT, strict match) | 95,6% | 0,6 | 1.319 | no_think, greedy |
| IFEval (prompt-level strict) | 83,9% | 1,6 | 541 | no_think, greedy |
| HumanEval pass@1 | 97,0% | 1,3 | 164 | no_think, greedy |
| MBPP (3-shot) | 83,4% | 1,7 | 500 | no_think, greedy |
| GPQA-Diamond | 77,8% | 3,0 | 198 | no_think, greedy |
| MATH-500 | 95,6% | 0,9 | 500 | no_think, greedy |
| MMLU-Pro (subconjunto fijo de 1.000 preguntas) | 73,3% | 1,4 | 1.000 | no_think, greedy |
| GPQA-Diamond, thinking | 87,4% | 2,4 | 198 | high, temperature 0,9, max_tokens 18.944 |
| Needle retrieval (2K-11K, solo y con 7 usuarios) | 6/6 | — | 6 | no_think, greedy |
| Acuerdo top-1 / top-5 / top-100 con la referencia BF16 en respuestas greedy propias (8 prompts de chat, uno con thinking, hasta 100 tokens cada uno), 8 usuarios | 93,8% / 100% / 100% | — | 775 tokens | teacher forced |
| Acuerdo top-1 / KL (top 32) con la referencia BF16 sobre texto de retencion (4 textos humanos de 1.000 tokens + 4 prompts de chat), 8 usuarios | 86,5% / 0,223 | — | 8 textos | teacher forced |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p300x2 (malla P300x2). No se documenta soporte para GPU convencionales (A100, H100, RTX 4090) en este paquete.
- VRAM: no aplica; el despliegue es sobre aceleradores Tenstorrent, no sobre GPU con memoria HBM convencional.
- RAM de host: unos 116 GB libres para velocidad de decodificacion completa; 17 GB como minimo. Por debajo de 116 GB el servidor arranca pero lee las tablas Engram de disco y decodifica mas lento; por debajo de 17 GB se niega a arrancar salvo con `HY4_RAM_CHECK=warn`.
- Disco: unos 610 GB (checkpoint de 440 GB mas unos 165 GB de caches generadas en el primer arranque).
- Despliegue: `tt serve raahemnabeel/hy4-flash` (Tenstorrent CLI) o `tt-model serve raahemnabeel/hy4-flash`; servidor compatible con OpenAI en el puerto 20000 (o el siguiente libre). Requiere Docker.
- Arranque: el primer arranque compila kernels para el dispositivo y construye las caches, tardando varios minutos; los arranques posteriores estan listos en unos 4 minutos.
- Latencia y throughput: no disponibles de forma numerica; se indica que greedy (temperature 0) es la configuracion mas rapida y que la decodificacion se ralentiza si las tablas Engram se leen de disco.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada. El unico punto de comparacion documentado es el propio checkpoint BF16 de tencent/Hy4-flash, frente al cual el paquete mantiene un 93,8% de acuerdo top-1 y un 100% de acuerdo top-5/top-100 en respuestas greedy con 8 usuarios concurrentes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| raahemnabeel/hy4-flash (este paquete) | 220B MoE (11,3B activos) + 63,5B Engram | 202.752 tokens | tencent-hy-license | Hugging Face, despliegue Tenstorrent p300x2 |
| tencent/Hy4-flash (modelo base) | 220B MoE (11,3B activos) + 63,5B Engram | 202.752 tokens | tencent-hy-license | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `tencent-hy-license` (license: other): es necesario revisar los terminos del enlace de licencia antes de cualquier uso comercial; no se garantiza permisividad comercial por defecto.
- El paquete esta atado a hardware Tenstorrent p300x2; no es desplegable en GPU convencionales ni en otros aceleradores segun la documentacion disponible.
- Requisitos de infraestructura elevados: unos 610 GB de disco, 116 GB de RAM de host para rendimiento completo y compilacion de kernels en el primer arranque.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion especifico; como modelo generativo de razonamiento, puede producir contenido incorrecto con apariencia de certeza.
- El modo thinking esta activado por defecto (`reasoning_effort: high`); si el presupuesto de `max_tokens` se agota dentro del razonamiento, el campo `content` queda vacio. Es necesario dimensionar `max_tokens` en consecuencia.
- Solo se aceptan los valores `high` y `no_think` para `reasoning_effort`; otros valores son rechazados.
- El contexto de 202.752 tokens es un pool compartido: las peticiones concurrentes se reparten la ventana y, cuando se agota, vLLM pausa y recalcula peticiones.
- La cuantizacion bfp4/FP8 introduce divergencia respecto a la referencia BF16 (86,5% de acuerdo top-1 en texto de retencion, KL 0,223), lo que puede afectar a tareas sensibles a la precision numerica.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- La reutilizacion de cache de prefijo solo se activa cuando el prompt comparte 2.048 tokens o mas con una peticion finalizada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/raahemnabeel/hy4-flash
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
