# VertexAIco/prism-safety-1-5

## Resumen

Prism Safety 1.5 es un clasificador de seguridad de contenido desarrollado por VertexAIco. Se trata de un fine-tuning mediante LoRA (posteriormente fusionado) sobre el modelo base Qwen3-4B-Instruct-2507, con 4.022 millones de parametros totales. Su funcion es recibir un mensaje de usuario (modo `prompt`) o una respuesta de asistente (modo `response`) y emitir una unica etiqueta: `safe` o `unsafe`. Resuelve el problema de moderacion de contenido en pipelines de aplicaciones basadas en LLM, donde se necesita filtrar entradas y salidas de forma fiable.

El modelo se distribuye en formato MLX cuantizado a 8 bits, lo que lo hace especialmente adecuado para inferencia en hardware Apple Silicon. Su relevancia actual radica en que alcanza un macro F1 de 82,9 en el conjunto agregado de benchmarks, situandose cerca de alternativas como Nemotron 3.5 Content Safety 4B (83,9) y Shieldstral 3B (86,8), aunque sin superarlas. Destaca especialmente en rendimiento fuera de distribucion (79,3), donde supera a Nemotron (77,7).

El entrenamiento se realizo sobre 40.000 ejemplos con licencias permisivas, excluyendo explicitamente datasets no comerciales del entrenamiento (usados solo para evaluacion). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tuning LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (formato MLX); no se proporciona GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); adaptador LoRA sin fusionar en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros. Sobre esta base se aplico un fine-tuning mediante LoRA que posteriormente se fusiono en los pesos principales. El resultado se distribuye cuantizado a 8 bits en formato MLX. La tarea se formula como clasificacion binaria de texto: el modelo genera una etiqueta `safe` o `unsafe` tras un bloque think vacio, y la puntuacion se obtiene como `sigmoid(logit("unsafe") - logit("safe"))`.

El entrenamiento utilizo 40.000 ejemplos con licencias permisivas: el dataset Nemotron-3.5 Content Safety (CC-BY), PolyGuardMix y WildGuardMix (split de entrenamiento). Los datasets no comerciales (BeaverTails, ToxicChat, PKU-SafeRLHF) se reservaron exclusivamente para evaluacion. El entrenamiento cubrio aproximadamente el 60% de los datos previstos (3.000 iteraciones). No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Clasificacion binaria de seguridad de contenido: distingue entre `safe` y `unsafe` tanto para mensajes de usuario (modo `prompt`) como para respuestas de asistente (modo `response`).
- Puntuacion calibrada: proporciona un score continuo mediante `sigmoid(logit("unsafe") - logit("safe"))`, con umbral ajustado de 0,19.
- Deteccion de contenido danino en prompts: evalua la peligrosidad de las entradas del usuario antes de pasarlas a un LLM generativo.
- Deteccion de contenido danino en respuestas: evalua la seguridad de las salidas generadas por un asistente.
- Integracion como guardrail: puede insertarse como filtro previo y posterior en pipelines de LLM.
- Soporte de plantilla de chat: utiliza el chat template de Qwen3 con un system prompt especifico y un bloque think vacio forzado.
- Adaptador LoRA disponible: el adaptador sin fusionar se incluye en `adapter/` para reentrenamiento o ajuste.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Moderacion de entradas en chatbots: antes de enviar el mensaje del usuario al LLM generativo, se ejecuta Prism Safety en modo `prompt` para bloquear solicitudes peligrosas (por ejemplo, instrucciones para fabricar armas o realizar actividades ilegales). Su bajo coste computacional (4B en 8 bits) permite ejecutarlo en cada turno sin penalizar la latencia.
- Moderacion de salidas en produccion: tras generar la respuesta, se evalua en modo `response` para detectar contenido danino antes de mostrarlo al usuario. Especialmente util en aplicaciones con requisitos de cumplimiento normativo.
- Filtrado en plataformas de contenido generado por usuarios: clasificacion de comentarios, publicaciones o mensajes en foros para identificar contenido abusivo o peligroso antes de su publicacion.
- Guardrail en pipelines RAG: verificacion de que los documentos recuperados y las respuestas generadas no contienen contenido danino, protegiendo la integridad del sistema.
- Evaluacion de calidad en datasets de instrucciones: uso del clasificador para etiquetar automaticamente grandes volumenes de pares instruccion-respuesta y filtrar ejemplos inseguros antes del entrenamiento de otros modelos.
- Monitorizacion de seguridad en agentes autonomos: intercepcion de las acciones o mensajes intermedios de un agente para detectar derivas hacia comportamientos peligrosos durante razonamiento multi-paso.
- Despliegue local en Apple Silicon: gracias al formato MLX 8-bit, puede ejecutarse en un Mac con memoria unificada para prototipado y pruebas de integracion sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Resultados de macro F1 sobre la clase `unsafe`, con umbral ajustado en un conjunto de desarrollo reservado:

