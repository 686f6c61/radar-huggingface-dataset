# SparseMindAI/Qwen3.8-27B-SMAI-Sparse-24-V1

## Resumen
Qwen3.8-27B-SMAI-Sparse-24-V1 es una variante con dispersidad semi-estructurada 2:4 del modelo base Qwen3.8-27B, publicada por SparseMindAI. A diferencia de un pruneado one-shot, la máscara de dispersidad se aprende durante el entrenamiento mediante Cannistraci–Hebb Training (CHT), un método de entrenamiento disperso dinámico desarrollado por el profesor Carlo Cannistraci (Tsinghua University, fundador de SparseMind). El resultado conserva únicamente dos de cada cuatro pesos (50 % de dispersidad) con una calidad de texto cercana al modelo denso.

El modelo tiene 27.356.728.560 parámetros en pesos completos según los metadatos del Hub y ocupa 54,7 GB en safetensors BF16. Los tags del repositorio indican pipeline `text-generation` e incluyen `image-text-to-text` y `qwen3_5`/`qwen3.8`, aunque la model card no documenta capacidades de visión ni la longitud de contexto. Es relevante ahora porque demuestra que el entrenamiento disperso desde el inicio (sparse-to-sparse) puede superar al pruneado posterior en perplexidad manteniendo una aceleración real de prefill de 1,30–1,36× sobre kernels 2:4 de cuSPARSELt.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card pública; los datos que no aparecen se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8 (etiqueta `qwen3_5`/`qwen3.8` en el Hub) con dispersidad semi-estructurada 2:4 en capas lineales |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles en el repositorio (pesos publicados en BF16 safetensors; compatible con cuantizacion posterior mediante herramientas estándar) |
| Idiomas soportados | no disponibles (la evaluacion cubre ingles y chino) |
| Licencia | no disponible (la model card indica "Follows the base model card") |
| Formato de pesos | safetensors (BF16), ~54,7 GB |
| Dispersidad | 2:4 semi-estructurada (N:M = 2:4), 50 % de pesos eliminados |
| Libreria | transformers |
| Estado del repositorio | Repositorio privado; requiere `hf auth login` con acceso de lectura |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.8-27B y aplica una restricción de dispersidad 2:4 en las matrices de pesos: por cada grupo de cuatro pesos se conservan como máximo dos no nulos. El entrenamiento se divide en cuatro fases: (1) pruneado one-shot con SparseGPT usando activaciones de calibración y reconstrucción aproximada de segundo orden como línea base; (2) CHT (Cannistraci–Hebb Training), que aprende la máscara en lugar de fijarla, con puntuaciones de conectividad inspiradas en biología (CH2-L3n) que cada 100 pasos identifican conexiones débiles a podar y conexiones dormidas a regenerar, mientras los gradientes con aceleración de Nesterov y estado de optimizador adaptativo actualizan los pesos supervivientes (el estado se reinicia para las conexiones regeneradas); (3) SFT (ajuste por instrucciones); y (4) recuperación final con la máscara aprendida congelada para que los pesos retenidos se adapten plenamente a la red dispersa.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset. Sí documenta que la inferencia acelera el prefill mediante kernels cuSPARSELt 2:4 frente a BF16 denso, con una mejora media de latencia del 24,4 % en H20.

## Capacidades
- Generación de texto conversacional con plantilla de chat (`apply_chat_template`), incluyendo la opción `enable_thinking=False` en el ejemplo de la model card.
- Razonamiento y matemáticas: la evaluación incluye AIME 2026 y GSM8K (inglés y chino).
- Conocimiento general y de dominio: evaluado en MMLU-Pro (inglés) y C-Eval (chino).
- Seguimiento de instrucciones: evaluado en COIG-CQIA (chino) y diálogo en SmolTalk (inglés).
- Capacidad multilingüe inglés/chino evidenciada por el conjunto de evaluación; el resto de idiomas no está documentado.
- Los tags del Hub incluyen `image-text-to-text`, pero la model card no describe ni valida capacidades de visión.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.

## Casos de uso
- Servicio de chat e instrucciones en inglés y chino: el modelo está ajustado con SFT y evaluado en COIG-CQIA y SmolTalk con perplexidad inferior a la del denso, por lo que es adecuado para asistentes conversacionales con cargas de prefill intensivas.
- Razonamiento matemático y resolución de problemas: las ganancias de perplexidad en GSM8K (+6,3 %) y AIME 2026 (+67,6 %) lo hacen útil para tutores o pipelines de verificación aritmética en producción.
- Despliegue con restricciones de potencia: el prefill 1,32× más rápido y la latencia 23–27 % menor implican un ahorro de energía equivalente, relevante en inferencia en borde o centros de datos con presupuesto energético ajustado.
- Prototipado de métodos de compresión: al ser una publicación de investigación, sirve como referencia reproducible para comparar SparseGPT one-shot frente a entrenamiento disperso dinámico en tareas de recuperación de calidad.
- Evaluación de kernels cuSPARSELt 2:4: útil para ingenieros que quieran medir el rendimiento real de kernels dispersos frente a BF16 denso en su propio hardware y longitudes de entrada.
- Investigación sobre entrenamiento sparse-to-sparse: la combinación CHT + SFT + máscara congelada es un protocolo completo que puede replicarse en modelos de otros tamaños.

## Benchmarks y rendimiento

Los resultados publicados son de perplexidad (menor es mejor); no se han publicado métricas de precisión estándar como MMLU, HumanEval o GSM8K accuracy.

