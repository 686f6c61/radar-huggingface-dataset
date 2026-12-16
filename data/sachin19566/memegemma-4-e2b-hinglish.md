# sachin19566/MemeGemma-4-E2B-Hinglish

## Resumen

MemeGemma-4-E2B-Hinglish es un adaptador LoRA experimental para conversación en Hinglish (mezcla de hindi e inglés) afinado sobre el modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una variante cuantizada en 4 bits de Gemma 4 E2B instruction-tuned. Lo desarrolla Sachin Mishra (usuario `sachin19566`) y su objetivo es generar respuestas conversacionales con humor contextual, sarcasmo y "roasting" amistoso, devolviendo además metadatos estructurados en JSON que permiten a una aplicación externa recuperar memes de reacción o generar subtítulos sobre plantillas reutilizables.

El modelo no genera píxeles: produce un JSON con un campo `response_type` (texto, texto y meme, solo meme o generación de meme), un `meme_id` y, opcionalmente, un `caption`. Un renderizador en Python se encarga de resolver la imagen o el GIF asociado. Se entrenó con QLoRA (rango 8, alpha 16) durante 1.000 pasos y 2 épocas sobre 4.000 ejemplos conversacionales de un dataset propio, con una ventana de secuencia de 512 tokens durante el entrenamiento.

