# s-aluminum/PLaMo-3-Translate-0.8B-jaen-imatrix-GGUF

## Resumen

PLaMo-3-Translate-0.8B-jaen-imatrix-GGUF es una cuantización GGUF del modelo de traducción `pfnet/plamo-3-translate-0.8b` de Preferred Networks, publicada por el usuario `s-aluminum`. No se trata de un modelo nuevo ni de un ajuste fino: todos los pesos se derivan directamente del checkpoint oficial, y el trabajo del autor consiste en recalcular la matriz de importancia (`imatrix`) específicamente para el par japonés→inglés y aplicar una cuantización híbrida `Q4_K_M` con embeddings y capa de salida en `Q4_K`.

El objetivo es ejecutar traducción JA→EN en tiempo real dentro del navegador mediante `@wllama/wllama@4.1.0` (WASM SIMD sobre CPU y WebGPU), así como en `llama.cpp`. Frente a la cuantización oficial `Q4_K_M` (573,1 MB), esta versión reduce el tamaño a 530,5 MB y, según las mediciones del autor, mejora la calidad (chrF++ de 48,18 a 49,57) y la velocidad de decodificación.

El modelo base tiene 890.344.960 parámetros según los metadatos del Hub y un vocabulario de 107.520 tokens. La ficha se centra en la variante cuantizada, que es el artefacto distribuido en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base PLaMo 3; detalles de capas y atención no disponibles) |
| Parametros totales | 890.344.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` híbrido (`token_embd` y `output` en `Q4_K`); un único archivo publicado |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | PLaMo Community License (`other`) |
| Formato de pesos | GGUF (1 archivo de 530.548.928 bytes) |
| Vocabulario | 107.520 tokens |
| Pipeline | translation |
| Modelo base | pfnet/plamo-3-translate-0.8b (commit `81cf269eda669a128657aae7337fe6518eda772a`) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `pfnet/plamo-3-translate-0.8b`, un modelo de traducción de Preferred Networks con 890 millones de parámetros y un vocabulario de 107.520 tokens. La información disponible no detalla la arquitectura interna (número de capas, tipo de atención, dimensiones ocultas) ni los datos de entrenamiento del modelo base, por lo que esos datos figuran como no disponibles.

La contribución de esta variante es exclusivamente de cuantización. La matriz de importancia se calculó con `llama-imatrix --parse-special --process-output` sobre pares de traducción JA→EN sin fuga de datos: las particiones `train` y `dev` de `google/fleurs` (ja_jp / en_us) y el conjunto `ryo0634/bsd_ja_en`, excluyendo estrictamente la partición `test` de FLEURS. Esto sustituye la matriz genérica de 53 idiomas del modelo original por una calibrada para el dominio JA→EN.

Además, la cuantización híbrida `Q4_K_M` con `--output-tensor-type q4_K --token-embedding-type q4_K` reduce el archivo de 573,1 MB a 530,5 MB. El autor indica que se preservan las dimensiones 1D/2D de los tensores GGUF para compatibilidad con `@wllama/wllama@4.1.0` y los umbrales oficiales del tokenizador de PLaMo 3 (`tokenizer.ggml.break_around_consecutive_spaces_threshold=2`, `tokenizer.ggml.break_around_repeated_chars_threshold=4`). No se ha realizado ningún ajuste fino de pesos.

## Capacidades

- Traducción japonés→inglés, tarea principal del modelo (pipeline `translation`).
- Traducción orientada a voz: el autor la evalúa detrás de un ASR (`Haas-ja-v1.5 Q6_K`) en Chrome, con 0 fugas de japonés sin traducir y 0 fugas de etiquetas PFML.
- Ejecución en navegador mediante `@wllama/wllama@4.1.0`, con soporte de WASM SIMD en CPU y WebGPU.
- Ejecución en `llama.cpp` mediante el formato GGUF estándar.
- Preservación de nombres propios: recall medido del 85,0 % (B1), 80,8 % (B2) y 83,7 % (combinado).
- Manejo de contexto largo: tasa de acierto de KV en contexto largo del 84,5 %.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No consta soporte de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Traducción en tiempo real en el navegador: el modelo está optimizado para `@wllama/wllama@4.1.0`, lo que permite traducir texto JA→EN localmente en Chrome sin enviar datos a un servidor, con 104,9 tok/s en CPU (4 hilos) y 124,3 tok/s en WebGPU según las mediciones del autor.
- Subtitulado y transcripción de voz en directo: al funcionar detrás de un ASR como `Haas-ja-v1.5 Q6_K` con 0 fugas de japonés sin traducir, es adecuado para pipelines de subtitulado JA→EN de baja latencia (209 ms por segmento en WebGPU).
- Extensiones de navegador y aplicaciones web offline: el archivo de 530,5 MB cabe en la caché del navegador y permite traducción local sin conexión en equipos sin GPU dedicada, gracias al modo WASM SIMD.
- Procesamiento por lotes de documentos JA→EN en servidores modestos: con menos de 1.000 millones de parámetros y cuantización Q4, puede desplegarse en `llama.cpp` sobre CPU o GPU de gama media para traducir corpus, correos o documentación técnica.
- Traducción de contenido con nombres propios: el recall combinado del 83,7 % en nombres propios lo hace apto para noticias, fichas de producto o textos técnicos donde la preservación de entidades es crítica.
- Integración en pipelines de CI/CD o herramientas de desarrollo: la compatibilidad con `llama.cpp` y endpoints permite incorporarlo como servicio de traducción de cadenas de interfaz o documentación en flujos automatizados.
- Prototipado e investigación en traducción automática: al ser una cuantización reproducible con `imatrix` documentada y datos de calibración citados, sirve como referencia para estudiar el impacto de la cuantización en calidad de traducción.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Chrome con `@wllama/wllama@4.1.0` (evaluación end-to-end detrás de `Haas-ja-v1.5 Q6_K` ASR, 0 errores de consola):

| Modelo | Tamano | Chrome CPU 4t `bucketC` chrF++ (BLEU) | CPU tok/s | Recall nombres propios (B1 / B2 / Comb) | Acierto KV contexto largo | Chrome WebGPU `bucketC` chrF++ / tok/s |
|---|---:|---:|---:|---:|---:|---:|
| PFN oficial `Q4_K_M` | 573,1 MB | 48,18 (16,46) | 99,7 | 85,0 % / 76,9 % / 82,6 % | 84,5 % | 48,24 / 120,7 |
| Esta variante (`Q4_K_M+embQ4K` imatrix JA→EN) | 530,5 MB | 49,57 (18,48) | 104,9 | 85,0 % / 80,8 % / 83,7 % | 84,5 % | 51,45 / 124,3 (209 ms) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo GGUF ocupa 530,5 MB, por lo que la memoria necesaria es del orden de 0,6-1 GB incluyendo el contexto KV, según la longitud de contexto.
- GPU recomendadas: no se especifican; el autor valida Chrome WebGPU y CPU WASM SIMD (4 hilos).
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB de pesos), en cualquier GPU con soporte WebGPU o en CPU moderna con SIMD.
- Opciones de despliegue: `@wllama/wllama@4.1.0` (WASM SIMD y WebGPU en navegador) y `llama.cpp`; otras herramientas compatibles con GGUF no se mencionan explícitamente.
- Latencia y throughput medidos: 104,9 tok/s en CPU de Chrome con 4 hilos; 124,3 tok/s en WebGPU con 209 ms por segmento; chrF++ de 51,45 en WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad JA→EN (chrF++) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta variante (`Q4_K_M+embQ4K` imatrix) | 890.344.960 | no disponible | 49,57 (CPU) / 51,45 (WebGPU) | 530,5 MB | PLaMo Community License | GGUF en Hugging Face |
| PFN oficial `Q4_K_M` de `plamo-3-translate-0.8b` | 890.344.960 | no disponible | 48,18 (CPU) / 48,24 (WebGPU) | 573,1 MB | PLaMo Community License | GGUF en Hugging Face |
| `pfnet/plamo-3-translate-0.8b` (pesos originales) | 890.344.960 | no disponible | no disponible | no disponible | PLaMo Community License | Hugging Face |

No se dispone de datos de otros modelos comparables de traducción JA→EN de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Licencia PLaMo Community License: uso gratuito para fines personales y académicos; el uso comercial requiere registro previo y está limitado a empresas con ingresos anuales de 1.000 millones de JPY o menos.
- Solo cubre la dirección japonés→inglés; no hay evidencia de rendimiento en EN→JA ni en otros pares de idiomas.
- Al ser una cuantización Q4, existe pérdida de precisión respecto a los pesos originales en fp16/bf16; la evaluación publicada se limita a chrF++, BLEU, recall de nombres propios y acierto de KV.
- Los benchmarks son mediciones del autor en un entorno concreto (Chrome headless, ASR específico); no hay evaluación independiente.
- Riesgo de alucinación y errores de traducción en dominios no representados en los datos de calibración (FLEURS y bsd_ja_en).
- La longitud de contexto no está documentada; el acierto de KV del 84,5 % sugiere degradación en contextos largos.
- No consta soporte de tool calling, agentes ni modo de razonamiento; el modelo está orientado exclusivamente a traducción.
- El repositorio tiene pocas descargas (193) y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/s-aluminum/PLaMo-3-Translate-0.8B-jaen-imatrix-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- Dataset de calibración FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset de calibración bsd_ja_en: https://huggingface.co/datasets/ryo0634/bsd_ja_en
