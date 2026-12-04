# Pranavvazrala/max-stage1-personality

## Resumen
max-stage1-personality es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario Pranavvazrala en Hugging Face y su nombre sugiere que forma parte de una primera etapa ("stage1") orientada a dotar al modelo de un perfil de personalidad concreto. No es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse junto al modelo base Qwen2.5-1.5B-Instruct para funcionar.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y capacidad para generar hasta 8.192 tokens. El adaptador hereda por tanto esas caracteristicas de arquitectura y contexto, y anade un ajuste fino especifico de estilo conversacional o personalidad.

La relevancia de esta ficha es limitada: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card detallada, sin licencia declarada de forma explicita y sin datos de evaluacion. Resulta util como ejemplo de flujo de trabajo con TRL y PEFT, pero no esta pensado para produccion sin una validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (heredado, no reentrenado) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones habituales como GPTQ, AWQ o GGUF, pero no se documentan en esta ficha) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero el adaptador no declara idiomas) |
| Licencia | no disponible (la model card indica "licence: license" sin especificar; el modelo base Qwen2.5-1.5B-Instruct usa Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se entrena con SFT (supervised fine-tuning) mediante TRL 1.19.0 y PEFT 0.22.0, sobre Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. Se trata de un LoRA clasico: se congelan los pesos del modelo base y se entrenan matrices de baja dimension en las capas de atencion y/o MLP. La model card no especifica el rango (rank), el alpha, las capas objetivo ni el numero de tokens de entrenamiento.

No se documenta la composicion del dataset, si hubo RLHF o DPO posteriores, ni ninguna innovacion tecnica adicional. El nombre "stage1-personality" sugiere una primera fase de un pipeline de ajuste de personalidad, pero no hay informacion publica sobre etapas posteriores ni sobre la metodologia de evaluacion.

## Capacidades
- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 1.5B parametros.
- Generacion de codigo sencillo y tareas de matematicas de complejidad baja o media, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (Qwen2.5-Instruct lo incluye), aunque el adaptador puede degradar esta capacidad si el ajuste de personalidad no la preserva.
- Capacidades multilingues del modelo base (chino, ingles y otros idiomas), no verificadas tras el ajuste.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en el adaptador.

## Casos de uso
- Prototipado de asistentes con personalidad definida: el adaptador permite experimentar con un tono o estilo concreto sin reentrenar el modelo base, cargandolo con PEFT sobre Qwen2.5-1.5B-Instruct en un entorno de desarrollo.
- Investigacion sobre ajuste de personalidad: util para estudiar como un LoRA SFT de bajo coste modifica el estilo conversacional de un modelo pequeno, comparando respuestas con y sin adaptador.
- Generacion de dialogos sinteticos: se puede usar para producir conversaciones con un registro determinado que sirvan como datos de entrenamiento o evaluacion de otros sistemas.
- Chatbot de bajo coste en hardware modesto: al partir de un modelo de 1.5B, cabe en GPUs de consumo con cuantizacion, lo que permite desplegar demos locales con el adaptador cargado.
- Evaluacion de pipelines TRL/PEFT: sirve como caso de referencia para validar flujos de entrenamiento y publicacion de adaptadores en Hugging Face.
- Pruebas de regresion de capacidades: permite medir cuanto se degradan tool calling, matematicas o multilingueismo tras un ajuste de estilo, antes de decidir si el adaptador es apto para un producto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en FP16, el modelo base de 1.5B ocupa aproximadamente 3 GB de pesos; con el adaptador y el overhead de activaciones, se recomienda al menos 6-8 GB de VRAM.
- En cuantizacion de 8 bits, cabe en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB, mas overhead.
- GPU recomendadas: cualquier GPU con 8 GB o mas, como RTX 3060, RTX 4060, RTX 4070 o superiores; para despliegue en servidor, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas, e incluso en algunas con 6 GB usando cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y TGI con adaptadores.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 1.5B, se espera una latencia baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| max-stage1-personality (adaptador) | 1.5B (base) | 32.768 tokens (base) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 tokens | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, con restricciones de uso |

El adaptador no aporta ventajas medibles frente al modelo base en capacidades generales; su interes es exclusivamente el estilo o personalidad ajustada, sin datos publicos que lo respalden.

## Limitaciones y advertencias
- No hay licencia declarada de forma clara: la model card indica "licence: license" sin especificar terminos, lo que impide confirmar si el uso comercial esta permitido.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso real ni validacion por parte de la comunidad.
- Sin datos de evaluacion: se desconoce el impacto del ajuste sobre las capacidades del modelo base (razonamiento, codigo, tool calling, multilingueismo).
- Riesgo de alucinacion y de degradacion de instrucciones: un ajuste de personalidad puede sesgar las respuestas hacia un estilo concreto a costa de precision.
- Sesgos: no documentados; al heredar el modelo base Qwen2.5, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Limitaciones de contexto e idioma: el adaptador no amplia la ventana de contexto ni declara idiomas adicionales; el comportamiento multilingue tras el ajuste no esta verificado.
- No apto para produccion sin validacion previa: al ser un adaptador de investigacion sin model card detallada, requiere pruebas propias de calidad, seguridad y regresion antes de cualquier despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/Pranavvazrala/max-stage1-personality
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft
