# netprojects/Loyal-6GB-MLX-1.75bit

## Resumen

Loyal-6GB-MLX-1.75bit es un reempaquetado en formato MLX de precisión 1,75 bits del modelo LoyalAI/loyal-6gb, publicado por netprojects (Paris Michalas) para ejecución en Apple Silicon mediante la librería mlx-ternary-pack. El modelo subyacente es ternario: cada peso empaquetado toma los valores -1, 0 o +1 multiplicados por una escala por grupo en fp16. Este repositorio no re-cuantiza nada: parte del port MLX de 2 bits (netprojects/Loyal-6GB-MLX, revisión 9741db5c) y almacena los pesos ternarios originales con un empaquetado de 5 pesos por byte, lo que reduce el tamaño de descarga un 18 % (6,82 GB frente a 8,34 GB) y las capas empaquetadas un 22 %.

La relevancia práctica reside en que permite ejecutar un modelo de 6 GB de huella en memoria en equipos Apple Silicon con menos RAM y menos ancho de banda de memoria, manteniendo exactamente los mismos pesos que el original. Según el autor, la verificación bit a bit de todas las capas empaquetadas dio 0 diferencias y los primeros 32 tokens greedy coincidieron con el modelo original en ambos modos de ejecución, por lo que los números de calidad del modelo base se aplican sin cambios.

El repositorio incluye el runtime embebido (mlx_ternary_pack_model.py), de modo que puede cargarse con mlx-lm 0.32.2 o superior permitiendo código del checkpoint, o mediante la CLI de mlx-ternary-pack, que además expone un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (-1, 0, +1) y escala por grupo en fp16 (arquitectura exacta del modelo base: no disponible) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y el autor advierte de no inferir tamaño a partir de él) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos por byte + escala de grupo fp16); modo fast descomprime a 2 bits estándar de MLX en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx); 400 capas empaquetadas; manifiesto trit-manifest.json con SHA-256 por fichero y por tensor |

## Arquitectura y entrenamiento

El modelo base LoyalAI/loyal-6gb emplea pesos ternarios: cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo almacenada en fp16. Este repositorio es un reempaquetado, no un reentrenamiento ni una nueva cuantización: los pesos ternarios son los de LoyalAI, leídos desde su GGUF a través del port MLX de 2 bits de netprojects, y se almacenan con un esquema de 5 pesos por byte que da 1,75 bits por peso incluyendo la escala. Las capas empaquetadas pasan de 8,34 GB a 6,82 GB; las partes no empaquetadas (normas, etc.) se conservan tal cual.

El repositorio ofrece dos modos de ejecución sobre los mismos ficheros: el modo small (por defecto) mantiene los pesos empaquetados en memoria y minimiza el consumo de RAM; el modo fast descomprime a 2 bits estándar de MLX en el momento de la carga, igualando velocidad y memoria del port de 2 bits. La verificación bit a bit de todas las capas empaquetadas frente al original dio 0 diferencias, y los primeros 32 tokens greedy coincidieron con el modelo original en ambos modos. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Ejecución local en Apple Silicon mediante MLX, con dos modos de memoria/velocidad (small y fast).
- Servidor compatible con la API de OpenAI a través de `mlx-ternary-pack server`.
- Carga con mlx-lm 0.32.2 o superior permitiendo código del checkpoint (`--trust-remote-code`).
- Verificación de integridad del descarga mediante SHA-256 por fichero y por tensor (`mlx-ternary-pack verify`).
- Razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con RAM limitada: el empaquetado de 1,75 bits reduce la descarga a 6,82 GB y, en modo small, mantiene los pesos empaquetados en memoria, lo que permite cargar el modelo en equipos Apple Silicon con menos memoria unificada que el port de 2 bits.
- Servicio local compatible con OpenAI: `mlx-ternary-pack server --port 8080` expone una API OpenAI-compatible para integrar el modelo en aplicaciones existentes que ya hablan ese protocolo, sin salir del equipo.
- Prototipado y evaluación de modelos ternarios: investigadores que quieran medir el efecto de la cuantización ternaria en Apple Silicon pueden comparar los modos small y fast sobre los mismos ficheros, con la garantía de que los pesos son idénticos a los del original.
- Despliegue en entornos con ancho de banda de memoria reducido: el modo small evita la descompresión a 2 bits y reduce el tráfico de memoria, adecuado para equipos con memoria unificada compartida entre CPU y GPU.
- Integración en pipelines de mlx-lm: al incluir el runtime embebido, el modelo se carga con `mlx_lm.generate --trust-remote-code` en scripts existentes de mlx-lm sin instalar dependencias adicionales.
- Verificación de cadena de custodia de pesos: el manifiesto trit-manifest.json con SHA-256 por tensor permite auditar que la copia descargada coincide bit a bit con el original antes de usarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los números de calidad del modelo original se aplican sin cambios, ya que los pesos empaquetados son exactamente los originales (0 diferencias en la verificación bit a bit y coincidencia en los primeros 32 tokens greedy en ambos modos). Como dato de rendimiento de inferencia, el autor reporta 49 tok/s en modo small y 52 tok/s en modo fast en una prueba corta sobre un M5 Max.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 6,82 GB en disco; en modo small los pesos permanecen empaquetados en memoria (menor consumo), en modo fast se descomprimen a 2 bits estándar de MLX en la carga (consumo equivalente al port de 2 bits de 8,34 GB). No se dispone de cifras exactas de memoria pico.
- GPU recomendadas: Apple Silicon exclusivamente (tag apple-silicon, librería mlx); el autor reporta pruebas en un M5 Max. No hay soporte para GPU NVIDIA en esta información.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada suficiente para 6,82 GB de pesos más overhead; no se especifica el mínimo exacto.
- Opciones de despliegue: mlx-ternary-pack (generate, chat, server con API OpenAI-compatible) y mlx-lm 0.32.2 o superior con `--trust-remote-code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 49 tok/s en modo small y 52 tok/s en modo fast, en una prueba corta sobre un M5 Max (decode).

## Comparativa con modelos similares

| Modelo | Precision | Tamano en disco | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| netprojects/Loyal-6GB-MLX-1.75bit | Ternaria 1,75 bits | 6,82 GB | Apache 2.0 | Apple Silicon (MLX) | Este repositorio; 5 pesos por byte, 400 capas empaquetadas |
| netprojects/Loyal-6GB-MLX | 2 bits MLX | 8,34 GB | Apache 2.0 | Apple Silicon (MLX) | Port de 2 bits del que deriva este reempaquetado; 22 % más grande en capas empaquetadas |
| LoyalAI/loyal-6gb | Ternaria (GGUF) | no disponible | Apache 2.0 | GGUF (no MLX) | Modelo base original de LoyalAI; mismos pesos ternarios |

No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA ni para otros backends en la información disponible.
- El modo fast descomprime los pesos a 2 bits estándar de MLX en la carga, por lo que pierde la ventaja de memoria del empaquetado de 1,75 bits.
- El recuento de parámetros del repositorio no está verificado y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- La carga con mlx-lm requiere `--trust-remote-code`, ya que el repositorio incluye código de runtime (mlx_ternary_pack_model.py); implica ejecutar código del checkpoint.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o de idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus avisos de licencia se conservan en el repositorio y deben respetarse.
- Los datos de rendimiento (49 y 52 tok/s) provienen de una prueba corta del autor en un M5 Max y no de una evaluación exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Loyal-6GB-MLX-1.75bit
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Port MLX de 2 bits: https://huggingface.co/netprojects/Loyal-6GB-MLX
- Runtime mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- NetProjects: https://netprojects.com
