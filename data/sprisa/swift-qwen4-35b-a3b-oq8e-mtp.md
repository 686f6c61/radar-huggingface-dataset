# sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp

## Resumen
Swift-Qwen4-35B-A3B-oQ8e-mtp es una cuantización de 8 bits en formato MLX affine del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune orientado a razonamiento eficiente de Qwen/Qwen4-35B-A3B. Lo publica el usuario sprisa y está pensado para ejecutarse en Apple Silicon mediante el runtime oMLX (probado con la versión 0.8.6rc2), aunque al ser formato MLX estándar puede cargarse en cualquier runtime MLX compatible con Qwen4.

El paquete incluye el modelo de lenguaje, el embedding de n-gramas, el codificador de visión y la cabeza de predicción multi-token (MTP), lo que habilita decodificación especulativa Lightning MTP en oMLX. La arquitectura subyacente es un MoE (tag `qwen4_moe`) con 35B de parámetros totales y 3B activos, según el nombre del modelo. El pipeline declarado es image-text-to-text, por lo que soporta entrada multimodal de imagen y texto.

Su relevancia radica en que reduce el peso en disco a 62,1 GB y la memoria en carga a 38,1 GB con la opción SSD N-gram Offload activada (61,1 GB sin ella), manteniendo una divergencia KL de solo 0,023 frente a BF16. Es una de las cinco builds publicadas por sprisa y la única en formato MLX estándar, lo que la hace compatible fuera de oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (tag `qwen4_moe`), con codificador de visión y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits affine (nivel oQ8, precisión oQe enhanced) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX affine, librería `mlx`) |

## Arquitectura y entrenamiento
El modelo es una cuantización del fine-tune ukisai/Swift-Qwen4-35B-A3B, que a su vez parte de Qwen/Qwen4-35B-A3B. La arquitectura es un MoE con 35B de parámetros totales y 3B activos, con codificador de visión integrado y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. El modelo incluye además una tabla de n-gramas de 23,0 GB que puede mantenerse en SSD mediante la opción SSD N-gram Offload de oMLX.

El proceso de cuantización se realizó con la herramienta oQ de oMLX v0.8.6rc2, nivel oQ8 y precisión oQe (enhanced), partiendo de los pesos BF16 del modelo fuente. La matriz de importancia se calibró con el conjunto `oqe_code_multilingual` (384 muestras de 512 tokens), activando 31.473 de 31.488 expertos enrutados (99,95%). El refinamiento por error de salida reajustó 725 tensores y redujo el error ponderado por Hessiano un 9,7%. La cabeza MTP se mantiene a 8 bits; como Swift conserva la cabeza MTP del modelo base sin cambios, la tasa de aceptación de borradores puede ser algo inferior a la del modelo base.

## Capacidades
- Generación de texto y razonamiento, con modo de razonamiento configurable (el modelo fuente se evaluó con esfuerzo `xhigh`).
- Entrada multimodal image-text-to-text mediante el codificador de visión incluido.
- Decodificación especulativa MTP (Lightning MTP) en oMLX, que acelera la generación.
- Soporte de etiquetas think para modos de razonamiento extendido.
- Capacidades multilingües: no disponibles de forma explícita, aunque el conjunto de calibración se denomina `oqe_code_multilingual`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso
- Razonamiento científico y preguntas de dominio experto: el modelo alcanza un 86,36% en GPQA-Diamond con una sola semilla, por lo que es adecuado para asistentes de investigación que requieren cadenas de razonamiento largas (media de 5.369 tokens de salida).
- Asistencia de código en local sobre Apple Silicon: la cuantización de 8 bits mantiene una KL de 0,025 en código Python, lo que permite usarlo como asistente de programación en un Mac con 96 GB de memoria unificada sin depender de la nube.
- Análisis de imágenes con descripción textual: al incluir el codificador de visión, puede emplearse en tareas de image-text-to-text como descripción de capturas, extracción de información de documentos escaneados o moderación visual.
- Despliegue con memoria limitada: con SSD N-gram Offload activado necesita solo 38,1 GB de memoria, lo que lo hace viable en equipos Apple Silicon de 48 GB o 64 GB para prototipado y desarrollo.
- Evaluación comparativa de cuantizaciones: al ser formato MLX estándar y publicar métricas de KL y GPQA, sirve como referencia para medir el impacto de la cuantización en pipelines de investigación.
- Generación de texto de propósito general con razonamiento eficiente: el fine-tune Swift está orientado a reducir tokens de razonamiento manteniendo precisión, útil en aplicaciones donde el coste por token importa.
- Decodificación especulativa en producción local: la cabeza MTP incluida permite acelerar la inferencia en oMLX sin necesidad de un modelo borrador separado.

## Benchmarks y rendimiento

GPQA-Diamond (harness de UkisAI, esfuerzo `xhigh`, temperatura 1.0, top_p 0.95, top_k 20, límite de 100k tokens de salida; las builds de sprisa con una sola semilla, 198 preguntas, error estándar de ±2,5 puntos):

