# Rodfox/shurya-ai-model

## Resumen

Shurya-ai-model es un ajuste fino (fine-tune) del modelo Llama 3.2 3B Instruct de Meta, publicado por el usuario Rodfox en Hugging Face. Se trata de un modelo de generacion de texto de 3.212.749.824 parametros (aproximadamente 3,2 mil millones), derivado concretamente de la version cuantizada en 4 bits publicada por Unsloth (unsloth/Llama-3.2-3B-Instruct-bnb-4bit), y entrenado con la libreria Unsloth junto con TRL de Hugging Face.

El modelo hereda la arquitectura transformer decoder-only de la familia Llama 3.2 y esta orientado a tareas conversacionales y de generacion de texto en ingles. La model card es minima: no documenta el dataset de ajuste, el numero de tokens de entrenamiento, el metodo de alineacion ni resultados de evaluacion, por lo que la mayor parte de las capacidades y el rendimiento deben inferirse del modelo base del que parte.

Su relevancia practica es limitada: se trata de un experimento de ajuste fino con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Resulta util como ejemplo de pipeline de fine-tuning ligero con Unsloth sobre un modelo de 3B, pero no como una opcion recomendada para produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el base Llama 3.2 3B soporta 131.072 tokens) |
| Tipos de cuantizacion | pesos publicados en safetensors; el base de partida estaba cuantizado en 4 bits (bnb-4bit); no se documentan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 3,2 mil millones de parametros. Parte de la version Instruct de Llama 3.2 3B, que Meta entreno con datos multilingues y alineo mediante RLHF y DPO; el modelo aqui descrito es un ajuste fino adicional sobre la variante de Unsloth cuantizada en 4 bits (bnb-4bit), reentrenada con Unsloth y TRL. Unsloth aplica kernels optimizados que, segun la model card, permiten entrenar "2x mas rapido" que el pipeline estandar.

No se dispone de informacion sobre el dataset de ajuste fino, el numero de tokens utilizados, la composicion de los datos, si hubo RLHF o DPO en esta etapa, ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La unica innovacion documentada es el uso del stack de Unsloth para el entrenamiento eficiente en memoria.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, segun las capacidades del modelo base.
- Generacion de codigo y matematicas a nivel de un modelo de 3B, sin datos especificos de evaluacion para este fine-tune.
- Soporte de tool calling y function calling: no documentado en esta ficha; el base Llama 3.2 3B Instruct soporta plantillas de herramientas, pero no se confirma que el ajuste las preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: la model card declara unicamente ingles, aunque el base soporta varios idiomas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede generar respuestas multi-turno en un entorno de desarrollo, aprovechando que su tamano de 3B permite iterar rapidamente en una sola GPU consumer.
- Experimentacion academica con fine-tuning: sirve como referencia de un pipeline Unsloth + TRL sobre un modelo de 3B, util para comparar hiperparametros y estrategias de cuantizacion.
- Generacion de texto de bajo coste en local: al caber en GPUs de 8-12 GB en cuantizaciones de 4 bits, puede desplegarse en estaciones de trabajo para tareas de redaccion asistida sin depender de la nube.
- Base para nuevos ajustes finos: al estar bajo licencia Apache 2.0 y en formato safetensors, puede reutilizarse como punto de partida para especializaciones posteriores con datos propios.
- Evaluacion comparativa de fine-tunes: util en laboratorios que comparan el efecto de distintos datasets de ajuste sobre un mismo modelo base.
- Demostraciones y pruebas de concepto: para mostrar un chatbot funcional en ingles en un portatil con GPU, sin infraestructura dedicada.
- No se recomienda su uso en produccion con clientes reales sin una evaluacion previa de calidad y seguridad, dado que no hay benchmarks ni documentacion del dataset de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en FP16/BF16 para los 3,2B parametros; en cuantizacion de 4 bits, alrededor de 2-2,5 GB de pesos mas overhead de contexto.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para FP16; A100/H100 solo si se necesita throughput alto o lotes grandes.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits, y en 12-16 GB en precision completa.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF), entre otras.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shurya-ai-model (Rodfox) | 3,2B | no disponible en la card | Apache 2.0 | Hugging Face, 0 descargas | Fine-tune sin benchmarks publicados |
| Llama 3.2 3B Instruct (Meta) | 3,2B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base, con evaluaciones publicas |
| Qwen2.5 3B Instruct | 3,1B | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa densa de tamano similar con benchmarks publicos |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Alternativa de Google, contexto mas corto |

## Limitaciones y advertencias

- La model card no documenta el dataset de ajuste fino, por lo que se desconoce que sesgos o comportamientos especificos puede haber introducido el entrenamiento.
- Riesgo de alucinacion inherente a los modelos de 3B, especialmente en tareas de razonamiento complejo o datos factuales.
- Idioma declarado: solo ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Longitud de contexto no documentada para este fine-tune; no se debe asumir la ventana de 131.072 tokens del base sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia de comunidad que puede imponer condiciones adicionales; conviene revisar ambas.
- Sin benchmarks ni evaluaciones de seguridad publicadas: no apto para produccion sin una validacion propia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- El modelo parte de una version cuantizada en 4 bits (bnb-4bit), lo que puede implicar una perdida de calidad respecto al base en precision completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rodfox/shurya-ai-model
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
