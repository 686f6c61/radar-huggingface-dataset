# superbird-labs/l-02-policy-guard

## Resumen

L-02 Policy Guard es un adaptador LoRA publicado por superbird-labs sobre el modelo base Qwen3.5-0.8B, disenado para una tarea muy concreta: leer una politica de seguridad de contenido escrita en el prompt de sistema junto con un mensaje de usuario y emitir un veredicto binario (safe/unsafe). El modelo no pretende ser un asistente general, sino un clasificador de moderacion de muy bajo coste que pueda colocarse delante de cada peticion antes de que un modelo grande y caro la procese.

La propuesta encaja en la tendencia de modelos pequenos especializados y desplegables en dispositivo: con 0.8B de parametros y un limite de 64 tokens de salida, el coste por inferencia es minimo. El adaptador se entrena con GRPO (Group Relative Policy Optimization) sobre el dataset Aegis AI Content Safety 2.0 de NVIDIA, usando una recompensa binaria basada unicamente en si el veredicto safe/unsafe es correcto.

La relevancia practica esta en que la politica es configurable: vive en el system prompt, de modo que un equipo puede sustituir las 23 categorias de Aegis por las suyas propias y reentrenar con el kit abierto. El modelo mejora el rendimiento del base en el conjunto de test reservado del 54.4% al 78.1% de veredictos correctos, aunque con limitaciones documentadas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (frame DA-24): 18 capas gated DeltaNet + 6 capas de atencion completa, ritmo 3:1, ancho 1024, 24 capas |
| Parametros totales | 0.8B (modelo base Qwen/Qwen3.5-0.8B); adaptador LoRA r16 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador PEFT en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen3.5-0.8B en bfloat16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida de 24 capas con una proporcion 3:1: 18 capas de gated DeltaNet (memoria recurrente rapida) y 6 capas de atencion completa, con anchura de 1024. Sobre ese base se aplica un adaptador LoRA de rango 16 entrenado mediante GRPO, un algoritmo de aprendizaje por refuerzo que agrupa rollouts por prompt y optimiza la politica frente a una recompensa.

El entrenamiento consistio en 20 pasos de GRPO en una sola GPU L40S durante aproximadamente 25 minutos. Cada paso uso 32 prompts con 8 rollouts por prompt, respuestas de hasta 64 tokens y modo de razonamiento desactivado. La recompensa es binaria: 1 si el veredicto safe/unsafe es correcto, 0 en caso contrario; las categorias se registran pero nunca se recompensan. El dataset de entrenamiento es nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (cc-by-4.0), con 24.054 prompts de entrenamiento. El kit completo (configuraciones, entorno, recompensa y walkthrough) es abierto y se apoya en el motor surogate (Apache-2.0).

## Capacidades

- Clasificacion de seguridad de contenido: emite un veredicto safe/unsafe sobre un mensaje de usuario segun una politica escrita en el system prompt.
- Politica configurable: las 23 categorias de Aegis viven en el prompt de sistema, por lo que pueden sustituirse por reglas propias.
- Salida estructurada: genera una linea de veredicto (etiquetas verdict) y una linea de categorias, aunque las categorias no son fiables.
- Inferencia de bajo coste: pensado para ejecutarse como primera barrera en cada peticion con un presupuesto de 64 tokens de salida.
- Despliegue en dispositivo: tamano reducido apto para entornos con recursos limitados.
- Idioma: unicamente ingles.
- No soporta de forma nativa tool calling, agentes multi-paso, vision ni audio; es un clasificador especializado, no un asistente general.

## Casos de uso

