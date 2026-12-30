# YannickGaspar/Qwen3-TTS-12Hz-1.7B-Base-FLARE

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-FLARE es un export comunitario del checkpoint Qwen3-TTS-12Hz-1.7B-Base del equipo Qwen, adaptado por YannickGaspar para ejecutarse en una única GPU NVIDIA GB10 (DGX Spark, arquitectura Blackwell SM121) mediante el runtime HyperFlare de NVIDIA. Se trata de un modelo de texto a voz (text-to-speech) con clonación de voz: toma una grabación de referencia de exactamente 145.920 muestras de PCM16 mono a 24 kHz junto con su transcripción literal y sintetiza voz nueva a 24 kHz mono con 1.920 muestras por frame acústico. El modelo tiene 1,7B parámetros y una ventana de contexto de 8.192 posiciones compartidas entre transcripción, texto objetivo y tokens generados.

La relevancia de este export radica en que empaqueta el modelo en un núcleo cifrado y ejecutable (formato safetensors) con servidor HTTP propio que expone `POST /v1/audio/voices` y `POST /v1/audio/speech`, lo que permite desplegar TTS con clonación de voz en hardware de escritorio Blackwell sin infraestructura de GPU de centro de datos. La precisión es BF16 para el Talker y FP32 para el codificador y decodificador de audio, con 8 CUDA graphs y chunks de prefill de 256 tokens.

