# netprojects/Ternary-Bonsai-2-9B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-9B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo ternario prism-ml/Ternary-Bonsai-2-9B-mlx-2bit de PrismML, publicado por netprojects (Paris Michalas) para Apple Silicon mediante la herramienta mlx-ternary-pack. El modelo base es un transformer multimodal (pipeline image-text-to-text) de aproximadamente 9B de parámetros cuyos pesos empaquetados son ternarios: cada peso vale -1, 0 o +1 multiplicado por una escala por grupo.

La aportación de este repositorio no es el entrenamiento, sino la compactación del formato: PrismML almacena los pesos ternarios como códigos de 2 bits, mientras que este repack guarda 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16 por grupo). El resultado es un archivo de pesos de 2,97 GB frente a 3,46 GB del original (un 14 % menos, con capas empaquetadas un 22 % más pequeñas), sin recuantizar nada: los pesos empaquetados son bit a bit idénticos a los originales.

Es relevante porque permite ejecutar un modelo multimodal de 9B en memoria unificada de Apple Silicon con un consumo de almacenamiento reducido y dos modos de ejecución (empaquetado en memoria o desempaquetado a 2 bits estándar de MLX), manteniendo las cifras de calidad del modelo original. La licencia es Apache 2.0 y el repo tiene 55 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con pesos ternarios empaquetados; runtime prism_hadamard_qwen35 |
| Parametros totales | Aproximadamente 9B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (valores -1, 0, +1 con escala fp16 por grupo), empaquetado a 1,75 bits por peso; el base original usa códigos de 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx); 201 capas empaquetadas; repo de 3,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de aproximadamente 9B parámetros con torre de visión, según se desprende de su pipeline image-text-to-text y de la mención explícita a una "vision tower" que se mantiene sin cambios en este repack. Los pesos de las capas lineales están cuantizados de forma ternaria: cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo en fp16. El runtime identificado en los tags es prism_hadamard_qwen35, lo que sugiere una variante de Qwen3.5 con transformada de Hadamard aplicada antes de la cuantización ternaria, aunque no se detalla en la información disponible.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones como decodificación especulativa o atención lineal. La model card de este repositorio solo describe el proceso de reempaquetado: los pesos empaquetados se verificaron bit a bit contra el original (0 diferencias), se conservan los archivos de licencia y aviso originales, y se incluye un trit-manifest.json con SHA-256 de cada archivo y tensor. Se omiten las notas de runtime de PrismML (MTP.md, PACK-RUNTIME.md, quickstart.py) porque describen carpetas de runtime propias que no forman parte del repack.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text) mediante la torre de visión, que se mantiene intacta respecto al modelo original; requiere instalar el extra de visión de mlx-ternary-pack.
- Dos modos de ejecución con los mismos archivos: modo small (pesos empaquetados en memoria, menor consumo) y modo fast (desempaquetado a 2 bits estándar de MLX al cargar, con velocidad y memoria del original).
- Servidor compatible con la API de OpenAI incluido en mlx-ternary-pack (comando server).
- Carga con mlx-lm 0.32.2 o superior sin instalar mlx-ternary-pack (solo texto, con --trust-remote-code), ya que el repo incluye el runtime como mlx_ternary_pack_model.py.
- Verificación de integridad de la descarga mediante SHA-256 por archivo y tensor (comando verify).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local multimodal en Mac con Apple Silicon: el modelo puede describir imágenes (por ejemplo, "Describe this image." con vlm-generate) y mantener conversaciones de texto en el mismo dispositivo, aprovechando la memoria unificada y el menor tamaño del repack (2,97 GB de pesos) para dejar más memoria libre.
- Servidor local compatible con OpenAI: el comando server expone una API OpenAI-compatible en un puerto local, lo que permite sustituir llamadas a la nube por un endpoint en la propia máquina en prototipos, herramientas internas o entornos sin conectividad.
- Prototipado de aplicaciones de chat con MLX: con mlx-ternary-pack chat o mlx_lm.generate se puede integrar el modelo en scripts de Python sobre mlx-lm 0.32.2 sin dependencias adicionales más allá de --trust-remote-code, útil para experimentar con modelos ternarios en investigación.
- Evaluación de cuantización ternaria: al ser un repack bit a bit idéntico al original, sirve como referencia para comparar el modo small (empaquetado) frente al modo fast (2 bits estándar) en velocidad y memoria sin variaciones de calidad.
- Distribución con ancho de banda limitado: el 14 % de reducción en descarga (3,46 GB a 2,97 GB) y el 22 % en capas empaquetadas facilita la distribución del modelo en entornos con conexiones lentas o almacenamiento restringido.
- Flujos de visión por computador en local: la torre de visión sin cambios permite tareas de captioning o preguntas sobre imágenes en un Mac, con la opción de activar el modo fast si se prioriza velocidad (140 tok/s) frente a memoria (149 tok/s en modo small, según la medición corta en un M5 Max).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una comprobación cualitativa: los primeros 32 tokens greedy coincidieron con el modelo original en ambos modos, y las cifras de calidad del original aplican sin cambios. Como referencia de rendimiento de inferencia, se cita una medición corta en un M5 Max: 149 tok/s en modo small (decode) y 140 tok/s en modo fast.

