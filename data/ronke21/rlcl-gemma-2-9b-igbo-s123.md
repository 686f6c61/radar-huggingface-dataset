# ronke21/rlcl-gemma-2-9b-igbo-s123

## Resumen

`ronke21/rlcl-gemma-2-9b-igbo-s123` es un fine-tune de `google/gemma-2-9b` publicado por el usuario ronke21 en Hugging Face. Segun los tags del repositorio, se trata de un ajuste mediante RLCL (Reinforcement Learning with Contrastive Learning o una variante similar de la familia RLCL) orientado a la lengua igbo, con adaptadores LoRA ya fusionados en los pesos finales (`lora-merged`). El modelo conserva la arquitectura Gemma 2 de 9.241.705.984 parametros del modelo base y se distribuye en formato safetensors para su uso con la libreria `transformers`.

El interes de esta ficha es limitado pero concreto: documenta un experimento academico o de investigacion sobre olvido catastrofico (`forgetting`) y ajuste especifico de idioma de bajos recursos sobre un modelo grande. No hay model card publica con detalles de entrenamiento, datos, hiperparametros ni evaluaciones, por lo que la mayor parte de las especificaciones se heredan del modelo base o quedan marcadas como no disponibles.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El repositorio ocupa 18.5 GB, coherente con pesos en precision bf16/fp16 de un modelo de ~9.240 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atencion alterna local/global y logit soft-capping |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2 9B; no confirmada en la model card de este fine-tune) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors de Gemma 2 es compatible con cuantizacion a 8 y 4 bits (GPTQ, AWQ, bitsandbytes) y GGUF via conversion |
| Idiomas soportados | No disponibles en la model card; el nombre del repositorio sugiere igbo como idioma objetivo del ajuste |
| Licencia | No disponible en los metadatos del repositorio; el modelo base Gemma 2 se distribuye bajo Gemma Terms of Use |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-9b |
| Metodo de ajuste | RLCL con LoRA fusionado (`lora-merged`) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 9B: un transformer decoder-only denso de 9.240 millones de parametros con 42 capas, atencion por ventanas alternando capas locales (ventana de 4.096 tokens) y globales (8.192 tokens), atencion con query/key normalizadas, logit soft-capping y embeddings atados entre entrada y salida. El contexto maximo del modelo base es de 8.192 tokens.

Sobre el proceso de entrenamiento de este fine-tune concreto no hay informacion publicada: no se documenta el numero de tokens de entrenamiento, la composicion del dataset en igbo, si se aplico RLHF, DPO u otra tecnica de alineacion, ni los hiperparametros del ajuste LoRA. Los tags indican `rlcl`, `forgetting` y `lora-merged`, lo que sugiere un experimento de ajuste con LoRA (posteriormente fusionado) para evaluar olvido catastrofico al especializar el modelo en igbo, pero no se aportan detalles metodologicos.

## Capacidades

- Generacion de texto conversacional en el formato de chat de Gemma 2, segun el tag `conversational`.
- Razonamiento, codigo y matematicas heredados del modelo base Gemma 2 9B, aunque el ajuste en igbo puede degradar estas capacidades (el tag `forgetting` sugiere precisamente que se estudia ese efecto).
- Capacidad multilingue del modelo base, con foco declarado en igbo por el nombre del repositorio; no hay evaluacion publicada del rendimiento en igbo ni del resto de idiomas.
- Compatible con `text-generation-inference` y `endpoints_compatible`, segun los tags.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio en este fine-tune.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como punto de comparacion en experimentos que miden cuanto se degradan las capacidades del modelo base (MMLU, HumanEval, GSM8K) tras un ajuste especifico de idioma con LoRA fusionado.
- Generacion de texto en igbo para prototipos: permite generar respuestas conversacionales en igbo en entornos de investigacion, siempre que se valide cualitativamente la calidad, dado que no hay evaluaciones publicadas.
- Estudio de tecnicas RLCL: util como artefacto reproducible para comparar variantes de ajuste por refuerzo o contraste frente a fine-tuning supervisado clasico en idiomas de bajos recursos.
- Base para experimentos de adaptacion multilingue: al partir de Gemma 2 9B, se puede seguir ajustando o evaluar la transferencia entre igbo y otros idiomas africanos de bajos recursos.
- Evaluacion de pipelines de despliegue: al ser compatible con TGI y `transformers`, sirve para probar infraestructura de inferencia con modelos gated y pesos safetensors de ~18 GB.
- Docencia y formacion: ejemplo practico de fine-tune con LoRA fusionado sobre un modelo grande y de acceso restringido, util en cursos de ajuste de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 18-20 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda una GPU de 24 GB o superior.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 10-12 GB; en 4 bits (GPTQ/AWQ/bitsandbytes): aproximadamente 6-7 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para produccion; RTX 4090 (24 GB) para inferencia en bf16 ajustada o en 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 con margen limitado, y en RTX 3090/4080 en cuantizacion 8 o 4 bits; en GPUs de 16 GB solo en 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), vLLM, llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-igbo-s123 | 9,24 B | 8.192 (heredado) | No disponible (base Gemma Terms of Use) | Gated en HF | Fine-tune RLCL en igbo con LoRA fusionado; sin benchmarks |
| google/gemma-2-9b | 9,24 B | 8.192 | Gemma Terms of Use | Publico en HF | Modelo base oficial, con evaluaciones publicadas |
| google/gemma-2-9b-it | 9,24 B | 8.192 | Gemma Terms of Use | Publico en HF | Version instruct oficial, referencia para comparar olvido |
| Mistral-7B-v0.3 | 7,25 B | 32.768 | Apache 2.0 | Publico en HF | Alternativa abierta de tamano similar con contexto mayor |

## Limitaciones y advertencias

- No hay model card con detalles de entrenamiento, datos, hiperparametros ni evaluaciones; el comportamiento real del modelo en igbo y en otros idiomas es desconocido.
- El tag `forgetting` indica que el ajuste puede degradar capacidades del modelo base (razonamiento, codigo, matematicas); no se cuantifica esa degradacion.
- Riesgo de alucinacion no evaluado; al ser un fine-tune de bajo recurso, la calidad en igbo puede ser irregular.
- Licencia no indicada en los metadatos del repositorio; al derivar de Gemma 2, se aplican las Gemma Terms of Use del modelo base, que incluyen obligaciones de uso y restricciones para uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado en pipelines.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por la comunidad.
- El repositorio ocupa 18.5 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-igbo-s123
- Modelo base: https://huggingface.co/google/gemma-2-9b
- Terminos de uso de Gemma 2: https://ai.google.dev/gemma/terms
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
