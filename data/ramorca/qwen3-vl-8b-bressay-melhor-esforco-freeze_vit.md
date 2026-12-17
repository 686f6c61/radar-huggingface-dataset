# ramorca/qwen3-vl-8b-bressay-melhor-esforco-freeze_vit

## Resumen

`ramorca/qwen3-vl-8b-bressay-melhor-esforco-freeze_vit` es un ajuste fino mediante LoRA del modelo multimodal `Qwen/Qwen3-VL-8B-Instruct` de Alibaba, orientado a la transcripcion automatica de texto manuscrito (HTR, *handwritten text recognition*) en portugues brasileno. El autor, `ramorca`, entrena el adaptador sobre el dataset BRESSAY, un corpus de documentos manuscritos brasilenos con anotaciones a nivel de palabra, linea y parrafo.

El modelo conserva el backbone Qwen3-VL de aproximadamente 8.770 millones de parametros y aplica un LoRA de rango 16 sobre los modulos de atencion y MLP del componente de lenguaje, manteniendo el codificador visual congelado (`freeze_vit`). El resultado es un sistema especializado en transcribir recortes de escritura manuscrita devolviendo unicamente el texto reconocido, sin explicaciones adicionales.

Su relevancia radica en que aborda una tarea de nicho con un coste de inferencia moderado (el autor reporta entre 8,62 y 18,90 USD por cada 1.000 paginas segun el nivel de recorte) y con metricas publicadas de CER, WER y exact match sobre un conjunto de test de 2.400 recortes. Es un ejemplo de adaptacion eficiente de un VLM generalista a un dominio documental concreto mediante LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language) con adaptador LoRA r=16, alpha=32, dropout=0.05 |
| Parametros totales | 8.767.123.696 (~8,77 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | portugues brasileno (dominio de entrenamiento); capacidades multilingues heredadas del base no documentadas |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,5 GB |
| Modulos LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Resolucion de imagen | por defecto (min 1024 / max 16.777.216 px) |
| Checkpoint base | Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-8B-Instruct`, un VLM de tipo transformer con codificador visual y decoder de lenguaje. Sobre ese backbone se aplica un LoRA con rango 16, alpha 32 y dropout 0,05 en los siete modulos lineales de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El codificador visual se congela (`freeze_vit=True`), de modo que el ajuste se concentra en la parte de lenguaje y en la proyeccion multimodal. El learning rate es 1e-4 con scheduler coseno y warmup del 5 %, durante 2 epocas (15.000 pasos, 10,486 GPU-hora).

El entrenamiento utiliza 60.000 muestras del split `training` de BRESSAY, repartidas en 35.439 palabras (sin repeticion), 19.561 lineas (sin repeticion) y 5.000 lineas de parrafo procedentes de 2.733 parrafos unicos (factor de repeticion 1,83x, con copias explicitas en el manifiesto y sin remuestreo por epoca). Se emplean tres variantes de prompt (`faithful`, `simple`, `strict`) y el prompt `faithful` para evaluacion: "Transcreva fielmente o texto manuscrito nesta imagem. E uma redacao em portugues brasileiro (pode ser uma palavra, uma frase ou um paragrafo). Retorne apenas o texto transcrito, sem explicacoes." La validacion usa 640 recortes (256 palabras, 256 lineas y 128 parrafos del split `validation`).

## Capacidades

- Transcripcion de texto manuscrito en portugues brasileno a nivel de palabra, linea y parrafo.
- Generacion de texto condicionada a imagen (capacidad heredada de Qwen3-VL, no evaluada en la model card).
- Salida restringida al texto transcrito cuando se usa el prompt `faithful`, sin explicaciones ni formato adicional.
- Procesamiento de imagenes de alta resolucion (hasta 16.777.216 px configurados por defecto).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: no documentadas; el ajuste se limita a portugues brasileno.
- Modo de razonamiento (*thinking mode*), vision adicional o audio: no documentado.

## Casos de uso

- Digitalizacion de archivos historicos manuscritos: el modelo transcribe recortes de linea o parrafo con CER de 0,2238 y 0,1875 respectivamente, lo que permite procesar lotes de documentos escaneados con un coste estimado de 9,52 a 8,62 USD por 1.000 paginas.
- Extraccion de texto en formularios y actas manuscritas: al devolver unicamente el texto transcrito con el prompt `faithful`, la salida se puede encadenar directamente a un pipeline de post-procesado o a un OCR de estructura.
- Reconocimiento de palabras sueltas en cupones, cheques o etiquetas: con EM del 46,13 % y EM@80 del 51,66 % a nivel de palabra, es adecuado para tareas de verificacion asistida donde se tolera revision humana.
- Automatizacion de digitalizacion en administraciones publicas brasilenas: el ajuste esta especializado en portugues brasileno, lo que reduce errores de normalizacion linguistica frente a VLMs genericos.
- Generacion de conjuntos de datos de entrenamiento para otros modelos HTR: las transcripciones del modelo pueden servir como pseudoetiquetas para preentrenar o aumentar corpus de escritura manuscrita.
- Evaluacion comparativa de sistemas HTR: las metricas publicadas (CER, WER, EM, EM@80) y el coste por pagina permiten usar el modelo como referencia en estudios de reconocimiento de escritura.
- Integracion en pipelines de digitalizacion masiva con vLLM o TGI: al ser un VLM de ~8,77 B en safetensors, se puede servir con frameworks estandar de inferencia y escalar horizontalmente por GPU.

## Benchmarks y rendimiento

Evaluacion sobre el split `test` de BRESSAY (1.000 palabras, 1.000 lineas y 400 parrafos; 5 palabras y 1 linea descartadas por referencia vacia), con prompt `faithful` y decoding fijo:

| Nivel | Evaluadas | CER (IC95) | EM | EM@80 | WER | USD/1.000 paginas |
|---|---:|---|---:|---:|---:|---:|
| Palabras | 995 | 0,409 (0,375-0,443) | 46,13 % | 51,66 % | 0,5417 | 18,90 |
| Lineas | 999 | 0,2238 (0,1958-0,2529) | 13,61 % | 68,37 % | 0,3718 | 9,52 |
| Parrafos | 400 | 0,1875 (0,1618-0,2135) | 1,75 % | 70,25 % | 0,3149 | 8,62 |

Metricas de validacion: mejor epoca 2, val accuracy 0,2083, val CER 0,2574. En el nivel de linea, la comparacion pareada con el modelo controlado es indistinguible (EM +0,0030, IC95 -0,0120 a 0,0180, p=0,772, n=999). El coste de evaluacion se calcula con `--crops-per-page` de 412,2 / 29,7 / 4,19 segun nivel y el precio de GPU-hora de `configs/custo.yaml`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un VLM de ~8,77 B en bfloat16 se requieren aproximadamente 18-20 GB de VRAM; en cuantizacion de 8 bits, en torno a 10-12 GB; en 4 bits, en torno a 6-8 GB (estimaciones generales, no publicadas por el autor).
- GPU recomendadas: no disponibles. Por tamano, encajan A100 40/80 GB, H100, L40S o RTX 4090 24 GB en bfloat16; GPUs consumer con 12-16 GB requeririan cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 24 GB con bfloat16, y en GPUs de 12-16 GB con cuantizacion (no verificada por el autor).
- Opciones de despliegue: no documentadas por el autor. Al publicarse en safetensors, es compatible con frameworks de inferencia de VLMs como vLLM o TGI; la conversion a GGUF para llama.cpp/Ollama no esta documentada.
- Latencia y throughput: no disponibles. El autor reporta un coste de evaluacion de 8,62-18,90 USD por 1.000 paginas segun nivel de recorte, pero no latencias por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ramorca/qwen3-vl-8b-bressay-melhor-esforco-freeze_vit` | ~8,77 B | no disponible | CER 0,1875-0,409 segun nivel (BRESSAY test) | no disponible | Hugging Face (41 descargas) |
| `Qwen/Qwen3-VL-8B-Instruct` (base) | ~8,77 B | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Otros ajustes LoRA de Qwen3-VL sobre BRESSAY | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La unica comparacion publicada es interna: frente a un modelo controlado en el nivel de linea, la diferencia en EM no es estadisticamente significativa (p=0,772).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. El modelo hereda los sesgos del checkpoint base Qwen3-VL-8B-Instruct y del dataset BRESSAY.
- Riesgo de alucinacion: presente, como en cualquier VLM; el prompt `faithful` reduce explicaciones pero no garantiza que el texto transcrito corresponda a la imagen.
- Limitaciones de contexto o idioma: el ajuste esta especializado en portugues brasileno manuscrito; el rendimiento en otros idiomas o en texto impreso no esta evaluado.
- Restricciones de licencia: la licencia no esta declarada en el repositorio; antes de uso comercial debe verificarse la licencia del modelo base Qwen3-VL-8B-Instruct y del dataset BRESSAY.
- Caveats para produccion: la exactitud a nivel de palabra es baja (EM 46,13 %), por lo que no es adecuada para transcripcion sin revision humana en ese nivel; a nivel de parrafo el EM es 1,75 %, aunque EM@80 alcanza 70,25 %, lo que indica que la mayoria de errores son de caracteres aislados.
- El codificador visual esta congelado, lo que limita la adaptacion a dominios visuales muy distintos del entrenamiento.
- El repositorio tiene solo 41 descargas y 0 likes, sin validacion externa de la comunidad.
- El tamano del repositorio (17,5 GB) es superior al esperado para un LoRA puro, lo que sugiere que se publican pesos completos o el checkpoint fusionado; debe verificarse antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/ramorca/qwen3-vl-8b-bressay-melhor-esforco-freeze_vit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset BRESSAY: no disponible en la informacion proporcionada
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada
