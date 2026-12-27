# qilun-ai/job-department-classifier-v2

## Resumen

Job Department Classifier v2 es un modelo de clasificación de texto multilingüe desarrollado por qilun-ai que asigna una oferta de empleo a una de 38 subdepartamentos agrupados en 14 departamentos. Se construye como un estudiante mmBERT-base destilado mediante destilación de conocimiento multiarquitectura a partir de un ensamblado de cuatro profesores (~1,7B parámetros combinados), y se distribuye como un modelo ONNX cuantizado de 239,3 MB optimizado para inferencia en CPU.

El modelo se entrenó sobre 51.310 ofertas etiquetadas (que cubren las 38/38 clases y unas 10.170 empresas) junto con 54.081 ofertas sin etiquetar puntuadas por los profesores. Frente a su versión v1, incorpora 16.823 ofertas adicionales con licencia MIT procedentes de 9.949 empresas nuevas, lo que reduce sesgos de dominio en verticales como Retail y Healthcare, y añade una receta de entrenamiento con ponderación de clases desacoplada, ajuste de logits, cabeza auxiliar de 14 departamentos y dropout de metadatos.

Su relevancia radica en que alcanza una precisión de 82,05% en clasificación de 38 vías sobre empresas nunca vistas, prácticamente al nivel de encoders grandes de 434-600M de parámetros (DeBERTa-v3-large, ettin-encoder-400m, Qwen3-Embedding-0.6B), pero con un cuerpo transformer de ~110M parámetros activos, multilingüe y entre 2,5 y 4 veces más rápido en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base) destilado, exportado a ONNX |
| Parametros totales | 307M (cuerpo transformer ~110M activo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana; longitud de entrada de inferencia max_len = 320 tokens |
| Tipos de cuantizacion | ONNX weight-only: MatMul 8 bits simetrico (MatMulNBits) + embeddings 4 bits asimetrico (Gather), block size 32 |
| Idiomas soportados | Multilingue (vocabulario de 256k tokens) |
| Licencia | agent-hire-model-license (categoria: other) |
| Formato de pesos | ONNX (model_w4.onnx, 239,3 MB) + tokenizer.json + labels.json + parity.json |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base como estudiante y se destila desde un ensamblado de cuatro profesores con arquitecturas distintas: mmBERT-base, ModernBERT-large, DeBERTa-v3-large y Qwen3-Embedding-0.6B, que suman aproximadamente 1,7B parámetros y alcanzan un 84,28% de precisión en empresas no vistas. La destilación se realizó en dos etapas: la primera con modelos base (ModernBERT-base, mDeBERTa-v3-base, bge-m3, DeBERTa-v3-base) y la segunda con profesores de mayor tamaño; el estudiante final conserva la naturaleza multilingüe de mmBERT.

Los datos de entrenamiento comprenden 51.310 ofertas etiquetadas y 54.081 ofertas sin etiquetar puntuadas por los profesores, además de 16.823 ofertas con licencia MIT de 9.949 empresas nuevas incorporadas en la etapa 2. La receta incluye ponderación de clases desacoplada, ajuste de logits, una cabeza auxiliar de 14 departamentos, dropout de metadatos del 35% para departamento y del 50% para empresa, y pesos EMA con anillado coseno completo. El formato de entrada concatena campos no vacíos con " <eos> ": título (hasta 160 caracteres), etiqueta de departamento de la empresa (hasta 80), nombre de la empresa (hasta 60) y extracto de la descripción (hasta 700), con longitud máxima de 320 tokens.

## Capacidades

- Clasificación de texto multilingüe en 38 subdepartamentos y 14 departamentos.
- Clasificación auxiliar de 14 departamentos mediante cabeza secundaria.
- Resistencia a la ausencia de metadatos: rendimiento de 80,27% de precisión sin metadatos de empresa o departamento.
- Top-2 de 92,60% sobre empresas no vistas, útil para desambiguación con revisión humana.
- Inferencia en CPU mediante ONNX Runtime con paridad del 98,25% respecto a fp32.
- Manejo de vocabulario multilingüe de 256k tokens.
- Soporte de entrada estructurada en cuatro campos con separador <eos>.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación masiva de ofertas en portales de empleo: el modelo asigna cada oferta a uno de los 38 subdepartamentos en CPU, lo que permite procesar lotes grandes sin GPU gracias al ONNX de 239,3 MB y a la ventana de 320 tokens.
- Enrutamiento de candidatos y vacantes: con un Top-2 del 92,60% sobre empresas no vistas, se pueden dirigir ofertas a dos departamentos candidatos y resolver la ambigüedad con reglas de negocio o revisión humana.
- Normalización de taxonomías de empleo: unificar categorías internas dispares de distintos clientes o países aprovechando la naturaleza multilingüe del modelo base.
- Enriquecimiento de datasets de investigación: etiquetar automáticamente corpus de ofertas sin etiquetar, como los 54.081 ejemplos usados en el propio entrenamiento, para construir conjuntos de datos etiquetados a bajo coste.
- Filtrado de ofertas para bolsas de empleo o agregadores: descartar o priorizar ofertas por departamento antes de la indexación, con inferencia en CPU integrada en pipelines de ingestión.
- Detección de verticales emergentes: analizar la distribución de departamentos por empresa o región para identificar sectores en crecimiento mediante la cabeza auxiliar de 14 departamentos.
- Clasificación en entornos sin GPU: servicios en contenedores ligeros o funciones serverless donde el presupuesto de cómputo es reducido y se requiere latencia baja en CPU.

## Benchmarks y rendimiento

Evaluación estricta con 0% de solapamiento de empresas (group_fold 2, 45 empresas nunca vistas, n = 2.418, 38/38 clases):

| Modelo | Parametros / Idioma | Precision 38 vias | Top-2 | Dept (14) | Precision tecnica | Sin metadatos | SWE < 0.3 |
|---|---|---:|---:|---:|---:|---:|---:|
| v1 shipped recipe (group_f2_legacy) | 307M (Multi) | 79,82% | 89,83% | 86,31% | 82,12% | 77,46% | 19 |
| ModernBERT-base (Stage 1) | 149M (EN) | 77,83% | — | 85,28% | 80,73% | — | 3 |
| mDeBERTa-v3-base (Stage 1) | 278M (Multi) | 78,91% | 88,88% | 86,72% | 80,87% | 77,67% | 1 |
| BAAI/bge-m3 (Stage 1) | 568M (Multi) | 80,02% | 92,31% | 86,31% | 82,82% | 78,25% | 2 |
| DeBERTa-v3-base (Stage 1) | 184M (EN) | 80,31% | 90,57% | 87,18% | 81,84% | 78,25% | 3 |
| mmBERT-base (Stage 2, undistilled) | 307M (Multi) | 80,73% | 91,07% | 86,81% | 82,96% | 77,96% | 6 |
| ModernBERT-large (Stage 2 teacher) | 395M (EN) | 81,35% | 91,56% | 87,88% | 83,80% | 78,95% | 3 |
| DeBERTa-v3-large (Stage 2 teacher) | 434M (EN) | 82,09% | 92,31% | 88,79% | 83,24% | 80,31% | 0 |
| jhu-clsp/ettin-encoder-400m (Stage 2) | 395M (EN) | 82,13% | 92,18% | 88,21% | 83,52% | 79,69% | 0 |
| Qwen/Qwen3-Embedding-0.6B (Stage 2 teacher) | 600M (Multi) | 82,13% | 92,80% | 88,21% | 84,78% | 80,65% | 0 |
| **v2 Distilled Student (este modelo)** | **307M (~110M body, Multi)** | **82,05%** | **92,60%** | **87,92%** | **83,52%** | **80,27%** | 6 |
| Ensamblado de 4 profesores (referencia) | ~1,7B (4 modelos) | 84,28% | 94,04% | 89,74% | — | — | — |

Ganancias por expansion de dominio en la etapa 2:

| Retencion de empresa o vertical no vista | Antes (sin datos Stage 2) | Con datos Stage 2 (+16,8k MIT) | Ganancia |
|---|---:|---:|---:|
| Target Retail (group_fold 0, n = 2.419) | 68,21% | 89,87% (Top-2 96,69%, sin metadatos 89,42%) | +21,66 pts |
| Providence Healthcare (group_fold 1, n = 2.431) | 64,74% | 77,26% (Top-2 94,25%, sin metadatos 75,49%) | +12,52 pts |

Paridad de cuantizacion ONNX (n = 400, CPU ONNX Runtime):

| Variante | Tamano | Concordancia vs. fp32 | Diferencia media abs. de logits | Top-2 | Dept14 | SWE < 0.3 |
|---|---:|---:|---:|---:|---:|---:|
| fp32 ONNX | 1.171,6 MB | 100,0% | 0,0000 | 99,25% | 97,00% | 0 |
| 8-bit MatMul + 4-bit Gather (model_w4.onnx) | 239,3 MB | 98,25% | 0,0300 | 98,75% | 96,50% | 0 |

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; el artefacto distribuido pesa 239,3 MB (8-bit MatMul + 4-bit Gather) y la variante fp32 pesa 1.171,6 MB.
- No requiere GPU: disenado explicitamente para inferencia rapida en CPU (mas de 2,5-4 veces mas rapido que profesores de 434-600M, segun el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; al ser un clasificador de encoder de ~110M de cuerpo activo, cualquier GPU consumer puede ejecutarlo, aunque la informacion no detalla cifras.
- Cabe en cualquier GPU consumer y en entornos sin GPU (contenedores, serverless), al ser un modelo de clasificacion de 239,3 MB.
- Opciones de despliegue: ONNX Runtime (recomendado); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible (el autor afirma ser 2,5-4 veces mas rapido que modelos de 434-600M en CPU).

## Comparativa con modelos similares

| Modelo | Parametros / Idioma | Precision 38 vias | Top-2 | Dept (14) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Job Department Classifier v2 (este modelo) | 307M (~110M activo), multilingue | 82,05% | 92,60% | 87,92% | agent-hire-model-license (other) | ONNX en Hugging Face |
| DeBERTa-v3-large (profesor, Stage 2) | 434M, ingles | 82,09% | 92,31% | 88,79% | MIT | Hugging Face |
| jhu-clsp/ettin-encoder-400m (Stage 2) | 395M, ingles | 82,13% | 92,18% | 88,21% | no disponible | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B (profesor, Stage 2) | 600M, multilingue | 82,13% | 92,80% | 88,21% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia "agent-hire-model-license" bajo categoria "other": es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia estandar tipo MIT o Apache.
- Riesgo de alucinacion inherente a la clasificacion: el modelo puede asignar departamentos incorrectos en ofertas atipicas o ambiguas, con un 6 de casos SWE por debajo de 0,3 de confianza.
- Limitacion de longitud: la entrada se trunca a 320 tokens, por lo que ofertas muy largas o con descripciones detalladas pueden perder informacion relevante.
- Dependencia de metadatos: aunque el rendimiento sin metadatos es de 80,27%, la precision mejora cuando estan disponibles el nombre de la empresa y la etiqueta de departamento.
- Sesgos de dominio: aunque la etapa 2 mejoro Retail (+21,66 pts) y Healthcare (+12,52 pts), la brecha en Healthcare (77,26%) sigue siendo notable frente a otras verticales, lo que sugiere posible infrarrepresentacion residual.
- La evaluacion se realizo sobre un conjunto de 45 empresas no vistas; comunidades mas amplias o verticales no representadas en el entrenamiento pueden presentar precision inferior a la reportada.
- La cuantizacion presentada (98,25% de concordancia) no puede alcanzar el rendimiento fp32; para aplicaciones sensibles a errores de clasificacion debe considerarse la variante fp32 de 1.171,6 MB.
- No se documentan sesgos linguisticos especificos por idioma dentro del soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qilun-ai/job-department-classifier-v2
- Version anterior v1: https://huggingface.co/qilun-ai/job-department-classifier
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Licencia: archivo LICENSE dentro del repositorio del modelo
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada
