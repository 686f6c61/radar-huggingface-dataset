# Vignesh6902/minillm-30m-tinystories

## Resumen

minillm-30m-tinystories-sft es un transformer decoder-only de 26,7 millones de parametros entrenado desde cero en PyTorch puro por el autor Vignesh6902, sin frameworks de entrenamiento de alto nivel ni pesos preentrenados externos. Forma parte de un proyecto educativo (repositorio mini-llm, licencia MIT) cuyo objetivo es reproducir de extremo a extremo las practicas de ingenieria de LLM modernos: preentrenamiento, ajuste supervisado y despliegue en una unica GPU de Google Colab.

El modelo se preentrena sobre TinyStories (65,5 millones de tokens) y se ajusta con SFT sobre OpenAssistant oasst2 durante 2 epochs (640 pasos), lo que le permite adquirir un formato de asistente basico. La arquitectura incorpora tecnicas actuales de bajo coste: Pre-RMSNorm, QK-Norm por cabeza, RoPE, Grouped-Query Attention (8 cabezas de consulta y 2 de clave/valor), FlashAttention via SDPA, SwiGLU sin sesgo y embeddings ligados con vocabulario de 8.192 tokens y ventana maxima de 1.024 tokens.

Su relevancia es estrictamente formativa: sirve como referencia verificable de dinamica de preentrenamiento (enfriamiento WSD, BPB de validacion de 0,576 bits/byte en UTF-8 exacto) y de formateo conversacional tras SFT. No es un modelo apto para produccion ni para tareas que requieran fiabilidad factual o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Pre-RMSNorm, QK-Norm por cabeza, RoPE, GQA 8Q/2KV, FlashAttention/SDPA, SwiGLU sin sesgo, embeddings ligados) |
| Parametros totales | 26.748.416 segun model card; 30.942.720 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (max_seq_len) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en bfloat16 |
| Idiomas soportados | no disponible (entrenamiento en ingles: TinyStories y oasst2) |
| Licencia | MIT |
| Formato de pesos | model.pt (PyTorch, bfloat16, weights-only, sin estados del optimizador); el repo tambien declara safetensors en las etiquetas |

Vocabulario: 8.192 tokens (tokenizer.json incluido en el repositorio de codigo).

## Arquitectura y entrenamiento

Transformer decoder-only de 26,7 millones de parametros con las componentes estandar de un LLM moderno pero de escala minima: normalizacion RMS previa en lugar de LayerNorm post-residual, normalizacion QK por cabeza para estabilizar la atencion, codificacion posicional rotatoria (RoPE), atencion con consultas agrupadas (8 cabezas de consulta, 2 de clave/valor), atencion flash via SDPA de PyTorch y capa MLP SwiGLU sin terminos de sesgo. Los embeddings de entrada y la proyeccion de salida estan ligados, lo que reduce el recuento de parametros dados los 8.192 tokens de vocabulario.

