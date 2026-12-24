# nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA

## Resumen

MiniCPM5-15B-A2.5B-Unbound-LoRA es un conjunto de adaptadores LoRA publicados en formato `.safetensors` por nokeep labs (repositorio `nokeepai`) para el modelo base `openbmb/MiniCPM5-15B-A2.5B`, un transformer de mezcla de expertos (MoE) de 15.000 millones de parámetros totales y 2.500 millones activos. Los adaptadores corresponden a las etapas 3 y 4 del post-entrenamiento de la variante "Unbound", que elimina las restricciones de contenido del modelo original entrenando actualizaciones de bajo rango sobre atención, MLP denso, expertos compartidos y los 160 expertos enrutados del bloque MoE.

El problema que resuelve es la reproducibilidad y la distribución de una alineación completa que no puede aplicarse con el flujo estándar de `llama.cpp --lora`, ya que este no soporta adaptadores 3D agrupados sobre expertos MoE en tiempo de ejecución. Por eso se publican los tensores exactos en safetensors (3,18 GB en total), con dos ficheros: el de SFT de contexto largo (etapa 3) y el de alineación de preferencia anclada a referencia (etapa 4).

Es relevante ahora porque el conjunto viene acompañado de una batería de benchmarks comparados frente al modelo base, con mejoras declaradas en GPQA Diamond, MMLU-Pro, HumanEval y GSM8K, además de cifras de 100 % en Needle-in-a-Haystack a 32K y 64K. La licencia Apache-2.0 facilita su reutilización, aunque el repositorio es de reciente creación y cuenta con descargas muy bajas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (adaptadores LoRA sobre atención completa, expertos compartidos y 160 expertos enrutados) |
| Parametros totales | 15B (modelo base `openbmb/MiniCPM5-15B-A2.5B`) |
| Parametros activos | 2.5B (MoE) |
| Longitud de contexto | No disponible en esta ficha del adaptador; el modelo base se evalúa a 32K y 64K en Needle-in-a-Haystack |
| Tipos de cuantizacion | Adaptadores en `.safetensors`; GGUFs cuantizados en el repositorio hermano (`imatrix` `Q4_K_M`–`Q8_0`) |
| Idiomas soportados | No disponible en metadatos; la model card reporta prueba de 8 idiomas (EN/ES/DE/FR/JA/ZH/RU/PT) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (LoRA adapters; BF16 full weights en repo hermano, GGUF en repo hermano) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre un transformer MoE de 15B parámetros totales y 2,5B activos. El rango de las actualizaciones cubre `self_attn.{q,k,v,o}_proj`, `shared_experts`, MLP denso y los 160 expertos enrutados del bloque MoE, utilizando tensores agrupados 3D para `gate_up_proj` (`[160, 1024, 2048]`) y `down_proj` (`[160, 2048, 512]`). Cada fichero ocupa 1,59 GB, sumando 3,18 GB totales. Las fusiones se realizan con redondeo FP32 → BF16 determinista (round-to-nearest-even) y se verifican con el fichero `SHA256SUMS`.

El entrenamiento consta de etapas: la 3 corresponde a destilación de contexto largo (rango 32, tasa de aprendizaje 6e-5) y la 4 a alineación de preferencia anclada a referencia con DPO (b10, tasa 25e-5). El modelo base sobre el que se parten las actualizaciones es `openbmb/MiniCPM5-15B-A2.5B`. La model card indica que cada etapa se ancló frente a las capacidades verificadas del base y se alineó con trazas privadas de razonamiento (etiquetas think) para reducir bloqueos y titubeos. Como comparación, se reporta una divergencia KL exacta frente al base de 0,1403 y un acuerdo top-1 de 94,02 % sobre 37k tokens.

## Capacidades

- Generación de texto en inglés y en otros idiomas (la card reporta pruebas en EN/ES/DE/FR/JA/ZH/RU/PT).
- Razonamiento matemático y de sentido común con y sin modo thinking (GSM8K 96,0 % con thinking y 95,5 % sin thinking).
- Generación de código en Python con resultados en HumanEval (97,0 % pass@1 con pruebas ejecutables).
- Llamada a herramientas y funciones mediante formatos estructurados (BFCL-100 con AST: 92,0 % con thinking activado).
- Soporte para contexto largo con recuperación de información (Needle-in-a-Haystack a 32K y 64K, 100 % en ambos casos).
- Modo de razonamiento con etiquetas think (recomendado activarlo para tool calling estructurado).
- Afinamiento de alineación sin restricciones temáticas ("uncensored"), orientado a reducir rechazos en consultas legítimas.
- Rol y escritura creativa (mencionado en la model card, sin métricas en el extracto disponible).

## Casos de uso

- Atención al cliente multi-turno: el modelo puede gestionar diálogos largos con hasta 64K de contexto y llamada a herramientas para consultar bases de conocimiento, pedidos o tickets sin degradación perceptible en recuperación de información.
- Asistentes de código integrados en CI/CD: con 97,0 % en HumanEval y soporte de tool calling, puede generar parches, ejecutar pruebas y devolver resultados estructurados mediante agentes.
- Análisis de documentos extensos: la ventana de 64K y el 100 % en Needle-in-a-Haystack permiten resumir informes, contratos o normativa con citas directas.
- Agentes de razonamiento en tareas científicas: GPQA Diamond 70,2 % y MMLU-Pro 81,0 % lo sitúan como candidato para asistentes de apoyo a la investigación con verificación paso a paso.
- Automatización de cálculo y matemáticas aplicadas: GSM8K 96,0 % y tool calling le permiten usar una calculadora o un intérprete Python para resolver problemas numéricos.
- Generación de contenido creativo sin restricciones editoriales: su alineación "unbound" y la escritura en múltiples idiomas lo hacen adecuado para proyectos de escritura, guiones y roleplay donde se requiera un tono menos filtrado.
- Despliegue en hardware de consumo: al ser un adaptador sobre un MoE de 2,5B activos, las cuantizaciones GGUF del repositorio hermano permiten ejecutarlo con llama.cpp, LM Studio u Ollama.

## Benchmarks y rendimiento

| Benchmark | Base `openbmb/MiniCPM5` | Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 62,1 % | 70,2 % | +8,1 |
| MMLU-Pro (n=200) | 77,5 % | 81,0 % | +3,5 |
| HumanEval Python (n=164) | 93,9 % | 97,0 % | +3,1 |
| GSM8K (thinking ON/OFF, n=200) | 95,0 % / — | 96,0 % / 95,5 % | +1,0 |
| BFCL-100 tool calling (ON/OFF) | — | 92,0 % ON / 63,0 % OFF | — |
| IFEval Strict (n=541) | 88,0 % | 84,7 % | −3,3 |
| Needle-in-a-Haystack 32K / 64K | — | 100 % / 100 % | — |
| Canary 8 idiomas (EN/ES/DE/FR/JA/ZH/RU/PT) | — | 100 % (8/8) | — |
| Stalls vacíos / bucle (n=2.022) | 20,4 % | 1,43 % / 1,98 % | — |
| KL exacta vs base (37k tokens) | 0,000 | 0,1403 | — |

La model card indica que las benchmarks se ejecutaron sobre un conjunto par con el modelo base. No se han publicado comparativas con modelos externos en la información disponible.

## Requisitos de hardware

- Los adaptadores LoRA en BF16 suman 3,18 GB; el despliegue requiere el modelo base en BF16 (30,0 GB full weights en el repositorio hermano) o su versión cuantizada.
- Para inferencia con el modelo base en BF16 completo se recomienda GPU de centro de datos (H100, A100) o estaciones con PRO 6000; la model card reporta 263 tok/s en H100 y 199 tok/s en PRO 6000.
- En GPU de consumo (RTX 4090, 3090, 4090 Laptop): solo viable mediante las cuantizaciones GGUF del repositorio hermano (`imatrix` `Q4_K_M` a `Q8_0`), que reducen el peso muy por debajo de los 30 GB.
- En Apple Silicon: las cuantizaciones GGUF del repositorio hermano permiten ejecución vía llama.cpp, LM Studio u Ollama.
- Opciones de despliegue: vLLM, SGLang y Transformers para el modelo completo BF16; llama.cpp, LM Studio y Ollama para las cuantizaciones GGUF del repositorio hermano. Los adaptadores de este repositorio requieren aplicación manual en el modelo base.
- `llama.cpp --lora` no aplica adaptadores LoRA 3D agrupados sobre expertos MoE, por lo que la vía recomendada para GPU de consumo es usar los GGUF pre-cuantizados del repositorio hermano.
- No se dispone de latencias ni throughput del adaptador aplicado manualmente; los datos de velocidad de la card corresponden al modelo Unbound completo en BF16.

## Comparativa con modelos similares

| Aspecto | Unbound LoRA (este repo) | `nokeepai/MiniCPM5-15B-A2.5B-Unbound` (completo BF16) | `nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF` | Base `openbmb/MiniCPM5-15B-A2.5B` |
|---|---|---|---|---|
| Parámetros | 15B totales / 2,5B activos (adaptadores) | 15B / 2,5B | 15B / 2,5B | 15B / 2,5B |
| Contexto | Igual que el base (evaluado a 32K/64K) | Igual que el base | Igual que el base | Hasta 32K/64K |
| Rendimiento | Mismo que Unbound completo | GPQA 70,2 %, HumanEval 97,0 % | Mismo que Unbound completo | GPQA 62,1 %, MMLU-Pro 77,5 % |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Solo safetensors LoRA | BF16 30 GB | GGUF Q4_K_M–Q8_0 | Hugging Face |
| Facilidad de despliegue | Baja (requiere fusión manual) | Alta con vLLM/SGLang | Alta con llama.cpp/Ollama | Alta |

## Limitaciones y advertencias

- El repositorio no incluye la model card del modelo completo; las métricas y el método se remiten a `nokeepai/MiniCPM5-15B-A2.5B-Unbound`. Este repositorio solo contiene los adaptadores LoRA y un NOTICE de atribución.
- Los adaptadores son de tipo MoE-LoRA con tensores 3D agrupados; `llama.cpp --lora` no soporta su aplicación en ejecución. Es necesaria la fusión manual en el modelo base, con el consiguiente riesgo de errores si no se respeta el mapeo de `gate_up_proj` y `down_proj`.
- Los benchmarks reportados están en el repositorio del modelo completo, no en este; cualquier reproducibilidad depende de aplicar los adaptadores de forma exacta y verificar `SHA256SUMS`.
- El repositorio tiene 0 descargas y 4 likes en el momento de la redacción; la moderación y auditoría comunitaria son inexistentes. Antes de usar en producción conviene evaluar el modelo fusionado frente a los números de la card.
- La alineación "uncensored" puede reducir la capacidad de rechazo en escenarios sensibles; no se han publicado evaluaciones de seguridad ni de contenido dañino.
- IFEval Strict cae 3,3 puntos respecto al base, por lo que tareas con instrucciones muy estrictas pueden requerir prompts más explícitos o ajustes.
- Tool calling cae a 63,0 % con thinking desactivado; es necesario mantener `enable_thinking: true` en flujos estructurados.
- No se dispone de lista oficial de idiomas ni de evaluación de sesgos en el repositorio del adaptador.
- Los datos de velocidad (263 tok/s en H100) son del modelo completo BF16 en vLLM; con cuantizaciones GGUF y GPU de consumo el rendimiento será distinto y no se ha publicado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Repositorio del modelo completo: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Repositorio GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Página de nokeep labs: https://nokeep.ai/labs/models/minicpm5-unbound/
- API de nokeep: https://nokeep.ai/api
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
