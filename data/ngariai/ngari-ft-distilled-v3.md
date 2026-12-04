# NGARiAI/ngari-ft-distilled-v3

## Resumen

NGARi ngari-ft-distilled-v3 es un ajuste fino del modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por NGARiAI y publicado el 28 de noviembre de 2026 dentro de su programa "Open Source Saturday". Se trata de un checkpoint de recuperacion: tras el colapso del modelo v2 (que perdio por completo la capacidad de tool calling, cayendo a una puntuacion de 0.00), el autor reconstruyo el corpus de destilacion y reentreno el modelo, logrando recuperar parcialmente dicha capacidad hasta 0.35 (0.45 en la reejecucion r1). El modelo se distribuye unicamente en formato GGUF cuantizado Q4_K_M, con un tamano de 0.99 GB, pensado para despliegue en entornos de borde y en Ollama.

La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros totales. El modelo esta orientado exclusivamente a conversacion en ingles y su licencia Apache-2.0 permite uso comercial sin restricciones adicionales. El autor lo marca explicitamente como superseded: el checkpoint vigente es ngari-ft-distilled, y esta version se mantiene solo por trazabilidad y para quienes la fijaron en sus pipelines.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeno de borde con resultados de evaluacion publicados y trazables (los ficheros JSON de evaluacion por ejemplo estan en el repositorio); por otro, ejemplifica una practica de publicacion que incluye los fallos y las limitaciones junto a los numeros, algo poco habitual en el ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1.0 GB |
| Fichero principal | ngari-ft-distilled-v3-q4_K_M.gguf (0.99 GB, sha256 5c18862fec5aa0ba...) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct (Apache-2.0) |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros aproximadamente, y se ajusta mediante destilacion sobre un corpus reconstruido. La model card indica que el modelo base queda "sin modificar excepto por el adaptador o el ajuste fino completo descrito", pero no especifica si el ajuste fue LoRA/QLoRA o fine-tuning completo, ni detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El dataset de entrenamiento se publica en NGARiAI/ngari-datasets y la receta en el directorio training/ del mismo repositorio, lo que permite reproducir el proceso.

La innovacion tecnica destacable no esta en la arquitectura (que es la estandar de Qwen2.5) sino en el enfoque de publicacion: el autor publica los ficheros de evaluacion por ejemplo con los nombres de campo que genero el evaluador, incluye las reejecuciones (r1) y documenta explicitamente el fallo del modelo anterior. La model card advierte que no se reclama ninguna comparacion de capacidad con modelos mayores ni resultados de benchmarks presentados como resultados de flota.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento basico y respuesta a instrucciones, heredado del ajuste del modelo base.
- Tool calling parcialmente recuperado: puntuacion de 0.35 en la evaluacion de herramientas (0.45 en la reejecucion r1), frente al 0.00 del modelo v2. No obstante, el autor indica explicitamente que para tool calling debe usarse ngari-tool.
- Capacidad multilingue limitada al ingles segun la model card (el modelo base soporta mas idiomas, pero este checkpoint solo declara en).
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso.
- No se declara soporte de function calling estructurado mas alla de la evaluacion de herramientas mencionada.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en 0.99 GB en formato Q4_K_M y puede ejecutarse en CPU o GPU de gama baja, lo que lo hace adecuado para validar flujos de chat antes de invertir en modelos mayores.
- Despliegue en dispositivos de borde (edge AI): su tamano reducido permite ejecutarlo en mini-PC, Raspberry Pi 5 con suficiente RAM o moviles de gama alta mediante llama.cpp u Ollama, para tareas de asistencia offline.
- Generacion de texto de bajo coste en pipelines por lotes: para clasificacion, resumen o reescritura de textos cortos en ingles donde la latencia y el coste por token importan mas que la calidad punta.
- Educacion y experimentacion con destilacion: al publicarse el dataset y la receta, sirve como caso de estudio reproducible de un ciclo de destilacion con evaluacion por ejemplo incluida.
- Base para fine-tuning posterior: al ser Apache-2.0 y estar en formato GGUF, puede servir como punto de partida para ajustes especificos de dominio en ingles, aunque requeriria reconvertir a safetensors para entrenamiento.
- Evaluacion de robustez de tool calling en modelos pequenos: sus resultados publicados (0.35 y 0.45) permiten comparar tecnicas de recuperacion de capacidad tras un colapso de entrenamiento.
- Chat de soporte interno con contexto limitado: para consultas frecuentes en ingles donde no se requiere conocimiento actualizado ni razonamiento complejo.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las puntuaciones de evaluacion de chat y de herramientas, sobre un conjunto de 20 ejemplos. No se presentan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

| Evaluacion | Puntuacion | Notas |
|---|---|---|
| Chat eval avg_score | 0.4188 | Mejor de la linea de chat de 1.5B segun el autor |
| Chat eval avg_score (r1) | 0.4167 | Reejecucion |
| Tool eval | 0.35 | Recuperado desde 0.00 en v2 |
| Tool eval (r1) | 0.45 | Reejecucion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.0-1.5 GB en Q4_K_M, incluyendo overhead de contexto; el fichero pesa 0.99 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada de los ultimos ocho anos y en muchas integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama en el repo), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM o TGI para este checkpoint cuantizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ngari-ft-distilled-v3 | 1.54B | no disponible | GGUF Q4_K_M | Apache-2.0 | Checkpoint superseded; tool calling 0.35-0.45 |
| Qwen/Qwen2.5-1.5B-Instruct | 1.54B | 32.768 tokens (segun model card del base) | safetensors, GGUF | Apache-2.0 | Modelo base; capacidades originales sin destilar |
| NGARiAI/ngari-ft-distilled | no disponible | no disponible | no disponible | Apache-2.0 (presumible) | Checkpoint vigente que sustituye a este |
| NGARiAI/ngari-tool | no disponible | no disponible | no disponible | no disponible | Modelo dedicado a tool calling; recomendado por el autor para esa tarea |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, salvo la mencion de que ngari-ft-distilled-v3 obtiene 0.35-0.45 en tool eval frente al 0.00 de v2 y que ngari-tool es superior en esa tarea.

## Limitaciones y advertencias

- Checkpoint superseded: el autor indica que debe usarse NGARiAI/ngari-ft-distilled en su lugar; esta version no se mantiene.
- Tool calling debil: 0.35-0.45 sobre 20 ejemplos, muy por debajo de un modelo dedicado; no apto para produccion con function calling.
- Solo ingles: la model card declara unicamente el idioma en, aunque el modelo base soporte mas.
- Evaluacion limitada: las puntuaciones provienen de un conjunto de 20 ejemplos, sin benchmarks estandar, por lo que la significacion estadistica es baja.
- Riesgo de alucinacion: inherente a un modelo de 1.5B; no se documentan medidas de mitigacion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Contexto no confirmado: la model card no especifica la longitud de contexto efectiva de este checkpoint.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Formato unico: solo se publica GGUF Q4_K_M; no hay safetensors ni otras cuantizaciones, lo que limita el fine-tuning directo.
- Fecha de publicacion futura (2026): verificar la vigencia y disponibilidad real del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGARiAI/ngari-ft-distilled-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Checkpoint vigente: https://huggingface.co/NGARiAI/ngari-ft-distilled
- Dataset de entrenamiento: https://huggingface.co/datasets/NGARiAI/ngari-datasets
- Coleccion Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4
- Programa y reglas: https://ngari.ai/open-source-saturday
