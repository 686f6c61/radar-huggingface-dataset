# positron-ai/google_gemma-4-12B-it-ingest-best-gptq-permuted

## Resumen
`positron-ai/google_gemma-4-12B-it-ingest-best-gptq-permuted` es una cuantizacion GPTQ de 4 bits del modelo `google/gemma-4-12B-it`, publicada por Positron AI. El artefacto esta pensado para inferencia en GPU con el runtime `transformers` y se distribuye en formato `safetensors` con un tamano de repositorio de 8,0 GB. El modelo base pertenece a la familia Gemma 4 de Google, con arquitectura `gemma4_unified` y pipeline `image-text-to-text`, lo que indica soporte de entrada multimodal imagen-texto ademas de generacion de texto conversacional.

La relevancia de esta publicacion radica en que ofrece una version cuantizada de 4 bits con metadatos detallados del proceso de cuantizacion (group size 64, cuantizacion simetrica, `desc_act` activado, 128 muestras de calibracion de 4096 tokens) y una evaluacion de fidelidad frente al modelo original en bf16: divergencia KL media de 0,0582 nats por token y una tasa de coincidencia top-1 del 93,8% sobre 12.169 posiciones evaluadas en 13 prompts fijos.

El modelo esta etiquetado como compatible con endpoints y con licencia `apache-2.0` en la ficha de Hugging Face, aunque la model card enlaza a la licencia especifica de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`), lo que introduce una discrepancia que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (transformers); detalles internos no disponibles |
| Parametros totales | 12B nominales segun el nombre del modelo; recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la calibracion uso secuencias de 4096 tokens) |
| Tipos de cuantizacion | GPTQ 4-bit, group size 64, simetrica, `desc_act` activado, damp 0,05, activaciones sin cuantizar |
| Idiomas soportados | no disponibles de forma oficial; la evaluacion cubrio ingles tecnico y cientifico, arabe, chino, japones y espanol |
| Licencia | `apache-2.0` en la ficha de HF; la model card enlaza a la licencia de Gemma 4 de Google |
| Formato de pesos | `safetensors` (repo de 8,0 GB) |

## Arquitectura y entrenamiento
El artefacto es una cuantizacion del modelo base `google/gemma-4-12B-it`, cuya arquitectura se identifica como `gemma4_unified` en la libreria `transformers`. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion ni detalles del entrenamiento del modelo original (tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO). El pipeline declarado es `image-text-to-text`, lo que sugiere capacidad multimodal de entrada imagen mas texto, aunque no se detallan los componentes de vision.

El proceso de cuantizacion si esta documentado: GPTQ de 4 bits con group size 64, cuantizacion simetrica, `desc_act` activado y damp percent de 0,05. Se uso un conjunto de calibracion mixto de 128 muestras con longitud de secuencia 4096. El toolchain empleado fue GPTQModel 7.1.0, transformers 5.11.0, torch 2.9.1 y CUDA 12.8. La evaluacion de fidelidad se realizo sobre hardware FPGA de Positron con el runtime `tron`, comparando la generacion greedy de 13 prompts fijos (codigo, ingles tecnico y cientifico, chat multi-turno, uso de herramientas, arabe, chino, japones y espanol) sobre 12.169 posiciones.

## Capacidades
- Generacion de texto conversacional en modo instruccion (`-it`).
- Entrada multimodal imagen-texto segun el pipeline `image-text-to-text` declarado.
- Razonamiento y generacion de codigo, evidenciado por los prompts de evaluacion que cubren codigo e ingles tecnico.
- Uso de herramientas (tool use), incluido en el conjunto de prompts de evaluacion.
- Conversacion multi-turno.
- Capacidad multilingue parcial: la evaluacion incluye arabe, chino, japones y espanol, aunque no hay lista oficial de idiomas soportados.
- Compatible con `transformers` y con endpoints (tag `endpoints_compatible`).
- No se documentan modo thinking, audio ni otras capacidades especiales.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en varios idiomas (la evaluacion cubre espanol, arabe, chino y japones) con un peso de 4 bits que reduce el coste de despliegue en GPU.
- Generacion de codigo asistida: los prompts de evaluacion incluyen codigo, por lo que el modelo es adecuado para autocompletado y generacion de fragmentos en entornos de desarrollo integrado con inferencia local en GPU.
- Asistentes con uso de herramientas: el soporte de tool use permite integrarlo en agentes que invocan APIs o funciones externas en flujos multi-paso.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` habilita tareas de extraccion o descripcion sobre capturas, formularios o imagenes acompanadas de texto.
- Despliegue en infraestructura con VRAM limitada: al ser una cuantizacion GPTQ de 4 bits con repo de 8,0 GB, es una opcion para servir el modelo en GPU de gama alta consumer o profesional con menos memoria que la version bf16.
- Evaluacion comparativa de cuantizaciones: los metadatos de fidelidad (KL 0,0582, top-1 93,8%) permiten usar este artefacto como referencia en estudios de degradacion por cuantizacion frente a otras tecnicas.
- Investigacion multilingue: la cobertura de prompts en arabe, chino, japones y espanol lo hace util para pruebas preliminares de calidad multilingue en entornos de investigacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion publicada mide fidelidad frente al modelo original en bf16:

