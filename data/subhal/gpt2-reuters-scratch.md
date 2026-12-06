# SubhaL/gpt2-reuters-scratch

## Resumen

`SubhaL/gpt2-reuters-scratch` es un ajuste fino del modelo GPT-2 de OpenAI, publicado por Subhagya Lakshani (usuario SubhaL), orientado a la generación de texto en inglés con estilo periodístico. El modelo parte de la arquitectura transformer autorregresiva original de GPT-2 y se ha entrenado sobre el conjunto de datos `ingeniumacademy/reuters_articles`, compuesto por artículos de la agencia Reuters. Su propósito es generar texto que imite el registro y la estructura de una noticia.

Se trata de un modelo de tamaño muy reducido: 16.537.088 parámetros en formato safetensors, lo que corresponde a la variante más pequeña de la familia GPT-2 (la de 124M es la estándar, pero este checkpoint declara 16,5M, coherente con una configuración reducida o con pesos parciales). El repositorio ocupa 0,1 GB y la licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es limitada en el panorama actual de modelos de gran escala: se trata de un experimento académico o didáctico de ajuste fino, con 87 descargas y sin resultados de benchmarks publicados. Resulta útil como ejemplo de fine-tuning sobre un corpus periodístico concreto y para tareas de generación de texto corto en inglés, pero no compite con modelos instructivos modernos en razonamiento, código o multilingüismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (GPT-2) |
| Parametros totales | 16.537.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de GPT-2, típicamente 1.024 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar vía llama.cpp/GGUF, no documentada por el autor) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer autorregresiva de GPT-2, con atención causal estándar y decodificación token a token. No incorpora innovaciones como atención lineal, mezcla de expertos ni decodificación especulativa. El ajuste fino se realizó sobre el dataset `ingeniumacademy/reuters_articles`, una colección de artículos de Reuters en inglés, con el objetivo de que el modelo aprenda la distribución de tokens propia del texto periodístico.

La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, la configuración de hiperparámetros ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta si el entrenamiento se hizo desde cero ("scratch", como sugiere el nombre) o como fine-tuning de los pesos de GPT-2; la etiqueta `base_model: openai-community/gpt2` indica que parte de GPT-2 y se ajusta, aunque el nombre del repositorio sugiere un entrenamiento desde cero sobre el corpus. Esta ambigüedad no se resuelve en la información disponible.

## Capacidades

- Generación de texto en inglés con estilo periodístico y registro informativo.
- Continuación de prompts y generación de párrafos coherentes a corto plazo.
- Producción de titulares y cuerpos de noticia sintéticos para experimentación.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingüismo limitado al inglés; no se declaran otros idiomas.
- Sin modo de razonamiento explícito (thinking mode), visión, audio ni otras modalidades.

## Casos de uso

- Generación de texto sintético para aumento de datos: el modelo puede producir titulares y párrafos con estilo de Reuters para ampliar corpus de entrenamiento de clasificadores de noticias, gracias a su ajuste sobre el dominio periodístico.
- Prototipado de sistemas de generación de noticias: útil para demostrar pipelines de generación de texto corto en inglés antes de migrar a modelos mayores.
- Experimentación académica sobre fine-tuning: sirve como caso de estudio de ajuste de GPT-2 sobre un corpus específico, con licencia MIT que facilita su reutilización en docencia.
- Generación de resúmenes breves de noticias: aunque sin garantías de fidelidad, puede emplearse para generar borradores de sumarios en inglés a partir de contexto.
- Pruebas de infraestructura de despliegue: su tamaño reducido (0,1 GB) permite validar pipelines de inferencia con transformers, TGI o llama.cpp en entornos con recursos mínimos.
- Generación de contenido de relleno en inglés para maquetación y pruebas de interfaz, donde no se requiere precisión factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 16,5M de parámetros; menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) e incluso CPU.
- Cabe en cualquier GPU consumer y en Raspberry Pi / CPU modesta.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference, llama.cpp u Ollama previa conversión a GGUF, y endpoints compatibles según los tags del repositorio.
- Latencia y throughput: no documentados; por el tamaño, la generación en GPU es prácticamente instantánea para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SubhaL/gpt2-reuters-scratch | 16,5M | no disponible | MIT | Hugging Face |
| openai-community/gpt2 | 124M | 1.024 tokens | MIT | Hugging Face |
| openai-community/gpt2-medium | 355M | 1.024 tokens | MIT | Hugging Face |
| distilgpt2 | 82M | 1.024 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia GPT-2 por tratarse de un ajuste derivado de ella. No se dispone de datos de rendimiento comparativo del modelo ajustado frente a estas alternativas.

## Limitaciones y advertencias

- Hereda los sesgos del corpus de preentrenamiento de GPT-2 y del dataset de Reuters; puede reproducir estereotipos presentes en noticias.
- Riesgo elevado de alucinación factual: el modelo genera texto plausible pero no verificado, inadecuado para producción periodística real sin revisión humana.
- Tendencia a la repetición y a la pérdida de coherencia en secuencias largas, propia de modelos de este tamaño.
- Contexto limitado (heredado de GPT-2, no confirmado) que restringe tareas de contexto largo.
- Solo inglés; no apto para generación multilingüe.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre derechos de terceros en los datos de Reuters.
- Sin datos de evaluación publicados: no se puede certificar su calidad frente a alternativas.
- El nombre "scratch" y la etiqueta `base_model` resultan contradictorios; conviene verificar el proceso de entrenamiento antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SubhaL/gpt2-reuters-scratch
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
- Dataset de ajuste fino: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
