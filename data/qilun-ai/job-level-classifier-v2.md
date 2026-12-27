# qilun-ai/job-level-classifier-v2

## Resumen

`qilun-ai/job-level-classifier-v2` es un clasificador de texto multilingue desarrollado por qilun-ai que asigna una oferta de empleo a uno de seis niveles de seniority: `intern`, `fresher`, `junior`, `mid`, `senior` y `lead`. Se trata de un modelo estudiante derivado de `jhu-clsp/mmBERT-base` (307 millones de parametros) entrenado mediante destilacion de conocimiento multi-profesor a partir de tres modelos docentes: dos instancias de mmBERT-base y un DeBERTa-v3-large.

La version v2 sustituye a `qilun-ai/job-level-classifier` (v1) e incorpora tres cambios tecnicos principales: destilacion con tres profesores sobre 135.091 filas (86.130 ofertas etiquetadas y 48.961 sin etiquetar), pesos EMA con cosine annealing completo y calibracion de probabilidades mediante temperature scaling (T = 0,95) integrada directamente en la cabeza lineal del modelo exportado.

El resultado es un artefacto ONNX cuantizado a 4 bits de 183,7 MB que mantiene un 99,2 % de concordancia con la version fp32 sobre `dev_v3`, con una precision del 85,28 % y un MAE de 0,1624 sobre el conjunto `gold_v2`. El modelo esta pensado para inferencia en CPU mediante ONNX Runtime en pipelines de reclutamiento y contratacion, donde la latencia y el coste de despliegue son criticos frente a la precision marginal de modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base, destilado) |
| Parametros totales | 307 millones (modelo base; artefacto ONNX 4 bits de 183,7 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 384 tokens (`max_len = 384`, separador `<eos>`) |
| Tipos de cuantizacion | 4 bits: `MatMulNBits` (weight-only) y embedding `Gather` de 4 bits, block size 32; tamien disponible en fp32 |
| Idiomas soportados | Multilingue (sin desglose de idiomas en la informacion disponible) |
| Licencia | `agent-hire-model-license` (licencia personalizada, etiquetada como `other`) |
| Formato de pesos | ONNX (`onnx/model_w4.onnx`), mas `tokenizer.json`, `labels.json` y `parity.json` |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder de 307 millones de parametros de la familia ModernBERT orientado a entornos multilingues. Sobre esa base se aplica un proceso de destilacion de conocimiento con tres profesores: dos variantes de mmBERT-base y un DeBERTa-v3-large de 434 millones de parametros. Los profesores se seleccionaron mediante validacion de ensamblado sobre `gold_v2`, excluyendo deliberadamente profesores mas debiles o ruidosos que reducian la precision sobre el conjunto gold. El conjunto de entrenamiento suma 135.091 filas: 86.130 ofertas etiquetadas procedentes de `train_v3_clean` (sin fuga de datos) y 48.961 ofertas sin etiquetar.

El entrenamiento utiliza pesos EMA con cosine annealing completo, en lugar de early stopping sobre el conjunto de desarrollo, lo que segun la documentacion del autor reduce el MAE ordinal y mejora la precision en `gold_v2`. La calibracion de temperatura (T = 0,95), ajustada sobre `dev_v3`, se integra en la cabeza lineal del ONNX exportado, de modo que el codigo de inferencia en Rust o Python no necesita aplicar ninguna transformacion posterior. La cuantizacion a 4 bits usa `MatMulNBits` con block size 32 para las matrices lineales y `Gather` de 4 bits para los embeddings, reduciendo el modelo de 1.171,5 MB en fp32 a 183,7 MB con una diferencia media absoluta de logits de 0,0828 sobre una muestra de `dev_v3`. El formato de entrada es `v3`, con `max_len = 384` y separador `<eos>` entre los campos de la oferta (titulo, requisitos, etc.).

## Capacidades

- Clasificacion de ofertas de empleo en 6 niveles de seniority (`intern`, `fresher`, `junior`, `mid`, `senior`, `lead`) con probabilidades calibradas.
- Procesamiento multilingue de descripciones de puesto y requisitos.
- Manejo de entradas estructuradas por campos mediante el formato v3 con separador `<eos>` (titulo, anos de experiencia, requisitos).
- Inferencia en CPU con ONNX Runtime sin dependencia de GPU.
- Robustez ante ofertas sin anos de experiencia explicitos: el modelo infiere el nivel a partir del titulo y el fragmento de alcance (76,14 % de precision en el subconjunto `no_x` de `gold_v2`).
- Capacidad de distinguir niveles adyacentes en casos ambiguos: el 91,5 % de los errores en el subconjunto `src_inferred` corresponden a un unico nivel de diferencia.
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es un modelo exclusivamente de clasificacion.

## Casos de uso

- Enriquecimiento de bases de datos de empleo: clasificar masivamente ofertas historicas o recien scrapeadas para poblar campos de seniority en un ATS o agregador de empleo, aprovechando la inferencia en CPU y el tamano reducido de 183,7 MB.
- Filtrado y recomendacion de ofertas: asignar nivel de seniority a cada vacante para ajustar las recomendaciones a candidatos junior, mid o senior, usando las probabilidades calibradas (ECE de 0,0516 en `gold_v2`) para ordenar o descartar candidatos con umbral de confianza.
- Analitica de mercado laboral: agregar la distribucion de niveles por sector, region y empresa a partir de ofertas multilingues, con un coste por inferencia lo bastante bajo para procesar volumenes de cientos de miles de ofertas en CPU.
- Enrutamiento en pipelines de seleccion: derivar automaticamente cada candidatura o vacante al reclutador o proceso adecuado segun el nivel detectado, usando el MAE de 0,1624 sobre `gold_v2` para gestionar la incertidumbre en los niveles adyacentes.
- Validacion de calidad de publicaciones: detectar incoherencias entre el titulo y los requisitos declarados (por ejemplo, un titulo "senior" con requisitos de menos de un ano de experiencia) en plataformas que permiten publicar ofertas libremente.
- Extraccion de senales para modelos de matching: usar la distribucion de probabilidad sobre los 6 niveles como caracteristica de entrada en un sistema de recomendacion empleo-candidato, en lugar de una etiqueta dura.
- Procesamiento multilingue en mercados europeos: clasificar ofertas en varios idiomas con un unico modelo, evitando mantener clasificadores separados por idioma y reduciendo el coste de mantenimiento del pipeline.

## Benchmarks y rendimiento

Evaluado sobre `dev_v3` (n = 6.576, empresas no vistas) y `gold_v2` (n = 394, ofertas reales de empresas no vistas y titulos no vistos, con sobremuestreo intencional de roles sin anos declarados, fresher y no ingleses).

| Modelo | Parametros / idioma | Dev Acc | Dev F1 | Dev MAE | Gold Acc | Gold F1 | Gold MAE | Gold ECE |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `ModernBERT-large` (profesor) | 395M (EN) | 88,06 % | 0,8792 | 0,1439 | 81,73 % | 0,8393 | 0,2056 | 0,0612 |
| `Qwen/Qwen3-Embedding-0.6B` (profesor) | 600M (Multi) | 88,40 % | 0,8891 | 0,1359 | 83,50 % | 0,8519 | 0,1777 | 0,0622 |
| `DeBERTa-v3-large` (profesor) | 434M (EN) | 87,65 % | 0,8793 | 0,1454 | 84,26 % | 0,8619 | 0,1751 | 0,0667 |
| `jhu-clsp/ettin-encoder-400m` | 395M (EN) | 88,38 % | 0,8841 | 0,1378 | 84,77 % | 0,8621 | 0,1802 | 0,0394 |
| `mmBERT-base` (seed 13, sin destilar) | 307M (Multi) | 88,05 % | 0,8784 | 0,1384 | 84,77 % | 0,8644 | 0,1751 | 0,0563 |
| `mmBERT-base` (seed 7, sin destilar) | 307M (Multi) | 88,31 % | 0,8814 | 0,1376 | 84,77 % | 0,8649 | 0,1701 | no disponible |
| Estudiante v2 destilado (`mmBERT-base`, fp32) | 307M (Multi) | 88,85 % | 0,8906 | 0,1294 | 84,77 % | 0,8626 | 0,1675 | 0,0525 |
| Estudiante v2 destilado (`model_w4.onnx`, 4 bits) | 183,7 MB (Multi) | 91,20 %* | 0,9027* | 0,1000* | 85,28 % | 0,8677 | 0,1624 | 0,0516 |
| Referencia: ensamblado de 3 profesores (`2×mmBERT + DeB-L`) | ~1,05B (3 modelos) | 89,02 % | 0,8886 | 0,1293 | 85,28 % | 0,8687 | 0,1650 | no disponible |
| Referencia: ensamblado de 5 profesores | ~2,0B (5 modelos) | 89,46 % | 0,8939 | 0,1227 | 84,77 % | 0,8642 | 0,1675 | no disponible |

`*` Medido sobre una muestra fija de n = 1.000 de `dev_v3` (fp32: 91,00 % Acc y 0,1030 MAE frente a w4: 91,20 % Acc y 0,1000 MAE, con 99,20 % de concordancia).

Analisis por subconjunto sobre `gold_v2` (n = 394, ONNX de 4 bits):

| Subconjunto | n | Precision 4 bits | Notas |
|---|---:|---:|---|
| Experiencia declarada explicitamente (`src_stated`) | 148 | 94,59 % | Alta precision cuando los anos o el nivel son explicitos |
| Sin anos extraidos (`no_x`) | 197 | 76,14 % | Depende del titulo y el fragmento de alcance |
| Seniority inferido (`src_inferred`) | 138 | 65,94 % | 47 fallos, de los cuales 43 son de un solo nivel adyacente |

Paridad de cuantizacion ONNX (CPU ONNX Runtime):

| Split | Tamano (fp32 a w4) | Acc fp32 | Acc 4 bits | Concordancia | Diferencia media abs. de logits |
|---|---|---:|---:|---:|---:|
| `gold_v2` (n = 394) | 1.171,5 MB a 183,7 MB | 84,77 % | 85,28 % | 97,97 % | 0,0975 |
| Muestra de `dev_v3` (n = 1.000) | 1.171,5 MB a 183,7 MB | 91,00 % | 91,20 % | 99,20 % | 0,0828 |

## Requisitos de hardware

- VRAM para inferencia: el artefacto ONNX de 4 bits ocupa 183,7 MB en disco y puede ejecutarse integramente en CPU mediante `CPUExecutionProvider`, sin necesidad de GPU; la version fp32 requiere 1.171,5 MB de pesos.
- GPU recomendadas: no se especifican; el modelo esta disenado para inferencia en CPU con ONNX Runtime y no requiere GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1,2 GB de memoria libre para la version fp32, y en practicamente cualquier equipo para la version cuantizada de 4 bits.
- Opciones de despliegue: ONNX Runtime (proveedor CPU documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificacion de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo procesa entradas de hasta 384 tokens con un encoder de 307 millones de parametros cuantizado a 4 bits, por lo que se espera latencia de milisegundos por inferencia en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Gold Acc | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `qilun-ai/job-level-classifier-v2` (4 bits) | 307M (183,7 MB ONNX) | Multilingue | 384 tokens | 85,28 % | `agent-hire-model-license` | Hugging Face, ONNX |
| `jhu-clsp/ettin-encoder-400m` | 395M | Ingles | no disponible | 84,77 % | no disponible | Hugging Face |
| `DeBERTa-v3-large` (profesor) | 434M | Ingles | no disponible | 84,26 % | no disponible | Hugging Face |
| `jhu-clsp/mmBERT-base` (sin destilar) | 307M | Multilingue | no disponible | 84,77 % | no disponible | Hugging Face |
| `Qwen/Qwen3-Embedding-0.6B` (profesor) | 600M | Multilingue | no disponible | 83,50 % | no disponible | Hugging Face |

Frente a los profesores y al modelo base sin destilar, el estudiante v2 iguala o supera la precision sobre `gold_v2` con un artefacto 6,4 veces mas pequeno que el fp32 equivalente y con calibracion integrada (ECE de 0,0516 frente a 0,0563-0,0667 de los profesores). El ensamblado de 3 profesores obtiene la misma precision gold (85,28 %) con aproximadamente 1,05B de parametros en tres modelos, mientras que el ensamblado de 5 profesores alcanza 89,46 % en dev pero baja a 84,77 % en gold, lo que refuerza el argumento a favor del estudiante destilado.

## Limitaciones y advertencias

- Ambiguedad de frontera: en el subconjunto `src_inferred` de `gold_v2` la precision cae al 65,94 %, con 43 de 47 fallos a un solo nivel adyacente. Los modelos frontera de LLM rondan el 88-89 % en `gold_v2` segun la documentacion del autor, lo que indica un techo practico por ambiguedad genuina de las ofertas.
- Dependencia de anos explicitos: cuando la oferta no declara anos de experiencia (`no_x`), la precision baja al 76,14 % y el modelo depende del titulo y del fragmento de alcance.
- Contexto limitado a 384 tokens: las ofertas largas se truncan, por lo que la informacion de seniority que aparezca al final del documento puede perderse.
- Sesgos: no se documentan analisis de sesgo por genero, origen o sector; el conjunto `gold_v2` esta sobremuestreado intencionalmente con roles sin anos declarados, fresher y no ingleses, lo que puede distorsionar la distribucion de errores respecto a un trafico real.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de asignar un nivel con excesiva confianza en ofertas ambiguas; se recomienda usar las probabilidades calibradas y no solo la etiqueta argmax.
- Licencia: `agent-hire-model-license` (etiquetada como `other`), una licencia personalizada cuyo texto no se detalla en la informacion disponible; es imprescindible revisar el archivo `LICENSE` del repositorio antes de cualquier uso comercial o de redistribucion.
- Adopcion nula: el repositorio registra 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-27, por lo que no existe validacion independiente de la comunidad ni soporte a terceros.
- Formato de entrada especifico: el modelo espera el formato v3 con separador `<eos>` y `max_len = 384`; usar otro formato o no respetar el separador degrada la precision.
- Idiomas: aunque se declara multilingue, no se publica el desglose de idiomas cubiertos ni metricas por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qilun-ai/job-level-classifier-v2
- Version anterior (v1): https://huggingface.co/qilun-ai/job-level-classifier
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Licencia: archivo `LICENSE` dentro del repositorio del modelo (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
