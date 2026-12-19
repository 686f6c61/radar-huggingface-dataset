# primitive-ai/Muse-Glimmer-1.5-30B-NVFP4A16

## Resumen

Muse-Glimmer-1.5-30B-NVFP4A16 es una cuantización weight-only en formato NVFP4 (W4A16) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por primitive-ai. El checkpoint reduce el peso de 59,55 GB en BF16 a 21,27 GB (2,80x menos), manteniendo las activaciones en BF16 y el encoder de visión en MXFP8 más NVFP4, con el objetivo de ejecutarse en una única GPU de 24 GB o más usando vLLM 0.33.0 sin parches.

La relevancia de esta versión radica en que el release oficial NVFP4 de Meta (17,4 GB) mantiene `embed_tokens` y `lm_head` en 4 bits, lo que exige un PR en borrador de vLLM para cargar. Esta cuantización conserva esas capas en BF16 y elimina tensores obsoletos, de modo que `vllm serve` funciona directamente. Según las mediciones del autor, la pérdida de calidad frente a BF16 es de +22,89 e-3 nats/token con un 96,58 % de acuerdo top-1, mientras que la velocidad mejora 2,36x en concurrencia 1 y 1,47x en concurrencia 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuración de servicio documentada) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos de texto y fc1 de visión), MXFP8 (atención y fc2 de visión), BF16 (embeddings, lm_head, normas, adaptador de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 2.774 tensores, 21.267.819.888 bytes) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un modelo image-text-to-text con encoder de visión y torre de texto transformer. Esta versión no se ha entrenado desde cero: reutiliza los pesos NVFP4 de QAT del release `meta-models/Muse-Glimmer-1.5-30B-NVFP4` con la cuantización de activaciones eliminada, y copia `embed_tokens` y `lm_head` en BF16 desde el modelo base original.

La cuantización se aplica con ModelOpt y sigue un esquema mixto: 156 módulos MLP de texto y 260 módulos de atención de texto en W4A16 NVFP4 con grupo 16; 50 módulos `mlp.fc1` de visión en W4A16 NVFP4; 250 módulos de atención y `mlp.fc2` de visión en MXFP8 con bloque 32. Las auditorías estáticas de ModelOpt reportan 0 errores y 156 grupos de escala global verificados sin discrepancias. En vLLM 0.33.0 la ruta de ejecución es NVFP4 weight-only mediante Marlin con activaciones BF16.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de esfuerzo de razonamiento configurable (`reasoning_effort` low/high en las evaluaciones del autor).
- Comprensión de imagen y vídeo (pipeline image-text-to-text); el servicio de texto solo requiere desactivar las modalidades multimedia.
- Procesamiento de prompts largos, hasta 16.384 tokens en la configuración documentada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Decodificación con `prompt_logprobs` y muestreo configurable (temperatura, top-p, top-k) para evaluación determinista.

## Casos de uso

- Servicio de chat multimodal en producción: el checkpoint carga en vLLM 0.33.0 sin parches y ocupa 21,3 GB, por lo que puede desplegarse en una GPU de 24 GB con `--max-model-len 16384` y `--max-num-seqs 32` para conversaciones con imágenes.
- Inferencia de texto a gran escala en GPUs Blackwell: con 56,58 tok/s en concurrencia 1 y 659,08 tok/s en concurrencia 32 (RTX PRO 6000), es adecuado para endpoints de generación con requisitos de throughput alto y presupuesto de memoria ajustado.
- Evaluación de conocimiento y razonamiento: el autor lo evalúa con PQE-60 (60 ítems de conocimiento en 9 benchmarks) obteniendo 91,7 % estricto, por lo que sirve como modelo de referencia en pipelines de evaluación de calidad.
- Sustitución directa de BF16 en despliegues existentes: al mantener el mismo pipeline y librería (transformers, vLLM), se puede cambiar el checkpoint sin modificar la aplicación y reducir el consumo de VRAM a menos de la mitad.
- Procesamiento de documentos con imagen y texto: el encoder de visión en MXFP8 más NVFP4 permite clasificar o resumir capturas, formularios o páginas escaneadas dentro de un flujo de extracción de información.
- Prototipado en estación de trabajo: al caber en una GPU consumer de 24 GB, permite desarrollar y depurar aplicaciones multimodales localmente antes de pasar a clústeres con H100 o B200.

## Benchmarks y rendimiento

