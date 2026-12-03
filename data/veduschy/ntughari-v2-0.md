# Veduschy/ntughari-v2.0

## Resumen

Ntụgharị v2.0 es un modelo de traducción automática neuronal bidireccional inglés ↔ igbo estándar (*Igbo Izugbe*) desarrollado por Udokwu T. Ugochukwu bajo el sello Veduschy. Se trata de un transformer encoder-decoder compacto de 56,95 millones de parámetros, entrenado desde cero sin apoyarse en checkpoints multilingües preentrenados como NLLB. Resuelve un problema concreto: la traducción de calidad hacia y desde una lengua de bajos recursos como el igbo, con especial énfasis en el cumplimiento ortográfico del igbo estándar.

El modelo emplea la disposición de `MarianMTModel` (6 capas de encoder, 6 de decoder, `d_model=512`, 8 cabezas de atención), con embeddings compartidos y atados entre encoder, decoder y proyección de salida. Incluye un tokenizador SentencePiece Unigram compartido de 24.000 piezas y una longitud máxima de secuencia de 256 subtokens. Su tamaño reducido permite inferencia en CPU y cuantización INT8 de 103,22 MB.

Su relevancia actual radica en dos factores: por un lado, demuestra que es posible construir un traductor competitivo para una lengua de bajos recursos sin depender de modelos multilingües masivos; por otro, incorpora 32 tokens de glosario (`<t0>` a `<t31>`) entrenados durante la fase de SFT para traducción con terminología restringida, algo poco habitual en modelos de este tamaño. La licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (disposicion `MarianMTModel`) |
| Parametros totales | 56.950.784 (~57,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 subtokens de maxima secuencia |
| Tipos de cuantizacion | FP32 (safetensors) e INT8 dinamico (PyTorch, `model_int8.pt`) |
| Idiomas soportados | Ingles (en) e igbo estandar / Igbo Izugbe (ig) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (FP32, ~218 MB) y PyTorch INT8 (~103,22 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder clasico con 6 capas en cada bloque, 8 cabezas de atencion, `d_model=512`, `d_ff=2048` y activacion ReLU. Los embeddings estan compartidos y atados por pesos entre encoder, decoder y proyeccion de salida, lo que reduce el recuento de parametros. El tokenizador es un SentencePiece Unigram compartido de 24.000 piezas con normalizacion `nmt_nfkc`, `byte_fallback=True` y `split_digits=True`. Ademas de los tokens de direccion `<2ig>` y `<2en>`, el modelo reserva `<bt>` como marcador de fuente en back-translation etiquetada y 32 placeholders de glosario `<t0>` a `<t31>`.

El entrenamiento se desarrollo en tres etapas secuenciales sobre una unica GPU NVIDIA T4 (Google Colab). La etapa de back-translation se realizo exclusivamente con Ntụgharị v1 (ig→en) mediante auto-back-translation iterativa con etiquetado de fuente al estilo Caswell (`<bt>`), lo que mantiene los pesos y los datos sinteticos independientes de modelos de traduccion de terceros. La segunda etapa consistio en un SFT que introdujo los tokens de glosario. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del corpus, aunque menciona corpus internos curados por Veduschy que permanecen privados. El modelo declara un cumplimiento ortografico del 0,00 % de violaciones (0/997) en el dev de FLORES-200 en→ig y del 0,07 % (2/3.000) en un dev interno, medido con un motor automatico de reglas del igbo estandar (alfabeto Onwu de 36 letras, puntos diacriticos solo en `ị ọ ụ ṅ`, ausencia de marcas tonales en prosa general, armonia vocalica en pronombres sujeto y negacion `-ghi/-ghị`, y division de palabras y guiones estandar).

## Capacidades

- Traduccion bidireccional ingles → igbo estandar e igbo → ingles con etiquetas de direccion `<2ig>` y `<2en>`.
- Generacion de texto mediante decodificacion por haz (beam search), con 5 haces como valor recomendado en los ejemplos de la model card.
- Traduccion restringida por glosario mediante 32 tokens placeholder `<t0>` a `<t31>` para fijar terminologia cientifica o educativa.
- Cumplimiento ortografico del igbo estandar verificado con un motor de reglas propio (alfabeto Onwu, diacriticos, armonia vocalica).
- Capacidad de back-translation etiquetada mediante el marcador `<bt>`, util para aumentacion de datos.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas estrictamente a los pares en↔ig.

## Casos de uso

- Traduccion de documentacion tecnica y cientifica al igbo: el modelo permite fijar terminos especializados con los placeholders `<t0>` a `<t31>`, de modo que un glosario aprobado se mantiene consistente en todo el texto traducido.
- Localizacion de interfaces y contenidos web: su tamano de 57 M de parametros y su version INT8 de 103 MB permiten desplegarlo en servidores modestos o incluso en el navegador mediante ONNX, traduciendo cadenas de UI en lotes pequenos.
- Traduccion offline en dispositivos de bajos recursos: la version INT8 esta pensada para CPU, lo que habilita aplicaciones de escritorio o moviles sin conexion para comunidades igbo-parlantes.
- Atencion al cliente en igbo: con una ventana de 256 subtokens, cubre consultas y respuestas de longitud corta o media, adecuadas para turnos conversacionales simples.
- Creacion de material educativo bilingue: el modelo puede generar versiones en igbo de textos escolares, apoyandose en el glosario para mantener la terminologia curricular.
- Aumentacion de datos para otros proyectos de PLN en igbo: la capacidad de back-translation etiquetada con `<bt>` permite generar pares sinteticos ig→en que alimenten el entrenamiento de modelos posteriores.
- Investigacion en traduccion de bajos recursos: sirve como linea base reproducible (pesos abiertos, tokenizador incluido y baseline cientifico congelado de 30 frases) para comparar tecnicas de NMT sin depender de NLLB.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre FLORES-200 devtest, variante Standard Igbo / Igbo Izugbe v8:

| Tarea | Dataset | chrF++ | BLEU |
|---|---|---|---|
| Ingles → igbo | FLORES-200 devtest | 40,68 | 14,89 |
| Igbo → ingles | FLORES-200 devtest | 40,90 | 16,33 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo esta especializado exclusivamente en traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~218 MB de pesos mas activaciones) y en torno a 150-200 MB en INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una NVIDIA T4. Funciona tambien en RTX 4090, A100 o H100 sin aprovechar su capacidad, dado el reducido tamano del modelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU sin GPU.
- Opciones de despliegue: `transformers` con `MarianMTModel`, PyTorch con el checkpoint INT8 (`model_int8.pt`) para CPU, y exportacion a ONNX. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera latencia de milisegundos por frase en GPU moderna y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ntụgharị v2.0 | 56,95 M | 256 subtokens | NMT dedicado en↔ig desde cero | CC-BY-SA-4.0 | Hugging Face, pesos abiertos |
| NLLB-200 (variante pequena) | Cientos de millones | 512 tokens | NMT multilingue masivo (200 idiomas) | CC-BY-NC-4.0 | Hugging Face, uso no comercial |
| M2M-100 (418M) | 418 M | 1024 tokens | NMT multilingue (100 idiomas) | MIT | Hugging Face |

La comparacion con NLLB-200 y M2M-100 es cualitativa: no se dispone de resultados de estos modelos sobre FLORES-200 en el mismo par en↔ig dentro de la informacion proporcionada, por lo que no es posible establecer una comparacion numerica de rendimiento. La ventaja principal de Ntụgharị v2.0 es su licencia permisiva para uso comercial (frente a la CC-BY-NC de NLLB) y su tamano, dos ordenes de magnitud menor que los modelos multilingues. Como contrapartida, su cobertura linguistica se limita a un unico par de idiomas y su contexto es mas corto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con corpus curados por el autor, puede reflejar sesgos de seleccion de ese corpus.
- Riesgo de alucinacion: en traduccion automatica el riesgo se manifiesta como omisiones, adiciones o terminologia inventada, especialmente fuera del dominio cientifico o educativo para el que se optimizo el glosario.
- Limitacion de contexto: 256 subtokens maximos, insuficiente para documentos largos sin segmentacion previa.
- Cobertura limitada a ingles e igbo; no traduce entre igbo y otros idiomas.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir-igual sobre pesos derivados; los corpus internos y futuros modelos CPO/v3 del autor permanecen privados y no se incluyen.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El modelo no soporta tool calling ni razonamiento multi-paso; no debe emplearse como asistente general.
- La model card menciona 56,95 M de parametros mientras que el recuento real de safetensors es de 56.450.496; la discrepancia es menor pero conviene verificarla en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veduschy/ntughari-v2.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