El preentrenamiento se realizo sobre roneneldan/TinyStories (licencia CDLA-Sharing-1.0, 65,5 millones de tokens), un corpus de cuentos infantiles sinteticos en ingles disenado para estudiar el aprendizaje temprano de gramatica y coherencia en modelos pequenos. El autor reporta un BPB de validacion de 0,576 bits/byte medido sobre UTF-8 exacto y un calendario de learning rate WSD con fase de enfriamiento. El ajuste posterior fue SFT sobre OpenAssistant/oasst2 (Apache-2.0) durante 2 epochs y 640 pasos. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles a nivel de cuento infantil: continuaciones gramaticales y coherentes dentro de las tramas simples de TinyStories.
- Formato de asistente basico tras el SFT con oasst2, con turnos delimitados segun el template del entrenamiento.
- Tokenizacion con vocabulario de 8.192 tokens y ventana de 1.024 tokens.
- Inferencia reproducible con el script scripts/chat.py del repositorio.
- No tiene soporte documentado de tool calling ni function calling.
- No tiene modo de razonamiento extendido (etiquetas think no mencionadas en la model card).
- No hay capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Docencia y laboratorio de preentrenamiento: reproducir la curva de perdida, medir BPB en UTF-8 y estudiar el efecto del enfriamiento WSD ejecutando el pipeline completo en una sola GPU de Colab.
- Validacion de implementaciones propias de atencion: comparar una implementacion manual de GQA y RoPE contra la referencia del repositorio usando los pesos en bfloat16 como oraculo.
- Pruebas de inferencia y decodificacion: verificar el efecto de temperature, top_p y repetition_penalty con el script scripts/chat.py, incluido el diagnostico de bucles de repeticion con decodificacion greedy.
- Generacion de cuentos sinteticos para prototipado de pipelines de datos: producir continuaciones de tramas infantiles simples para probar de punta a punta un sistema de recogida, filtrado y versionado de datasets.
- Benchmarking de frameworks de inferencia: medir latencia y memoria de vLLM, llama.cpp u Ollama con un checkpoint de 30 millones de parametros y formato de convertir a GGUF manualmente, antes de escalar a modelos mayores.
- Ensayos de cuantizacion y verificacion numerica: validar rutas de conversion (bfloat16 a float16 o int8) y comprobar la degradacion del BPB en un modelo lo bastante pequeno para iterar en segundos.
- Estudio de seguridad y alucinacion a baja escala: analizar como un modelo entrenado en cuentos inventa hechos plausibles, util como caso de laboratorio sobre fiabilidad de LLM.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| BPB de validacion (preentrenamiento) | 0,576 bits/byte | Medido sobre UTF-8 exacto, modelo preentrenado |
| MMLU, HumanEval, GSM8K | no disponible | No publicados |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM en bfloat16: aproximadamente 55 MB para los pesos (2 bytes por parametro), con 15 MB adicionales en el repositorio por el archivo de pesos. En la practica la memoria la domina el contexto: 1.024 tokens con vocabulario de 8.192 ocupan pocos megas, por lo que caben holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer, incluida RTX 2060 o RTX 3050; el autor entreno en una unica GPU de Google Colab. No hay datos de rendimiento para A100 ni H100.
- Cabe en GPU consumer: si, practicamente en todas, y tambien en CPU.
- Opciones de despliegue: scripts de chat del repositorio mini-llm con PyTorch; vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint y requeririan conversion de formato.
- Latencia y throughput: no disponible. Con 30 millones de parametros y 1.024 tokens de contexto la inferencia en GPU es del orden de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| minillm-30m-tinystories | 26,7 M | 1.024 tokens | MIT | Educativo, TinyStories + SFT oasst2 |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Preentrenado en WebText, mucho mas capaz en texto general |
| DistilGPT-2 | 82 M | 1.024 tokens | MIT | Destilado de GPT-2, disponible en Ollama y transformers |
| SmolLM2-135M | 135 M | 8.192 tokens | Apache-2.0 | Preentrenado en un corpus web grande, ingles y multimodal de texto |

No hay resultados de benchmarks publicados para este modelo que permitan comparar numeros con las alternativas. El criterio de eleccion es la intencion de uso: este checkpoint es de estudio,end-to-end y reproducible en Colab; las alternativas son modelos usables fuera del laboratorio.

## Limitaciones y advertencias

- El propio autor lo declara no fiable factualmente, sin razonamiento ni aritmetica dependible, y desaconseja su uso en produccion o tareas de alto riesgo.
- Entrenado sobre cuentos infantiles sinteticos: el vocabulario y las estructuras se limitan a dominio narrativo infantil, en ingles. Los idiomas soportados no se declaran formalmente.
- Riesgo alto de alucinacion: inventa hechos y detalles de forma plausible, especialmente ante preguntas fuera del dominio de entrenamiento.
- Con decodificacion greedy (temperature=0) entra en bucles de repeticion. El autor recomienda temperature=0.7, top_p=0.9 y repetition_penalty entre 1.1 y 1.2.
- Contexto maximo de 1.024 tokens, con degradacion esperable en las ultimas posiciones de la ventana.
- Licencia MIT para codigo y notas; los conjuntos de datos subyacentes conservan sus licencias (CDLA-Sharing-1.0 para TinyStories, Apache-2.0 para oasst2), recogidas en DATA_LICENSES.md.
- Discrepancia en el recuento de parametros: la model card indica 26.748.416 y los metadatos del Hub 30.942.720. Conviene verificarla antes de fijar presupuestos de memoria o comparativas.
- El checkpoint se distribuye como model.pt en bfloat16 sin estados del optimizador; el formato GGUF o safetensors ligero para despliegue no esta provisto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vignesh6902/minillm-30m-tinystories
- Repositorio de codigo: https://github.com/vignesh277/mini-llm
- Dataset de preentrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset de SFT: https://huggingface.co/datasets/OpenAssistant/oasst2
