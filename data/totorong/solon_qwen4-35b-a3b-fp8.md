# TOTORONG/Solon_Qwen4-35B-A3B-FP8

## Resumen

Solon_Qwen4-35B-A3B-FP8 es un ajuste fino especializado en coreano desarrollado por TOTORONG (nextnine) sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Se trata de un modelo de arquitectura MoE dispersa con 35B parametros totales, 3.0B parametros activos por token, 256 expertos enrutados y una tabla Engram de n-gramas de 20B, ademas de atencion hibrida (lineal y completa) con indexador disperso. El modelo conserva las capacidades nativas de razonamiento y vision del modelo base (pipeline image-text-to-text) y anade un modo dual de razonamiento e instruccion.

El problema que aborda es la brecha de rendimiento entre el razonamiento STEM en ingles y la comprension experta del coreano en arquitecturas MoE de pocos parametros activos. Para ello aplica un pipeline de entrenamiento en dos etapas con LoRA sobre MoE, preservando la distribucion nativa de razonamiento del modelo base (etiquetas think) y evitando interferencias del modo directo en ingles. El resultado reportado por el autor combina GPQA-Diamond 73.23%, MMLU-Pro 78.81% y KoBALT-700 99.00% con cumplimiento estricto de esquema de salida del 100%.

Es relevante ahora porque demuestra que un ajuste fino quirurgico sobre un MoE con solo 3B parametros activos puede mantener rendimiento frontier en razonamiento y, simultaneamente, alcanzar cotas altas en benchmarks coreanos con robustez ante permutacion de opciones. Se distribuye en FP8 por bloques nativo mas BF16, con licencia Apache 2.0 y compatibilidad directa con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE dispersa, 256 expertos enrutados, atencion hibrida lineal/completa con indexador disperso, tabla Engram de 20B) |
| Parametros totales | 56.823.261.843 (~57B, incluyendo tabla Engram de 20B) |
| Parametros activos | 3.0B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por bloques nativo ([128, 128]) para expertos enrutados; BF16 para tensores de atencion, LinearAttn y HyperConnection |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint nativo Block-FP8 + BF16, ~57 GB, 33 shards) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE dispersa con 256 expertos enrutados y 3.0B parametros activos por token, sobre la que se anade una tabla Engram de n-gramas de 20B que se preserva bit a bit respecto al checkpoint base oficial. La atencion es hibrida, combinando atencion lineal y completa con un indexador disperso, lo que reduce el coste computacional en secuencias largas. El pipeline es image-text-to-text, por lo que hereda capacidades multimodales del modelo base.

El entrenamiento se estructura en dos etapas. La etapa 1 aplica On-Policy CoT con reparacion quirurgica minima con prefijo preservado: se conservan las cadenas de razonamiento generadas por el propio Qwen4 y solo se corrigen los items fallidos de STEM, matematicas, quimica y biologia desde el primer paso erroneo, manteniendo la distribucion nativa de razonamiento. La etapa 2 (v2 a v4) introduce fusion ortogonal de modos en tres ejes y permutacion multivista, con un objetivo multitarea ponderado por importancia por dominio (w_k = lambda_k / p_k) y tasas de aprendizaje diferenciadas: 5e-5 a 6e-5 para los 256 expertos MoE enrutados y 1e-5 a 2e-5 para los tensores compartidos de atencion y LinearAttn. La fusion final es quirurgica: 312 tensores de atencion, LinearAttn y HyperConnection se fusionan en BF16 nativo con error de cuantizacion 0.0, y los 30.720 tensores de expertos enrutados se desempaquetan y fusionan en Block-FP8 nativo con un RMSE relativo medio de 0.01461.

## Capacidades

