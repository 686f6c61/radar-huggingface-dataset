# sabamaryam/gpt2-next-word-wikitext

## Resumen

`gpt2-next-word-wikitext` es un ajuste fino (fine-tuning) del modelo GPT-2 de 124 millones de parametros de OpenAI, publicado por el usuario sabamaryam en Hugging Face. El modelo parte de `openai-community/gpt2` y se ha entrenado sobre el corpus WikiText-103 (configuracion `wikitext-103-raw-v1` de Salesforce) con el objetivo declarado de mejorar la prediccion de la siguiente palabra y la generacion de texto enciclopedico en ingles.

Se trata de un modelo causal de lenguaje de proposito general y tamano pequeno, pensado para tareas de autocompletado, demostraciones educativas y experimentos de modelado del lenguaje. Su relevancia es limitada: no compite con modelos frontera, pero sirve como ejemplo reproducible de un pipeline completo de fine-tuning (limpieza, tokenizacion, bloques de 128 tokens, entrenamiento en una unica GPU T4 de Google Colab durante 2000 pasos) con licencia MIT y pesos en safetensors y ONNX.

El modelo declara una perplejidad de validacion de 36,83 sobre WikiText-103, y su autora advierte explicitamente de que se trata de un predictor estadistico de palabras, no de una base de conocimiento, por lo que no es adecuado para responder preguntas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (GPT-2) |
| Parametros totales | 124.439.808 (~124M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso bloques de 128 tokens) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors y ONNX; la model card no detalla cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un GPT-2 estandar de 124M de parametros: transformer causal decoder-only con atencion multi-cabeza y embeddings posicionales aprendidos. No incorpora innovaciones arquitectonicas propias; hereda la arquitectura de `openai-community/gpt2`.

El ajuste fino se realizo sobre WikiText-103 (`Salesforce/wikitext`, configuracion `wikitext-103-raw-v1`). Los datos de entrenamiento consistieron en 100.000 parrafos convertidos en 77.280 bloques de 128 tokens, con 1.894 bloques de validacion. El preprocesado elimino parrafos vacios y anadio un token EOS tras cada parrafo. Se entreno durante 2.000 pasos con optimizador AdamW (weight decay 0,01), tasa de aprendizaje 1e-5 con decaimiento lineal y 100 pasos de warmup, batch size de 2, en una unica GPU NVIDIA T4 de Google Colab, guardando el checkpoint con mejor perdida de validacion. No se menciona uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto en ingles con estilo formal y enciclopedico (Wikipedia).
- Prediccion de la siguiente palabra y autocompletado de frases cortas.
- Generacion autoregresiva con decodificacion por muestreo (top-k, top-p) o greedy.
- Capacidad multilingue limitada al ingles; el autor advierte de resultados debiles en otros idiomas.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), vision, audio ni capacidades multimodales.
- No dispone de ventana de contexto extendida declarada; el entrenamiento se realizo con bloques de 128 tokens.

## Casos de uso

- Autocompletado de texto en editores y formularios: el modelo puede sugerir continuaciones cortas de frases en ingles formal, aprovechando su ajuste sobre texto enciclopedico para mantener un tono informativo.
- Demostraciones educativas de modelado del lenguaje: sirve para ilustrar conceptos de perplejidad, decodificacion y fine-tuning en cursos de NLP, dado su tamano reducido y su entrenamiento reproducible en una sola GPU.
- Generacion de parrafos breves de estilo enciclopedico: util para prototipos que necesiten texto descriptivo en ingles con formato similar a Wikipedia, siempre con revision humana.
- Prototipado rapido de pipelines de transformers: el modelo se carga con `pipeline("text-generation", ...)` o `AutoModelForCausalLM`, lo que facilita pruebas de integracion en entornos de desarrollo.
- Experimentos de investigacion sobre perplexity y tokenizacion: su perplejidad declarada de 36,83 sobre WikiText-103 permite usarlo como linea base en comparaciones academicas.
- Pruebas de despliegue en entornos ligeros: al tener 124M de parametros y pesos en safetensors y ONNX, puede integrarse en servicios de inferencia modestos para validar flujos de despliegue.
- Generacion de texto sintetico de relleno en ingles: para datos de prueba en aplicaciones que requieran texto formal sin valor factual.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplexity | WikiText-103 (wikitext-103-raw-v1, validation) | 36,83 |
| Validation loss | WikiText-103 (validation) | 3,6062 |

Evolucion de la perplejidad durante el entrenamiento (declarada por el autor):

| Paso | 250 | 500 | 750 | 1000 | 1250 | 1500 | 1750 | 2000 |
|---|---|---|---|---|---|---|---|---|
| Perplexity | 42,64 | 39,56 | 38,43 | 37,85 | 37,33 | 37,12 | 36,91 | 36,83 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (124M de parametros), y menos de 0,3 GB en cuantizaciones de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo cabe en RTX 3060, RTX 4090, T4, A100 o H100 sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (pipeline y AutoModelForCausalLM), text-generation-inference (el repo esta marcado como `endpoints_compatible`), ONNX Runtime (hay pesos ONNX en el repo), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una T4, lo que sugiere que la inferencia en GPU consumer sera muy rapida para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-103 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-next-word-wikitext | 124M | no disponible (entrenado con 128 tokens) | 36,83 (declarada) | MIT | Hugging Face |
| openai-community/gpt2 | 124M | 1024 tokens | no disponible en la informacion | MIT | Hugging Face |
| gpt2-medium | 355M | 1024 tokens | no disponible en la informacion | MIT | Hugging Face |
| gpt2-large | 774M | 1024 tokens | no disponible en la informacion | MIT | Hugging Face |

La comparativa se limita a la familia GPT-2 porque el modelo es un ajuste fino de `openai-community/gpt2`. No se dispone de datos de perplejidad de los modelos base en la informacion proporcionada para comparar directamente.

## Limitaciones y advertencias

- Entrenamiento corto (2.000 pasos) sobre un subconjunto de WikiText-103, por lo que la calidad de generacion es limitada.
- Funciona mejor con ingles formal de estilo Wikipedia; el lenguaje coloquial, la jerga y otros idiomas pueden dar resultados debiles.
- La salida imita el formato de WikiText (por ejemplo, `word , word .`), ya que los datos estaban pre-tokenizados de esa forma; se recomienda un postprocesado para limpiar espacios.
- Puede producir texto inexacto, repetitivo o sesgado; el propio autor cita el ejemplo de que el prompt "The capital of France is" genero "the city of Marseille".
- No es adecuado para responder preguntas factuales ni como base de conocimiento.
- Licencia MIT: permite uso comercial con atribucion, pero el modelo hereda los sesgos de WikiText-103 y de GPT-2.
- El contexto de entrenamiento fue de 128 tokens; no hay evidencia de buen rendimiento en secuencias mas largas.
- Solo soporta ingles; no hay capacidades multilingues declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/sabamaryam/gpt2-next-word-wikitext
- Modelo base: https://huggingface.co/openai-community/gpt2
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
- Perfil del autor: https://huggingface.co/sabamaryam
