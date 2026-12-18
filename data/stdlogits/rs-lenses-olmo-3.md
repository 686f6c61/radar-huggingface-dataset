# stdlogits/rs-lenses-olmo-3

## Resumen

`stdlogits/rs-lenses-olmo-3` no es un modelo de lenguaje en sentido estricto, sino un paquete de lentes lineales de interpretabilidad (R-lens y S-lens) ajustadas sobre la familia OLMo 3 7B de AI2. El repositorio contiene matrices de proyección por capa que permiten mapear vectores internos del modelo (salidas de capa, entradas de MLP, embeddings) a distribuciones de tokens, tanto hacia delante (qué predice el modelo a partir de una activación) como hacia atrás (qué entradas producen una activación dada). Se distribuyen lentes para el modelo base `Olmo-3-1025-7B` y para los seis checkpoints de sus dos líneas de post-entrenamiento (Instruct y Think, en sus fases SFT, DPO y final).

La relevancia reside en que permite analizar de forma sistemática la evolución interna de OLMo 3 a lo largo del post-entrenamiento: al disponer de lentes por checkpoint, se puede seguir cómo cambian las representaciones de neuronas MLP y cabezas de atención entre la fase base, SFT y DPO. Las lentes se ajustan con un único estimador sobre el mismo corpus de 1.000 documentos web, y el repositorio ocupa 60,1 GB en total, con ficheros de 2,1 GB por modelo (67 MB por capa para un modelo de anchura 4.096 y 32 capas).

El proyecto se complementa con el dataset `stdlogits/neuron-lens-olmo-3`, que contiene las lecturas de cada neurona MLP y cabeza de atención de estos modelos a través de las lentes, y con el código y la metodología publicados en GitHub bajo la referencia arXiv:2508.21258.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (matrices por capa) sobre modelos transformer OLMo 3 7B; no es un modelo generativo |
| Parametros totales | No disponible (el artefacto son matrices de proyección `[d, d]` por capa; el modelo base subyacente tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo OLMo 3 subyacente) |
| Tipos de cuantizacion | No aplica; las matrices se distribuyen en fp32 |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Ficheros `.pt` (PyTorch) con diccionarios de matrices fp32 por capa |

## Arquitectura y entrenamiento

El paquete implementa dos familias de lentes lineales. La **R-lens** (`J[L]`) mapea la salida de la capa `L` (o la entrada de su MLP) al vector residual que entra en el último bloque, de modo que al aplicar la norm final y la matriz de unembedding `W_U` se obtiene una distribución sobre tokens: responde a "qué hace decir al modelo este vector". La **S-lens** (`K[L]`) hace el mapeo inverso, desde los embeddings de tokens hasta la entrada del MLP de la capa `L` (o su salida): responde a "qué entradas producen este vector". Ambas se ajustan con un único estimador sobre el mismo corpus de 1.000 documentos web, y los ficheros incluyen metadatos de procedencia con la diferencia split-half por capa como medida de fiabilidad (valores típicos entre 0,00 y 0,09).

Una particularidad técnica relevante es que OLMo 3 usa **post-norm**: solo normaliza la salida de las subcapas (`h + norm(attn(h))`), por lo que las cabezas y los MLP leen el residual directamente. Esto implica que, al no haber peso de norm de entrada, una fila de lectura se convierte en un vector en la métrica del residual con `γ = 1`. El repositorio incluye además ficheros `scale.pt` con la escala del residual (`in`, `mid`) por coordenada en la entrada de cada norm. La regla de lectura es: `out` lee salidas de MLP y entradas de atención; `mid` lee entradas de MLP y salidas de atención. El layout de `lens.pt` sigue el de `camilablank/workspace-lenses` (`J`, `n_prompts`, `source_layers`, `d_model`, `provenance`).

## Capacidades

- Lectura de vectores residuales por capa a distribuciones de tokens (R-lens) y lectura inversa de embeddings a activaciones internas (S-lens).
- Cobertura de 7 checkpoints de OLMo 3 7B: base, Instruct (SFT, DPO, final) y Think (SFT, DPO, final), lo que permite seguir la evolución de representaciones a lo largo del post-entrenamiento.
- Lectura de neuronas MLP individuales y cabezas de atención concretas (complementado por el dataset `stdlogits/neuron-lens-olmo-3`).
- Métricas de fiabilidad split-half por capa incluidas en los metadatos de procedencia.
- No es un modelo generativo: no realiza generación de texto, tool calling, agentes ni capacidades multilingües por sí mismo.

## Casos de uso

