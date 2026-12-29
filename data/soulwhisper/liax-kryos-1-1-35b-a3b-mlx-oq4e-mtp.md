# soulwhisper/Liax-Kryos-1.1-35B-A3B-MLX-oQ4e-MTP

## Resumen
Liax-Kryos 1.1 35B-A3B MLX oQ4e MTP es una conversión no oficial, realizada por soulwhisper, del modelo ReXyleria/Liax-Kryos-1.1-35B-A3B (a su vez derivado de Qwen4-35B-A3B) al formato MLX con cuantización mixta oQ4e de 4 bits y grupo 64. Está orientado a diálogo de personaje y escritura creativa, principalmente en chino con soporte parcial de inglés, y conserva la cabeza nativa de predicción multitoken (MTP) así como el torre de visión del modelo original.

El modelo resuelve el problema de ejecutar un MoE de ~35B parámetros con ~3B activos en Apple Silicon con memoria unificada limitada, mediante pesos MLX cuantizados a 4 bits con sobrescrituras por módulo a 6 y 8 bits. Es relevante ahora porque permite inferencia local razonable en chips Apple (oMLX 0.8.5) sin depender de GGUF ni de GPUs NVIDIA, manteniendo MTP nativo para decodificación especulativa.

La conversión consta de siete shards safetensors MLX (35,22 GB / 32,80 GiB), 3.260 tensores (76 de MTP, 333 de visión) y una auditoría de calibración en estado `REVIEW` (15 de 31.488 entradas de expertos sin observaciones). No se han publicado benchmarks de esta conversión; el autor indica que solo se han realizado pruebas funcionales de humo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza nativa MTP y torre de visión, en formato MLX |
| Parametros totales | 35B (según nombre del modelo; recuento oficial no verificado en la información disponible) |
| Parametros activos | ~3B (según nombre A3B; no verificado oficialmente) |
| Longitud de contexto | no disponible (probado con prefijo de 8.192 tokens en pruebas de humo) |
| Tipos de cuantizacion | oQ4e: 4 bits afín, group size 64 por defecto, con sobrescrituras por módulo a 6 y 8 bits y otros tamaños de grupo |
| Idiomas soportados | Chino (zh) principal, inglés (en) secundario |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (7 shards), más tokenizer y processor con código Python propio |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) con aproximadamente 35B parámetros totales y ~3B activos. ReXyleria lo especializó y ajustó para delimitación de personajes y escritura creativa, con reducción de comportamiento de rechazo (abliterated) y sin entrenamiento de seguridad para menores. Esta conversión no añade fine-tuning adicional: soulwhisper solo cuantiza y re-sharda los pesos, actualiza `config.json` para MLX y regenera el índice de pesos, dejando intactos tokenizer y processor.

La cuantización oQ4e se aplica con 4 bits afín y grupo 64 por defecto, con sobrescrituras per-module a 6 y 8 bits, calibrada con el dataset `oqe_code_multilingual` (128 muestras × 512 tokens). Se han preservado 76 tensores de la cabeza MTP (permitiendo decodificación especulativa de forma nativa, sin modelo draft externo) y 333 tensores de la torre de visión. El modelo usa código Python propio para tokenizer y processor, lo que requiere `trust_remote_code` previa revisión.

## Capacidades
- Generación de texto en chino e inglés, con foco en diálogo de personaje multi-turno y escritura creativa de formato largo.
- Reducción de rechazo deliberada (modelo abliterated), pensada para narraciones sin evasivas.
- Predicción multitoken (MTP) nativa para acelerar la decodificación especulativa en MLX.
- Pesos de torre de visión incluidos en el checkpoint, aunque el autor indica que la entrada de imagen no está verificada.
- Compatibilidad con el ajuste de razonamiento vía `chat_template_kwargs` (nivel `reasoning_effort`) y con etiquetas think en el formato de chat upstream.
- Soporte de chat templating Qwen4 propio; sin datos sobre tool calling o function calling en la información disponible.
- No hay evidencia en la información disponible de capacidades de audio, generación de código avanzado o matemáticas.