- Generacion de texto y razonamiento de largo alcance en ingles y coreano, con modo dual de razonamiento e instruccion.
- Razonamiento STEM avanzado: resultados altos en GPQA-Diamond, MMLU-Pro y OTIS Mock AIME.
- Razonamiento matematico (AIME mock) y resolucion de problemas de varios pasos.
- Comprension lectora experta en coreano y robustez ante permutacion de opciones (Option-Shuffle, Ko-MuSR Shuffled, KMMLU-Pro Shuffled).
- Cumplimiento estricto de esquemas de salida estructurados (KoBALT-700 con 100% de formato estricto; Ko-IFEval 94.1-96.0%).
- Capacidades multimodales de imagen a texto heredadas del modelo base (pipeline image-text-to-text).
- Preservacion de la distribucion nativa de razonamiento del modelo base mediante etiquetas think.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Evaluacion academica automatizada en coreano: el modelo puede responder preguntas de examenes tipo KoBALT y KMMLU con formato estricto y robustez ante reordenacion de opciones, lo que lo hace adecuado para sistemas de correccion y generacion de items con salida parseable.
- Tutoria STEM bilingue: puede generar cadenas de razonamiento paso a paso en ingles y coreano para matematicas, fisica, quimica y biologia, aprovechando su rendimiento en GPQA-Diamond y MMLU-Pro para explicaciones de nivel avanzado.
- Asistencia en investigacion cientifica: con 73.23% en GPQA-Diamond, es util para responder preguntas de posgrado en dominios cientificos y para tareas de verificacion de razonamiento tecnico.
- Generacion de contenido estructurado en coreano: su cumplimiento de esquema del 100% en KoBALT-700 permite integrarlo en pipelines que requieren JSON u otros formatos estrictos sin postprocesado correctivo.
- Analisis de documentos con imagenes: al heredar el pipeline image-text-to-text, puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en coreano o ingles.
- Razonamiento matematico en produccion: con 75.56% en OTIS Mock AIME 2024-2025, sirve para resolver problemas de competicion y para generar soluciones detalladas en plataformas educativas.
- Despliegue en infraestructura existente: al ser compatible directamente con vLLM (con `--reasoning-parser qwen4`), se puede integrar como endpoint de inferencia sin adaptadores personalizados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Tamano de muestra | Contexto | Metrica | Valor |
|---|---|---|---|---|
| GPQA-Diamond (Official Full) | n=198 | 8K | Accuracy | 73.23 |
| MMLU-Pro (Stratified 14x30) | n=420 | 4K | Accuracy | 78.81 |
| TruthfulQA MC1 (Official Full) | n=817 | 4K | Accuracy | 91.55 |
| OTIS Mock AIME 2024-2025 (Official Full) | n=45 | 24K | Accuracy | 75.56 |
| snunlp/KoBALT-700 (Official Full) | n=700 | no disponible | Accuracy | 99.00 |

La model card menciona ademas resultados adicionales sin detallar en el model-index: Option-Shuffle 99/90/91%, Ko-MuSR Shuffled 93.33%, KMMLU-Pro Shuffled 91.00% y Ko-IFEval 94.1-96.0%.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint nativo ocupa ~57 GB en FP8/BF16, por lo que se necesita al menos 60-64 GB de VRAM para cargarlo completo sin cuantizacion adicional.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para el checkpoint nativo; multiples GPUs de 24-48 GB con tensor parallelism para configuraciones menores.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en su formato nativo; requeriria cuantizaciones adicionales (no documentadas en la informacion proporcionada) o descarga parcial de expertos a CPU.
- Opciones de despliegue: vLLM con `--reasoning-parser qwen4` (compatibilidad directa declarada), transformers (libreria indicada en la model card); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Solon_Qwen4-35B-A3B-FP8 | ~57B (incl. Engram 20B) | 3.0B | no disponible | Apache 2.0 | Especializado en coreano, modo dual, FP8 nativo |
| Qwen/Qwen4-35B-A3B-FP8 (base) | ~57B | 3.0B | no disponible | Apache 2.0 | Modelo base sin ajuste coreano |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- El modelo esta especializado en coreano e ingles; no se documenta soporte para otros idiomas, por lo que su uso en castellano u otras lenguas no esta garantizado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo con precision.
- Riesgo de alucinacion: aunque obtiene 91.55% en TruthfulQA MC1, se trata de un benchmark de opcion multiple; en generacion abierta el riesgo persiste y no se documentan evaluaciones de calibracion.
- Sesgos conocidos: no se documentan en la model card; al derivar de un modelo base entrenado predominantemente en ingles y ajustarse en coreano, pueden persistir sesgos culturales y linguisticos del corpus original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base Qwen4 y de los datasets de entrenamiento no detallados.
- El checkpoint nativo FP8/BF16 de ~57 GB requiere hardware de gama alta; no se documentan cuantizaciones alternativas (GGUF, AWQ, GPTQ) para entornos con menos VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- El repositorio incluye un informe tecnico en PDF (`SOLON_QWEN4_35B_COMPLETE_REPORT.pdf`) que no se ha podido verificar en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TOTORONG/Solon_Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Informe tecnico y de reproduccion (PDF): https://huggingface.co/TOTORONG/Solon_Qwen4-35B-A3B-FP8/blob/main/SOLON_QWEN4_35B_COMPLETE_REPORT.pdf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
