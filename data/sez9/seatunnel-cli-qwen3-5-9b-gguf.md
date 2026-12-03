# SEZ9/SeaTunnel-CLI-Qwen3.5-9B-GGUF

## Resumen

SeaTunnel-CLI-Qwen3.5-9B-GGUF es la versión cuantizada en 4 bits del modelo SEZ9/SeaTunnel-CLI-Qwen3.5-9B, un ajuste fino de Qwen3.5-9B orientado a generar comandos y configuraciones para la CLI de inteligencia artificial de Apache SeaTunnel, una plataforma de integración de datos y ETL distribuida. El modelo lo publica el usuario SEZ9 y está pensado para ejecutarse localmente mediante llama.cpp, exponiendo una API compatible con OpenAI que la propia CLI consume como proveedor.

El modelo resuelve un problema muy concreto: traducir instrucciones en lenguaje natural a invocaciones correctas de la CLI de SeaTunnel (definición de jobs, conectores, transformaciones y parámetros de sincronización) sin depender de un servicio en la nube. Con 8.953.803.264 parámetros (aproximadamente 9B) y una ventana de contexto operativa de 32.768 tokens según el ejemplo de despliegue, está diseñado para bucles multiagente donde el modelo recibe el estado del entorno y devuelve el siguiente comando.

