# solitude6060/mmqa-qwen3.5-4b-zh-tw-lora

## Resumen

`solitude6060/mmqa-qwen3.5-4b-zh-tw-lora` es un adaptador LoRA de rango 16 entrenado sobre el modelo base multimodal Qwen/Qwen3.5-4B. Lo desarrolla el usuario de Hugging Face solitude6060 y resuelve una tarea concreta: responder preguntas en chino tradicional sobre un documento de Wikipedia que se le suministra en el propio prompt, ya sea a partir del texto del documento, de su imagen o de ambos. El adaptador no aporta conocimiento nuevo: su funcion es forzar al modelo base a ceñirse al documento de referencia y a rechazar explicitamente las preguntas cuya respuesta no aparece en el material proporcionado.

El interes tecnico esta en que se trata de un ajuste QLoRA muy ligero (0,1 GB de repositorio) que mejora de forma medible la fidelidad al contexto: en el conjunto de desarrollo, el F1 por tokens sube de 0,480 a 0,656 y el F1 de rechazo en preguntas sin respuesta pasa de 0,725 a 0,983. El entrenamiento se hizo con Unsloth sobre una unica RTX 4090, lo que lo convierte en un ejemplo realista de adaptacion de un modelo vision-lenguaje de 4B en hardware de consumo.

La relevancia actual es doble: por un lado, demuestra que el paradigma de adaptadores pequenos sigue siendo competitivo para tareas de QA documental con grounding estricto; por otro, aporta una evaluacion honesta con particion a nivel de documento y un juez LLM, algo poco habitual en adaptadores de este tamano. La licencia CC-BY-SA-4.0 (heredada del dataset) condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.5-4B con atencion hibrida Gated DeltaNet |
| Parametros totales | No disponible (adaptador de rango 16; el modelo base Qwen3.5-4B no detalla el desglose en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de presupuesto de entrada en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NormalFloat con doble cuantizacion en entrenamiento; el adaptador se distribuye en safetensors BF16 |
| Idiomas soportados | Chino tradicional (zh); el base soporta mas idiomas pero el adaptador solo se entreno y evaluo en zh |
| Licencia | CC-BY-SA-4.0 (base Apache-2.0) |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo vision-lenguaje que combina un tower de vision con un decoder de lenguaje que incorpora proyecciones Gated DeltaNet (una variante de atencion lineal/SSM hibrida). El LoRA tiene rango 16, alpha 32 y dropout 0, y se inserta en las proyecciones de atencion, en las proyecciones de entrada y salida de Gated DeltaNet y en las proyecciones gate, up y down de la feed-forward de cada capa del decoder. El tower de vision, el proyector, los embeddings y la cabeza de salida quedan congelados, de modo que el adaptador solo ajusta el comportamiento del decoder de lenguaje.

El entrenamiento uso QLoRA con pesos base en 4-bit NormalFloat y doble cuantizacion, computo en BF16, carga con Unsloth y el Trainer de Transformers. El dataset es `ysh1257/multimodal-ir-zh-tw-qa`: 8.752 filas de entrenamiento y 989 filas de desarrollo extraidas de 178 documentos reservados (split a nivel de documento, semilla 42). Se hicieron 2 epocas, 2.188 actualizaciones del optimizador, 8 ejemplos por actualizacion mediante acumulacion de gradiente, learning rate pico de 1e-4 con warm-up lineal de 219 pasos y decaimiento coseno, y norma de gradiente maxima de 1,0. La perdida se calculo solo sobre los tokens de respuesta y el fin de turno. Las imagenes se redimensionaron a un maximo de 280 tokens visuales. El checkpoint liberado es el de menor perdida de desarrollo (0,6728), en el paso 1095. Todo el entrenamiento cupo en una NVIDIA RTX 4090.

## Capacidades

- Respuesta a preguntas en chino tradicional con grounding estricto sobre un documento de texto suministrado en el prompt.
- QA sobre imagenes: el adaptador acepta una imagen junto al texto y responde preguntas sobre su contenido.
- QA multimodal combinada: puede responder usando simultaneamente el texto del documento y su imagen.
- Rechazo explicito: cuando la respuesta no esta en el documento, genera una negativa del tipo "提供的资料没有提到……" con una breve explicacion de la informacion faltante.
- Formato de prompt especifico con mensaje de sistema que instruye a no usar conocimiento externo.
- No soporta tool calling ni function calling de forma declarada en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- El modo thinking del chat template se desactiva durante el entrenamiento y el uso previsto.

## Casos de uso

- Atencion al cliente sobre base documental cerrada: el adaptador responde en chino tradicional unicamente con la informacion del documento aportado y rechaza lo que no aparece, lo que reduce respuestas inventadas en entornos de soporte con corpus controlado.
- QA sobre articulos de Wikipedia o enciclopedias internas: el formato de prompt (titulo, cuerpo, pregunta) encaja directamente con pipelines de extraccion de articulos y generacion de respuestas citables.
- Busqueda documental multimodal: para documentos con figuras, el modelo puede responder preguntas sobre la imagen ademas del texto, util en catalogos, manuales o fichas tecnicas.
- Verificacion de contenido y deteccion de vacios: el alto F1 de rechazo (0,983) lo hace adecuado para tareas donde interesa saber si una pregunta es respondible con el material disponible.
- Generacion de FAQ a partir de documentacion corporativa: dado un documento y una bateria de preguntas, produce respuestas cortas y fieles que luego se revisan manualmente.
- Prototipado rapido en hardware de consumo: al entrenarse en una RTX 4090 y ocupar 0,1 GB, sirve para experimentar con adaptadores de QA documental sin infraestructura dedicada.
- Evaluacion de pipelines de recuperacion: aunque la model card advierte que no se evaluo con documentos recuperados, el adaptador puede usarse como componente de QA una vez recuperado el documento, con la cautela de que su rendimiento fuera de distribucion no esta medido.

## Benchmarks y rendimiento

Resultados en el conjunto de desarrollo (989 preguntas, corte document-disjoint del train oficial), decoding greedy, maximo 512 tokens nuevos, con el documento gold suministrado:

| Split | Version | Token F1 | Character F1 | Short-answer token F1 | Juez LLM: correcto | Juez LLM: incorrecto | Refusal F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Development | base, adaptador off | 0,480 | 0,485 | 0,187 | 0,671 | 0,182 | 0,725 |
| Development | este adaptador | 0,656 | 0,658 | 0,344 | 0,709 | 0,041 | 0,983 |

El juez LLM es Claude Haiku 5.5 (effort low) con rubrica de tres niveles. La metrica Token F1 usa segmentacion mixta tipo CMRC 2018. No se han publicado resultados en los splits oficiales de test ni held_out en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el grueso del coste esta en el modelo base Qwen3.5-4B.
- Entrenamiento validado en una unica NVIDIA RTX 4090 con QLoRA 4-bit.
- Para inferencia en BF16, un modelo de 4B requiere aproximadamente 8-10 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache; cifra exacta no disponible.
- En 4-bit (NF4 o GGUF Q4), el base cabe en GPUs de consumo con 8 GB o mas, como RTX 3060 Ti, 4060 Ti, 4070 o superiores; no confirmado por el autor.
- En cuantizaciones de 4 bits es plausible su ejecucion en GPUs de 6-8 GB, aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers + PEFT (documentado en la model card), vLLM o TGI si se fusiona el adaptador en el base; llama.cpp u Ollama requeririan conversion a GGUF del modelo fusionado, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-4B + LoRA) | Base 4B + LoRA r16 | 4.096 tokens de entrada en entrenamiento | QA documental multimodal zh-TW con rechazo | CC-BY-SA-4.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo vision-lenguaje generalista | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de QA documental comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros para una comparativa cuantitativa fiable; la unica comparacion publicada es la del propio autor contra el base sin adaptador.