## Casos de uso
- Diálogo de personaje en local en Apple Silicon: el modelo está pensado para mantener conversaciones multi-turno con un system prompt que define carácter y límites; encaja con usuarios que ejecutan oMLX en Mac y no quieren depender de la nube.
- Escritura creativa en chino: autoría de relatos, diálogos novelados y guiones donde la reducción de rechazo permite abordar temáticas adultas sin evasivas.
- Pruebas de interfaz conversacional local: el modelo se ha validado con dos peticiones concurrentes y reutilización de prefijo de 8.192 tokens, útil para prototipar asistentes personales o apps de chat.
- Investigación sobre cuantización mixta oQ4e: al exponer `config.json` con sobrescrituras 4/6/8 bits, sirve como referencia metodológica para comparar calidad frente al BF16 original.
- Traducción asistida chino-inglés en contextos narrativos: gracias al bilingüe zh/en, se puede usar como apoyo en redacción bilingüe y adaptación de guiones.
- Experimentos con MTP nativo: es un caso de uso técnico para medir aceleración de decodificación especulativa con cabeza MTP incluida en el propio checkpoint, sin draft externo.
- Prototipado de asistentes con entrada de imagen: aunque no verificado, el checkpoint incluye la torre de visión, permitiendo experimentos en plataformas MLX que ya soporten multimodalidad Qwen4.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Peso del repo: 35,22 GB (32,80 GiB) en siete shards safetensors MLX; esta cifra no equivale al pico de memoria, que debe sumar KV cache, sistema operativo y cargas adicionales.
- Recomendado para Apple Silicon con memoria unificada amplia (macOS Apple Silicon; chips y capacidades exactas no disponibles en la información proporcionada).
- Ejecutable con oMLX 0.8.5 o superior mediante MLX 0.32.5; el stack de referencia es oMLX sobre Apple Silicon.
- Opciones de despliegue: oMLX (probado), API compatible `/v1/chat/completions`; PLE SSD offload disponible para reducir residencia en memoria unificada.
- Activación de MTP nativo recomendada; usar modelo draft externo está explícitamente desaconsejado.
- No está pensado para GGUF, llama.cpp ni GPUs NVIDIA según la información disponible; latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato / Plataforma |
|---|---|---|---|---|---|
| Liax-Kryos 1.1 35B-A3B MLX oQ4e MTP (esta conversión) | ~35B totales / ~3B activos (no verificado) | no disponible | sin benchmarks; solo pruebas de humo | Apache 2.0 | MLX safetensors (oQ4e) |
| ReXyleria/Liax-Kryos-1.1-35B-A3B (upstream BF16) | ~35B / ~3B (no verificado) | no disponible | referencia cualitativa del autor | Apache 2.0 | BF16 Transformers |
| Qwen/Qwen4-35B-A3B | ~35B / ~3B (según nombre) | no disponible | no disponible | no disponible | Transformers |

## Limitaciones y advertencias
- Calibración auditada como `REVIEW`: 15 de 31.488 entradas de expertos no fueron observadas en las 128 muestras × 512 tokens; esto es una cobertura de calibración, no un indicador de precisión, pero no se ha medido su impacto.
- No existen benchmarks de esta conversión ni comparación cuantitativa con el BF16 original; no se pueden atribuir puntuaciones del upstream a estos pesos.
- La torre de visión está presente, pero la entrada de imagen no está verificada por el autor.
- Modelo abliterated sin entrenamiento de seguridad para menores: no debe usarse con menores ni para contenido sexual con menores.
- Riesgo de alucinación inherente a modelos conversacionales: el personaje puede afirmar ser humano, confundir interlocutores o inventar detalles; el autor pide revelar que se trata de una IA y moderar entradas y salidas.
- Idiomas limitados a chino e inglés; no se ha verificado calidad en castellano.
- Uso de `trust_remote_code` necesario para tokenizer y processor Qwen4: revisar los archivos `.py` antes de habilitar; no activarlo globalmente.
- No flatar ni mezclar archivos entre releases; mantener la estructura de `tokenizer-compat/` y usar `--revision` para reproducibilidad.
- Penalizaciones de repetición superiores a 1.05 pueden degradar la escritura de formato largo según el autor upstream.
- Licencia Apache 2.0 con aviso de modificación de soulwhisper: preservar NOTICE y atribución a Qwen y ReXyleria; la conversión no está avalada por los autores upstream.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/soulwhisper/Liax-Kryos-1.1-35B-A3B-MLX-oQ4e-MTP
- Modelo base: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
- Revisión BF16 upstream: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B/tree/b39442b2f927364f053b9728112a12bcbb3ac3bb
- Guía de tokenizer upstream: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B/blob/b39442b2f927364f053b9728112a12bcbb3ac3bb/README-tokenizer.md
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Commit del conversor oMLX 0.8.9: https://github.com/jundot/omlx/commit/7053ba8ec993290e17856c317e184a20a4a016f7
- Guía de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