| Metrica | Este build |
|---|---|
| Divergencia KL media frente al original (nats por token, menor es mejor) | 0,0582 |
| Divergencia KL percentil 95 (media de los valores por prompt) | 0,278 |
| Coincidencia top-1 con el original | 93,8% |

Estas cifras se midieron sobre 12.169 posiciones en 13 prompts fijos y no deben compararse con mediciones de KL sobre otros textos o promediadas de otra forma, como los resultados de llama.cpp sobre WikiText.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 8,0 GB en pesos de 4 bits, por lo que la huella de pesos ronda ese orden de magnitud, a lo que hay que sumar cache KV y overhead del runtime (no cuantificado en la informacion).
- GPU recomendadas: no disponibles; la evaluacion se realizo en hardware FPGA de Positron con el runtime `tron`, no en GPU.
- Cabe en GPU consumer: no confirmado en la informacion; por tamano de pesos de 4 bits es plausible en GPU consumer de gama alta, pero no hay dato verificado.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `positron-ai/google_gemma-4-12B-it-ingest-best-gptq-permuted` | 12B nominales (sin verificar) | no disponible | GPTQ 4-bit | `apache-2.0` en HF / licencia Gemma 4 en model card | Hugging Face, 593 descargas |
| `google/gemma-4-12B-it` (original) | 12B nominales | no disponible | bf16 | licencia Gemma 4 de Google | Hugging Face (modelo base) |
| Otras cuantizaciones GPTQ/AWQ/GGUF de Gemma 4 12B | 12B nominales | no disponible | 4-bit u otras | segun autor | no disponible en la informacion |

No se dispone de datos de rendimiento de tareas para comparar frente a alternativas de la misma categoria.

## Limitaciones y advertencias
- La divergencia KL de 0,0582 y la coincidencia top-1 del 93,8% indican una degradacion no nula frente al modelo bf16; en tareas sensibles a la precision conviene validar antes de produccion.
- Las metricas de fidelidad dependen del texto evaluado y no son comparables con mediciones de KL sobre otros corpus o promediadas de otra forma.
- Discrepancia de licencia: la ficha de Hugging Face declara `apache-2.0`, pero la model card enlaza a la licencia de Gemma 4 de Google y senala que las restricciones de uso del modelo original siguen aplicando. Verificar antes de uso comercial.
- No hay lista oficial de idiomas soportados; la cobertura multilingue solo esta evidenciada por los prompts de evaluacion.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar el despliegue.
- El recuento de parametros de 12B proviene del nombre del modelo y no esta verificado.
- No se indica si el modelo soporta tool calling de forma nativa ni el formato esperado de las llamadas.

## Enlaces
- Hugging Face: https://huggingface.co/positron-ai/google_gemma-4-12B-it-ingest-best-gptq-permuted
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
