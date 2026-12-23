# Tugrases/trenet-plus-v4-medium-base

## Resumen

trenet-plus-v4-medium-base es un modelo de lenguaje de tipo base (preentrenamiento) para turco, desarrollado por Tugrases y entrenado desde cero con 70 millones de parámetros. Se trata de la variante "medium" de la familia trenet-plus v4, que también incluye versiones nano y mini, y que cuenta con una versión ajustada para chat (trenet-plus-v4-medium) separada de este checkpoint base.

El modelo emplea una arquitectura transformer decoder-only denominada `trenet4`, con 17 capas, dimensión oculta de 576 y FFN con activación ReLU². Fue preentrenado con aproximadamente 7.000 millones de tokens de turco general, texto educativo, matemáticas y preguntas y respuestas, y utiliza un tokenizador BPE byte-level específico para turco con un vocabulario de 8.192 tokens.

Es relevante como ejemplo de modelo pequeño de idioma específico (small language model) entrenado íntegramente desde cero para turco, con licencia MIT y pesos en safetensors. No es un modelo de chat: su función es la continuación de texto, y el propio autor advierte de que puede generar contenido incorrecto o inapropiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`trenet4`), 17 capas, dimension 576, FFN con ReLU² |
| Parametros totales | 70.004.752 (~70 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only llamada `trenet4`, con 17 capas, dimensión de modelo de 576 y una red feed-forward con activación ReLU². El tokenizador es un BPE byte-level entrenado para turco con un vocabulario de 8.192 tokens, un tamaño reducido coherente con el presupuesto de parámetros del modelo.

El preentrenamiento se realizó desde cero sobre aproximadamente 7.000 millones de tokens procedentes de turco general, texto educativo, matemáticas y preguntas y respuestas. Los detalles del conjunto de datos no se publican. El autor indica que se trata de un modelo base, no ajustado para chat; la versión conversacional es un checkpoint distinto (trenet-plus-v4-medium). En la model card se documentan los tokens especiales de formato de chat: `<|user|>` (id 3), `<|assistant|>` (id 4) y `<|endoftext|>` (id 0). No se mencionan técnicas de RLHF, DPO ni innovaciones de inferencia como decodificación especulativa.

## Capacidades

- Generación de texto por continuación de prompt en turco; no es un modelo de instrucciones ni de chat.
- Modelado de lenguaje general y texto educativo en turco.
- Capacidad limitada de razonamiento y respuesta a preguntas de opción múltiple, cercana al nivel de azar según los benchmarks publicados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: únicamente turco.
- No se documenta modo de razonamiento (etiquetas think), visión ni audio.

## Casos de uso

- Continuación de texto en turco para prototipos: el modelo puede completar prompts en turco con una ventana de 2.048 tokens, adecuado para experimentos de generación de texto en entornos de investigación con recursos limitados.
- Estudio de modelos pequeños de idioma específico: sirve como referencia reproducible para analizar el comportamiento de modelos de 70 millones de parámetros entrenados desde cero en turco, con métricas BPB y benchmarks abiertos publicados.
- Base para fine-tuning posterior: al ser un modelo base con licencia MIT y pesos safetensors, puede partirse de él para ajustes supervisados en tareas concretas de turco (clasificación, extracción, generación de texto especializado).
- Evaluación de tokenizadores para turco: su tokenizador BPE byte-level de 8.192 tokens puede analizarse para estudiar la eficiencia de tokenización en turco frente a tokenizadores multilingües más grandes.
- Generación de texto educativo de baja latencia: con 70 millones de parámetros, el modelo puede ejecutarse en CPU o GPU de gama baja para generar borradores de texto en turco en aplicaciones donde la latencia y el coste importan más que la calidad.
- Benchmarking comparativo de modelos pequeños: los resultados publicados en XCOPA-TR, HellaSwag-TR, WinoGrande-TR, ARC, PIQA, Belebele-TR y TurkishMMLU permiten usarlo como línea base en comparaciones de modelos pequeños para turco.

## Benchmarks y rendimiento

El autor publica métricas de validación (BPB, bits por byte, menor es mejor) y benchmarks abiertos en turco con precisión 0-shot / 5-shot (%). La model card advierte de que, en este tamaño, todos los modelos están cerca del nivel de azar.

| Benchmark | Azar | v4-nano-base | v4-mini-base | v4-medium-base |
|---|---:|---:|---:|---:|
| BPB validacion, turco general (menor mejor) | no aplica | 0.955 | 0.954 | 0.929 |
| BPB validacion, Wikipedia (menor mejor) | no aplica | 1.003 | 0.963 | 0.933 |
| XCOPA-TR | 50.0 | 54.6/54.6 | 56.0/55.8 | 56.8/57.6 |
| HellaSwag-TR | 25.0 | 26.6/26.0 | 28.2/28.0 | 29.2/28.7 |
| WinoGrande-TR | 50.0 | 49.6/48.5 | 47.0/49.4 | 49.4/49.0 |
| ARC-Challenge-TR | 25.0 | 26.5/25.0 | 25.8/24.4 | 25.9/25.2 |
| ARC-Easy-TR | 25.0 | 36.1/37.7 | 36.6/39.4 | 36.7/39.7 |
| PIQA-TR | 50.0 | 58.0/57.8 | 59.4/58.8 | 60.1/60.1 |
| Belebele-TR | 25.0 | 31.7/31.7 | 31.0/31.0 | 32.3/32.3 |
| TurkishMMLU | 20.0 | 19.8/20.4 | 20.7/21.7 | 19.3/20.0 |
| Media (8 benchmarks) | 33.8 | 37.9/37.7 | 38.1/38.6 | 38.7/39.1 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en pesos safetensors en precisión completa (el tamaño del repositorio es de 0,3 GB); en float16 rondaría los 140 MB y en cuantizaciones de 8 o 4 bits sería inferior a 100 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090, así como en Apple Silicon y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con más de 1 GB de VRAM; también es viable en CPU para inferencia interactiva.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; el autor proporciona un script `generate.py` basado en PyTorch, tokenizers y safetensors, con modo interactivo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| trenet-plus-v4-medium-base | 70 M | 2.048 | Base, solo turco, entrenado desde cero | MIT | Hugging Face |
| trenet-plus-v4-mini-base | no disponible | no disponible | Base, solo turco, misma familia | MIT (segun model card de la familia) | Hugging Face |
| trenet-plus-v4-nano-base | no disponible | no disponible | Base, solo turco, misma familia | MIT (segun model card de la familia) | Hugging Face |
| trenet-plus-v4-medium | no disponible | no disponible | Chat, solo turco, misma familia | MIT (segun model card de la familia) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de instrucciones: solo continúa texto y puede generar contenido incorrecto o inapropiado, según advierte el autor.
- Riesgo de alucinación alto: la propia model card incluye un ejemplo de salida con errores factuales sobre fotosíntesis.
- Rendimiento en benchmarks cercano al azar en la mayoría de tareas (media de 38,7/39,1 frente a 33,8 de azar en 8 benchmarks), lo que limita su uso en tareas que requieran razonamiento fiable.
- Solo soporta turco; no hay capacidades multilingües documentadas.
- Contexto limitado a 2.048 tokens.
- Los detalles del conjunto de datos de entrenamiento no se publican, lo que dificulta evaluar sesgos y composición.
- Licencia MIT: permite uso comercial, pero al ser un modelo base experimental conviene validar su calidad antes de integrarlo en producción.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia optimizados (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face (modelo base): https://huggingface.co/Tugrases/trenet-plus-v4-medium-base
- Hugging Face (versión chat): https://huggingface.co/Tugrases/trenet-plus-v4-medium
