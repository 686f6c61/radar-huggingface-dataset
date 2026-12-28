# qmint-ai/Muse-1.5-30B-MLX-24GB

## Resumen
Muse-1.5-30B-MLX-24GB es una cuantización mixta publicada por qmint-ai sobre el modelo base multimodal (VLM) denso meta-models/Muse-Glimmer-1.5-30B. Su objetivo es hacer que un VLM de 30 000 millones de parámetros quepa con holgura en equipos Apple Silicon de 24 GB de memoria, mediante un formato nativo MLX con pesos safetensors en precisión mixta de 3, 4, 5 y 6 bits: 13,59 GiB de pesos frente a los 55,46 GiB del profesor en BF16. La arquitectura es densa, con 52 capas de texto (hidden_size 6656, intermediate_size 19968, vocabulario 202048) y una torre de visión de 50 capas (hidden_size 1536, patch_size 14).

La relevancia reside en que los VLM de este tamaño quedan fuera del alcance de un Mac de 24 GB en sus formas de 4 bits uniformes, y esta build permite inferencia multimodal real de extremo a extremo con un pico de memoria Metal medido de 14,13 a 15,31 GiB, entre 2,45 y 3,63 GiB de margen y 19,3-20,6 t/s en decodificación densa. Además, declara calidad cercana a 4 bits: KLD de WikiText-2 de 0,0764 frente a 0,0571 de la versión 4 bits uniforme de lmstudio-community y 0,1212 de la versión 3 bits de netprojects.

Para aplicaciones de extracción y razonamiento sobre imágenes local; es importante tener en cuenta que se trata de una cuantización experimental, con descargas y likes casi nulos, y que la model card incluye los benchmarks, los ficheros con SHA-256 y los comandos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal denso (transformer); 52 capas de texto y 50 capas de torre de visión |
| Parametros totales | 30B (etiqueta del autor; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Contexto probado hasta 16K en MLX (el contexto máximo del modelo base no está disponible) |
| Tipos de cuantizacion | Precisión mixta nativa MLX: 3, 4, 5 y 6 bits afines (grupos g=64, g=128 y g=32 en visión); torre de visión INT4/INT8 heredada del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4 shards, 14,589,830,360 B / 13,59 GiB) |
| Capas de texto | hidden_size 6656, intermediate_size 19968, vocab_size 202048 |
| Torre de vision | 50 capas, hidden_size 1536, patch_size 14 |
| Libreria | mlx / mlx-vlm >= 0.8.6, mlx >= 0.33.0 |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento
El modelo base es un VLM denso de 52 capas de conformidad con el formato `muse_glimmer`, con un encoder de visión de 50 capas y patch size de 14. La cuantización de qmint-ai reparte precisión de acuerdo con la sensibilidad de cada proyección: en la sección de atención (260 proyecciones, g=64 afín) asigna 6 bits a 107 proyecciones sensibles, 4 bits a 58 y 3 bits a 95 con menor sensibilidad; en el bloque MLP (156 proyecciones) da 4 bits a 32 y 3 bits a las 124 restantes, principalmente con g=128. Los embeddings de entrada usan cuantización de 4 bits (g=64) y la cabeza de salida de 5 bits (g=64), lo que suma 12,00 GiB de pesos de texto. La pila de visión hereda literalmente 300 proyecciones INT4/INT8 (g=32) de Muse-Glimmer-1.5-30B-INT4 en formato MLX afín BF16, con el patch embedder, el adaptador de visión y el proyector multimodal sin cuantizar para preservar la fidelidad visual; el total de la pila de visión es de 1,59 GiB.

Después de la cuantización se aplica una calibración de logits a partir de una única GPU RTX 5090 que mantiene la perplejidad de WikiText-2 (6,583) por encima de la del BF16 (6,357) sin sobreajuste de calibración, según declara el autor. La model card no informa sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO en el modelo base; esos datos no están disponibles en la información proporcionada.

## Capacidades
- Comprensión y generación de texto e imagen: pipeline image-text-to-text con el encoder de visión completo en INT4/INT8.
- Instrucciones conversacionales: plantilla de chat propia del ecosistema Muse, con presupuestos de razonamiento controlables mediante `--reasoning-effort` (low, medium, high, xhigh).
- Razonamiento matemático y de código: resultados de GSM8K (97,7%) y MATH (86,0%) según la tabla de benchmarks del autor.
- Conocimiento general y lectura de imágenes: los benchmarks de ARC-C (63,6%) y la suite de humo de VLM (23/23, incluidas 4/4 imágenes) indican buena cobertura e instrucciones de formato.
- Inferencia en texto puro y multimodal: `mlx_vlm.generate` acepta imagen y prompt combinados o solo prompt.
- Servidor local compatible con la API de OpenAI: `mlx_vlm.server` expone el modelo en localhost.
- Control de muestreo: temperature 1.0, top_p 0.95 y top_k 64 por defecto en `generation_config.json`; se puede forzar salida determinista con temperature 0.0.
- Capacidad de tool calling, agentes y multimodalidad con audio: no disponible en la información proporcionada.