Su relevancia es acotada: se trata de un proyecto de investigación y demostración sobre afinado de modelos pequeños para personalidades concretas y salidas estructuradas, no de un modelo de propósito general. No tiene descargas ni likes en el momento de redactar esta ficha y la licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B) con adaptador LoRA sobre el modelo base cuantizado en 4 bits |
| Parametros totales | No disponible (los pesos publicados son un adaptador LoRA; el modelo base no se detalla en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 512 tokens según la configuración de carga del ejemplo de inferencia (`max_seq_length=512`); no se especifica la ventana nativa del modelo base |
| Tipos de cuantizacion | Modelo base cargado en 4 bits (bnb-4bit); el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | Hindi (`hi`) e inglés (`en`), combinados en Hinglish |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT |
| Tamano del repositorio | 0,1 GB |
| Modelo base | `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit` |
| Metodo de entrenamiento | Supervised Fine-Tuning con QLoRA (rango 8, alpha 16) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 añadido sobre `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una versión instruction-tuned de Gemma 4 E2B cuantizada en 4 bits. El entrenamiento se realizó con Unsloth, Transformers, TRL y PEFT, con un learning rate de 0,0002, batch size 1, acumulación de gradientes de 8 pasos, 1.000 pasos de entrenamiento y 2 épocas completas sobre 4.000 registros conversacionales.

La pérdida de entrenamiento final registrada es de aproximadamente 1,12e-06 y la de validación final de 1,874. El dataset asociado (`sachin19566/MemeGemma-Hinglish-Dataset`) contiene 5.000 ejemplos conversacionales (4.000 de entrenamiento, 500 de validación y 500 de test), 2.000 ejemplos relacionados con visión (1.600/200/200), 450 memes PNG de reacción, 50 GIF animados y 50 plantillas de meme reutilizables. Sin embargo, esta versión del modelo solo se afinó con el split conversacional: no se realizó afinado específico de visión.

La innovación principal es el formato de salida estructurado: el modelo emite JSON con `response_type`, `text`, `meme_id` y `caption`, de modo que una aplicación externa puede combinar texto y recursos visuales. En la evaluación sobre 50 muestras de test se reporta un 100 % de JSON válido, un 100 % de `response_type` correcto y un 86 % de `meme_id` correcto. Estas métricas son de formato y recuperación de identificadores, no de calidad humorística.

## Capacidades

- Generación de texto conversacional en Hinglish con tono informal, humor y sarcasmo.
- Salida estructurada en JSON con cuatro modos de respuesta: `text`, `text_and_meme`, `meme_only` y `generate_meme`.
- Recuperación de memes de reacción por identificador (`meme_id`) y generación de subtítulos sobre plantillas reutilizables.
- Conversación multi-turno dentro de la ventana configurada (512 tokens en el ejemplo de carga).
- Soporte de instrucciones mediante system prompt incluido en el repositorio.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa según la información disponible.
- No incluye capacidades de visión efectivas: aunque el dataset contiene ejemplos visuales, no se afinó para visión y el modelo no genera píxeles; el renderizado lo hace un script Python externo.
- Capacidades multilingües limitadas a hindi e inglés en registro Hinglish.

## Casos de uso

- Chatbot de entretenimiento en Hinglish: el modelo mantiene conversaciones informales con humor y sarcasmo, devolviendo JSON que la aplicación interpreta para mostrar texto y, opcionalmente, un meme de reacción acorde al contexto.
- Asistente de memes para redes sociales: a partir de una frase del usuario, el modelo elige un `meme_id` existente o genera un `caption` sobre una plantilla, que un renderizador Python convierte en imagen lista para publicar.
- Personalización de asistentes con "personalidad desi": el system prompt incluido y el estilo de salida permiten integrar el modelo como capa conversacional en aplicaciones de mensajería con tono cercano y bromista.
- Proyectos educativos de GenAI: sirve como ejemplo reproducible de afinado QLoRA con Unsloth sobre un modelo pequeño y de diseño de salidas JSON verificables con métricas de validez.
- Investigación sobre modelos pequeños con salida estructurada: el repositorio incluye métricas de entrenamiento, script de inferencia y dataset, lo que facilita reproducir experimentos de ajuste de formato y recuperación de identificadores.
- Generación de respuestas con recursos visuales en demos interactivas: el modo `text_and_meme` permite construir interfaces donde cada respuesta del bot incluye una reacción visual, útil para prototipos de entretenimiento.
- Evaluación de calidad humorística: el modelo puede usarse como objeto de estudio en experimentos de evaluación humana de humor y sarcasmo en modelos pequeños, dado que el autor advierte que estas métricas requieren juicio humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas internas de entrenamiento y evaluación sobre un subconjunto de test de 50 muestras:

| Metrica | Valor |
|---|---|
| Pérdida final de entrenamiento | ~1,12e-06 |
| Pérdida final de validación | 1,874 |
| JSON válido | 100,0 % |
| `response_type` correcto | 100,0 % |
| `meme_id` correcto | 86,0 % |
| Muestras de test evaluadas | 50 |

El propio autor advierte que estas métricas no deben interpretarse como benchmarks independientes de calidad humorística.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargar el modelo base en 4 bits con `load_in_4bit=True` y `max_seq_length=512`, el consumo es propio de un modelo pequeño cuantizado, pero no se publican cifras concretas.
- GPU recomendadas: no disponible; el script de inferencia incluido requiere una GPU CUDA compatible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base (E2B) y la carga en 4 bits, aunque no se especifican modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: Unsloth (`FastModel.from_pretrained`), Transformers y PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos disponibles del modelo y marca como no disponible la comparación cuantitativa:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MemeGemma-4-E2B-Hinglish | No disponible (adaptador LoRA sobre Gemma 4 E2B) | 512 tokens en configuración de carga | No disponible | Afinado QLoRA para Hinglish y memes |
| Gemma 4 E2B (base) | No disponible en la información | No disponible | No disponible | Modelo base instruction-tuned cuantizado en 4 bits |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental entrenado con datos sintéticos; el dataset contiene variaciones de un conjunto limitado de escenarios.
- La calidad del humor y del sarcasmo requiere evaluación humana y no está garantizada por las métricas reportadas.
- Puede generar JSON inválido o identificadores de meme incorrectos (el 14 % de `meme_id` falló en la evaluación de test).
- Los memes son ilustraciones procedurales, no imágenes reales ni generadas por el modelo.
- No se realizó afinado específico de visión; el renderizado de imágenes es responsabilidad de un script Python externo.
- Los pesos publicados son adaptadores LoRA: se necesita el modelo base compatible para la inferencia.
- El script de inferencia incluido requiere una GPU CUDA.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- La ventana de contexto usada en el ejemplo de carga es de 512 tokens, adecuada para conversaciones cortas pero limitada para diálogos largos.
- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo entrenado con datos sintéticos en Hinglish, es previsible que refleje los sesgos de ese corpus, pero no se documentan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sachin19566/MemeGemma-4-E2B-Hinglish
- Dataset de entrenamiento: https://huggingface.co/datasets/sachin19566/MemeGemma-Hinglish-Dataset
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Meme de ejemplo: https://huggingface.co/datasets/sachin19566/MemeGemma-Hinglish-Dataset/resolve/main/memes/celebrate_0_0.png
