# WUrbane/vartrace-coverage-130m

## Resumen

VarTrace coverage 130m es un repositorio de modelos de lenguaje de 130 millones de parámetros publicados por el usuario WUrbane en Hugging Face. No se trata de un modelo único, sino de un conjunto de ocho variantes fine-tuned organizadas en subcarpetas, cada una con su propia model card y un fichero `EXPORT.json` que documenta hiperparámetros, hashes y modelo base. Todas las variantes parten de modelos preentrenados de la serie `OptimizerStudy/adamw_*` o `OptimizerStudy/muon_*` y se diferencian en el optimizador de fine-tuning (AdamW o Muon), la variante de datos (anchor_cov, anchor_unc, perm_cov, perm_unc) y la tasa de aprendizaje.

El interés del repositorio es fundamentalmente experimental: compara el efecto de distintos optimizadores y variantes de cobertura en un modelo pequeño de 130M, con 682 pasos de fine-tuning, precisión tf32 y entrenamiento sobre GPUs H100. El tamaño del repositorio es de 8,5 GB, lo que refleja que contiene las ocho variantes completas en formato safetensors. La información pública disponible es muy escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni datos de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM, inferida por el uso de `AutoModelForCausalLM`; detalles internos no disponibles) |
| Parámetros totales | 130 millones (según el nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Variantes incluidas | 8 subcarpetas (adamw/muon × anchor_cov/anchor_unc/perm_cov/perm_unc) |
| Pasos de fine-tuning | 682 |
| Precisión de matmul | tf32 |
| Clase de host de entrenamiento | h100 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer decoder-only para generación de texto causal, a juzgar por la carga mediante `AutoModelForCausalLM`. El tamaño de 130M parámetros lo sitúa en la categoría de modelos pequeños, adecuados para experimentación y despliegue en hardware modesto. No se dispone de información sobre el número de capas, dimensiones de atención, cabezas o función de activación.

El entrenamiento consta de dos fases: un preentrenamiento previo (realizado por el proyecto `OptimizerStudy` con AdamW o Muon) y un fine-tuning posterior de 682 pasos sobre el que se centra este repositorio. Las ocho variantes cruzan dos optimizadores de fine-tuning (AdamW con LR 1e-4 y Muon con LR 1e-3) con cuatro variantes de datos o configuración (anchor_cov, anchor_unc, perm_cov, perm_unc), manteniendo la rotación k0 y la semilla 20261022. No se documentan el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto causal mediante `AutoModelForCausalLM` y `AutoTokenizer` de la librería transformers.
- Fine-tuning experimental comparativo entre optimizadores AdamW y Muon.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas, visión o tool calling: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.

## Casos de uso

- Investigación sobre optimizadores: el repositorio permite comparar directamente AdamW frente a Muon en un mismo modelo base y presupuesto de pasos (682), lo que resulta útil para estudiar convergencia y estabilidad en modelos de 130M.
- Experimentos de cobertura de datos: las variantes anchor_cov, anchor_unc, perm_cov y perm_unc permiten analizar cómo distintas estrategias de selección o permutación de datos afectan al fine-tuning.
- Reproducibilidad de experimentos: cada subcarpeta incluye un `EXPORT.json` con hiperparámetros, hashes y modelo base, lo que facilita replicar resultados en entornos de investigación.
- Prototipado de pipelines de transformers: al ser un modelo pequeño y compatible con la API estándar de transformers, sirve para validar código de carga, tokenización e inferencia antes de escalar a modelos mayores.
- Evaluación de precisión tf32 en H100: el repositorio documenta el uso de tf32 y clase de host h100, útil para estudios de rendimiento y precisión numérica en GPUs Hopper.
- Base para fine-tuning posterior: al ser modelos de 130M, pueden servir como punto de partida para tareas específicas de bajo coste computacional, siempre que se verifique la licencia y la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 130M en fp32 se estiman aproximadamente 0,5 GB de pesos más overhead, y en fp16/bf16 alrededor de 0,26 GB, aunque no está confirmado por el autor.
- GPU recomendadas: el entrenamiento se realizó en H100 (clase de host documentada); para inferencia no se especifican GPU.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con al menos 1-2 GB de VRAM, dado el tamaño de 130M, aunque no está documentado.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VarTrace coverage 130m | 130M | no disponible | no disponible | Hugging Face (8 variantes) |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |
| OPT-125M | 125M | 2048 tokens | MIT | Hugging Face |

La comparativa se limita a modelos de tamaño similar; no hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La información pública es mínima: no hay licencia, idiomas, pipeline ni benchmarks declarados, lo que impide evaluar su idoneidad para producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-11-22; no hay evidencia de uso o validación por la comunidad.
- No se documenta el dataset de entrenamiento ni el modelo base exacto más allá de las referencias `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*`.
- Al ser un modelo de 130M, es previsible una capacidad limitada de razonamiento, conocimiento factual y generación de código, aunque no hay datos que lo confirmen.
- Riesgo de alucinación: no evaluado; en modelos pequeños de esta escala suele ser elevado.
- Restricciones de licencia para uso comercial: desconocidas, ya que no se especifica licencia.
- El tamaño del repositorio (8,5 GB) incluye ocho variantes completas, lo que puede complicar la descarga y el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/WUrbane/vartrace-coverage-130m
- Modelos base referenciados (no verificados): `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*` en Hugging Face.