| Cuantización | Tamaño | GPQA-Diamond | Tokens medios | Tokens mediana |
|---|---|---|---|---|
| sprisa oQ6h-ngram (1 semilla) | 66,7 GiB | 87,88% | 5.627 | 1.191 |
| BF16 (UkisAI, 5 semillas) | 105,1 GiB | 87,17% | 5.702 | 980 |
| oQ8e (este modelo, 1 semilla) | 57,8 GiB | 86,36% | 5.369 | 1.140 |
| GGUF Q8_0 (UkisAI, 5 semillas) | 55,9 GiB | 85,96% | 5.650 | 1.026 |
| sprisa oQ6h (1 semilla) | 45,2 GiB | 85,86% | 6.254 | 967 |
| GGUF Q4_K_M (UkisAI, 5 semillas) | 33,6 GiB | 83,94% | 5.903 | 1.043 |

Divergencia KL frente a BF16 sobre 32.768 tokens retenidos (8 archivos de la biblioteca estándar de Python y 8 artículos de WikiText-2, 2.048 tokens cada uno; perplejidad BF16 de 2,971):

| Build | Tamaño en disco | KL medio código | KL medio prosa | KL medio total | KL p99 | Concordancia top-1 | Perplejidad |
|---|---|---|---|---|---|---|---|
| oQ8e (este modelo) | 62,1 GB | 0,025 | 0,021 | 0,023 | 0,36 | no disponible (dato truncado en la model card) | no disponible (dato truncado en la model card) |

## Requisitos de hardware
- Memoria en carga: 38,1 GB con SSD N-gram Offload activado (medido); 61,1 GB con la tabla de n-gramas en memoria (medido). El KV cache y los buffers de runtime se suman a estas cifras.
- Tamaño en disco: 62,1 GB.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones se realizaron en un M5 Ultra de 96 GB. No hay datos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no hay información sobre GPUs de consumo NVIDIA; en Apple Silicon requiere al menos 48 GB de memoria unificada para funcionar con offload activado.
- Opciones de despliegue: oMLX 0.8.6rc2 (probado); cualquier runtime MLX que soporte Qwen4 (formato MLX affine estándar). No compatible con llama.cpp, vLLM ni TGI según la información disponible.
- Latencia y throughput: no disponibles.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

## Comparativa con modelos similares

| Build | Disco | Memoria (offload on) | Memoria (offload off) | KL frente a BF16 | Runtime |
|---|---|---|---|---|---|
| oQ8e (este modelo) | 62,1 GB | 38,1 GB | 61,1 GB | 0,023 | MLX estándar |
| oQ6h-ngram | 71,6 GB | 30,1 GB | 71,1 GB | 0,024 | oMLX 0.8.6rc2+ |
| oQ6h | 48,5 GB | 30,1 GB | 48,1 GB | 0,026 | oMLX 0.8.6rc2+ |
| oQ3h-ngram | 59,0 GB | 17,8 GB | 58,8 GB | 0,089 | oMLX 0.8.6rc2+ |
| oQ3h | 30,9 GB | 17,8 GB | 30,6 GB | 0,097 | oMLX 0.8.6rc2+ |

Frente a GGUF Q8_0 (55,9 GiB, 85,96% en GPQA-Diamond, 5 semillas) y GGUF Q4_K_M (33,6 GiB, 83,94%), este modelo ofrece una precisión comparable o superior con un formato nativo de MLX. La build oQ6h-ngram es la recomendada por el autor con offload activado por su menor uso de memoria (30,1 GB) y menor deriva (0,024); oQ3h-ngram es la opción para entornos muy ajustados de memoria (17,8 GB). Este modelo oQ8e es la opción con menor deriva y la única que funciona fuera de oMLX.

## Limitaciones y advertencias
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica riesgo de seguridad si no se audita.
- Solo funciona en runtimes MLX; no es compatible con llama.cpp, vLLM ni TGI según la información disponible.
- La cabeza MTP se mantiene sin cambios respecto al modelo base, por lo que la aceptación de borradores en decodificación especulativa puede ser inferior a la del modelo base.
- Los benchmarks de GPQA-Diamond de este modelo se ejecutaron con una sola semilla (198 preguntas), con error estándar de ±2,5 puntos, por lo que las comparaciones con resultados de 5 semillas deben tomarse con cautela.
- La tabla de n-gramas ocupa 23,0 GB; sin SSD N-gram Offload la memoria en carga sube a 61,1 GB, más KV cache y buffers.
- Idiomas soportados no disponibles; la model card no detalla cobertura lingüística.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el fine-tune fuente deben verificarse por separado.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y está marcado como no verificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Copia MLX 8bit usada para medir sensibilidad: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Build oQ6h-ngram: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp
- Build oQ6h: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp
- Build oQ3h-ngram: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-ngram-mtp
- Build oQ3h: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Harness de benchmarks de UkisAI: https://github.com/UkisAI/Benchmark_configs