## Casos de uso
- Extracción estructurada de facturas y documentos con imágenes: leer números y totales directamente de la imagen y verificarlos, como propone el ejemplo de la propia model card; encaja porque la pila de visión conserva la precisión INT4/INT8 del modelo base meta-models y solo requiere 24 GB de RAM.
- Asistencia local en portátiles Apple: servir un chat VLM con el servidor OpenAI-compatible de mlx-vlm en un Mac de 24 GB para tareas privadas sin enviar imágenes a la nube; el pico de memoria medido de 14,13-15,31 GiB deja margen para el sistema operativo.
- Generación asistida de código en el editor: usar el modo de razonamiento de coste bajo junto con prompts cortos para completar funciones (por ejemplo, listas de intervalos), con inferencia en local sin GPU dedicada.
- Investigación y evaluación reproductible: comparar cuantizaciones (3 bits, 4 bits uniforme, precisión mixta) sobre los mismos conjuntos WikiText-2, ARC-C, HE+, GSM8K y MATH con los scripts de mlx-vlm; los shards incluyen SHA-256 para verificar la integridad.
- Atención al cliente multimodal de baja latencia: con respuestas cortas y `--reasoning-effort low`, el modelo puede gestionar turnos multi-turno con imágenes en el contexto de hasta 16K tokens para consultas sobre productos.
- Prototipado de agentes de razonamiento visual: el presupuesto de razonamiento configurable permite ajustar el coste de cómputo entre respuestas rápidas y análisis extendidos en tareas de lectura de gráficos o capturas de pantalla.
- Verificación de cadena de custodia de modelos:
- Verificación y reproducción de benchmarks: los ficheros y hashes publicados permiten auditar la reproducibilidad de una build cuantizada frente al profesor BF16.

## Benchmarks y rendimiento
Datos de la model card (WikiText-2, 12 750 tokens para KLD; ARC-C 1172 preguntas; HE+ 164; GSM8K 300; MATH 200):

| Build | Pesos | Cabe en Mac 24 GB? | Wiki KLD (vs BF16) | Wiki PPL | ARC-C | HE+ | GSM8K | MATH |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 Teacher (meta-models) | 55,46 GiB | No | 0,0000 | 6,357 | 64,2% | no disponible | no disponible | no disponible |
| lmstudio-community MLX-4bit | 16,18 GiB | Ajustado (>16 GiB) | 0,0571 | 6,511 | 63,3% | 90,2% | 97,7% | 87,0% |
| qmint-ai MLX-24GB (este repo) | 13,59 GiB | Sí (14,13-15,31 GiB de pico) | 0,0764 | 6,583 | 63,6% | 92,1% | 97,7% | 86,0% |
| netprojects LayerFit MLX-3bit | 12,94 GiB | Sí | 0,1212 | 6,770 | 61,2% | 91,5% | 97,3% | 87,0% |

El autor declara que la build DEMO no supera al MLX-4bit uniforme en perplejidad: el 4-bit de lmstudio-community mantiene un KLD menor (0,0571 frente a 0,0764) y un Code PPL menor (2,003 frente a 2,031). Frente al LayerFit de 3 bits, esta build es 0,65 GiB más grande, reduce el KLD de Wiki en un 37,0%, gana 2,4 puntos porcentuales en ARC-C (p=0,0066) y empata en las tres tareas de generación. También destaca que no hay diferencia estadísticamente significativa frente al 4-bit en 7 de 7 tareas posteriores (p >= 0,508) y que empata con el BF16 en 3 de 3 tareas de log-verosimilitud normalizada por longitud de caracteres (p >= 0,314). En la model card se advierte de fallos no significativos frente a la de 3 bits en GPQA-LL (p=0,093) y WinoGrande (p=0,069).