La relevancia de esta ficha radica en que se trata de un artefacto GGUF de 5,68 GB (Q4_K_M) que cabe en GPUs de 8 GB de VRAM, lo que lo hace desplegable en hardware de consumo. No obstante, las propias notas del autor indican que el rendimiento en CPU pura (4,2 tokens/s en un servidor de 32 GB) resulta insuficiente para el bucle multiagente de la CLI, por lo que su uso práctico exige aceleración por GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B; detalles internos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con llama-server; el maximo nativo del modelo base no se especifica) |
| Tipos de cuantizacion | Q4_K_M (4 bits, 5,68 GB); no se listan otras variantes en el repo |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `qwen35-9b-seatunnel-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tune) de Qwen3.5-9B, un transformer decoder-only de aproximadamente 9B parámetros. La model card no detalla la composición del dataset de ajuste fino, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO; únicamente indica que el modelo fue entrenado sin trazas de razonamiento (reasoning traces), motivo por el cual se recomienda desactivar el modo thinking en el despliegue mediante el parámetro `enable_thinking: false`.

La conversión a GGUF se realizó con llama.cpp en el commit `44d50873`, y el artefacto resultante emplea la cuantización Q4_K_M. El repositorio incluye un único archivo de pesos con hash SHA-256 `3b2b39d10bd87c6b594b5b5fb6c1161dd82bf3514763e09b22e545eb01e64744`, lo que permite verificar la integridad de la descarga. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional orientada a instrucciones, con pipeline `text-generation` y marcado como `conversational`.
- Generación de comandos y configuraciones para la CLI de Apache SeaTunnel (jobs ETL, conectores, transformaciones).
- Soporte de plantilla de chat Jinja (`--jinja` en llama-server), necesaria para el formato de conversación del modelo.
- Compatibilidad con endpoints de API estilo OpenAI (`/v1`), lo que permite integrarlo como proveedor en la CLI de SeaTunnel.
- Capacidad de operar en bucles multiagente (la CLI lo emplea en un "multi-agent loop" según las notas del autor).
- Multilingüe limitado a inglés y chino.
- Sin modo de razonamiento: el modelo fue entrenado sin trazas de pensamiento y se recomienda desactivar las etiquetas think.

## Casos de uso

- Generación de jobs de SeaTunnel desde lenguaje natural: el usuario describe un pipeline de ingesta (por ejemplo, de MySQL a Iceberg) y el modelo produce la configuración y el comando CLI correspondientes, apoyándose en su ajuste específico sobre la sintaxis de SeaTunnel.
- Asistente local para equipos de datos con requisitos de privacidad: al ejecutarse con llama.cpp en una GPU de 8 GB, las definiciones de conectores y credenciales de infraestructura no salen de la red corporativa.
- Automatización de tareas ETL en CI/CD: la CLI puede invocar al modelo como proveedor OpenAI-compatible en `http://127.0.0.1:8000/v1` para generar o validar configuraciones antes de desplegarlas.
- Soporte a operadores noveles de SeaTunnel: el modelo traduce instrucciones ambiguas en comandos válidos, reduciendo la curva de aprendizaje de la CLI.
- Prototipado rápido de integraciones de datos en estaciones de trabajo con GPU de consumo (por ejemplo, RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB), usando el GGUF Q4_K_M.
- Evaluación de modelos especializados en dominios técnicos: sirve como caso de estudio de fine-tuning vertical sobre una base Qwen3.5-9B para una herramienta concreta.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Benchmark completo de 100 tareas | 78,0 | Medido sobre el modelo BF16 con la CLI mejorada; ejecución completa en 4 bits pendiente |
| Smoke test (3 tareas) bajo límite simulado de 8 GB | 2 de 3 superadas | Sobre el GGUF Q4_K_M |
| VRAM pico | 6,39 GB | Medido en NVIDIA T4 |
| Throughput en CPU | ~4,2 tokens/s | Servidor CPU-only de 32 GB; el autor lo considera demasiado lento para el bucle multiagente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,39 GB pico medidos en NVIDIA T4 con Q4_K_M; el autor indica que cabe en GPUs de 8 GB.
- GPU recomendadas: NVIDIA T4 (validada), así como cualquier GPU consumer con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Cabe en GPU de consumo: sí, con al menos 8 GB de VRAM.
- Despliegue: llama.cpp mediante `llama-server` con `--jinja -c 32768 --chat-template-kwargs '{"enable_thinking": false}'`; también es compatible con cualquier runtime que consuma GGUF (por ejemplo, Ollama o llama-cpp-python), aunque no se documentan en la model card.
- Latencia y throughput: ~4,2 tokens/s en CPU-only (32 GB), insuficiente para el bucle multiagente; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SeaTunnel-CLI-Qwen3.5-9B-GGUF (este) | ~8,95B | 32.768 (config. de despliegue) | Apache 2.0 | GGUF Q4_K_M | Fine-tune vertical para SeaTunnel CLI |
| Qwen3.5-9B (base) | ~9B | no disponible en la informacion proporcionada | Apache 2.0 | safetensors (BF16) | Modelo generalista del que deriva; sin ajuste para SeaTunnel |
| SeaTunnel-CLI-Qwen3.5-9B (BF16) | ~8,95B | no disponible | Apache 2.0 | safetensors | Versión sin cuantizar; sobre ella se midió el benchmark de 78,0 |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en CPU pura (~4,2 tokens/s) es demasiado bajo para el bucle multiagente de la CLI; se requiere GPU para uso práctico.
- El benchmark completo de 100 tareas (78,0) se midió sobre el modelo BF16; la ejecución completa en 4 bits está pendiente, por lo que el rendimiento real del GGUF no está validado a escala.
- En el smoke test de 3 tareas bajo un límite simulado de 8 GB, solo 2 de 3 se superaron.
- El modelo fue entrenado sin trazas de razonamiento; activar el modo thinking puede degradar la calidad de las respuestas.
- Idiomas limitados a inglés y chino; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinación en nombres de conectores, parámetros o sintaxis de la CLI; conviene validar los comandos generados antes de ejecutarlos en producción.
- Es un fine-tune altamente especializado: su utilidad fuera del dominio de SeaTunnel es limitada.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no documenta sesgos conocidos ni evaluaciones de seguridad.
- El repositorio tiene un volumen de descargas bajo (100) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/SEZ9/SeaTunnel-CLI-Qwen3.5-9B-GGUF
- Modelo base (fine-tune BF16): https://huggingface.co/SEZ9/SeaTunnel-CLI-Qwen3.5-9B
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- Apache SeaTunnel: https://seatunnel.apache.org/
