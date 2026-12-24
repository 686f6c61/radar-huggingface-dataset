# Xylolabs/LFM3-1.7B-tt-model

## Resumen

LFM3-1.7B-tt-model es un empaquetado de despliegue de LiquidAI/LFM3-1.7B para aceleradores Tenstorrent Blackhole, publicado por Xylolabs. No es un modelo nuevo: es un bundle de manifest, scripts y pesos cuantizados en bfp8 que permite ejecutar el modelo base de 1.700 millones de parámetros sobre una sola chip Blackhole P150 mediante los proyectos tensix-runner y tensix-kernels de Xylolabs, con ttnn 0.83.0.

El paquete resuelve un problema de infraestructura: ejecutar inferencia de texto con API compatible con OpenAI sobre hardware Tenstorrent sin tener que compilar kernels ni preparar pesos manualmente. Incluye comandos de gestión (pull, serve, check, stop) a través de tt-model-manager, y provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

Es relevante porque muestra el estado actual del ecosistema Tenstorrent: soporte de un modelo de 1,7B en bfp8 con 2,10 GB de pesos, 63,8 ms de TTFT en prompt de 512 tokens y 86,84 tokens/s de generación en una sola chip, pero con limitaciones severas de producción como `max_num_seqs = 1` y `max_model_len = 4224`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; bundle de despliegue para Tenstorrent Blackhole) |
| Parametros totales | 1,7 mil millones (según nombre y modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len` en el servidor OpenAI del bundle) |
| Tipos de cuantizacion | bfp8 (`bfp8/`, 2,10 GB) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 para los pesos; Apache-2.0 para los scripts y manifest del bundle |
| Formato de pesos | formato propio de Xylolabs/Tenstorrent (no safetensors ni GGUF; pesos en `bfp8/`) |

## Arquitectura y entrenamiento

La ficha corresponde a un bundle de ejecución, no a un modelo entrenado desde cero. El modelo subyacente es LiquidAI/LFM3-1.7B, un transformer de 1,7.000 millones de parámetros de LiquidAI, del que este paquete consume los pesos y los convierte a bfp8 (bloque de punto flotante de 8 bits) para su ejecución en Tensix. El bundle fija commits concretos de tensix-runner y tensix-kernels en `install.sh` y depende de `ttnn==0.83.0`.

Los pesos se cargan desde Xylolabs/LFM3-1.7B-Tenstorrent-Tensix (revisión `05e5465b96cf`, carpeta `bfp8/`, 2,10 GB). No hay información en la model card sobre volumen de tokens de entrenamiento, composición del dataset, ni etapas de RLHF/DPO o alineación; toda esa información correspondería al modelo base de LiquidAI, no documentada aquí.

La innovación técnica del bundle es de infraestructura: kernels TT-NN compilados por longitud de prompt en `.tt-cache` en el primer arranque, servidor HTTP compatible con OpenAI sobre una sola chip Blackhole P150, y la variante d4096 con 82,63 tokens/s frente a 86,84 tokens/s del perfil base. También se menciona una métrica de divergencia KL y precisión de respuesta en el repositorio de pesos, pero no se dan cifras.

## Capacidades

- Generación de texto autoregresiva con API compatible con OpenAI.
- Tool calling: el bundle incluye un comando de verificación específico (`tt-model check --tools`).
- Inferencia sobre una sola chip Tenstorrent Blackhole P150.
- Gestión mediante tt-model-manager (pull, serve, check, stop).
- Carga de pesos desde caché local o desde Hugging Face con `--with-weights`.
- No hay evidencia en la información disponible de capacidades de visión, audio, modo pensamiento extendido, agentes multi-paso ni multitarea especializada.

## Casos de uso

- Prototipado de aplicaciones LLM sobre hardware Tenstorrent: un equipo con una Blackhole P150 puede levantar un endpoint compatible con OpenAI y probar integraciones existentes sin portar código específico de TT.
- Evaluación de cuantización bfp8 en producción: el bundle permite medir divergencia de respuestas frente al modelo base de LiquidAI para decidir si la pérdida de precisión es aceptable en tareas concretas.
- Inferencia local de baja latencia en un solo usuario: con 63,8 ms de TTFT para 512 tokens de prompt y 86,84 tokens/s de generación, encaja en escenarios interactivos individuales donde la concurrencia no es requisito.
- Asistentes de soporte single-tenant: un endpoint dedicado a una única conversación simultánea, con tool calling para consultar APIs o bases de conocimiento, dentro del límite de 4224 tokens de contexto.
- Laboratorios y entornos educativos de hardware alternativo: demostración reproducible de despliegue de un LLM de 1,7B con scripts de instalación y kernels fijados por commit, útil para clases y talleres.
- Generación de borradores y clasificación de texto con autenticación simple: el servidor HTTP acepta peticiones estándar compatibles con clientes OpenAI, por lo que se integra en flujos internos ligeros.
- Validación de regresión de kernels TT-NN: al compilar kernels por longitud de prompt y cachear en `.tt-cache`, sirve como banco de pruebas para probar nuevas versiones de ttnn (0.83.0 y posteriores) con una carga realista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo publica métricas de rendimiento hardware.

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 63,8 | 8.027,8 | 86,84 | 56,2 | 0,622 | 1 chip, bfp8 (d4096: 82,63) |

Medido en QuietBox 2 (4 Blackhole p300c, 180 W TDP, ttnn 0.83.0). El paquete señala que las cifras de divergencia KL y precisión de respuesta están en Xylolabs/LFM3-1.7B-Tenstorrent-Tensix.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole P150 (1 chip) obligatorio; no hay ruta de ejecución en GPU NVIDIA/AMD documentada.
- Memoria: pesos bfp8 de 2,10 GB; potencia medida de 56,2 W en el perfil p150.
- Plataforma host: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, SFPI 7.96.0.
- Software: ttnn 0.83.0, tensix-runner y tensix-kernels con commits fijados en `install.sh`.
- Servidor HTTP compatible con OpenAI en el puerto configurable (`--port`).
- No cabe en GPU de consumo: no es un modelo GGUF ni safetensors de PyTorch estándar; los pesos son propietarios del stack Tenstorrent.
- Latencia/rendimiento: TTFT 63,8 ms y 86,84 tokens/s en decode con 1 usuario, ISL 512 y OSL 128.
- Concurrencia: `max_num_seqs = 1`; solo una petición simultánea.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, con coste de arranque no cuantificado en la card.

## Comparativa con modelos similares

No hay alternativas directas comparables en la información disponible: este bundle es específico de Tenstorrent Blackhole. La referencia natural es el propio modelo base LiquidAI/LFM3-1.7B ejecutado en GPU o CPU.

| Modelo | Parametros | Contexto | Hardware | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-1.7B-tt-model | 1,7B | 4224 tokens | 1x Blackhole P150 | lfm1.0 (pesos) / Apache-2.0 (bundle) | Publicado 2026-12-20, 0 descargas |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | GPU/CPU (stack estándar) | lfm1.0 | Modelo base de referencia |
| Xylolabs/LFM3-1.7B-Tenstorrent-Tensix | 1,7B | no disponible | Blackhole | no disponible | Repositorio de pesos bfp8 |

## Limitaciones y advertencias

- Servidor OpenAI single-request: `max_num_seqs = 1` impide servir a más de un usuario simultáneamente; no es apto para cargas concurrentes sin réplicas.
- Contexto reducido: `max_model_len = 4224` tokens frente a ventanas de 32K o más en modelos comparables.
- Coste de arranque: el primer lanzamiento compila kernels TT-NN por longitud de prompt en `.tt-cache`; longitudes nuevas provocan recompilación.
- Licencia de pesos lfm1.0: es "other", no una licencia permisiva estándar; es necesario revisar los términos antes de uso comercial (el bundle de scripts sí es Apache-2.0).
- Restricción de plataforma: requiere Blackhole P150, TT-KMD >= 2.11 y ttnn 0.83.0; no es portable a otro hardware ni a versiones no fijadas de las piezas.
- Riesgo de alucinación y sesgos inherentes al modelo base LFM3-1.7B: no documentados en esta ficha; habría que consultar la card de LiquidAI.
- Idiomas soportados no disponibles en la información del bundle.
- Proyecto comunitario sin afiliación, patrocinio ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Estado de adopción: 0 descargas y 0 likes en Hugging Face en la fecha de actualización (2026-12-22); proyecto muy reciente.

## Enlaces

- https://huggingface.co/Xylolabs/LFM3-1.7B-tt-model
- https://huggingface.co/LiquidAI/LFM3-1.7B
- https://huggingface.co/Xylolabs/LFM3-1.7B-Tenstorrent-Tensix
- https://github.com/XylolabsInc/tensix-runner
- https://github.com/XylolabsInc/tensix-kernels
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://github.com/tenstorrent/tt-model-manager
