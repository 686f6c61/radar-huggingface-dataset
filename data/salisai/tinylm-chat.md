# salisai/tinyLM-chat

## Resumen

tinyLM-chat es un modelo de lenguaje conversacional de 15.587.328 parámetros desarrollado por salisai. Se trata de un fine-tuning supervisado (SFT) del modelo base salisai/tinyLM, un decoder-only transformer escrito desde cero en PyTorch. El modelo se ha entrenado sobre el dataset salisai/sft-50m-dataset para tareas de chat, con un formato de conversación explícito mediante tokens especiales de rol.

El modelo resuelve el problema de dotar de comportamiento conversacional a un LM de pretraining muy pequeño. Con una ventana de contexto de 512 tokens y solo 6 capas, está pensado como proyecto de aprendizaje más que como herramienta de producción. El propio autor advierte que, a este tamaño, cabe esperar respuestas fluidas y bien formateadas pero con errores factuales frecuentes y repeticiones.

Es relevante como referencia didáctica: documenta de forma transparente el proceso de SFT (máscara de pérdida, plantilla de chat, curvas de entrenamiento por época) y publica los pesos de la época con menor pérdida de validación (época 4), ilustrando el fenómeno de sobreajuste en modelos de muy baja capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 15.587.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16/safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors), libreria PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con d_model de 384 y 6 capas. Usa 6 cabezas de query y 2 cabezas KV (GQA), atencion de ventana deslizante de 312 tokens con cada cuarta capa global, RMSNorm, RoPE, SwiGLU y embeddings atados. El vocabulario base es de 16.000 tokens, ampliado a 16.003 con tres tokens especiales de chat: `<|user|>` (16000), `<|assistant|>` (16001) y `<|end|>` (16002), cuyas filas de embedding se inicializan en la media de los embeddings preentrenados.

El fine-tuning mantiene el objetivo de cross-entropy de siguiente token, pero aplica una mascara de perdida que solo puntua la respuesta del asistente y su token de cierre (el 78% de los tokens); el texto del usuario, las cabeceras de rol y el padding quedan con etiqueta -100. Se entrena una conversacion por fila, con padding a la derecha, durante 10 epocas con LR pico de 0,0003 (frente a 1,5e-3 en pretraining), decaimiento coseno, batch de 64 conversaciones, bf16 y una unica NVIDIA A10G. Los pesos publicados corresponden a la epoca 4, la de menor perdida de validacion.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat estructurado mediante tokens de rol.
- Respuestas de estilo atencion al cliente: aproximadamente el 44% de los datos de SFT son preguntas de soporte.
- Cierre controlado de turno mediante el token `<|end|>`, lo que permite parar la generacion de forma explicita.
- Seguimiento de conversaciones de un solo turno o multi-turno dentro de los 512 tokens de contexto.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No soporta vision, audio ni modo de razonamiento extendido.
- Multilingue: no; solo ingles.

## Casos de uso

- Prototipado de chatbots de soporte: el modelo esta entrenado mayoritariamente con preguntas de atencion al cliente, por lo que puede generar respuestas con el tono y formato esperados en ese dominio dentro de los 512 tokens de contexto.
- Educacion y experimentacion con SFT: sirve como ejemplo reproducible de pipeline de fine-tuning conversacional (plantilla de chat, mascara de perdida, seleccion de checkpoint por validacion) para quienes aprenden a entrenar LMs.
- Generacion de respuestas cortas en entornos con recursos minimos: sus 15,6 M de parametros permiten ejecutarlo en CPU o en GPUs de gama baja para pruebas de integracion.
- Pruebas de formato y tokenizacion: util para validar plantillas de chat, manejo de tokens especiales y logica de parada en pipelines propios antes de escalar a modelos mayores.
- Baseline de evaluacion: referencia para medir mejoras en tareas de chat de dominio cerrado frente a modelos mas grandes.
- Demostraciones docentes de sobreajuste: las curvas publicadas (perdida de validacion minima en la epoca 4 y posterior ascenso) permiten ilustrar el fenomeno en clase o en articulos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de validacion sobre 1.121 conversaciones reservadas del dataset de SFT:

| Epoca | Train loss | Val loss | Val ppl | Val top-1 acc |
|---|---|---|---|---|
| 0 (pre-SFT) | - | 2,9112 | 18,38 | 43,7% |
| 1 | 2,1284 | 2,0082 | 7,45 | 56,9% |
| 2 | 1,8905 | 1,9728 | 7,19 | 57,8% |
| 3 | 1,7791 | 1,9685 | 7,16 | 58,1% |
| 4 (publicada) | 1,6880 | 1,9683 | 7,16 | 58,3% |
| 5 | 1,6030 | 1,9744 | 7,20 | 58,4% |
| 6 | 1,5230 | 1,9871 | 7,29 | 58,4% |
| 7 | 1,4490 | 2,0099 | 7,46 | 58,3% |
| 8 | 1,3848 | 2,0373 | 7,67 | 58,2% |
| 9 | 1,3343 | 2,0611 | 7,85 | 58,0% |
| 10 | 1,3011 | 2,0806 | 8,01 | 57,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (15,6 M de parametros, aproximadamente 31 MB de pesos) mas el coste del contexto y del runtime.
- GPU recomendadas: cualquier GPU moderna; el autor entreno en una NVIDIA A10G, pero para inferencia basta una GPU integrada o incluso CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el modelo se carga con safetensors y PyTorch usando el codigo propio incluido en el repositorio (`model.py`, `chat_format.py`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| salisai/tinyLM-chat | 15,6 M | 512 | no disponible | Hugging Face (repo propio, codigo custom) |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2.048 | Apache 2.0 | Hugging Face, transformers, GGUF |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Hugging Face, transformers, GGUF, vLLM |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Hugging Face, transformers, GGUF |

No se dispone de datos de rendimiento comparables entre estos modelos y tinyLM-chat en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Errores factuales frecuentes y repeticiones: el propio autor lo advierte por el tamano reducido del modelo.
- Sobreajuste al dataset de SFT: la perdida de validacion minima se alcanza en la epoca 4 y empeora en las siguientes; los pesos publicados son los de esa epoca.
- Contexto muy limitado (512 tokens), lo que restringe conversaciones largas y documentos extensos.
- Solo ingles; no hay soporte multilingue documentado.
- Sin tool calling, sin capacidades de agente y sin modo de razonamiento.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Requiere codigo propio del repositorio para la carga y la generacion; no es compatible directamente con pipelines estandar de transformers.
- No apto para produccion en dominios donde la exactitud factual sea critica.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salisai/tinyLM-chat
- Modelo base: https://huggingface.co/salisai/tinyLM
- Dataset de SFT: https://huggingface.co/datasets/salisai/sft-50m-dataset
