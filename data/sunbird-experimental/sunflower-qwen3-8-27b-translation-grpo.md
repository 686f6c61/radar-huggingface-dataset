# Sunbird-experimental/sunflower-qwen3.8-27b-translation-grpo

## Resumen

Sunflower-qwen3.8-27b-translation-grpo es un adaptador LoRA de tipo PEFT publicado por el usuario Sunbird-experimental sobre el modelo base Sunbird-experimental/sunflower-qwen3.8-27b-sft. Por el nombre del identificador y las etiquetas de la model card, se trata de un ajuste fino orientado a traduccion, entrenado con GRPO (Group Relative Policy Optimization) sobre un modelo previamente sometido a SFT (supervised fine-tuning). Es decir, no es un modelo completo, sino un delta de pesos que debe aplicarse sobre el checkpoint SFT indicado como base_model.

El repositorio ocupa 1,9 GB y contiene pesos en safetensors compatibles con la libreria PEFT 0.20.0, ademas de las etiquetas que apuntan a transformers, TRL y Unsloth como herramientas del pipeline de entrenamiento. La model card esta practicamente vacia: todos los campos de descripcion, datos de entrenamiento, evaluacion y limitaciones aparecen como "[More Information Needed]", por lo que los detalles tecnicos deben inferirse del identificador, de las etiquetas y del modelo base, no de documentacion explicita.

La relevancia de esta ficha es limitada pero concreta: sirve para quien quiera evaluar un adaptador de traduccion afinado con RL sobre una familia Qwen3 de 27B, y tambien como ejemplo de publicacion incompleta en Hugging Face. El numero de descargas (11) y de likes (0) indica una adopcion muy baja y escasa validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer decoder-only de la familia Qwen3; arquitectura exacta del modelo base no disponible |
| Parametros totales | No disponible para el adaptador; el modelo base se identifica como de 27B en el nombre del repositorio |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (el nombre sugiere orientacion a traduccion, pero no se detallan pares de idiomas) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |
| Libreria | PEFT 0.20.0 |
| Modelo base | Sunbird-experimental/sunflower-qwen3.8-27b-sft |
| Metodo de ajuste | GRPO sobre SFT (segun tags y nombre) |
| Tamano del repositorio | 1,9 GB |
| Descargas / likes | 11 / 0 |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. La arquitectura subyacente corresponde al checkpoint SFT sunflower-qwen3.8-27b-sft, que por nomenclatura se asocia a la familia Qwen3 con aproximadamente 27.000 millones de parametros. No se dispone de informacion sobre el rango del LoRA, los modulos objetivo, el numero de tokens de entrenamiento ni la composicion del dataset.

El entrenamiento combina dos fases segun las etiquetas del repositorio: primero un SFT que produce el modelo base, y despues un ajuste con GRPO, un algoritmo de optimizacion por politica con recompensas relativas dentro de grupos de respuestas, habitual en tareas donde existe una metrica verificable (en este caso, presumiblemente calidad de traduccion). Las herramientas declaradas son transformers, TRL y Unsloth. No hay informacion sobre hiperparametros, funcion de recompensa, datos de preferencia ni proceso de evaluacion.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3 y del pipeline text-generation declarado.
- Traduccion: el identificador del repositorio indica un ajuste especifico para tareas de traduccion, aunque no se detallan direcciones ni pares de idiomas.
- Ajuste por recompensa: el uso de GRPO sugiere optimizacion hacia criterios de calidad medibles, probablemente adecuacion y fluidez de la traduccion.
- Capacidades del modelo base (razonamiento, codigo, matematicas, tool calling) no verificadas en este adaptador; dependen del checkpoint SFT subyacente y no estan documentadas.
- Soporte multilingue: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion automatica especializada: aplicar el adaptador sobre el checkpoint SFT para generar traducciones en el dominio para el que fue entrenado, siempre que se conozca el par de idiomas objetivo, dato que la model card no especifica.
- Evaluacion comparativa de tecnicas de RL: usar este adaptador como referencia para medir el efecto de GRPO frente al modelo SFT sin ajuste, manteniendo constante el resto del pipeline.
- Investigacion en alineacion de modelos de traduccion: analizar como una recompensa basada en metricas de traduccion modifica el comportamiento del modelo base mediante un delta LoRA de bajo coste (1,9 GB).
- Prototipado de pipelines de traduccion en entornos con recursos limitados: al ser un adaptador, permite cargar el modelo base cuantizado y aplicar el delta sin duplicar los pesos completos.
- Experimentacion academica con PEFT y TRL: el repositorio sirve como ejemplo reproducible de un flujo SFT + GRPO con Unsloth y PEFT 0.20.0.
- Fine-tuning posterior sobre el adaptador: al ser un LoRA, se puede componer o continuar el entrenamiento con datos propios de un dominio concreto, siempre que la licencia del modelo base lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: 1,9 GB en disco; en memoria, el delta LoRA es una fraccion pequena del modelo, pero requiere cargar el modelo base completo.
- Modelo base de 27B: en bf16 necesita aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, alrededor de 14-16 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) para cuantizacion de 4 bits con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 con cuantizacion de 4 bits; en GPUs de 12-16 GB solo con cuantizaciones agresivas y contextos reducidos.
- Despliegue: vLLM o TGI con soporte de adaptadores LoRA; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunflower-qwen3.8-27b-translation-grpo | Adaptador sobre base de 27B | No disponible | LoRA + GRPO | No disponible | Hugging Face, 11 descargas |
| Modelo base sunflower-qwen3.8-27b-sft | ~27B | No disponible | Modelo completo SFT | No disponible | Hugging Face |
| Familia Qwen3 (modelos oficiales) | 0,6B a 235B | Variable segun variante | Modelo completo | Apache 2.0 en la mayoria de variantes | Hugging Face, ampliamente adoptado |

No se dispone de datos de rendimiento del adaptador ni de modelos comparables de traduccion afinados con GRPO en la informacion proporcionada.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos de entrenamiento, evaluacion, sesgos ni uso previsto, lo que impide una validacion rigurosa.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base; conviene verificar la licencia del checkpoint SFT antes de cualquier despliegue.
- Riesgo de alucinacion y de traducciones infieles: sin benchmarks publicados ni evaluacion humana documentada, no hay evidencia de calidad.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere cargar sunflower-qwen3.8-27b-sft con la version de PEFT indicada (0.20.0).
- Idiomas no especificados: se desconoce que pares de idiomas cubre el ajuste y en que direccion.
- Adopcion minima: 11 descargas y 0 likes indican ausencia de validacion por la comunidad.
- Fecha de creacion futura en los metadatos (2026): conviene tratar las marcas temporales del repositorio con cautela.
- Sin informacion sobre sesgos: no se puede evaluar el comportamiento en dominios sensibles ni en variedades dialectales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunbird-experimental/sunflower-qwen3.8-27b-translation-grpo
- Modelo base SFT: https://huggingface.co/Sunbird-experimental/sunflower-qwen3.8-27b-sft
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de TRL: https://huggingface.co/docs/trl
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto de carbono (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
