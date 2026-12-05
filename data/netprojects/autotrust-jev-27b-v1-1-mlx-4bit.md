# netprojects/AutoTrust-JEV-27B-v1.1-mlx-4bit

## Resumen

AutoTrust-JEV-27B-v1.1-mlx-4bit es una cuantización de 4 bits en formato MLX del modelo AutoTrust-JEV-27B-v1.1, un modelo de decisión de texto de 27.356 millones de parámetros construido por AutoTrust AI sobre vllm-sr/d3 y Qwen3.8-27B. No es un modelo generativo conversacional: cada llamada formula una única pregunta sobre un estado (una elección entre hasta 255 opciones o una respuesta sí/no) y devuelve, en un solo paso hacia delante, una probabilidad calibrada para cada opción. Su función es clasificar, enrutar, filtrar y ordenar, no mantener diálogo ni producir texto libre.

Esta build concreta la publica NetProjects (Internet Projects Ltd) para Apple Silicon, con todas las capas a 4 bits afines con grupo de 64, salvo las filas de lectura de decisión en `lm_head`, que se mantienen a 8 bits. El resultado ocupa 16,7 GB y se recomienda para Macs con 24-32 GB de memoria unificada. Según el autor, reproduce la misma respuesta que los pesos bf16 en 227 de 231 decisiones de prueba, con una deriva KL media de 0,004, y mantiene una coincidencia de 39/39 frente a una implementación de referencia independiente en PyTorch.

La relevancia de esta ficha radica en que el modelo exige un runtime específico: lee el prompt de forma bidireccional en sus capas de atención completa, tal como se entrenó, por lo que cargarlo con mlx-vlm o mlx-lm estándar produce respuestas distintas. Es un caso claro de cuantización que preserva fidelidad solo si se respeta el formato de prompt propio (`jev_format.py`) y el motor de lectura correcto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-27B con atención bidireccional en capas de atención completa (tipo qwen3_5) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4 bits afín, grupo de 64, con filas de `lm_head` a 8 bits; existe build de 8 bits del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.8-27B y de vllm-sr/d3, y se ha adaptado como modelo de decisión tipada: la salida no es texto generado sino una distribución de probabilidad sobre opciones suministradas por el usuario (hasta 255) o sobre una respuesta binaria. La innovación central es la lectura bidireccional del prompt en las capas de atención completa, especificada por StartLux-Decision y servida en vLLM mediante el plugin prefix-bidirectional de StartLux. Esta lectura es la que produce las respuestas de referencia; un modo causal cambia los resultados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card tampoco detalla el proceso de calibración de probabilidades más allá de indicar que el modelo devuelve probabilidades calibradas. La conversión a MLX se realizó con mlx-vlm, y la build mantiene las filas de lectura de decisión en 8 bits para preservar la fidelidad de la distribución de salida.

## Capacidades

- Clasificación de texto con etiquetas definidas por el usuario: elección entre hasta 255 opciones por llamada.
- Decisiones binarias sí/no (denominadas `noul` en la model card).
- Enrutamiento y triaje: asignación de una entrada a un destino entre un conjunto cerrado.
- Filtrado y gating: aceptación o rechazo de contenidos según criterios.
- Ordenación y ranking mediante probabilidades por opción.
- Salida de probabilidades calibradas por opción, aptas para umbrales y agregación.
- Procesamiento de prompts largos: el autor reporta tiempos de 3,5 a 6 s para prompts de 3.000 a 4.000 tokens.
- Solo texto: no hay visión, audio ni generación de lenguaje natural.
- No soporta tool calling, agentes multi-paso ni razonamiento conversacional; la decisión se resuelve en un único paso hacia delante.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el mensaje del cliente y una pregunta de elección con categorías (facturación, envíos, soporte técnico, seguridad de cuenta) y devuelve la categoría más probable con su distribución, adecuado por su naturaleza de clasificador cerrado y probabilidades calibradas.
- Enrutamiento de correo o formularios: con una pregunta de elección sobre departamentos o colas, se obtiene el destino y la confianza para decidir si se escala a revisión humana.
- Moderación y gating de contenidos: pregunta binaria sobre si un texto cumple una política, usando la probabilidad como umbral configurable en lugar de una respuesta categórica rígida.
- Clasificación de intención en asistentes: elección entre un conjunto fijo de intenciones para dirigir el flujo de un bot sin que el modelo genere texto.
- Priorización y ranking: ordenar candidatos (por ejemplo, leads o incidencias) según la probabilidad asignada a cada opción en una pregunta de elección.
- Validación en pipelines de datos: decidir si un registro cumple un criterio antes de persistirlo, aprovechando que la inferencia es de un solo paso y de baja latencia en Apple Silicon (unos 285 ms por decisión en prompts de ~150 tokens).
- Despliegue local en Mac: servir el modelo con `python -m jev27b_mlx serve` y el endpoint POST `/v1/decide` para integrarlo en herramientas internas sobre hardware Apple.

## Benchmarks y rendimiento