- **Análisis de mecanismos internos en investigación de interpretabilidad**: aplicar la R-lens a la salida de una capa concreta para obtener la distribución de tokens que el modelo "tiene en mente" antes de las capas finales, útil para estudiar circuitos y features.
- **Seguimiento del efecto del post-entrenamiento**: comparar las lecturas de una misma neurona o cabeza entre el checkpoint base, SFT y DPO para cuantificar cómo el ajuste modifica las representaciones internas.
- **Atribución de predicciones a entradas**: usar la S-lens para identificar qué tokens de entrada producen una activación dada en la capa `L`, como aproximación a atribución por gradiente o por integración.
- **Auditoría de sesgos y comportamientos**: inspeccionar qué tokens favorece el modelo en capas intermedias ante prompts sensibles, detectando asociaciones antes de que se materialicen en la salida final.
- **Depuración de fallos en producción**: ante una respuesta incorrecta de OLMo 3, leer las activaciones intermedias para localizar en qué capa se desvía la representación respecto a la trayectoria esperada.
- **Construcción de datasets de interpretabilidad**: combinar estas lentes con el dataset `neuron-lens-olmo-3` para entrenar clasificadores de activaciones o estudiar la selectividad de neuronas MLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye únicamente métricas de fiabilidad split-half por capa (diferencias entre 0,00 y 0,09 según capa y checkpoint), que no son benchmarks de rendimiento del modelo sino medidas de consistencia del ajuste de las lentes.

## Requisitos de hardware

- **Almacenamiento**: 60,1 GB para el repositorio completo; cada fichero de lente ocupa aproximadamente 2,1 GB (67 MB por capa para 32 capas y anchura 4.096).
- **VRAM para las lentes**: cargar un fichero completo en fp32 requiere unos 2,1 GB de VRAM; cargar solo una capa requiere 67 MB.
- **VRAM para el modelo OLMo 3 7B subyacente**: no disponible en la información proporcionada; como referencia general de un transformer de 7B en fp16 serían aproximadamente 14 GB, pero este dato no está confirmado en la documentación del repositorio.
- **GPU recomendadas**: no disponibles en la información proporcionada. Las lentes en sí caben en cualquier GPU consumer con 4 GB o más de VRAM; el modelo OLMo 3 7B requiere hardware acorde a su tamaño.
- **Opciones de despliegue**: no se documentan servidores de inferencia (vLLM, TGI, Ollama) porque no es un modelo generativo; el uso es mediante PyTorch y el código de `github.com/stdlogits/neuron-lens`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Proyecto | Modelo subyacente | Tipo de lente | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stdlogits/rs-lenses-olmo-3` | OLMo 3 7B (base, Instruct, Think) | R-lens y S-lens | CC-BY-4.0 | Hugging Face |
| `stdlogits/rs-lenses-qwen3` | Qwen3 | R-lens y S-lens | No disponible | Hugging Face |
| `stdlogits/rs-lenses-gemma-4` | Gemma 4 12B | R-lens y S-lens | No disponible | Hugging Face |
| `camilablank/workspace-lenses` | Varios | Layout de referencia para `lens.pt` | No disponible | Hugging Face |

La comparativa directa con otras lentes del mismo autor (Qwen3, Qwen3.5, Gemma 4 12B, Olmo Hybrid 7B, Olmicro, Pythia) muestra que este repositorio es el específico para la familia OLMo 3 7B y cubre 7 checkpoints, incluyendo las dos líneas de post-entrenamiento (Instruct y Think).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni ejecuta tareas de inferencia; su uso requiere el modelo OLMo 3 7B correspondiente cargado en paralelo.
- Las lentes se ajustan sobre un corpus fijo de 1.000 documentos web; su validez fuera de dominios similares no está garantizada.
- Las diferencias split-half por capa (hasta 0,09) indican que la fiabilidad del ajuste varía según la capa y el checkpoint.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo base OLMo 3 tiene su propia licencia que debe verificarse por separado.
- El repositorio no documenta idiomas soportados ni contexto del modelo subyacente.
- Los ficheros están en fp32 y el repositorio completo ocupa 60,1 GB, lo que puede ser un obstáculo para entornos con almacenamiento limitado.
- No se han publicado benchmarks de rendimiento ni comparativas cuantitativas con otras lentes en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Dataset de lecturas de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-olmo-3
- Código y metodología: https://github.com/stdlogits/neuron-lens
- Paper de referencia: arXiv:2508.21258
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Checkpoints Instruct: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT, https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO, https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Checkpoints Think: https://huggingface.co/allenai/Olmo-3-7B-Think-SFT, https://huggingface.co/allenai/Olmo-3-7B-Think-DPO, https://huggingface.co/allenai/Olmo-3-7B-Think
- Lentes de otras familias: https://huggingface.co/stdlogits/rs-lenses-qwen3, https://huggingface.co/stdlogits/rs-lenses-qwen3.5, https://huggingface.co/stdlogits/rs-lenses-gemma-4, https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid, https://huggingface.co/stdlogits/rs-lenses-olmicro, https://huggingface.co/stdlogits/rs-lenses-pythia
- Layout de referencia: https://huggingface.co/camilablank/workspace-lenses
