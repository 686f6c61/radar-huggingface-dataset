# sander1946/Qwen3-0.6B-bitext-ticket-classifier

## Resumen

Qwen3-0.6B-bitext-ticket-classifier es un adaptador LoRA publicado por el usuario sander1946 sobre el modelo base Qwen/Qwen3-0.6B, orientado a clasificar mensajes de atencion al cliente en una de las 27 intenciones (intents) del dataset Bitext customer support. El adaptador se entrena mediante SFT con TRL `SFTTrainer` y PEFT `LoraConfig`, y se distribuye en formato safetensors con la libreria peft.

El modelo resuelve un problema acotado de clasificacion de texto: dado un mensaje de cliente, devuelve la etiqueta de intent correspondiente. Su relevancia practica reside en que demuestra que un modelo de 0,6B parametros puede pasar de un 8% de accuracy en el modelo base a un 100% en 100 ejemplos de evaluacion, con un coste de entrenamiento de unos 4 minutos en una GPU de consumo (RTX 4060 Laptop de 8 GB).

Se trata de un adaptador de investigacion o demostracion, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin idiomas especificados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen3-0.6B; el adaptador LoRA ocupa 0,1 GB en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max length 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B parametros. El ajuste se realiza con LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las proyecciones de atencion y MLP. El entrenamiento emplea SFT con TRL `SFTTrainer`: 800 pasos, batch size 8, learning rate 2e-4 con scheduler coseno, 24 pasos de warmup (ratio 0,03), longitud maxima 512, precision bf16 y calculo de perdida solo sobre la completion.

Los datos provienen del dataset bitext/Bitext-customer-support-llm-chatbot-training-dataset, usando unicamente las columnas `instruction` e `intent`: 4000 ejemplos para entrenamiento y 100 ejemplos separados para evaluacion (barajados con semilla 42). El prompt incluye un mensaje de sistema con la lista de las 27 intenciones mas el mensaje del cliente, y el objetivo es la etiqueta de intent. El entrenamiento se ejecuto en una NVIDIA RTX 4060 Laptop GPU de 8 GB durante aproximadamente 4 minutos.

## Capacidades

- Clasificacion de mensajes de atencion al cliente en 27 intenciones del dataset Bitext.
- Generacion de la etiqueta de intent como respuesta de texto a partir de un prompt con la lista de intenciones.
- Ajuste eficiente en parametros: el adaptador LoRA se carga sobre el modelo base sin modificar sus pesos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: no disponibles (los metadatos no especifican idiomas; el dataset Bitext es en ingles).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada mensaje entrante en una de las 27 intenciones para dirigirlo al equipo o cola adecuada, con un coste de inferencia bajo al usar un modelo de 0,6B.
- Etiquetado automatico de historicos de atencion al cliente: permite procesar lotes de mensajes y asignar intents para analitica y busqueda, aprovechando el adaptador sobre el modelo base.
- Prototipado rapido de clasificadores: sirve como plantilla reproducible (script `finetune.py`) para adaptar Qwen3-0.6B a otros conjuntos de etiquetas con LoRA en GPU de consumo.
- Filtrado previo en pipelines de chatbot: como primera etapa que detecta la intencion antes de invocar un flujo especifico o un modelo mayor.
- Demostracion de fine-tuning eficiente: caso de referencia para evaluar el impacto de LoRA en tareas de clasificacion con datasets sinteticos.
- Clasificacion en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,6B, puede desplegarse en hardware modesto para tareas de etiquetado acotadas.

## Benchmarks y rendimiento

| Modelo | Accuracy (100 ejemplos held-out) |
|---|---|
| Qwen3-0.6B (base) | 8/100 = 8% |
| Qwen3-0.6B + LoRA (este adaptador) | 100/100 = 100% |

El autor indica que el modelo base responde `contact_customer_service` en casi todos los mensajes. Tambien advierte que Bitext es un dataset sintetico basado en plantillas, por lo que los mensajes de una misma intencion son muy similares, lo que explica el 100% una vez visto el conjunto de etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,6B parametros y el adaptador ocupa 0,1 GB en el repo.
- GPU de entrenamiento utilizada: NVIDIA RTX 4060 Laptop GPU de 8 GB, con un tiempo de entrenamiento de unos 4 minutos.
- Cabe en GPU de consumo: si, segun el hardware de entrenamiento reportado (8 GB).
- Opciones de despliegue: carga mediante `peft.PeftModel` y `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) sobre el modelo base Qwen/Qwen3-0.6B. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-bitext-ticket-classifier (este) | Base 0,6B + LoRA | No disponible | 100% accuracy en 100 ejemplos Bitext | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | 8% accuracy en los mismos 100 ejemplos | No disponible | Hugging Face |
| Otros clasificadores Bitext | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El 100% de accuracy se obtiene sobre un dataset sintetico y basado en plantillas; el rendimiento en mensajes reales de clientes puede ser muy inferior.
- No hay licencia declarada en los metadatos, por lo que el uso comercial queda sin cobertura legal clara.
- No se especifican idiomas soportados; el dataset de entrenamiento es en ingles.
- El prompt debe coincidir con `build_prompt()` de `finetune.py`; un formato distinto puede degradar la salida.
- Es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3-0.6B y aplicar el adaptador con PEFT.
- No se documentan evaluaciones fuera del conjunto de 100 ejemplos ni pruebas de robustez ante entradas fuera de distribucion.
- Riesgo de alucinacion en la etiqueta si el mensaje no encaja en ninguna de las 27 intenciones.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sander1946/Qwen3-0.6B-bitext-ticket-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Script de entrenamiento: `finetune.py` (en el repositorio del adaptador)
- Resultados de evaluacion: `baseline_results.json` y `finetuned_results.json` (en el repositorio del adaptador)