## Requisitos de hardware

- VRAM/memoria: no se indica una cifra oficial; el repo ocupa 3,0 GB en disco y los pesos pesan 2,97 GB. En modo small los pesos permanecen empaquetados en memoria (menor consumo); en modo fast se desempaquetan a 2 bits estándar de MLX (memoria del original).
- GPU recomendadas: Apple Silicon con MLX (la model card cita un M5 Max; no se detallan otros chips).
- GPU consumer: el formato está orientado exclusivamente a Apple Silicon; no se indica soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: mlx-ternary-pack (generate, chat, server OpenAI-compatible, vlm-generate, verify) y mlx-lm 0.32.2 o superior con --trust-remote-code (solo texto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 149 tok/s en modo small y 140 tok/s en modo fast en una comprobación corta sobre M5 Max; no hay más datos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B-mlx-1.75bit (este repack) | ~9B | No disponible | MLX, ternario 1,75 bits, 2,97 GB | Apache 2.0 | Hugging Face, 55 descargas |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit (original) | ~9B | No disponible | MLX, ternario 2 bits, 3,46 GB | Apache 2.0 | Hugging Face |
| Otros modelos de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento con alternativas de la misma categoría; la única comparación documentada es con el modelo base original, del que este repack difiere solo en el empaquetado (14 % menos de descarga, capas empaquetadas un 22 % más pequeñas) y en el modo de ejecución.

## Limitaciones y advertencias

- El modelo solo está pensado para Apple Silicon y la librería MLX; no se indica soporte para otros backends o hardware.
- La carga con mlx-lm sin mlx-ternary-pack requiere --trust-remote-code, lo que implica ejecutar código del repositorio; conviene revisar mlx_ternary_pack_model.py antes de usarlo en producción.
- El modo small mantiene los pesos empaquetados en memoria, pero el modo fast los desempaqueta a 2 bits estándar, por lo que el ahorro de memoria solo aplica en modo small.
- Las notas de runtime de PrismML (MTP.md, PACK-RUNTIME.md, quickstart.py) no están incluidas en este repo, por lo que funciones descritas en ellas no están disponibles aquí.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; deben asumirse las limitaciones del modelo base, no documentadas en esta ficha.
- El recuento de parámetros (~9B) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Aunque la licencia es Apache 2.0, se conservan los archivos de licencia y aviso originales de PrismML; conviene revisarlos antes de un uso comercial.
- El modelo tiene muy poca tracción (55 descargas, 0 likes) y fue creado y actualizado el mismo día (17 de diciembre de 2026), por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-9B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Herramienta de reempaquetado: https://github.com/internet-projects/mlx-ternary-pack
- Autor: https://netprojects.com
