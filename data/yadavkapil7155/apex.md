# yadavkapil7155/Apex

## Resumen

Apex es un modelo de lenguaje de tipo GPT, decoder-only, de aproximadamente 89,6 millones de parametros, entrenado desde cero en PyTorch puro por el usuario yadavkapil7155. Se ha preentrenado sobre unos 1,28 mil millones de tokens del corpus C4 en ingles y posteriormente fine-tuneado con Supervised Fine-Tuning sobre Databricks Dolly 15k para funcionar como asistente que sigue instrucciones.

Es relevante por su caracter completamente abierto y reproducible: no emplea pesos preentrenados externos, el codigo de arquitectura, entrenamiento y evaluacion esta publicado en el repositorio del autor, y su tamano permite ejecutarlo en CPU de portatil con menos de 300 MB de RAM. La ventana de contexto es de 512 tokens y usa un tokenizador BPE de tiktoken con vocabulario de 50.257 tokens.

Su utilidad practica es acotada: sirve como referencia didactica, para pruebas de concepto de bajo coste y para integrarse en entornos con recursos muy limitados, pero no compite con modelos de mayor tamano en razonamiento, codigo o conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (Pre-LN, atencion con `F.scaled_dot_product_attention`, pesos de embedding y cabeza LM compartidos) |
| Parametros totales | 89.554.944 (metadatos del Hub; la model card indica 63.823.360 ~ 89,62M, dato inconsistente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors/PyTorch; la model card menciona FP16 y FP32 para el calculo de peso, no formatos cuantizados como GGUF o GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,6 GB) y checkpoints PyTorch `.pt` en el repositorio del autor |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con dimension de embedding `d_model = 512`, 12 bloques transformer, 8 cabezas de atencion (`head_dim = 64`) y dimension de feed-forward `d_ffn = 2048` (4 x `d_model`). Emplea pre-normalizacion (Pre-LN), atencion fusionada mediante `F.scaled_dot_product_attention` y comparticion de pesos entre el embedding de tokens y la cabeza de salida LM (`wte.weight`). El tokenizador es un BPE de matiz OpenAI `tiktoken` (`r50k_base`, vocabulario de 50.257 tokens).

El preentrenamiento se realizo sobre aproximadamente 1,28 mil millones de tokens del corpus C4 en ingles, partiendo de inicializacion aleatoria N(0, 0,02), con AMP FP16, scheduler de learning rate cosenoidal y chequeo multi-cloud. La perdida de preentrenamiento reportada es de ~4,02. Despues se aplico SFT sobre Databricks Dolly 15k durante 3 epocas, con enmascaramiento de la perdida del prompt (`ignore_index = -1`) y desplazamiento autoregresivo de 1 token, alcanzando una perdida de ~3,17. El autor menciona un buffer de contexto de ventana deslizante para mantener memoria multi-turno dentro de los 512 tokens y un sistema de guardrails en dos capas (heuristica por palabras clave y filtrado neuronal de toxicidad con `unitary/toxic-bert`).

## Capacidades

- Generacion de texto autoregresiva en ingles con muestreo top-p y temperatura.
- Seguimiento de instrucciones basicas tras el SFT, con formato de prompt `### Instruction:` / `### Response:`.
- Conversacion multi-turno dentro de una ventana de 512 tokens mediante buffer de contexto deslizante.
- Guardrails de seguridad en entrada y salida (filtro por palabras clave y modelo de toxicidad `unitary/toxic-bert`).
- No hay evidencia documentada de tool calling, function calling, uso de agentes, razonamiento multi-paso, codigo, matematicas avanzadas, vision, audio, modo pensamiento ni otras capacidades multimodales.
- Capacidad multilingue limitada al ingles, segun los metadatos y la model card.

## Casos de uso

- Prototipado docente de extremo a extremo: el modelo permite mostrar el ciclo completo (tokenizacion, preentrenamiento, SFT y generacion) con un coste minimo, porque toda la pipeline esta escrita en PyTorch y se ejecuta en CPU.
- Pruebas de concepto de asistentes conversacionales con memoria de corto alcance: el buffer de ventana deslizante mantiene el contexto de las ultimas interacciones dentro de los 512 tokens, suficiente para demos de dialogo sencillas.
- Despliegue en dispositivos con recursos muy limitados: con unos 128 MB en FP16 y menos de 300 MB de RAM, puede embeberse en aplicaciones de escritorio o entornos sin GPU.
- Filtrado o clasificacion ligera de texto: combinado con el guardrail basado en `unitary/toxic-bert`, puede actuar como capa de saneamiento de entradas y salidas en sistemas mas grandes.
- Generacion de texto de relleno o borradores en aplicaciones con presupuesto de inferencia muy estrecho, aceptando la perdida de calidad frente a modelos mayores.
- Banco de pruebas para investigacion de tecnicas de entrenamiento (scheduler cosenoidal, AMP, SFT con mascara de prompt, packing de tokens con cache mapeado en memoria) gracias a su codigo abierto y pequeno tamano.
- Regresion y validacion de infraestructura de despliegue (por ejemplo, probar pipelines de inferencia concretos con un modelo ligero antes de escalar a modelos mayores).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta las perdidas de entrenamiento: ~4,02 en preentrenamiento sobre C4 en ingles y ~3,17 en SFT sobre Databricks Dolly 15k.

## Requisitos de hardware

- VRAM estimada: del orden de 128 MB para pesos en FP16 y unos 255 MB en FP32; con cache de clave/valor y estados intermedios para contexto de 512 tokens y vocabulario de 50.257, cabe comodamente por debajo de 1 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y tambien en CPU de portatil con menos de 300 MB de RAM, segun el autor.
- Opciones de despliegue: PyTorch nativo con el codigo del autor (`model.py`, `config.py`, `tokenizer.py`), interfaz Gradio incluida (`app.py`) e integracion con la libreria `transformers` segun los tags del Hub. No hay instrucciones documentadas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor afirma ejecucion rapida en CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| Apex (yadavkapil7155) | ~89,6M | 512 tokens | MIT | Hugging Face y repo GitHub del autor | Solo perdidas de entrenamiento (~4,02 preentrenamiento, ~3,17 SFT) |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face y OpenAI | Benchmarks publicados en el paper de GPT-2 |
| distilgpt2 | 82M | 1024 tokens | MIT | Hugging Face | Destilado de GPT-2; evaluaciones publicadas por Hugging Face |
| TinyStories-33M o modelos pedagogicos similares | ~33M | variable segun implementacion | no disponible para este modelo concreto | Hugging Face | Datos limitados a tareas narrativas |

La comparativa con modelos de la misma categoria debe tomarse con cautela: Apex esta entrenado solo con unos 1,28B de tokens y no tiene evaluaciones estandar publicadas, mientras que GPT-2 small y distilgpt2 cuentan con evaluaciones reproducibles y contextos mayores.

## Limitaciones y advertencias

- Ventana de contexto muy corta (512 tokens): no es adecuada para documentos largos, conversaciones extensas ni tareas que requieran mantener estado a lo largo de muchas interacciones.
- Modelo unicamente en ingles; no se garantiza calidad en castellano u otros idiomas.
- Riesgo alto de alucinacion y de coherencia limitada en conocimiento general, dada la escala (89,6M) y el volumen de entrenamiento (~1,28B de tokens).
- No dispone de tool calling, agentes ni capacidades de razonamiento multi-paso documentadas.
- Inconsistencia entre los parametros publicados en la model card (63.823.360) y los metadatos del Hub (89.554.944); conviene verificar antes de planificar despliegues.
- Los guardrails (palabras clave y `unitary/toxic-bert`) son heuristica y no filtros exhaustivos; no sustituyen a una moderacion en produccion.
- Licencia MIT: permite uso comercial y modificaciones, pero no exime de responsabilidad sobre sesgos y contenidos generados.
- El modelo fue creado y actualizado en fechas cercanas (agosto-diciembre de 2026) y tiene 0 descargas; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/yadavkapil7155/Apex
- Repositorio GitHub del autor: https://github.com/kapilverse/SMALL_MODEL
- `ARCHITECTURE.md` (documentacion de arquitectura del autor): referenciado en la model card como archivo local del repositorio del autor
- Paper de GPT-2 (referencia arquitectonica): https://d4mucfpksywv.cloudfront.net/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Databricks Dolly 15k (dataset de SFT): https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Corpus C4: https://www.tensorflow.org/datasets/catalog/c4
- Filtro de toxicidad `unitary/toxic-bert`: https://huggingface.co/unitary/toxic-bert
- Tokenizador tiktoken: https://github.com/openai/tiktoken
