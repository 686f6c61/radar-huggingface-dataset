# ulanvamos/kumru-2b-tr-autocomplete-gguf

## Resumen

Kumru-2B Turkish Autocomplete (GGUF) es una coleccion de cuantizaciones GGUF derivadas del modelo base `vngrs/Kumru-2B-Base`, publicada por el usuario `ulanvamos` para su uso en la aplicacion de escritorio TR Flow (`tr-autocomplete`). El modelo esta especializado en autocompletado de texto en turco (prediccion de siguiente palabra), un caso de uso de baja latencia y contexto corto donde un modelo de 2.38B parametros resulta adecuado para ejecucion local.

La coleccion incluye variantes obtenidas mediante Weight-Space Programming (WSP), ajuste fino con LoRA sobre 116K ejemplos en turco y una version podada y destilada de 15 capas (`Kumru-Mini-15L`). Se distribuyen en cuantizaciones desde `Q8_0` (2.35 GB) hasta `IQ4_XS` con imatrix (1.05-1.22 GB), lo que permite desplegar el modelo en GPUs de consumo con menos de 2 GB de VRAM. La licencia es Apache-2.0 y los idiomas declarados son turco e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida del modelo base; no se detalla en la informacion disponible) |
| Parametros totales | 2.38B (variante 18L); 2.03B (variante podada Kumru-Mini-15L) |
| Parametros activos | No disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 512`) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (imatrix), IQ4_XS (imatrix) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta coleccion) |

## Arquitectura y entrenamiento

El modelo parte de `vngrs/Kumru-2B-Base`, un transformer de 18 capas y 2.38B parametros. Sobre esa base, el autor aplica dos tecnicas principales: Weight-Space Programming (WSP), que produce la variante `Kumru-2B WSP`, y un ajuste fino con LoRA sobre 116K ejemplos en turco, que da lugar a las variantes LoRA. Ademas, se ofrece una variante `Kumru-Mini-15L WSP` obtenida mediante poda (pruning) de capas y destilacion, que reduce la profundidad a 15 capas y los parametros a 2.03B.

Las cuantizaciones Q4_K_M e IQ4_XS emplean matrices de importancia (imatrix) calculadas especificamente para turco, lo que segun la model card mejora la retencion de calidad en precisiones bajas. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y prediccion de siguiente palabra (next-word prediction) en turco.
- Autocompletado de texto orientado a escritura asistida en tiempo real.
- Capacidades conversacionales basicas (el tag `conversational` aparece en los metadatos).
- Soporte bilingue turco-ingles, con enfasis en turco.
- Ejecucion local mediante `llama.cpp` y `llama-server`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Autocompletado en editor de texto de escritorio: integrado en TR Flow (`TRFlow.exe`), el modelo sugiere la siguiente palabra mientras el usuario escribe en turco, con latencia baja gracias a su tamano reducido y a la opcion de cuantizacion 4-bit.
- Asistente de escritura para redaccion de correos y documentos en turco: el modelo completa frases a partir de un contexto corto (por ejemplo, 512 tokens), adecuado para sugerencias en linea.
- Correccion y aceleracion de tecleo en aplicaciones de productividad: al predecir palabras frecuentes, reduce pulsaciones en flujos de escritura repetitivos.
- Prototipado de funciones de autocompletado en aplicaciones web o moviles: el GGUF `IQ4_XS` (1.05-1.22 GB) se puede servir con `llama-server` en equipos modestos para validar experiencias de usuario antes de invertir en modelos mayores.
- Investigacion sobre tecnicas de compresion (WSP, poda, destilacion, imatrix): la coleccion ofrece variantes comparables del mismo modelo base, lo que permite medir el impacto de cada tecnica en metricas de autocompletado.
- Despliegue en entornos con GPU de consumo para demos locales: la variante `Q4_K_M` con imatrix (1.36 GB, ~1.501 MiB de VRAM) es la recomendada por el autor para un equilibrio entre precision y recursos.
- Generacion de sugerencias en herramientas de accesibilidad: ayuda a usuarios con dificultades motoras a completar palabras en turco con menos pulsaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 prompts no vistos en turco:

| Modelo | Capas / Parametros | Top-1 | Top-3 | Top-5 | MRR | Guard PPL |
|---|---:|---:|---:|---:|---:|---:|
| `Kumru-2B-Base` (baseline) | 18L / 2.38B | 44.0% | 62.0% | 67.0% | 0.524 | 24.00 |
| `Kumru-2B WSP` | 18L / 2.38B | 50.0% | 69.0% | 75.0% | 0.597 | 25.29 |
| `Kumru-Mini-15L WSP` (podado + destilado) | 15L / 2.03B | 47.0% | 64.0% | 73.0% | 0.570 | 26.32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la model card: ~1.501 MiB para `Q4_K_M` (imatrix); ~1.189 MiB para `Kumru-Mini-15L IQ4_XS`; el resto de variantes escala hasta ~2.35 GB de pesos en `Q8_0`.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamano de pesos, cabe en GPUs de consumo con 4 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM para las variantes 4-bit; 6-8 GB para `Q8_0` con margen para el contexto.
- Opciones de despliegue: `llama.cpp` y `llama-server` (ejemplo en la model card: `llama-server -m kumru-2b-tr-autocomplete-wsp-Q4_K_M-imatrix.gguf -ngl 99 -c 512 --port 8080`); integracion en la app de escritorio TR Flow.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ulanvamos/kumru-2b-tr-autocomplete-gguf` | 2.38B (18L) / 2.03B (15L) | No disponible | Autocompletado turco, GGUF | Apache-2.0 | Hugging Face |
| `vngrs/Kumru-2B-Base` | 2.38B | No disponible | Modelo base turco | No disponible en la informacion | Hugging Face |
| `ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf` | ~5B (segun el nombre) | No disponible | Autocompletado turco, GGUF | No disponible en la informacion | Hugging Face |
| `ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf` | No disponible | No disponible | Embedding para Auto-RAG | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en autocompletado en turco; su rendimiento en otras tareas generativas (razonamiento, codigo, matematicas) no esta documentado y previsiblemente sera limitado.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo base turco, hereda los sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en autocompletado se manifiesta como sugerencias gramaticalmente plausibles pero semanticamente incorrectas.
- Limitaciones de contexto e idioma: la ventana de contexto no esta documentada; el ejemplo de despliegue usa 512 tokens. El soporte se centra en turco, con ingles como idioma secundario.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; el modelo base `vngrs/Kumru-2B-Base` debe verificarse por separado.
- Caveat de produccion: las metricas de benchmark provienen de 100 prompts propios del autor; no hay evaluacion independiente. La variante `Kumru-Mini-15L` presenta un Guard PPL ligeramente superior (26.32 frente a 25.29), lo que indica mayor perplejidad en el conjunto de guarda.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/ulanvamos/kumru-2b-tr-autocomplete-gguf
- Modelo base: https://huggingface.co/vngrs/Kumru-2B-Base
- Repositorio TR Flow: https://github.com/ulanvamos/tr-autocomplete
- Modelo hermano 5B: https://huggingface.co/ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf
- Modelo de embedding Auto-RAG: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
