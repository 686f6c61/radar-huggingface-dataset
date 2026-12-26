# tuhoiisa/Qwen4-35B-A3B-Genesis-UD-IQ4_NL-GGUF

## Resumen

Qwen4-35B-A3B-Genesis-UD-IQ4_NL-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen4-35B-A3B-Genesis, publicado por tuhoiisa a partir de la versión BF16 de LuffyTheFox, que a su vez deriva de la arquitectura base Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE (mixture of experts) multilingüe con capacidades multimodales (image-text-to-text), razonamiento, generación de código y uso agéntico, orientado a su ejecución local con llama.cpp, LM Studio, Ollama y Strata.

La relevancia de esta ficha concreta es que aplica el perfil dinámico Unsloth Dynamic v3.1 con 912 reglas por tensor e importance matrix (`imatrix`) del repositorio `unsloth/Qwen4-35B-A3B-GGUF`, generando una variante IQ4_NL no lineal de 30,83 GiB (33,1 GB) que incluye capas densas/compartidas en Q8_0. Esto la sitúa en el punto intermedio de la suite de cuantizaciones publicada, entre IQ4_XS (29,84 GiB) y Q4_K_XL (33,75 GiB).

El modelo se publicó el 23 de diciembre de 2026 y se actualizó el 24 de diciembre de 2026, con 3.629 descargas en el momento de la consulta. La licencia es Apache 2.0 y los pesos se distribuyen en formato GGUF más un proyector de visión opcional en BF16 (861 MiB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo Qwen4, con proyector de visión multimodal |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B, discrepancia no aclarada en la model card |
| Parámetros activos | 3B (según el nombre del modelo, "A3B"); no disponible como dato verificado en metadatos |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `--ctx-size 32768` |
| Tipos de cuantización | GGUF: UD-IQ3_XXS, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL (perfil Unsloth Dynamic v3.1); proyector de visión BF16 |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal `mmproj-*.gguf` |

Notas de la cuantización concreta (UD-IQ4_NL):

| Dato | Valor |
|---|---|
| Tamaño del archivo IQ4_NL | 30,83 GiB (33,1 GB) |
| Capas densas/compartidas | Q8_0 |
| Reglas aplicadas | 912/912 reglas Unsloth Dynamic v3.1 por tensor |
| Importance matrix | `unsloth/Qwen4-35B-A3B-GGUF` |
| Tamaño total del repositorio | 226,4 GB (incluye todas las variantes) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen4 con diseño MoE y pipeline `image-text-to-text`, lo que implica un componente de visión acoplado al modelo de lenguaje mediante un proyector multimodal. Los tags del repositorio confirman los ejes de entrenamiento/fine-tuning: `reasoning`, `coding`, `agentic`, `multimodal` y `unsloth-dynamic`. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF, DPO u otras técnicas de alineamiento.

La innovación técnica documentada en esta ficha corresponde exclusivamente al proceso de cuantización: el autor aplica el perfil Unsloth Dynamic v3.1 con 912 reglas por tensor sobre el GGUF BF16 de LuffyTheFox, usando la importance matrix de `unsloth/Qwen4-35B-A3B-GGUF`. El resultado IQ4_NL emplea cuantización no lineal de 4 bits combinada con capas densas y compartidas en Q8_0, lo que busca preservar las capas más sensibles a la cuantización y reducir la degradación respecto a un 4-bit uniforme. La model card también documenta la existencia de etiquetas think en las variantes de razonamiento, aunque no detalla el mecanismo de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Razonamiento explícito mediante etiquetas think en el modelo base (según los tags `reasoning`).
- Generación de código (tag `coding`).
- Capacidades agénticas y de razonamiento multi-paso (tag `agentic`).
- Multimodalidad imagen-texto mediante el proyector `mmproj-Qwen4-35B-A3B-Genesis-BF16.gguf`.
- Soporte multilingüe (etiqueta `multilingual`; el conjunto exacto de idiomas no está detallado).
- Compatibilidad con function calling / tool calling: no disponible de forma explícita en la model card, aunque el tag `agentic` y el uso de `--jinja` en `llama-server` son compatibles con plantillas de chat con herramientas.
- Despliegue con llama.cpp, LM Studio, Ollama y Strata v0.2.35+ (importación directa de GGUF).

## Casos de uso

- Asistente de programación local: el modelo puede ejecutarse en llama.cpp o LM Studio con la variante IQ4_NL (33,1 GB) para autocompletado, revisión de código y generación de parches sin enviar datos a servicios externos, aprovechando el tag `coding` y el formato GGUF optimizado para CPU/GPU.
- Agentes de automatización de tareas: con el tag `agentic` y la plantilla Jinja de `llama-server`, puede encadenar llamadas a herramientas en flujos multi-paso (consulta de APIs, ejecución de scripts, resumen de resultados) en un entorno controlado.
- Atención al cliente multilingüe: el soporte multilingüe permite atender conversaciones en varios idiomas con una ventana configurable de hasta 32.768 tokens en el ejemplo de despliegue, suficiente para historiales largos de tickets.
- Análisis de documentos con imágenes: usando el proyector `mmproj` en BF16, el modelo puede extraer texto de capturas, diagramas o formularios y responder preguntas sobre ellos, integrándose en pipelines de extracción de información.
- Razonamiento asistido en investigación: las etiquetas think permiten obtener cadenas de razonamiento explícitas para tareas de análisis, verificación de hipótesis o resolución de problemas matemáticos en cuadernos locales.
- Despliegue en estaciones de trabajo con VRAM limitada: la variante IQ4_NL (33,1 GB) permite servir el modelo en una única GPU de 48 GB o en configuraciones con offload parcial a RAM, siendo una alternativa práctica frente al BF16 completo.
- Evaluación comparativa de cuantizaciones: al existir la suite completa (de IQ3_XXS a Q6_K_XL) con las mismas reglas Unsloth Dynamic v3.1 e imatrix, el repositorio sirve para medir el impacto de la precisión en tareas de código, razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con UD-IQ4_NL: 33,1 GB de pesos, más overhead de contexto KV y buffers de llama.cpp; se recomienda un mínimo de 36-40 GB para contexto moderado.
- Otras variantes de la suite: UD-IQ3_XXS 28,7 GB, UD-IQ4_XS 32,0 GB, UD-Q4_K_XL 36,2 GB, UD-Q5_K_XL 43,2 GB, UD-Q6_K_XL 52,2 GB (dividido en tres shards). El proyector de visión añade 903 MB.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 48 GB; en consumer, RTX 4090 24 GB solo es viable con offload parcial a RAM o con cuantizaciones de menor tamaño combinadas con mayor uso de CPU.
- No cabe completo en GPUs consumer de 24 GB sin offload; sí puede ejecutarse en configuraciones con 48 GB (por ejemplo, A6000) o en estaciones con 64 GB de RAM usando llama.cpp en CPU o híbrido.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `--mmproj` y `--ctx-size`), LM Studio, Ollama y Strata v0.2.35+.
- Para el shard Q6_K_XL, descargar los tres archivos y apuntar `llama-server` al shard `00001`, que carga los restantes automáticamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis-UD-IQ4_NL (esta ficha) | 56,38B en metadatos del Hub; nombre indica 35B-A3B | No disponible; ejemplo con 32.768 | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face, compatible con llama.cpp/LM Studio/Ollama |
| LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF | Mismo modelo base en BF16 | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF BF16 en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B-A3B según nombre | No disponible | Sin benchmarks en la información proporcionada | No disponible en esta ficha | Modelo base en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B-A3B según nombre | No disponible | Sin benchmarks en la información proporcionada | No disponible en esta ficha | Fuente de las reglas Dynamic v3.1 e imatrix |

La comparativa directa de rendimiento no puede realizarse porque ninguna de las fuentes proporcionadas incluye resultados de benchmarks. La diferencia observable se limita al formato (BF16 frente a cuantizaciones GGUF) y a la precisión de cada variante de la suite.

## Limitaciones y advertencias

- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la degradación de la cuantización IQ4_NL frente al BF16.
- Discrepancia de tamaño: los metadatos del Hub indican 56.376.690.560 parámetros totales, mientras que el nombre del modelo indica 35B-A3B; no se aclara si los 56,38B incluyen el proyector de visión u otra componente. Conviene verificar antes de dimensionar hardware.
- La cuantización IQ4_NL con capas densas en Q8_0 puede afectar de forma desigual a tareas sensibles (razonamiento largo, matemáticas, código complejo); no hay evaluación comparativa entre variantes.
- Idiomas: solo se declara inglés y multilingüe de forma genérica; no hay lista de idiomas verificada ni evaluación de calidad por idioma.
- Contexto: la model card no documenta la longitud máxima nativa; el valor de 32.768 procede de un ejemplo de despliegue, no de una especificación oficial.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos; no obstante, la licencia del modelo base Qwen4 y de las herramientas de cuantización no se detalla en esta ficha, por lo que hay que consultar los repositorios originales antes de producir.
- El repositorio incluye variantes de hasta 7,41 BPW; mezclar shards de distintas variantes o usar el proyector de visión sin coincidencia de versión puede provocar errores de carga.
- Para multimodalidad, el proyector `mmproj-Qwen4-35B-A3B-Genesis-BF16.gguf` se carga con `--mmproj`; omitirlo desactiva la visión sin aviso adicional por parte de llama.cpp.
- No hay información sobre sesgos conocidos ni sobre filtros de seguridad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Genesis-UD-IQ4_NL-GGUF
- Modelo fuente BF16: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfiles Dynamic v3.1 e imatrix: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/tuhoiisa
