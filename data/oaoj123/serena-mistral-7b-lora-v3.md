# oaoj123/serena-mistral-7b-lora-v3

## Resumen

Serena-mistral-7b-lora-v3 es un adaptador LoRA publicado por el usuario oaoj123 sobre el modelo base unsloth/mistral-7b-instruct-v0.3-bnb-4bit. Se trata, por tanto, de un ajuste fino por instrucciones (SFT) de un Mistral 7B Instruct v0.3 cuantizado en 4 bits en el momento del entrenamiento, empaquetado como adaptador PEFT en formato safetensors. El repositorio ocupa 0,7 GB, lo que corresponde al peso del adaptador y no al del modelo completo.

El modelo hereda la arquitectura transformer decoder-only de Mistral 7B, con 7.248 millones de parametros, atencion con sliding window y una ventana de contexto nativa de 32.768 tokens en la version v0.3 del modelo base. El adaptador se entrena con la libreria Unsloth y TRL, segun las etiquetas del repositorio.

La relevancia de esta ficha es limitada: la model card esta practicamente vacia (todos los campos marcados como "More Information Needed"), no se declara licencia, idiomas, datos de entrenamiento ni evaluacion, y el repositorio no tiene descargas ni likes en el momento de la consulta. Es un artefacto de experimentacion personal, no un modelo listo para produccion. Cualquier uso requiere cargar primero el modelo base y aplicar despues el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B) con adaptador LoRA |
| Parametros totales | 7.248 millones (modelo base); el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Mistral 7B Instruct v0.3) |
| Tipos de cuantizacion | El modelo base referenciado esta en bnb-4bit; el adaptador se distribuye en safetensors. No se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles, frances, italiano, aleman y espanol, pero el autor no lo declara) |
| Licencia | no disponible (el modelo base Mistral 7B se distribuye bajo Apache 2.0, pero el autor no especifica la licencia del adaptador) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral 7B Instruct v0.3, un transformer decoder-only con 32 capas, atencion por grupos (GQA) con 8 cabezas de clave/valor y 32 cabezas de consulta, activacion SwiGLU y sliding window attention de 4.096 tokens combinada con atencion completa en capas alternas. El modelo base fue entrenado por Mistral AI con un corpus no publico en detalle y ajustado por instrucciones; la version v0.3 amplia el tokenizador y el contexto respecto a v0.1 y v0.2.

Del entrenamiento del adaptador no hay informacion: la model card no documenta el dataset, el numero de tokens, la composicion de los datos, hiperparametros (rango LoRA, alpha, dropout, learning rate, epochs) ni si hubo RLHF o DPO. Solo se sabe, por las etiquetas, que se uso SFT con TRL y Unsloth sobre el checkpoint base cuantizado en 4 bits, y que la version de PEFT empleada fue 0.19.1. No hay innovaciones tecnicas declaradas ni evaluacion de ningun tipo.

## Capacidades

- Generacion de texto conversacional en ingles (y, por herencia del base, en otros idiomas europeos), condicionada a la calidad real del ajuste, que no se ha evaluado.
- Razonamiento basico y respuesta a instrucciones, heredados del modelo base Mistral 7B Instruct v0.3.
- Generacion de codigo y matematicas a nivel de un 7B de su generacion, sin datos especificos de evaluacion.
- Soporte de tool calling y function calling: no documentado por el autor; el modelo base no tiene un formato nativo de tool calling, aunque puede emularse por prompt.
- Soporte de agentes y razonamiento multi-paso: no documentado y no verificado.
- Capacidades multilingues: no declaradas; dependen del modelo base.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en local: el adaptador se puede cargar sobre el base en 4 bits y ejecutar en una GPU de consumo para experimentar con respuestas ajustadas al estilo del autor, sin coste de API.
- Investigacion sobre fine-tuning con Unsloth: sirve como ejemplo reproducible de pipeline LoRA + SFT sobre Mistral 7B en 4 bits, util para comparar hiperparametros y tecnicas de entrenamiento eficiente en memoria.
- Evaluacion de adaptadores de la comunidad: permite estudiar como un ajuste SFT pequeno modifica el comportamiento del base en tareas concretas, siempre que se disponga de un conjunto de evaluacion propio.
- Generacion de texto asistida en entornos de desarrollo: integrable en scripts con transformers y PEFT para tareas de redaccion o resumen de documentos cortos, con la advertencia de que no hay garantia de calidad.
- Base para un segundo ajuste: al ser un adaptador LoRA, se puede fusionar con el base o combinar con otros adaptadores (por ejemplo, uno de dominio) para experimentar con composicion de LoRA.
- Docencia y formacion: util para explicar el flujo completo de publicacion de un adaptador PEFT en Hugging Face, desde el entrenamiento con TRL hasta la carga con PeftModel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo ocupa 0,7 GB, pero hay que cargar el modelo base. En 4 bits (como el checkpoint de referencia) el conjunto ronda los 4-5 GB de VRAM; en fp16, unos 14-15 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para cuantizacion 4 bits; RTX 4090, A100 o H100 para fp16 y contextos largos.
- Cabe en GPU de consumo: si, en 4 bits cabe en GPUs de 8 GB o mas (con contexto moderado); en fp16 requiere al menos 16 GB.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (tras fusionar el adaptador con el base), llama.cpp u Ollama (requiere convertir a GGUF tras fusionar), TGI (tras fusion).
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| serena-mistral-7b-lora-v3 | 7,2 B (base) + LoRA | 32.768 | no disponible | Hugging Face, 0 descargas |
| Mistral 7B Instruct v0.3 | 7,2 B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Zephyr 7B beta | 7,2 B | 32.768 | MIT | Hugging Face, con evaluacion publica |
| Llama 3.1 8B Instruct | 8 B | 131.072 | Llama 3.1 Community License | Hugging Face, muy usado |

No hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Model card vacia: no se declaran datos de entrenamiento, hiperparametros ni evaluacion, por lo que no se puede verificar que el ajuste mejore al base en ninguna tarea.
- Licencia no declarada: el uso comercial del adaptador es incierto aunque el base sea Apache 2.0; conviene contactar con el autor antes de usarlo en produccion.
- Riesgo de alucinacion y de sobreajuste al estilo del dataset de entrenamiento, que se desconoce.
- Idiomas no declarados: el comportamiento fuera del ingles no esta garantizado.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de que el adaptador funcione correctamente.
- Dependencia del checkpoint base en 4 bits: la fusion del adaptador con el base en fp16 puede degradar la calidad si el entrenamiento se hizo sobre pesos cuantizados.
- No apto para uso clinico, legal o financiero sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/oaoj123/serena-mistral-7b-lora-v3
- Modelo base: https://huggingface.co/unsloth/mistral-7b-instruct-v0.3-bnb-4bit
- Mistral 7B Instruct v0.3 (original): https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Articulo citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
