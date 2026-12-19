# Wave-Official/taiko_one-pico-300m-dense

## Resumen

Taiko One Pico (300M Dense) es un modelo de generacion de texto de 310.831.104 parametros desarrollado por Wave-Official, presentado por sus autores como un prototipo de modelo denso de tamano minimo que aun conserva capacidad de generar texto coherente. Se trata de un transformer denso (sin mezcla de expertos) entrenado desde cero con PyTorch y las librerias de Hugging Face, y distribuido en formato safetensors para su uso con transformers y text-generation-inference.

El modelo esta orientado a generacion de texto en ingles y su model card menciona el uso de datasets como SmolTalk, DailyDialog y conjuntos de codigo Python (flytech/python-codes-25k aparece como dataset declarado en los metadatos). Su relevancia es limitada pero ilustrativa: sirve como ejercicio reproducible de entrenamiento de un modelo pequeno, con scripts de construccion de datos y entrenamiento incluidos, y como referencia para estudiar los limites de escala en modelos de ~300M de parametros.

La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios. El autor reconoce explicitamente que el modelo se entreno con menos de 6.000 millones de tokens, por debajo del minimo recomendado por la ley de escala de Chinchilla, y que en algunos aspectos rinde peor que SmolLM2-135M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin MoE), segun la denominacion "dense" del nombre del modelo; detalles internos no disponibles |
| Parametros totales | 310.831.104 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no se documentan cuantizaciones GGUF o similares) |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer denso de 300M de parametros (310.831.104 segun los metadatos del Hub). No se publican detalles sobre numero de capas, dimensiones de atencion, tipo de atencion ni funcion de activacion. El entrenamiento se realizo con PyTorch (torch), tokenizers y datasets de Hugging Face, numpy, tqdm, pyarrow y safetensors, en Google Colab y Kaggle Notebook. El repositorio incluye scripts `build_data.py` y `train.py` para reproducir el pipeline de datos y el entrenamiento.

Los datos de entrenamiento provienen de SmolTalk, DailyDialog y conjuntos de codigo Python, con `flytech/python-codes-25k` declarado como dataset en los metadatos. El autor indica que se usaron menos de 6.000 millones de tokens, por debajo del minimo de la ley de escala de Chinchilla para este tamano de modelo. No se documenta si hubo fases de RLHF, DPO u otro ajuste por preferencias, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Generacion de codigo Python, dado que parte del entrenamiento usa datasets de codigo.
- Conversacion basica de multiples turnos, con un comando `/reset` documentado para reiniciar el estado de la conversacion cuando el modelo se desvia del tema.
- Interfaz de linea de comandos propia (`python -m tk1`) con control de `temperature`, `top-k` y `repetition-penalty`.
- Compatibilidad con el pipeline `text-generation` de transformers y con text-generation-inference.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado y experimentacion educativa: el repositorio incluye `build_data.py` y `train.py`, por lo que es adecuado para estudiar el ciclo completo de construccion de datos y entrenamiento de un modelo de ~300M de parametros en entornos gratuitos como Colab o Kaggle.
- Generacion de texto en ingles de baja latencia en CPU o GPU de gama baja: con 310M de parametros en safetensors, la inferencia cabe en memoria de un portatil y permite experimentar con decodificacion (temperatura, top-k, penalizacion de repeticion) sin infraestructura dedicada.
- Asistente conversacional de demostracion: la demo publica en Hugging Face Spaces muestra su uso como chatbot basico; es util para validar interfaces de chat antes de migrar a un modelo mayor.
- Autocompletado y generacion de fragmentos de codigo Python: el entrenamiento con datasets de codigo permite generar snippets simples, siempre con revision humana dado el riesgo de errores sintacticos.
- Base para ajuste fino (fine-tuning) de bajo coste: al ser un modelo pequeno y con licencia GPL-3.0, puede servir como punto de partida para experimentos academicos de ajuste fino en dominios concretos.
- Evaluacion comparativa de leyes de escala: el propio autor lo compara con SmolLM2-135M y documenta el subentrenamiento respecto a Chinchilla, lo que lo convierte en un caso de estudio para analisis de eficiencia de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza una hoja de calculo externa con metricas comparativas frente a SmolLM2, pero los valores no aparecen en la informacion proporcionada. El unico dato cualitativo es la afirmacion del autor de que el modelo es "peor que SmolLM2-135M en algunos aspectos".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 (310M de parametros x 4 bytes), unos 0,65 GB en fp16/bf16 y menos de 0,5 GB en cuantizacion de 8 bits. No se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, T4, A100 o H100 sin problemas, y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en portatiles con GPU integrada.
- Opciones de despliegue: transformers (pipeline `text-generation`), text-generation-inference (etiqueta declarada en el Hub) y la CLI propia `python -m tk1`. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Taiko One Pico 300M Dense | 310.831.104 | No disponible | GPL-3.0 | Hugging Face (87 descargas, 2 likes) | Entrenado con <6B tokens; autor indica que en algunos aspectos es peor que SmolLM2-135M |
| SmolLM2-135M | 135M | No disponible en la informacion proporcionada | Apache-2.0 (no verificado en esta ficha) | Hugging Face | Referencia citada por el propio autor como superior en algunos aspectos |
| SmolLM2-360M | 360M | No disponible en la informacion proporcionada | Apache-2.0 (no verificado en esta ficha) | Hugging Face | Alternativa de tamano comparable en la familia SmolLM2 |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se aportan cifras de rendimiento porque no se han publicado en la documentacion consultada.

## Limitaciones y advertencias

- Entrenamiento subescalado: menos de 6.000 millones de tokens, por debajo del minimo de Chinchilla para su tamano, lo que limita la calidad y coherencia de las respuestas.
- Deriva tematica: el autor advierte que el modelo puede desviarse del tema y recomienda usar `/reset` para reiniciar la conversacion.
- Rendimiento inferior a SmolLM2-135M en algunos aspectos, segun la propia model card.
- Riesgo de alucinacion y de generar codigo Python incorrecto, dado el entrenamiento limitado y la inclusion de datasets de codigo.
- Cobertura linguistica restringida al ingles; no se documenta soporte multilingue.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con ventanas largas.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden resultar incompatibles con productos propietarios; conviene revisar el cumplimiento antes de uso comercial.
- Modelo experimental con muy baja adopcion (87 descargas, 2 likes) y sin benchmarks publicados en la informacion disponible; no se recomienda para produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wave-Official/taiko_one-pico-300m-dense
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Wave-OfficialIndia/taiko-one-pico-demo
- Hoja de metricas comparativas con SmolLM2: https://docs.google.com/spreadsheets/d/1E6HlJmGhy2038AaUBPPeDLzkgDikD0g5ccVKkuvXvAU/edit?usp=sharing
- Dataset declarado: https://huggingface.co/datasets/flytech/python-codes-25k