Mediciones del autor en una RTX PRO 6000 Blackwell (96 GB) con vLLM 0.33.0, `max_model_len=16384`, `max_num_seqs=32` y modo solo texto:

| Modelo | Tamano | dNLL vs BF16 (e-3) | Top-1 vs BF16 | PQE-60 estricto (macro) | c1 tok/s (TPOT) | c32 tok/s (TPOT) |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16) | 59,55 GB | 0 (ref, NLL 0,1630) | 100,00 % | 90,0 (91,1) | 23,99 (41,12 ms) | 448,31 (62,50 ms) |
| Muse-Glimmer-1.5-30B-NVFP4A16 | 21,27 GB | +22,89 (se 0,86) | 96,58 % | 91,7 (92,5) | 56,58 (17,01 ms) | 659,08 (37,96 ms) |
| Muse-Glimmer-1.5-30B-mixed-NVFP4A16-FP8 | 23,21 GB | +21,45 (se 0,89) | 96,33 % | 90,0 (91,1) | 53,20 (18,19 ms) | 669,34 (38,37 ms) |
| Muse-Glimmer-1.5-30B-NVFP4 (W4A4, embed/head BF16) | 21,27 GB (17,40 original) | +33,40 (se 1,17) | 95,76 % | 91,7 (92,5) | 45,13 (21,88 ms) | 832,56 (33,97 ms) |

La deriva y el acuerdo top-1 se calculan sobre 400 trazas de referencia (68.200 tokens) generadas por BF16. Frente al W4A4 de Meta, este checkpoint mejora en -10,51 e-3 nats/token (top-1 97,12 %). Las diferencias de 1,7 puntos en PQE-60 (1 ítem de 60) están dentro del ruido de una sola ejecución, según el autor.

## Requisitos de hardware

- VRAM estimada: 21,3 GB de pesos; con KV cache y overhead de vLLM, una GPU de 24 GB es el mínimo práctico para contexto moderado.
- GPU recomendadas: RTX PRO 6000 Blackwell (mediciones oficiales), Blackwell en general (el formato NVFP4 está orientado a esta generación); no se documentan pruebas en A100, H100 o RTX 4090.
- GPU consumer: cabe en tarjetas de 24 GB o más, aunque la ruta NVFP4 está pensada para arquitecturas Blackwell.
- Despliegue: vLLM 0.33.0 con `--dtype bfloat16`; para solo texto, añadir `--limit-mm-per-prompt '{"image":0,"video":0}'`. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: 56,58 tok/s con TPOT de 17,01 ms en concurrencia 1 y 659,08 tok/s con TPOT de 37,96 ms en concurrencia 32, medidos en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Top-1 vs BF16 | c1 tok/s | c32 tok/s | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16) | 59,55 GB | BF16 | 100,00 % | 23,99 | 448,31 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4A16 (este) | 21,27 GB | NVFP4 W4A16 + MXFP8 | 96,58 % | 56,58 | 659,08 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-mixed-NVFP4A16-FP8 | 23,21 GB | NVFP4 + FP8 mixto | 96,33 % | 53,20 | 669,34 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | 17,40 GB | W4A4 NVFP4 | 95,76 % | 45,13 | 832,56 | Apache 2.0 | Hugging Face (requiere PR #75696 de vLLM) |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros autores.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al ser una cuantización del modelo base, hereda los sesgos de este.
- Alucinación: la cuantización introduce una deriva de +22,89 e-3 nats/token y un 3,42 % de desacuerdo top-1 frente a BF16, que puede afectar a tareas sensibles a la precisión.
- Contexto e idioma: el contexto documentado es de 16.384 tokens; los idiomas soportados no están disponibles.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución.
- Compatibilidad: la ruta NVFP4 depende de vLLM 0.33.0 y de hardware Blackwell; el release oficial NVFP4 de Meta no carga en vLLM estable sin el PR #75696.
- Rendimiento: en concurrencia 32, el W4A4 de Meta alcanza mayor throughput (832,56 frente a 659,08 tok/s), aunque con peor fidelidad; la elección depende del equilibrio calidad/velocidad.
- El recuento de parámetros de 30B procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/Muse-Glimmer-1.5-30B-NVFP4A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante mixta: https://huggingface.co/primitive-ai/Muse-Glimmer-1.5-30B-mixed-NVFP4A16-FP8
- Perfil del autor: https://huggingface.co/primitive-ai
- Web del autor: https://primitive.com
- PR de vLLM citado: PR #75696 (sin URL directa en la información proporcionada)
