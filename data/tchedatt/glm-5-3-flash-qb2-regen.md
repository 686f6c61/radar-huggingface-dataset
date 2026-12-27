# tchedaTT/glm-5.3-flash-qb2-regen

## Resumen
`tchedaTT/glm-5.3-flash-qb2-regen` es un paquete de despliegue autocontenido para ejecutar GLM-5.3-Flash (modelo base de zai-org) sobre un único Tenstorrent QuietBox 2, un sistema con cuatro chips Blackhole p300c. El repositorio incluye servidor, firmware y código fuente (C++ y C), con API compatible con OpenAI para chat y completions, razonamiento, tool calls e entrada de imagen.

El modelo es un MoE cuyos expertos enrutados no caben íntegramente en la memoria de los cuatro chips: aproximadamente dos tercios se mantienen en los chips y el resto reside en RAM del host, ejecutándose en CPU cuando el router los selecciona. Un caché por sesión sigue el enrutado de la conversación, y el prefill reparte trabajo entre chips y host.

Es relevante porque demuestra inferencia de un modelo de contexto largo (hasta 1.048.576 tokens) con decodificación especulativa DFlash2 en aceleradores no-GPU, sin pila Python ni tt-metal en el host. El paquete pesa unos 183 GB en disco y el servidor reserva ~170 GB de RAM.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión; detalles por capa no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | BFP4 (expertos enrutados), BFP8 (atención, experto compartido, capas densas, LM head y torre de visión), BF16 (router); borrador DFlash2 en BFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TTQ (`glm53-flash-qb2-im.ttq`), TTV (`glm53-flash-qb2-vision.ttv`), GGUF para vocabulario (`GLM-5.3-Flash-vocab.gguf`) y safetensors para el borrador DFlash2 |

## Arquitectura y entrenamiento
El paquete no documenta los datos de entrenamiento del modelo base. La arquitectura es de mezcla de expertos con router en BF16 y expertos enrutados cuantizados a BFP4 mediante redondeo ponderado por imatrix; la atención, el experto compartido, las capas densas y el LM head están en BFP8. La torre de visión y el merger van en BFP8 y se codifican en los chips.

El despliegue emplea decodificación especulativa con el borrador DFlash2 (`incoai/GLM-5.3-Flash-DFlash2`), activada por defecto, con ganancia declarada del +17% en chat y código, sin pérdida para generación greedy ni con muestreo, y con anchura de verificación elegida en tiempo de ejecución. También aplica caché de prefijo entre turnos de conversación, cachés que crecen con la conversación y muestreo sobre los 64 candidatos superiores del dispositivo con sumas exactas de vocabulario.

## Capacidades
- Generación de texto y completions con stream.
- Razonamiento configurable mediante `reasoning_effort`, separado en `reasoning_content`.
- Tool calling y function calling parseado en `tool_calls`.
- Entrada de imágenes en mensajes de chat (PNG en base64, PPM o JPEG) codificadas por la torre de visión en chips.
- Caché de prefijo entre turnos de conversación.
- Contexto hasta 1.048.576 tokens, con cachés que crecen de forma incremental.
- Decodificación especulativa DFlash2 (desactivable con `--no-spec`).
- Muestreo con temperature, top_p, top_k, min_p, penalizaciones, semilla y logprobs de hasta 20.
- Endpoints `POST /v1/chat/completions`, `POST /v1/completions`, `GET /v1/models` y `GET /health`, con uso incluyendo `prompt_tokens_details.cached_tokens`.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 1.048.576 tokens y caché de prefijo, de modo que cada turno reanuda desde un checkpoint en lugar de recalcular el historial.
- Asistentes con razonamiento explícito: uso de `reasoning_effort` y separación en `reasoning_content` para flujos que muestran razonamiento antes de la respuesta.
- Asistentes con herramientas y agentes: function calling parseado en `tool_calls`, integrable en clientes que consumen la API compatible con OpenAI.
- Conciencia de imágenes en chat: clasificación y descripción de documentos escaneados o capturas JPEG/PNG mediante la torre de visión.
- Procesamiento de documentos largos: resumen o extracción sobre entradas de cientos de miles de tokens aprovechando el contexto de 1.048.576 tokens.
- Generación y refactorización de código asistida: el paquete declara +17% de rendimiento con DFlash2 en chat y código, con y sin muestreo.
- Evaluación de modelos en silicio no-GPU: banco de pruebas para investigadores que comparan decodificación especulativa y reparto chips/host.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El paquete solo declara una ganancia del +17% en chat y código al activar DFlash2 sobre el modelo base.

## Requisitos de hardware
- Acelerador: un Tenstorrent QuietBox 2 con cuatro chips Blackhole p300c; driver KMD 2.11.0 o superior (probado con 2.12.0 y firmware 19.15.0.0).
- Host: Linux x86_64, 256 GB de RAM o más (el servidor ocupa ~170 GB), CPU con AVX-512 para velocidad completa.
- Disco: ~183 GB para los pesos.
- VRAM estimada: no aplica como GPU; ~170 GB residentes en RAM del host, con dos tercios aproximados de los expertos enrutados residentes en memoria de chips.
- GPUs recomendadas: ninguna; el despliegue es específico de Tenstorrent QuietBox 2.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` / `tt-model stop` (tt-model-manager), o directamente `./run.sh --port 20000` con `runtime/ld-linux-x86-64.so.2 bin/qb2-serve`. No requiere Docker, Python en ejecución ni tt-metal. vLLM, llama.cpp, Ollama y TGI no están soportados.
- Tiempo de arranque: ~75 s hasta `serve: accepting requests`.
- Latencia y throughput: no disponibles (solo la ganancia del +17% con DFlash2).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash (zai-org) | no disponible (MoE) | no disponible | no disponible | Hugging Face (FP8, revisión eb9eb208) |
| tchedaTT/glm-5.3-flash-qb2-regen | no disponible | 1.048.576 tokens | Apache 2.0 | Hugging Face (paquete TTQ para QuietBox 2) |
| incoai/GLM-5.3-Flash-DFlash2 | borrador de decodificación especulativa | no disponible | no disponible | Hugging Face (revisión 6cc6c481) |

Alternativas generales de despliegue en GPU no disponibles en la información proporcionada.

## Limitaciones y advertencias
- Dependencia hardware estricta: solo QuietBox 2 con cuatro Blackhole p300c; no es portable a GPU ni a CPU convencional.
- El servidor bloquea memoria del host: requiere `ulimit -l unlimited`.
- Escucha únicamente en 127.0.0.1; el acceso desde otras máquinas exige túnel SSH.
- El borrador DFlash2 es opcional y se puede desactivar con `--no-spec`; sin él se pierde la ganancia declarada del +17%.
- El repositorio no incluye los pesos (tamaño 0.0 GB): hay que descargarlos aparte (~183 GB) desde `tchedaTT/GLM-5.3-Flash-QB2-ttq`.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del comportamiento del modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 del paquete; la licencia y restricciones del modelo base GLM-5.3-Flash y del borrador no están indicadas.

## Enlaces
- Repositorio: https://huggingface.co/tchedaTT/glm-5.3-flash-qb2-regen
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Pesos: https://huggingface.co/tchedaTT/GLM-5.3-Flash-QB2-ttq
- Borrador DFlash2: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- SFPI: https://github.com/tenstorrent/sfpi
