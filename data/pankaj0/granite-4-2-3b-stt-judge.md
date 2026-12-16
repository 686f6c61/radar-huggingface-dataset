# pankaj0/granite-4.2-3b-stt-judge

## Resumen

`pankaj0/granite-4.2-3b-stt-judge` es un ajuste fino (fine-tuning) del modelo base `ibm-granite/granite-4.2-3b` de IBM, publicado por el usuario pankaj0 en Hugging Face. El sufijo "stt-judge" sugiere que el ajuste esta orientado a tareas de evaluacion o juicio sobre transcripciones de voz (speech-to-text), aunque la model card no detalla el dataset ni el objetivo exacto del entrenamiento.

El modelo se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su tamano de repositorio es de aproximadamente 0,1 GB, coherente con un modelo de 3.000 millones de parametros cuantizado o con pesos en precision reducida. El entrenamiento se realizo con la libreria Unsloth, que acelera el fine-tuning aproximadamente 2 veces respecto a metodos convencionales.

Es relevante porque demuestra el ecosistema de ajustes finos comunitarios sobre la familia Granite de IBM, que ofrece modelos abiertos con licencia permisiva y buen rendimiento en tareas de razonamiento y generacion de texto en ingles. Sin embargo, la informacion publicada es minima: no hay detalles sobre datos de entrenamiento, benchmarks ni capacidades especificas del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.2-3b) |
| Parametros totales | 3.000 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; el modelo base soporta cuantizacion GGUF/AWQ/BnB, pero no se confirma para este ajuste) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer `ibm-granite/granite-4.2-3b`, un modelo denso de 3.000 millones de parametros disenado por IBM para generacion de texto y razonamiento. No se dispone de informacion sobre la composicion del dataset de preentrenamiento del modelo base en la informacion proporcionada.

El ajuste fino fue realizado por pankaj0 utilizando Unsloth y TRL (Transformer Reinforcement Learning), segun las etiquetas del repositorio. Unsloth optimiza el entrenamiento mediante kernels personalizados y tecnicas de ahorro de memoria, logrando aproximadamente 2 veces mas velocidad que el fine-tuning estandar. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se detalla si el ajuste fue completo o mediante LoRA/QLoRA, aunque el uso de Unsloth sugiere tecnicas de bajo rango.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Granite 4.2 3B.
- Razonamiento y respuesta a instrucciones, presumiblemente reforzados por el ajuste fino orientado a "judge" (evaluacion).
- Evaluacion o juicio de transcripciones de voz (speech-to-text), segun sugiere el nombre del modelo, aunque no hay documentacion que lo confirme.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de calidad de transcripciones STT: el modelo podria utilizarse para puntuar o comparar transcripciones generadas por sistemas de reconocimiento de voz, dado el sufijo "stt-judge" del nombre. Es adecuado por su tamano compacto (3B) que permite ejecucion en hardware modesto.
- Validacion automatizada en pipelines de datos de voz: integrado como juez en un pipeline que filtra transcripciones de baja calidad antes de entrenar otros modelos ASR.
- Generacion de texto en ingles en entornos con recursos limitados: al ser un modelo de 3B con licencia Apache 2.0, puede desplegarse en GPUs de consumo para tareas de generacion y resumen.
- Prototipado de sistemas de evaluacion automatica: util para experimentar con tecnicas de LLM-as-a-judge en tareas de voz sin coste de licencia.
- Fine-tuning adicional sobre tareas especificas: al estar basado en Granite 4.2 3B y usar Unsloth, sirve como punto de partida para nuevos ajustes en dominios concretos.
- Investigacion academica sobre evaluacion de STT: permite reproducir o extender experimentos de juicio automatico de transcripciones con un modelo abierto y ligero.
- Despliegue en entornos edge o on-premise: su tamano reducido y licencia permisiva facilitan su uso en infraestructura local sin dependencias de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB en FP16 para un modelo de 3B; alrededor de 2-3 GB en cuantizacion 4-bit (estimacion basada en el tamano del modelo base, no confirmada para este ajuste).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100, H100 para inferencia en precision completa; GPUs consumer con 8 GB o mas para cuantizacion 4-bit.
- Cabe en GPU consumer: si, en GPUs como RTX 3060 12GB, RTX 4060 Ti 16GB o superiores con cuantizacion.
- Opciones de despliegue: transformers (soportado segun la libreria declarada), text-generation-inference (etiqueta presente), vLLM y llama.cpp/Ollama si se convierte a GGUF (no confirmado para este ajuste).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pankaj0/granite-4.2-3b-stt-judge | ~3B | no disponible | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.2-3b (base) | ~3B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-3B | ~3B | 32K (segun documentacion publica) | Apache 2.0 | Hugging Face |
| Llama-3.2-3B | ~3B | 128K (segun documentacion publica) | Llama 3.2 Community License | Hugging Face |

El modelo se posiciona como un ajuste comunitario del Granite 4.2 3B, con la ventaja de la licencia Apache 2.0 frente a Llama, pero sin benchmarks publicados que permitan comparar su rendimiento real con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un ajuste comunitario sin documentacion, no se han analizado sesgos.
- Riesgo de alucinacion: presente como en cualquier LLM de 3B; sin evaluacion especifica publicada.
- Limitaciones de contexto o idioma: solo ingles segun la etiqueta `language: en`; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion sin restricciones significativas, siempre que se mantenga el aviso de licencia.
- Caveats para produccion: la model card es minima (generada automaticamente por Unsloth), sin detalles sobre datos de entrenamiento, evaluacion ni comportamiento esperado. No se recomienda su uso en produccion sin una evaluacion propia previa. El numero de descargas y likes es 0, lo que indica que no ha sido validado por la comunidad. El pipeline no esta declarado en Hugging Face, lo que puede dificultar su uso directo con la API de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/pankaj0/granite-4.2-3b-stt-judge
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Unsloth (repositorio): https://github.com/unslothai/unsloth