## Limitaciones y advertencias

- Todas las metricas se obtuvieron con el documento gold suministrado; no se evaluo el rendimiento sobre documentos recuperados por un sistema de retrieval.
- Un solo seed de entrenamiento y sin intervalos de confianza.
- Las preguntas y respuestas de referencia fueron generadas y filtradas por modelos de lenguaje sobre documentos de Wikipedia, de modo que las metricas miden acuerdo con esas referencias, no verdad absoluta.
- El juez LLM es un unico modelo sin calibracion humana.
- El adaptador esta entrenado y evaluado solo en chino tradicional; su comportamiento en otros idiomas no esta medido.
- El modo thinking se desactiva; usarlo activado puede degradar el formato esperado.
- La licencia CC-BY-SA-4.0 obliga a compartir bajo la misma licencia las obras derivadas y exige atribucion; el texto e imagenes de Wikipedia del dataset tienen sus propios terminos de atribucion.
- Riesgo de alucinacion residual: aunque el rechazo mejora mucho, el juez LLM aun marca un 4,1 % de respuestas incorrectas.
- El adaptador se distribuye como safetensors PEFT; requiere cargar el base con la revision concreta indicada (`851bf6e8...`) para reproducir resultados.
- Sin descargas ni likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solitude6060/mmqa-qwen3.5-4b-zh-tw-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset de entrenamiento: https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa/tree/37dc3a69f2daab2f2b2fecebf5a9f97080f7ba5a
- Libreria PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