## Requisitos de hardware
- Memoria: 13,59 GiB de pesos; en Apple M5 Pro 24 GB con el límite de Metal por defecto (17,76 GiB) el pico medido es de 14,13-15,31 GiB desde prompts cortos hasta 16K de contexto, con 2,45-3,63 GiB de margen.
- GPU recomendadas en Apple Silicon: portátiles y equipos con 24 GB o más de memoria unificada (verificado en Apple M5 Pro 24 GB, macOS 27.0.1, Metal); también es viable en modelos con 32/36 GB o más.
- Cabe en GPU de consumo: en Mac de 24 GB sí; en GPUs NVIDIA de consumo no se aplica directamente, ya que este repo es nativo MLX, pero el checkpoint de referencia (lmstudio-community 4bit / 55,46 GiB BF16 / 16,18 GiB) orienta los requisitos en GPU.
- Despliegue: `mlx-vlm >= 0.8.6` y `mlx >= 0.33.0`; CLI `python -m mlx_vlm.generate` (imagen y/o texto) y servidor compatible con OpenAI con `python -m mlx_vlm.server --host 127.0.0.1 --port 8080`; `strict=True` y `trust_remote_code=False` verificados.
- Rendimiento: 19,3-20,6 t/s en decodificación densa de 30B en M5 Pro 24 GB; la latencia exacta por prompt no está disponible.
- Recomendaciones de uso: usar `--reasoning-effort low` para respuestas cortas y `--max-tokens 2048-4096` para medium/high/xhigh, ya que el valor por defecto `xhigh` (presupuesto de razonamiento 512) puede consumir el límite de tokens antes de responder.

## Comparativa con modelos similares

| Modelo | Pesos | Cabe en 24 GB Mac | Wiki KLD | Wikimedia PPL | ARC-C | HE+ | GSM8K | MATH | Licencia |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| BF16 Teacher (meta-models) | 55,46 GiB | No | 0,0000 | 6,357 | 64,2% | no disp. | no disp. | no disp. | Apache 2.0 (según este repo) |
| lmstudio-community MLX-4bit | 16,18 GiB | Ajustado | 0,0571 | 6,511 | 63,3% | 90,2% | 97,7% | 87,0% | no disponible en la información |
| qmint-ai MLX-24GB (este repo) | 13,59 GiB | Sí | 0,0764 | 6,583 | 63,6% | 92,1% | 97,7% | 86,0% | Apache 2.0 |
| netprojects LayerFit MLX-3bit | 12,94 GiB | Sí | 0,1212 | 6,770 | 61,2% | 91,5% | 97,3% | 87,0% | no disponible en la información |

Frente al 4-bit uniforme, la ventaja principal de qmint-ai es la compatibilidad verificada con Mac de 24 GB y un tamaño 16,0% menor (13,588 frente a 16,178 GiB y también 13,59 GiB), a costa de un empeoramiento de la KLD de Wiki y del PPL de código. Frente al 3-bit de netprojects, gana en calidad de percepciones y encuestas de conocimiento general a costa de 0,65 GiB adicionales. No hay datos sobre el contexto máximo de cada alternativa ni licencias de terceros disponibles.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base, pero no hay evaluación de sesgo publicada.
- Riesgo de alucinación: no hay métricas de veracidad específicas; como cualquier VLM, puede inventar cifras en lectura de documentos o imágenes. La KLD frente al BF16 es de 0,0764, mayor que la del 4-bit uniforme.
- Limitaciones de contexto e idioma: el contexto máximo del modelo base no está especificado; el rendimiento verificado en memoria llega a 16K tokens. La lista de idiomas no está disponible, y no hay evaluación específica para español.
- Licencia: Apache 2.0 declarada en este repo y en el modelo base, sin restricciones conocidas para uso comercial derivadas de la información disponible; conviene revisar también las condiciones del modelo base meta-models.
- Advertencia de producción: la build está verificada solo en Apple Silicon MLX (`mlx-vlm 0.8.6`, `strict=True`, sin código remoto) y no hay rutas de despliegue vLLM, llama.cpp, Ollama ni TGI documentadas para este repo. La verificación se hizo con un único equipo (M5 Pro 24 GB), por lo que el margen en otros Mac o con prompts muy largos de imágenes puede variar.
- El presupuesto de razonamiento por defecto (`xhigh`) puede agotar `max_tokens` antes de dar la respuesta final; hay que ajustar `reasoning_effort` y `max_tokens` explícitamente.
- Repo con 2 descargas y 0 likes; la información de benchmark procede del propio autor de la cuantización y no está validada de forma independiente. Los parámetros de 30B son una etiqueta del autor y el recuento está sin verificar.
- Persistencia: no se han notificado detalles sobre el uso en teléfonos; las pruebas se centran en Apple Silicon.

## Enlaces
- Hugging Face: https://huggingface.co/qmint-ai/Muse-1.5-30B-MLX-24GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Referencia INT4 de visión: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Proyecto mlx-vlm: https://github.com/Blaizzy/mlx-vlm (librería citada en la model card)
- Ficheros de pesos verificados: `model-00001-of-00004.safetensors`, `model-00002-of-00004.safetensors`, `model-00003-of-00004.safetensors`, `model-00004-of-00004.safetensors`, con SHA-256 en la model card del repositorio
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos ni repositorios adicionales del autor