| Build | Tamano | Memoria en uso | Misma respuesta que bf16 (231) | Deriva KL media / p95 | Misma respuesta que PyTorch (39) | Mediana por decision |
|---|---|---|---|---|---|---|
| 8-bit | 28 GB | 31 GB | 231 / 231 | 0,0002 / 0,0004 | 39 / 39 | 318 ms |
| 4-bit | 16 GB | 18 GB | 227 / 231 | 0,004 / 0,019 | 39 / 39 | 285 ms |

Datos adicionales de la model card: el motor MLX sobre los pesos bf16 originales coincide con la referencia PyTorch en 39 de 39 decisiones (KL 0,0001). En el conjunto público JevBench, los pesos originales aciertan 209 de 231, la build de 8 bits 209 y la de 4 bits 210. Las mediciones se realizaron en un MacBook Pro M5 Max con 128 GB, con prompts de unos 150 tokens y otros modelos ejecutándose en la misma máquina; la memoria en uso se midió con un prompt de 3.970 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18 GB en uso con un prompt de 3.970 tokens según el autor; se recomienda Mac con 24-32 GB.
- GPU recomendadas: Apple Silicon; el autor probó en M5 Max de 128 GB. No hay datos de rendimiento en GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 24 GB o superior; no se dispone de datos para GPUs discretas de consumo.
- Opciones de despliegue: exclusivamente el paquete `autotrust-jev27b-mlx` (instalable desde GitHub), con modo servidor (`python -m jev27b_mlx serve`, endpoint POST `/v1/decide`). No es compatible con mlx-lm o mlx-vlm estándar por la lectura bidireccional del prompt; tampoco se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta build.
- Latencia: mediana de 285 ms por decisión con prompts de ~150 tokens; 3,5-6 s con prompts de 3.000-4.000 tokens. No se dispone de datos de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTrust-JEV-27B-v1.1-mlx-4bit | 27,36 B | No disponible | Clasificador de decisión tipada, 4 bits MLX | Apache-2.0 | Hugging Face (netprojects) |
| AutoTrust-JEV-27B-v1.1-mlx-8bit | 27,36 B | No disponible | Misma arquitectura, 8 bits MLX, mayor fidelidad (231/231) | Apache-2.0 | Hugging Face (netprojects) |
| AutoTrust-JEV-35B-MLX-8bit | No disponible | No disponible | Modelo de decisión MoE con visión | No disponible | Hugging Face (netprojects) |
| AutoTrust-JEV-27B-v1.1 (bf16) | 27,36 B | No disponible | Pesos originales de referencia | Apache-2.0 | Hugging Face (autotrust) |

La comparación con clasificadores generativos convencionales (por ejemplo, modelos de chat usados con prompts de clasificación) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el campo de idioma declara únicamente `en`; no se garantiza comportamiento en castellano ni en otros idiomas.
- Solo texto: no procesa imágenes, audio ni otros formatos.
- No es un modelo conversacional: no genera texto, no soporta tool calling ni razonamiento multi-paso; usarlo como chatbot produciría resultados incorrectos.
- Dependencia crítica del runtime: cargar los pesos con mlx-lm o mlx-vlm estándar aplica atención causal y altera las respuestas; es obligatorio usar `autotrust-jev27b-mlx` y el formato de prompt `jev_format.py`.
- Deriva por cuantización: 4 de 231 decisiones difieren de bf16, con KL p95 de 0,019; en aplicaciones sensibles a la calibración conviene evaluar la build de 8 bits.
- Riesgo de calibración fuera de distribución: no se documenta el comportamiento de las probabilidades con entradas muy distintas a las de entrenamiento; no se dispone de datos sobre sesgos conocidos.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar los avisos de `NOTICE.base` y `LICENSE.base-apache-2.0`; la build no está afiliada a AutoTrust AI.
- Contexto máximo no documentado: no se especifica la longitud máxima de prompt soportada, lo que limita la planificación de cargas con entradas muy largas.
- Rendimiento medido en un único equipo (M5 Max) y con otros modelos en ejecución; los tiempos pueden variar en otros Macs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/AutoTrust-JEV-27B-v1.1-mlx-4bit
- Modelo base: https://huggingface.co/autotrust/AutoTrust-JEV-27B-v1.1
- Build de 8 bits: https://huggingface.co/netprojects/AutoTrust-JEV-27B-v1.1-MLX-8bit
- Repositorio del runtime: https://github.com/internet-projects/autotrust-jev27b-mlx
- Organización NetProjects en Hugging Face: https://huggingface.co/netprojects
- Colección de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- JEV-35B en MLX: https://huggingface.co/netprojects/AutoTrust-JEV-35B-MLX-8bit
- H2O-Lightning-4B en MLX: https://huggingface.co/netprojects/H2O-Lightning-4B-MLX-8bit
- Modelo vllm-sr/d3: https://huggingface.co/vllm-sr/d3
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Especificación de lectura bidireccional StartLux-Decision: https://github.com/StartLuxLabs/StartLux-Decision
- Herramienta de conversión mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Sitio del publicador: https://netprojects.com
