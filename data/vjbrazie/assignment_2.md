# vjbrazie/assignment_2

## Resumen

`vjbrazie/assignment_2` es un ajuste fino (fine-tuning) del modelo Qwen2.5 de 0,5 mil millones de parametros, orientado a la traduccion bidireccional entre ingles y coreano. Lo publica el usuario `vjbrazie` en Hugging Face como un experimento academico o de aprendizaje, con 74 descargas registradas y sin documentacion tecnica detallada mas alla de una model card muy breve.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) y se entrena sobre el dataset `saillab/alpaca_korean_taco`, que combina instrucciones en formato Alpaca con datos de traduccion. El entrenamiento se realizo en una unica GPU RTX 3060 durante aproximadamente una hora, lo que indica un ajuste ligero y de bajo presupuesto computacional.

Su relevancia es limitada fuera del ambito educativo: no hay licencia declarada, no se publican benchmarks ni detalles de hiperparametros, y el rendimiento real en traduccion no esta verificado. Resulta util como ejemplo de pipeline de fine-tuning sobre un modelo pequeno de Qwen2.5, pero no como solucion de produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (~0,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | Ingles y coreano (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B: un transformer decoder-only con normalizacion RMSNorm, atencion con query/key/value biases, activacion SwiGLU y embeddings atados. El tamano de pesos declarado por el Hub (494.032.768 parametros) coincide con el de la variante de 0,5B de la familia Qwen2.5.

El ajuste fino se realizo sobre el dataset `saillab/alpaca_korean_taco`, que contiene pares de instruccion-respuesta en formato Alpaca con enfasis en coreano y traduccion. El autor indica que el entrenamiento se ejecuto en una RTX 3060 durante aproximadamente una hora. No se especifican hiperparametros (learning rate, batch size, epochs, tipo de LoRA o full fine-tuning), ni si hubo etapas de RLHF o DPO. Tampoco se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Traduccion bidireccional ingles-coreano, segun la model card.
- Generacion de texto en formato instruccion, heredada del ajuste sobre Alpaca.
- Razonamiento basico y respuesta a instrucciones en coreano e ingles (dependiente del modelo base).
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas a los dos idiomas declarados.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica ingles-coreano: el modelo puede traducir parrafos y fragmentos de manuales o READMEs entre ambos idiomas, aunque su tamano de 0,5B limita la fidelidad en textos largos y tecnicos.
- Prototipado de asistentes bilingues: util como base para experimentos academicos de chatbots que deban alternar entre ingles y coreano, con la ventaja de caber en una GPU consumer.
- Generacion de datos sinteticos en coreano: puede producir respuestas en formato Alpaca para aumentar datasets de entrenamiento, siempre que se revise la calidad de la salida.
- Educacion y aprendizaje de fine-tuning: sirve como ejemplo reproducible de ajuste de un modelo Qwen2.5-0.5B en una RTX 3060 en una hora, adecuado para cursos y talleres.
- Traduccion de formularios y mensajes cortos: en escenarios de atencion al cliente con textos breves, el modelo puede generar traducciones rapidas en local sin depender de APIs externas.
- Evaluacion comparativa de modelos pequenos: como baseline en experimentos de traduccion de bajo coste frente a modelos mayores o servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 1 GB de pesos mas overhead de activaciones y KV cache, tipicamente 1,5-2 GB en total.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 0,3-0,5 GB de pesos, con overhead total en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16, como RTX 3050, RTX 3060, RTX 4060; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM, e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (libreria declarada en el Hub), vLLM, llama.cpp, Ollama y TGI, siempre que se conviertan los pesos a los formatos soportados.
- Latencia y throughput estimados: no disponible; al ser un modelo de 0,5B, se espera baja latencia en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vjbrazie/assignment_2 | ~0,5 B | no disponible | Traduccion EN-KO | no disponible | Hugging Face |
| Qwen2.5-0.5B (base) | ~0,5 B | 32.768 tokens (segun documentacion de Qwen) | Modelo generalista | Apache 2.0 (segun Qwen) | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~0,5 B | 32.768 tokens (segun documentacion de Qwen) | Instrucciones generales | Apache 2.0 (segun Qwen) | Hugging Face |
| Helsinki-NLP/opus-mt-en-ko | ~70-80 M (aprox.) | limitado a frases | Traduccion EN-KO | CC-BY 4.0 (segun Helsinki-NLP) | Hugging Face |

La comparativa debe tomarse con cautela: los datos de los modelos alternativos provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda. El modelo ajustado no declara licencia, lo que impide confirmar si hereda la Apache 2.0 de Qwen2.5.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial permitido; conviene contactar con el autor o asumir la licencia del modelo base Qwen2.5 (Apache 2.0) con precaucion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de traduccion ni de retencion de capacidades generales tras el ajuste.
- Riesgo de alucinacion: como todo modelo de 0,5B ajustado con datos limitados, puede inventar traducciones o respuestas incoherentes, especialmente en textos largos o dominios tecnicos.
- Entrenamiento muy corto (una hora en RTX 3060): es probable que el ajuste sea superficial y que el modelo no haya convergido plenamente.
- Contexto no confirmado: aunque Qwen2.5-0.5B soporta ventanas largas, no hay garantia de que el ajuste preserve ese comportamiento.
- Idiomas limitados: solo ingles y coreano segun la model card; el espanol no esta soportado de forma fiable.
- Documentacion escasa: sin hiperparametros, sin composicion del dataset ni evaluacion, lo que dificulta reproducir o auditar el entrenamiento.
- Uso en produccion desaconsejado sin evaluacion previa: se recomienda validar con un conjunto de prueba propio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vjbrazie/assignment_2
- Dataset de entrenamiento: https://huggingface.co/datasets/saillab/alpaca_korean_taco
- Modelo base de referencia (Qwen2.5-0.5B): https://huggingface.co/Qwen/Qwen2.5-0.5B
