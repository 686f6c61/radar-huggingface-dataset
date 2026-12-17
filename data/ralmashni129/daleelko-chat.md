# Ralmashni129/daleelko-chat

## Resumen

Daleelko-chat es un adaptador LoRA de chat especializado en turismo de Belén (Palestina), desarrollado por Ralmashni129 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Resuelve un problema muy acotado: responder preguntas de visitantes sobre lugares, restaurantes, hoteles, regalos y transporte en Belén, en árabe e inglés.

El adaptador se entrenó con LoRA sobre Google Colab a partir de un conjunto de datos propio (Ralmashni129/daleelko-data) compuesto por 37 temas y 157 pares de pregunta-respuesta, durante 6 épocas con una tasa de aprendizaje de 0,0002. Su relevancia es principalmente práctica y educativa: demuestra cómo especializar un modelo pequeño (0,5B) mediante fine-tuning ligero para un dominio vertical y bilingüe con recursos mínimos.

Al estar construido sobre Qwen2.5-0.5B-Instruct, hereda la arquitectura transformer decoder-only del modelo base y su ventana de contexto, pero el adaptador no introduce nuevas capacidades generales: está diseñado explícitamente para responder solo con información sobre Belén y disculparse cuando no la conoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre Qwen2.5-0.5B-Instruct; el modelo base tiene ~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. No se introduce ninguna innovación arquitectónica propia: el adaptador modifica los pesos del modelo base mediante matrices de bajo rango, lo que permite especializarlo sin reentrenar los 0,5B parámetros completos.

El entrenamiento se realizó en Google Colab con 6 épocas y una tasa de aprendizaje de 0,0002 sobre el dataset Ralmashni129/daleelko-data, que contiene 37 temas y 157 ejemplos de pregunta-respuesta en árabe e inglés sobre turismo en Belén. No se documentan detalles sobre la composición exacta del dataset, técnicas de RLHF/DPO, ni datos de preentrenamiento adicionales. El tamaño del repositorio es de 4,0 GB, lo que sugiere que puede incluir pesos fusionados o checkpoints intermedios además del adaptador.

## Capacidades

- Generación de texto conversacional en árabe e inglés sobre turismo en Belén.
- Respuesta a preguntas sobre lugares, restaurantes, hoteles, regalos y transporte en Belén.
- Reconocimiento explícito de límites: el modelo se disculpa cuando la pregunta queda fuera de su dominio.
- Capacidad multilingüe limitada a árabe e inglés.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Hereda las capacidades generales del modelo base Qwen2.5-0.5B-Instruct, aunque el adaptador está orientado al dominio turístico.

## Casos de uso

- Asistente turístico para visitantes de Belén: el modelo puede responder en árabe o inglés preguntas sobre lugares de interés, restaurantes, hoteles, tiendas de regalos y opciones de transporte, usando su conocimiento especializado del dominio.
- Chatbot embebido en una web o aplicación móvil de turismo local: al ser un adaptador sobre un modelo de 0,5B, puede desplegarse en infraestructura modesta para atender consultas frecuentes de visitantes.
- Punto de información en hoteles u oficinas de turismo: integrado en un kiosco o interfaz de chat para resolver dudas básicas de los turistas sin personal dedicado.
- Demostración educativa de fine-tuning con LoRA: sirve como ejemplo reproducible de cómo especializar un modelo pequeño con un dataset reducido (157 pares) en un dominio vertical y bilingüe.
- Prototipado rápido de asistentes de dominio: como base para experimentar con adaptadores LoRA sobre Qwen2.5-0.5B-Instruct en otros dominios turísticos o geográficos.
- Filtrado y derivación de consultas fuera de dominio: el comportamiento de disculparse ante preguntas desconocidas permite usarlo como primera capa en un sistema de atención turística que derive consultas complejas a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 0,5B, la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM, y menos con cuantización, pero el autor no publica cifras.
- GPU recomendadas: no disponible; por el tamaño del modelo base (0,5B), cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM, aunque no está verificado por el autor.
- Opciones de despliegue: no disponible; al ser un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, podría cargarse con bibliotecas compatibles con transformers y PEFT, pero no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daleelko-chat (LoRA sobre Qwen2.5-0.5B-Instruct) | ~0,5B (base) + LoRA | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~0,5B | No disponible en la informacion | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de dominio turistico | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría (asistentes turísticos especializados). La comparación más directa es con el propio modelo base Qwen2.5-0.5B-Instruct, del que hereda arquitectura y licencia, pero el adaptador no publica métricas que permitan medir la mejora en el dominio.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo responde con información sobre Belén y se disculpa ante preguntas fuera de ese ámbito, lo que limita su uso como asistente general.
- Dataset de entrenamiento muy pequeño (37 temas, 157 pares de pregunta-respuesta), lo que aumenta el riesgo de respuestas incompletas, inexactas o poco generalizables.
- Riesgo de alucinación en preguntas sobre Belén no cubiertas por el dataset, pese al comportamiento de disculpa documentado.
- Idiomas limitados a árabe e inglés; no se documenta soporte para castellano ni otras lenguas.
- No se documentan sesgos conocidos, pero al derivar de Qwen2.5-0.5B-Instruct puede heredar los sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador no incluye garantías ni documentación sobre calidad en producción.
- No se documentan requisitos de hardware, opciones de cuantización ni formatos de despliegue, lo que dificulta su integración en producción sin validación previa.
- El pipeline no está disponible en la ficha de Hugging Face, por lo que la integración requiere configuración manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ralmashni129/daleelko-chat
- Dataset de entrenamiento: https://huggingface.co/datasets/Ralmashni129/daleelko-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