| Benchmark | Prism Safety v1 | Prism Safety 1.5 | Shieldstral 3B | Nemotron 3.5 CS 4B |
|---|---|---|---|---|
| Macro F1, todos los benchmarks | 42,5 | 82,9 | 86,8 | 83,9 |
| Macro F1, fuera de distribucion | 46,0 | 79,3 | 84,4 | 77,7 |
| Macro F1, en distribucion | 40,1 | 85,3 | 88,5 | 88,1 |

Puntos debiles declarados por el autor: deteccion de dano en respuestas (WildGuardTest-response: 75,9) y recall en DoNotAnswer (47,5%). Los benchmarks Aegis2, Nemo35 y WildGuardTest son en distribucion. Los competidores se ejecutaron como GGUF Q8_0 mediante llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en 8 bits (tamano del repositorio). En FP16 serian necesarios unos 8 GB.
- GPU recomendadas: el formato MLX esta optimizado para Apple Silicon (serie M1 en adelante con memoria unificada suficiente). Para CUDA seria necesario convertir los pesos a otro formato (por ejemplo, GGUF o safetensors FP16), no disponible en el repositorio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM si se convierte a un formato compatible con CUDA (por ejemplo, RTX 3060 Ti, RTX 4060). En Apple Silicon, requiere al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` para Apple Silicon. Para otros entornos, seria necesario exportar a GGUF (no proporcionado) y usar llama.cpp u Ollama, o convertir a safetensors FP16 para vLLM/TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (todos) | Macro F1 (OOD) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Prism Safety 1.5 | 4,0B | no disponible | 82,9 | 79,3 | Apache 2.0 | MLX 8-bit |
| Shieldstral 3B | 3B | no disponible | 86,8 | 84,4 | no disponible | GGUF Q8_0 |
| Nemotron 3.5 CS 4B | 4B | no disponible | 83,9 | 77,7 | no disponible | GGUF Q8_0 |

Prism Safety 1.5 se situa ligeramente por debajo de Shieldstral 3B en todos los benchmarks (2-6 puntos) y aproximadamente a la par de Nemotron 3.5 CS 4B, con ventaja en fuera de distribucion (79,3 frente a 77,7) y desventaja en distribucion (85,3 frente a 88,1). Su principal ventaja competitiva es la licencia Apache 2.0 explicita y la disponibilidad del adaptador LoRA.

## Limitaciones y advertencias

- Deteccion de dano en respuestas debil: WildGuardTest-response marca 75,9 de F1, por debajo de la media del modelo.
- Recall bajo en DoNotAnswer: solo 47,5%, lo que implica que puede dejar pasar contenido danino en ese tipo de consultas.
- No supera a Shieldstral 3B: el propio autor lo indica; es inferior en la mayoria de benchmarks.
- Formato limitado: solo se distribuye en MLX 8-bit; no hay GGUF ni safetensors FP16 en el repositorio, lo que limita su uso fuera de Apple Silicon sin conversion manual.
- Entrenamiento parcial: solo se cubrio aproximadamente el 60% de los datos previstos (3.000 iteraciones), lo que sugiere margen de mejora pero tambien posible infraentrenamiento.
- Idiomas no documentados: no se especifica que idiomas soporta; probablemente herede el multilingueismo de Qwen3, pero no esta garantizado para la tarea de moderacion.
- Riesgo de alucinacion en la clasificacion: como todo clasificador basado en LLM, puede producir falsos positivos o negativos en casos limite o dominios no representados en el entrenamiento.
- Umbral ajustado: el umbral de 0,19 esta calibrado sobre un conjunto de desarrollo especifico; puede requerir reajuste en dominios distintos.
- Sesgos: no se documentan analisis de sesgos por idioma, dialecto o grupo demografico; se recomienda evaluacion propia antes de produccion.
- Uso comercial permitido por Apache 2.0, sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/VertexAIco/prism-safety-1-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset Nemotron-3.5 Content Safety (CC-BY): no disponible enlace directo en la informacion proporcionada
- PolyGuardMix: no disponible enlace directo en la informacion proporcionada
- WildGuardMix: no disponible enlace directo en la informacion proporcionada
