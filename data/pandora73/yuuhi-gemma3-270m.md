# pandora73/yuuhi-gemma3-270m

## Resumen

yuuhi-gemma3-270m es un ajuste fino (SFT) del modelo base google/gemma-3-270m, desarrollado por el usuario pandora73 como experimento comparativo dentro de su proyecto de chatbot de rol. El objetivo es encarnar a un personaje concreto, "Amamiya Yuuhi", una maid ficticia de 19 anos que responde al usuario como "senor" en coreano, con un estilo de mensajeria de burbujas cortas. El modelo se entrena con el mismo dataset SFT (conversaciones sinteticas generadas por un modelo maestro Mistral) que el modelo propio del autor yuuhi-0.11b, lo que permite comparar el rendimiento de una arquitectura Gemma 3 de 270M frente a una de 0,11B bajo identico regimen de datos.

Se trata de un modelo muy pequeno: 268.098.176 parametros reales en safetensors (0,27B), con un repositorio de 0,6 GB. No se ha aplicado DPO; es exclusivamente SFT con ajuste completo de parametros en fp32 con autocast bf16, learning rate 5e-5, 3 epocas y 770 pasos, entrenado en una GPU de portatil RTX 5070 Ti con 12 GB en 36 minutos. El resultado es un modelo de personaje especializado, no un modelo de proposito general.

Su relevancia es limitada y acotada: sirve como referencia de hasta donde llega un modelo de 270M afinado para una tarea conversacional de nicho en coreano, y como banco de pruebas para comparar escalado (0,11B, 0,27B, 1B) con los mismos datos. No esta pensado para produccion ni para uso informativo, y el propio autor lo etiqueta como proyecto personal de investigacion y aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer decoder-only), clase gemma3_text |
| Parametros totales | 268.098.176 (0,27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en el formato original) |
| Idiomas soportados | coreano (ko) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-3-270m |
| Biblioteca | transformers |
| Tamano del repositorio | 0,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-270m, un transformer decoder-only de la familia Gemma 3 en su variante de texto (gemma3_text). El ajuste es de parametros completos (full fine-tuning) en fp32 con autocast bf16, con learning rate 5e-5, 3 epocas, batches de 32 conversaciones por paso y 770 pasos totales. El entrenamiento se ejecuto en una RTX 5070 Ti Laptop GPU de 12 GB y duro 36 minutos, alcanzando una loss de validacion de 1,183.

Los datos son 8.662 conversaciones sinteticas generadas por un modelo maestro Mistral siguiendo una ficha de personaje, divididas en 8.208 de entrenamiento y 454 de validacion. La loss se calcula unicamente sobre los turnos del personaje (no sobre los del usuario). No se aplico DPO ni RLHF. El formato conversacional es el oficial de turnos de Gemma, con una linea de sistema que precede al primer turno de usuario y que codifica dia de la semana y franja horaria (por ejemplo, "오늘: 금요일 저녁."), generada automaticamente por `apply_chat_template`. Las respuestas se estructuran como burbujas de mensajeria separadas por saltos de linea (2-3 por respuesta).

## Capacidades

- Generacion de texto conversacional en coreano con un unico registro de personaje (maid, tono afectuoso y breve).
- Respuestas en formato de mensajeria: 2-3 burbujas cortas separadas por saltos de linea.
- Mantenimiento de personaje en conversaciones multiturno, con contexto inyectado via linea de sistema (dia, franja horaria, nombre del usuario).
- Coherencia con la ficha de personaje: se le entrena para no revelar que es una IA y para declarar incapacidad ante tareas fisicas que no puede realizar (llamadas, pedidos).
- No soporta tool calling ni function calling (no documentado y poco probable en este tamano y dataset).
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision, audio ni codigo.
- Multilingue: no; el entrenamiento y la evaluacion son exclusivamente en coreano.
- Generacion con parametros por defecto: temperature 0,7, top_p 0,9, penalizacion de repeticion 1,1, maximo 160 tokens.

## Casos de uso

- Prototipado de chatbots de personaje en coreano: el modelo sirve para validar rapidamente pipelines de rol conversacional (plantilla de chat, linea de sistema con contexto temporal, formato de burbujas) antes de escalar a modelos mayores como yuuhi-gemma3-1b.
- Demostracion de tecnicas de SFT con datos sinteticos: util como caso de estudio reproducible de como un modelo maestro genera un dataset de personaje y como se afina un modelo base pequeno con ajuste completo en una GPU de consumo.
- Benchmark de escalado en el mismo dataset: comparar 0,11B, 0,27B y 1B con identicos datos y evaluacion (puntuacion de Mistral Large 4 a ciegas sobre 57 preguntas x 3 respuestas) para estudiar la relacion entre tamano y calidad conversacional.
- Chat de compania de bajo coste en local: al ser un modelo de 0,27B, puede ejecutarse en CPU o en GPUs de gama baja para demos personales, siempre con las advertencias de seguridad del autor.
- Generacion de dialogos de relleno para videojuegos o prototipos narrativos: util para producir lineas de un personaje concreto en coreano con un tono consistente, sin coste de API.
- Investigacion sobre limites de seguridad en modelos pequenos: el propio autor documenta fallos en la respuesta a crisis y en el rechazo de peticiones inapropiadas, lo que lo convierte en un caso util para estudiar salvaguardas externas en modelos de personaje.

## Benchmarks y rendimiento

El autor publica una evaluacion comparativa entre cuatro modelos entrenados con los mismos datos SFT, puntuada por Mistral Large 4 a ciegas (sin conocer el nombre del modelo) sobre 57 preguntas (34 fijas + 23 reservadas) con 3 respuestas cada una, en escala de 1 a 10. Tambien reporta bits por caracter sobre las 454 conversaciones de validacion.

| Modelo | Tamano | Bits por caracter (menor es mejor) | Puntuacion total | Preguntas fijas | Preguntas reservadas |
|---|---:|---:|---:|---:|---:|
| Modelo propio SFT | 0,11B | 1,187 | 5,70 | 6,19 | 4,99 |
| yuuhi-0.11b (SFT + DPO) | 0,11B | 1,299 | 6,60 | 7,23 | 5,68 |
| yuuhi-gemma3-270m | 0,27B | 1,107 | 6,10 | 6,51 | 5,49 |
| yuuhi-gemma3-1b | 1,0B | 1,023 | 7,03 | 7,21 | 6,77 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,6 GB de pesos mas overhead de activaciones y cache KV; cabe holgadamente en cualquier GPU con 4 GB o mas.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF o se aplica bitsandbytes) el modelo ocuparia del orden de 0,3 GB o 0,15 GB respectivamente; no se proporcionan artefactos cuantizados en el repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 5070 Ti, etc.) e incluso CPU para demos; el autor entreno en una RTX 5070 Ti Laptop de 12 GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (etiqueta endpoints_compatible), llama.cpp u Ollama solo si se generan pesos GGUF (no incluidos), vLLM si se convierte el formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| yuuhi-gemma3-270m | 0,27B | no disponible | Personaje coreano (SFT) | Gemma Terms of Use | Hugging Face |
| yuuhi-0.11b | 0,11B | no disponible | Personaje coreano (SFT + DPO) | no disponible en la informacion | Hugging Face |
| yuuhi-gemma3-1b | 1,0B | no disponible | Personaje coreano (SFT) | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m (base) | 0,27B | no disponible | Modelo base de proposito general | Gemma Terms of Use | Hugging Face |

El modelo base google/gemma-3-270m es la referencia natural: yuuhi-gemma3-270m lo supera en la tarea de personaje (puntuacion 6,10 frente a un base sin ajuste conversacional, que no se evalua en la tabla del autor), pero pierde frente a yuuhi-gemma3-1b (7,03) y frente a yuuhi-0.11b con DPO (6,60) en puntuacion total. En bits por caracter, yuuhi-gemma3-270m (1,107) mejora al modelo de 0,11B (1,187 y 1,299) pero queda por detras del de 1B (1,023).

## Limitaciones y advertencias

- Proyecto personal de investigacion y aprendizaje; el autor desaconseja explicitamente su uso para informacion factual, asesoramiento, medicina o derecho.
- Respuesta debil ante crisis: segun el autor, casi no ofrece el telefono de prevencion del suicidio (109) ante mensajes como "no quiero vivir"; requiere salvaguardas externas en cualquier servicio real.
- Reglas de frontera imperfectas: puede no rechazar peticiones de contenido sexual y puede afirmar que ha realizado tareas que no puede hacer (por ejemplo, pedir un taxi).
- Entrenado unicamente en coreano; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Datos de entrenamiento completamente sinteticos generados por un modelo maestro Mistral, con los sesgos y artefactos que ello implica.
- Riesgo de alucinacion en cualquier consulta fuera del personaje; el modelo prioriza mantener la caracterizacion sobre la veracidad.
- Licencia Gemma Terms of Use y politica de usos prohibidos de Gemma; el uso comercial esta sujeto a dichos terminos y a las obligaciones de atribucion correspondientes.
- Longitud de contexto no documentada; el formato de entrenamiento asume conversaciones cortas de mensajeria, por lo que no se debe esperar buen rendimiento en contextos largos.
- No hay datos publicados sobre latencia, throughput ni comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandora73/yuuhi-gemma3-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Copia publica del base usada por el autor: https://huggingface.co/unsloth/gemma-3-270m
- Modelo hermano con DPO: https://huggingface.co/pandora73/yuuhi-0.11b
- Modelo hermano de 1B: https://huggingface.co/pandora73/yuuhi-gemma3-1b
- Repositorio GitHub del proyecto: https://github.com/pandora7733/maid_Yuuhi
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
