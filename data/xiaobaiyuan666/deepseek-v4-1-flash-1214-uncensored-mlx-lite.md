# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite es un derivado cuantizado en formato MLX del modelo base DeepSeek-V4.1-Flash-1214, publicado por el usuario xiaobaiyuan666. Se trata de una variante multimodal (image-text-to-text) orientada a la ejecución local en Apple Silicon, con soporte para chino e inglés y licencia MIT. El repositorio contiene los pesos completos (313,27 GB en 45 shards) junto con dos perfiles de "baja residencia" de expertos (12 y 24 expertos residentes por capa) pensados para reducir el pico de memoria durante la inferencia.

La relevancia de esta versión reside en que permite ejecutar un modelo de gran tamaño (más de 95.000 millones de parámetros totales según los metadatos del Hub) en Mac equipados con memoria unificada, mediante descarga selectiva en SSD (Engram SSD offload) y MoE expert offload. El modelo ha sido modificado para eliminar restricciones de contenido ("uncensored"), lo que afecta a su comportamiento en producción. La fecha de publicación (diciembre de 2026) y la ausencia de descargas o likes indican un modelo muy reciente y poco validado por la comunidad.

El autor reporta mediciones preliminares en una única máquina (Apple M5 Max, 128 GiB), con tasas de decodificación Metal de 9,42 tok/s en el perfil de 12 expertos y picos de memoria de 19,53 GiB. La documentación advierte que las configuraciones de 32 o 48 GiB no han sido verificadas en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); MoE según la documentación de perfiles de expertos residentes; variante derivada de DeepSeek V4.1 |
| Parametros totales | 95.072.364.338 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 (configuración temporal de los lanzadores Lite); no disponible el contexto máximo nativo del modelo |
| Tipos de cuantizacion | Cuantizado en MLX; el modelo base referenciado es oQ2e; el autor no detalla el esquema exacto del Lite más allá de "quantized" |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 45 shards, 313,27 GB en el repo |

## Arquitectura y entrenamiento

El modelo es un fine-tune/derivado del base_model declarado `xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e`, del que reutiliza exactamente 45 shards y 313,27 GB de pesos. La model card indica que la variante Lite no modifica los pesos en disco: solo ajusta el número de expertos residentes por capa (12/384 o 24/384) para reducir la memoria viva en Apple Silicon. La arquitectura subyacente combina multimodalidad image-text-to-text con MoE, tal y como revelan las opciones de configuración (MoE expert offload, Engram SSD offload, desactivación de DSpark/MTP).

No se documentan detalles de entrenamiento en la información disponible: no hay número de tokens, composición del dataset, ni si se aplicó RLHF o DPO. La etiqueta "uncensored" sugiere un proceso de ablación o fine-tune para eliminar salvaguardas, pero el autor no describe la metodología. Se desaconseja explícitamente el uso de DSpark/MTP en esta variante y se recomienda habilitar offload de expertos MoE y Engram a SSD.

## Capacidades

- Generación de texto en chino e inglés con soporte multimodal de imagen a texto.
- Comprensión básica de imágenes: la model card indica que supera pruebas de "纯色图识别" (reconocimiento de imagen de color sólido).
- Razonamiento aritmético y recuperación de información: superó pruebas de aritmética y retrieval en los lanzadores.
- Simulación de tool calling: superó un "mock tool call" en los tests del autor.
- Modo de pensamiento desactivado por defecto en los lanzadores Lite; el autor indica que el modelo puede errar o rechazar respuestas.
- Comportamiento "uncensored": sin filtros de contenido aparentes para determinadas categorías; el alcance exacto no está documentado.
- No disponible: capacidades confirmadas de agentes multi-paso, uso de voz, o thinking mode nativo.

## Casos de uso

- Inferencia local en Mac Apple Silicon: con 19,53 GiB de pico de memoria en el perfil 12/384, es adecuado para un M5 Max de 128 GiB; como referencia, no está validado en equipos de 32 o 48 GiB.
- Experimentación con modelos MoE en MLX: los dos perfiles (12 y 24 expertos residentes) permiten estudiar el compromiso memoria/velocidad (9,42 vs 9,26 tok/s decodificación Metal).
- Prototipado de aplicación multimodal image-text local en macOS mediante oMLX.app y los lanzadores `.command`, con endpoint HTTP loopback y autenticación por fichero de clave temporal.
- Investigación sobre modelos "uncensored": útil para estudiar comportamiento sin restricciones, siempre que se cumpla la licencia MIT y se asuman los riesgos éticos.
- Integración en flujos con tool calling simulado: la model card confirma un mock tool call superado, pero no hay evidencia de function calling robusto en producción.
- Evaluación comparativa de offload MoE a SSD (Engram) como técnicas para servir modelos de gran tamaño en memoria unificada.

## Benchmarks y rendimiento

El autor publica mediciones propias de velocidad, no de benchmarks académicos (MMLU, HumanEval, GSM8K no aparecen). Las cifras son medianas de tres ejecuciones de 64 tokens por interfaz en un M5 Max de 128 GiB con macOS 27.4, oMLX 0.8.6rc2 y MLX 0.32.5:

| Perfil | Pico MLX | Decode Metal | HTTP TTFT | HTTP end-to-end | HTTP post-TTFT |
|---|---:|---:|---:|---:|---:|
| 12 / 384 residentes | 19,53 GiB | 9,42 tok/s | 2,13 s | 6,03 tok/s | 7,35 tok/s |
| 24 / 384 residentes | 24,47 GiB | 9,26 tok/s | 2,11 s | 6,69 tok/s | 8,48 tok/s |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- Memoria unificada: pico MLX de 19,53 GiB (perfil 12) o 24,47 GiB (perfil 24), a los que deben sumarse el sistema operativo, mapeo de ficheros, otras apps y conversaciones largas.
- Hardware validado: Apple M5 Max con 128 GiB y macOS 27.4; no verificado en equipos de 32 o 48 GiB según la propia model card.
- Almacenamiento: 313,27 GB de pesos en SSD más espacio para cuantizaciones y caché.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, la librería es MLX y está orientada a Apple Silicon; no se documenta soporte en CUDA.
- Despliegue: oMLX.app con Python nativo arm64 ≥ 3.9; lanzadores Lite-12.command y Lite-24.command que configuran temporalmente contexto 4096, salida máxima 512, una única vía, offload de expertos MoE y Engram SSD, y desactivación de DSpark/MTP.
- Latencia: TTFT HTTP de ~2,1 s; throughput HTTP end-to-end de 6,03-6,69 tok/s y decodificación Metal de 9,26-9,42 tok/s.

## Comparativa con modelos similares

No se dispone de datos públicos para comparar con modelos de tamaño equivalente en MLX. La única referencia directa en la información disponible es el modelo base:

| Modelo | Parámetros | Contexto | Rendimiento (tok/s Metal) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite | ~95,07 B totales | 4096 (configuración Lite) | 9,26-9,42 | MIT | Hugging Face; 0 descargas |
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e (base) | no disponible | no disponible | no disponible | MIT | Hugging Face (referenciado en la card) |
| Otros modelos MLX Grandes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativa con otros modelos de DeepSeek, Llama u otros MoE de tamaño comparable en este formato.

## Limitaciones y advertencias

- El modelo ha sido "uncensored": elimina o relaja salvaguardas de contenido; no se documenta el alcance ni la metodología, lo que supone un riesgo relevante para uso comercial y en producción.
- Riesgo de alucinación y errores: la propia model card advierte de que el modelo "puede equivocarse o rechazar responder", por lo que recomienda verificar todas las salidas.
- Contexto limitado en los lanzadores Lite a 4096 tokens y salida máxima de 512, con una sola vía; no apto para conversaciones largas sin reconfigurar.
- Idiomas restringidos a chino e inglés; no se documenta el comportamiento en castellano ni en otros idiomas, por lo que el uso en español no es previsible.
- Rendimiento no validado en hardware más allá del M5 Max 128 GiB; la propia card indica que los Mac de 32 o 48 GiB no están verificados.
- El repositorio se ha publicado en diciembre de 2026 con 0 descargas y 0 likes: sin validación comunitaria.
- Licencia MIT permite uso comercial, pero debe considerarse el impacto regulatorio de usar una variante sin filtros de contenido en contextos donde se exijan controles de seguridad.
- El autor recomienda no habilitar DSpark/MTP en esta variante, y las opciones de offload de expertos y Engram SSD no se aplican automáticamente al cargar los pesos; hay que configurarlas a mano o usar los lanzadores.
- La biblioteca MLX es exclusiva de Apple Silicon: no hay rutas de despliegue en CUDA ni servidores de alto rendimiento tipo vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite
- Modelo base: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e
- Descarga del paquete Lite: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite/resolve/main/XBY-MLX-Lite.zip?download=true
- Directorio de benchmarks: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite/tree/main/benchmarks
- Repositorio de pesos (base oQ2e, commit referenciado): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/tree/78a151b463018c6560f42337551ea9fbfdf826d2
- Detalles de medición: benchmarks/README.md dentro del repositorio
- Sumas de verificación: SHA256SUMS dentro del repositorio
- Licencia: LICENSE dentro del repositorio