| Dataset | Categoria | Dense | SparseGPT | SMAI | vs Dense |
|---|---|---:|---:|---:|---:|
| MMLU-Pro | Conocimiento (EN) | 3,4678 | 7,0833 | 4,5232 | −30,4 % |
| C-Eval | Conocimiento (ZH) | 1,7544 | 2,3361 | 1,9849 | −13,1 % |
| AIME 2026 | Matematicas (held-out) | 5,4178 | 6,1616 | 1,7539 | +67,6 % |
| English | Texto general | 10,5276 | 13,3043 | 11,1385 | −5,8 % |
| Chinese | Texto general | 12,6189 | 17,2892 | 14,7257 | −16,7 % |
| COIG-CQIA | Instrucciones (ZH) | 19,3784 | 16,2977 | 13,3273 | +31,2 % |
| SmolTalk | Dialogo (EN) | 2,1589 | 2,2268 | 1,9671 | +8,9 % |
| GSM8K EN | Problemas (EN) | 1,9645 | 2,4309 | 1,8405 | +6,3 % |
| GSM8K ZH | Problemas (ZH) | 1,9642 | 2,4304 | 1,8401 | +6,3 % |
| Media | — | — | — | — | +6,0 % |

Latencia de prefill medida en H20 (cuSPARSELt 2:4 frente a BF16 denso, mediana sincronizada):

| Tokens de entrada × batch | Dense (ms) | SMAI (ms) | Speedup | Reduccion de latencia |
|---|---:|---:|---:|---:|
| 2.048 × 1 | 837,0 | 636,1 | 1,32× | 24,0 % |
| 4.096 × 1 | 1.657,6 | 1.264,0 | 1,31× | 23,7 % |
| 512 × 4 | 816,2 | 626,8 | 1,30× | 23,2 % |
| 2.048 × 4 | 3.174,5 | 2.330,5 | 1,36× | 26,6 % |
| Media | — | — | — | 24,4 % |

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 55 GB de pesos, más el estado de activaciones y KV cache; con `device_map="auto"` se necesita al menos una GPU de 80 GB o un conjunto multi-GPU.
- GPU recomendadas: H20 de 96 GB (hardware de referencia en los benchmarks de la model card), A100 80 GB, H100 80 GB.
- Compatibilidad con GPU de consumo: no cabe en tarjetas de 24 GB en BF16; sería necesaria cuantizacion a 8 o 4 bits (no publicada en el repositorio) o descarga en CPU con offload.
- Opciones de despliegue: `transformers` con `accelerate` (`device_map="auto"`) documentado en la model card; para kernels 2:4 se necesita cuSPARSELt (NVIDIA). No se documentan otros motores como vLLM, llama.cpp, Ollama o TGI; la compatibilidad con ellos no está garantizada dado el patrón disperso.
- Latencia y throughput: prefill de 636 ms para 2.048 tokens con batch 1 en H20 (1,32× frente al denso); no se publican métricas de decodificación ni throughput en tokens por segundo.
- Acceso al repositorio privado mediante `hf auth login` con permiso de lectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (perplexidad media de evaluacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-SMAI-Sparse-24-V1 | 27,36 B (50 % disperso 2:4) | no disponible | +6,0 % respecto al denso | no disponible | Repo privado con acceso por token |
| Qwen3.8-27B (denso) | 27 B | no disponible | referencia base | no disponible | Modelo base citado en la model card |
| SparseGPT sobre Qwen3.8-27B (2:4) | 27 B (50 % disperso) | no disponible | peor que denso en la mayoria de datasets | no disponible | Baseline reproducida en la model card |

No hay en la informacion disponible otros modelos sparse comparables de terceros (por ejemplo, variantes de Llama o Mistral con pruneado 2:4) con datos de perplexidad equiparables.

## Limitaciones y advertencias
- La licencia no está especificada en el repositorio y remite a la model card del modelo base Qwen3.8-27B; cualquier uso comercial requiere verificar primero las condiciones de la licencia base.
- El repositorio es privado: requiere autenticación con permisos de lectura y no es descargable de forma anónima.
- El modelo no es denso: si el motor de inferencia no dispone de kernels 2:4 (cuSPARSELt) o de soporte para máscaras sparse, se ejecutarán como BF16 densos con pérdida de la ventaja de velocidad.
- La perplexidad media mejora al denso (+6,0 %), pero empeora de forma apreciable en MMLU-Pro (−30,4 %), inglés general (−5,8 %) y chino general (−16,7 %); no debe asumirse calidad equivalente en todas las tareas.
- No se publican resultados de precisión en benchmarks estándar (MMLU accuracy, HumanEval, GSM8K exact-match); la evaluación se limita a perplexidad, por lo que el riesgo de alucinación y calidad real en tareas agénticas o de código no está cuantificado.
- Idiomas distintos de inglés y chino no están documentados.
- Las capacidades de visión sugeridas por el tag `image-text-to-text` no están descritas ni verificadas.
- El ejemplo de la model card tiene un `model_id` desactualizado (`Qwen3.5-27B-SMAI-Sparse-24-V1`); el identificador correcto del repositorio es `SparseMindAI/Qwen3.8-27B-SMAI-Sparse-24-V1`.
- Los benchmarks se realizaron en una única GPU H20 y con cuSPARSELt; el comportamiento en otros aceleradores o con cuantización no está medido.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SparseMindAI/Qwen3.8-27B-SMAI-Sparse-24-V1
- Sitio oficial de SparseMind: https://www.sparsemind.ai/
- Publicación sobre Cannistraci–Hebb Training: no disponible
- Paper de SparseGPT (baseline de pruneado one-shot): no disponible en la información proporcionada
- Documentación de NVIDIA cuSPARSELt (kernels 2:4): no disponible en la información proporcionada