Advertencia importante del propio autor: es un *concept build*, no totalmente optimizado ni probado. El paquete no incluye ninguna voz de referencia, perfil de hablante ni grabación de ejemplo; el usuario debe aportar su propia grabación y transcripción. El autor indica que se han alcanzado paradas naturales en una petición de control en inglés y en una petición experimental en neerlandés, pero que los finales prematuros y las omisiones siguen siendo posibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook para TTS con tokenizador de audio Qwen3-TTS-Tokenizer-12Hz; hablante "Talker" en BF16 y codificador/decodificador de audio en FP32 |
| Parametros totales | 1,7B (según nombre del modelo y checkpoint base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 posiciones (compartidas entre transcripción, texto objetivo y tokens generados) |
| Tipos de cuantizacion | no disponible; el build usa BF16 (Talker) y FP32 (audio encoder/decoder) |
| Idiomas soportados | El modelo upstream Qwen3-TTS cubre 10 idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano, además de perfiles dialectales; para este export concreto el autor solo reporta pruebas en inglés y neerlandés experimental |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (núcleo firmado, `model.safetensors`, con verificación de pesos mediante `publisher.json`) |

## Arquitectura y entrenamiento

El modelo upstream Qwen3-TTS utiliza una arquitectura de modelo de lenguaje discreto multi-codebook que modela la voz de extremo a extremo, apoyada en el tokenizador propio Qwen3-TTS-Tokenizer-12Hz. Este tokenizador realiza compresión acústica eficiente y modelado semántico de alta dimensión de la señal de voz, preservando información paralingüística y características del entorno acústico, y permite reconstrucción de alta fidelidad mediante una arquitectura ligera no-DiT. El modelo soporta además control contextual de tono, velocidad de habla y expresión emocional a partir de instrucciones y semántica del texto.

En cuanto a este export de FLARE, YannickGaspar adaptó la receta (originalmente propuesta por nepenth en Local Inference Lab y el streaming TTS/API de voz de lukealonso en HyperFlare) para condicionamiento por transcripción y acústico, amplió el contexto a 8.192 posiciones y lo probó en GB10. El despliegue usa `gb10-tp1` (tensor-parallel 1), una petición activa simultánea, 8 CUDA graphs, chunks de prefill de 256 tokens y sin snapshots de prefijo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz mono, con 1.920 muestras por frame acústico.
- Clonación de voz a partir de una grabación de referencia de 6,08 segundos (exactamente 145.920 muestras de 24 kHz mono PCM16 en WAV) y su transcripción exacta.
- Control adaptativo de tono, velocidad de habla y expresión emocional a partir de instrucciones y semántica del texto (capacidad del modelo upstream).
- Robustez mejorada frente a texto de entrada ruidoso (capacidad del modelo upstream).
- Cobertura multilingüe del modelo upstream: 10 idiomas principales más perfiles dialectales.
- API HTTP nativa: `POST /v1/audio/voices` para registrar voces y `POST /v1/audio/speech` para sintetizar.
- Autenticación mediante fichero de clave API (`--api-key-file`) y verificación de pesos firmados (`--verify-weights`).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Clonación de voz para locuciones personalizadas: el modelo acepta una grabación de referencia de 6,08 segundos con su transcripción exacta y genera audio nuevo con esa voz, lo que permite crear locuciones consistentes para un mismo hablante sin regrabar cada texto.
- Accesibilidad y lectura en voz alta: integrado detrás de la API `POST /v1/audio/speech`, puede convertir documentos o artículos en audio a 24 kHz mono para usuarios con discapacidad visual o para consumo en movilidad.
- Prototipado de asistentes de voz en DGX Spark: al ejecutarse en una única GB10 con `--max-concurrency 1` y límite de memoria de 8 GB, sirve para validar flujos de conversación por voz en un equipo de escritorio Blackwell antes de escalar a producción.
- Doblaje y localización de contenido multilingüe: aprovechando la cobertura de 10 idiomas del modelo upstream (incluido el español), se puede sintetizar el mismo guion en varios idiomas manteniendo un perfil de voz coherente.
- Generación de audio para videojuegos y multimedia: la salida a 24 kHz mono con frames de 1.920 muestras encaja en pipelines que necesitan clips de voz cortos generados bajo demanda con control de tono y velocidad.
- Investigación en TTS y evaluación de runtimes: el paquete incluye guía GB10, perfil de verificación público y núcleo firmado, lo que lo hace útil para reproducir y auditar el despliegue de HyperFlare sobre SM121 con CUDA graphs y chunks de prefill de 256 tokens.
- Servicio de voz interno con control de acceso: el servidor exige clave API y puede escuchar solo en `127.0.0.1` con `--no-advertise`, adecuado para entornos privados donde no se quiere exponer el endpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta observaciones cualitativas: una petición de control en inglés y una petición experimental en neerlandés alcanzaron una parada natural, con posibles finales prematuros y omisiones. La guía GB10 incluye observaciones de tiempos, pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- GPU objetivo del build: una única NVIDIA GB10 (DGX Spark, arquitectura Blackwell SM121), con `--gpus 0 --tensor-parallel 1`.
- Límite de memoria configurado en el ejemplo del autor: `--memory-limit 8g`.
- Tamaño del repositorio: 4,6 GB, lo que da una idea del espacio en disco necesario para el núcleo descargado.
- Concurrencia: `--max-concurrency 1`, es decir, una petición activa simultánea.
- Caché: `--prefix-cache-memory 0`, `--prefix-cache-disk-limit 0`, `--kv-cache-limit concurrency`, `--kv-cache-extend off`.
- Opciones de despliegue: runtime NVIDIA HyperFlare sobre Linux ARM64 (rama `gb10` del repositorio contiene el núcleo firmado) y CLI de Hugging Face para la descarga. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en cifras; la guía GB10 menciona observaciones de tiempos sin detallarlas aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YannickGaspar/Qwen3-TTS-12Hz-1.7B-Base-FLARE | 1,7B | 8.192 posiciones | Apache 2.0 | Hugging Face (repo comunitario, 0 descargas) | Export FLARE para GB10 con servidor HTTP propio; concept build no totalmente probado |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7B | no disponible en esta ficha | Apache 2.0 (según el export) | Hugging Face (checkpoint upstream) | Modelo base original del equipo Qwen; el export FLARE deriva de él |
| Otros checkpoints de la familia Qwen3-TTS | no disponible | no disponible | no disponible | Hugging Face | La model card upstream menciona varios checkpoints y runtimes, pero solo se incluye el Base en este export |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un *concept build*: el autor advierte explícitamente de que no está totalmente optimizado ni probado.
- El paquete no incluye voz de referencia, perfil de hablante ni grabaciones de ejemplo; el usuario debe aportar una grabación de exactamente 145.920 muestras de 24 kHz mono PCM16 y su transcripción exacta.
- Riesgo de finales prematuros y omisiones en el audio generado; el autor recomienda verificar el resultado hablado contra el texto de entrada.
- Solo se han reportado pruebas cualitativas en inglés y neerlandés experimental; el español figura en la cobertura del modelo upstream, pero no hay evidencia de prueba en este export.
- El paquete contiene código GPU ejecutable: el autor recomienda revisar la guía de firma y comprobar el perfil del publicador (`publisher.json`) antes de aceptar el espacio de nombres `YannickGaspar`. Huella SHA-256 de la clave pública: `0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`.
- Restricción de concurrencia a una sola petición activa y contexto compartido de 8.192 posiciones entre transcripción, texto objetivo y tokens generados, lo que limita textos largos.
- Licencia Apache 2.0 permite uso comercial, pero la clonación de voz exige permiso del hablante de la grabación de referencia, según indica el propio autor.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación en el sentido de discrepancias entre texto y audio: no disponible como métrica, pero el autor señala omisiones y finales prematuros como fallos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/YannickGaspar/Qwen3-TTS-12Hz-1.7B-Base-FLARE
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base/tree/fd4b254389122332181a7c3db7f27e918eec64e3
- Guía GB10: https://huggingface.co/YannickGaspar/Qwen3-TTS-12Hz-1.7B-Base-FLARE/blob/main/GB10.md
- Rama `gb10` (núcleo firmado): https://huggingface.co/YannickGaspar/Qwen3-TTS-12Hz-1.7B-Base-FLARE/tree/gb10
- Perfil del publicador: https://huggingface.co/YannickGaspar/Qwen3-TTS-12Hz-1.7B-Base-FLARE/blob/main/publisher.json
- Licencia: https://huggingface.co/YannickGaspar/Qwen3-TTS-12Hz-1.7B-Base-FLARE/blob/main/LICENSE
- Avisos legales: https://huggingface.co/YannickGaspar/Qwen3-TTS-12Hz-1.7B-Base-FLARE/blob/main/NOTICE
- Model card upstream original: https://huggingface.co/YannickGaspar/Qwen3-TTS-12Hz-1.7B-Base-FLARE/blob/main/upstream/README.md
- NVIDIA HyperFlare: https://github.com/NVIDIA/hyperflare-inference/tree/c07d799053a16500a90d4061ebb54ed0287a5a3d
- Guía de firma de HyperFlare: https://github.com/NVIDIA/hyperflare-inference/blob/c07d799053a16500a90d4061ebb54ed0287a5a3d/docs/signing.md
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Receta 1.7B propuesta por nepenth: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/503
- Streaming TTS y API de voz de HyperFlare: https://github.com/NVIDIA/hyperflare-inference/pull/1140
- Paper asociado (arXiv:2601.15621): https://arxiv.org/abs/2601.15621