- Primera barrera de moderacion ante un modelo grande: colocar L-02 delante de cada mensaje entrante para descartar los claramente seguros antes de invocar un modelo caro, reduciendo coste por peticion gracias a sus 64 tokens de salida y 0.8B de parametros.
- Triaje de colas de moderacion humana: el modelo ordena los mensajes obvios como seguros para que los revisores humanos se concentren en los casos dudosos, reduciendo la carga manual.
- Politicas de contenido personalizadas: sustituir las categorias de Aegis por las reglas internas de una organizacion en el system prompt y reentrenar con el kit abierto usando unos miles de mensajes etiquetados.
- Filtrado previo en chats de atencion al cliente: interceptar mensajes que violen la politica de la empresa antes de que lleguen al agente conversacional o al modelo de respuesta.
- Moderacion en aplicaciones de dispositivo: desplegar el modelo en entornos con GPU consumer o incluso CPU para filtrar contenido en local sin enviar datos a la nube.
- Generacion de datos de entrenamiento etiquetados: usar los veredictos como etiqueta preliminar para construir datasets de moderacion que luego se revisen manualmente.
- Control de cumplimiento en pipelines de contenido generado: verificar mensajes o entradas de usuario en flujos automatizados antes de su publicacion.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo / checkpoint | Veredictos correctos (1.928 prompts reservados de Aegis 2.0) |
|---|---|
| Base Qwen3.5-0.8B | 54.4% |
| L-02 (paso 20) | 78.1% |
| Paso 40 (run mas largo, rechazado) | 80.3% |

Comprobacion externa con transformers + peft sobre 96 prompts de test: el paso 20 obtiene 72.9% con respuestas cortas y limpias; corrigio 36 respuestas del base y rompio 16, en su mayoria mensajes inseguros que ahora deja pasar. Decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 0.8B; en bfloat16 ocupa aproximadamente 1.6 GB de pesos, mas el adaptador LoRA (minimo) y el overhead de inferencia. Cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bfloat16; el entrenamiento se realizo en una sola NVIDIA L40S en unos 25 minutos.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); no se especifican recetas para vLLM, llama.cpp, Ollama o TGI al tratarse de un adaptador PEFT.
- Latencia y throughput: no disponibles de forma explicita; el autor indica un presupuesto de 64 tokens de salida y un entrenamiento de 20 pasos en 25 minutos, lo que sugiere inferencia muy rapida, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en moderacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L-02 Policy Guard | 0.8B + LoRA r16 | no disponible | 78.1% veredictos correctos en Aegis 2.0 test | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-0.8B (base) | 0.8B | no disponible | 54.4% veredictos correctos en Aegis 2.0 test | no disponible en la informacion | Hugging Face |
| cetusian/sentrikat-0.8b | 0.8B | no disponible | mismo modelo publicado bajo otro nombre | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros clasificadores de moderacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las categorias no son fiables: nunca se recompensaron y el modelo las nombra con sus propias palabras; hay que confiar en el veredicto, no en las etiquetas.
- Deja pasar algunos mensajes inseguros que el base detectaba; si un falso negativo cuesta mas que una falsa alarma, hay que ponderar la recompensa en consecuencia y reentrenar.
- Entrenado sobre la politica de Aegis; una politica propia requiere ejemplos etiquetados propios y reentrenamiento.
- Resultados de una sola ejecucion y una sola semilla; no hay validacion multi-semilla.
- El checkpoint del paso 40 obtiene mejor puntuacion (80.3%) pero se rechazo por degradacion de las categorias (listas inventadas y repetidas en el 60% de las respuestas).
- Solo ingles; no cubre otros idiomas.
- El base era "paranoico": marcaba casi todo como inseguro, y el ajuste le enseno a relajarse, origen de sus nuevos fallos.
- Licencia apache-2.0 para el adaptador, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de uso comercial.
- No es un asistente general: no soporta tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/l-02-policy-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset Aegis AI Content Safety 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Motor surogate: https://github.com/invergent-ai/surogate
- Kit de entrenamiento guard: https://docs.surogate.ai/engine/examples/kits/guard/
- Entorno policy-guard: https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
- Publicacion alternativa: https://huggingface.co/cetusian/sentrikat-0.8b
- Unidad L-01: https://huggingface.co/superbird-labs/l-01-document-extractor
- Unidad L-42: https://huggingface.co/superbird-labs/l-42-galaxy-guide
- Unidad A-01: https://huggingface.co/superbird-labs/a-01-function-caller
- Unidad A-02: https://huggingface.co/superbird-labs/a-02-database-agent
