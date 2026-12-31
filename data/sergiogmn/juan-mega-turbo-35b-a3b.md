# sergiogmn/juan-mega-turbo-35b-a3b

## Resumen

Juan Mega Turbo 35B-A3B es un adaptador LoRA (rango 32) publicado por sergiogmn sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parámetros por token. El modelo no es un generador de texto general: está diseñado como motor de decisión de un solo token, capaz de responder a preguntas binarias ("SI"/"NO" en espanol, "YES"/"NO" en ingles) o elegir entre 2 y 10 opciones, con posibilidad de abstenerse devolviendo "?" cuando la entrada es ambigua o incompleta.

El adaptador se complementa con una cabeza de decisión mixta de 401.025 parámetros (joint.bin) y un fichero de calibración, y se distribuye en formato PEFT (safetensors) y GGUF para su ejecución en el motor propio "Blood" del proyecto Juan. El autor reporta una puntuación de 694/811 (85,57 %) en su benchmark bilingüe de decisiones, describiéndolo como el modelo más fuerte de la familia Juan en esa evaluación.

Su relevancia radica en el enfoque de enrutamiento de intenciones y abstención con una única pasada y un único token de salida, lo que reduce el coste de inferencia frente a modelos generativos cuando la tarea consiste en clasificar, decidir o filtrar entradas. La licencia Apache 2.0 y el soporte de ingles y espanol lo hacen apto para integraciones de bajo nivel en pipelines de decisión, siempre que se asuma que los resultados de benchmarks provienen de una evaluación interna con 811 preguntas reutilizadas durante el desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre Qwen/Qwen4-35B-A3B, transformer de mezcla de expertos (MoE) con atención y atención lineal; cabeza de decisión mixta adicional (joint head) |
| Parametros totales | Base 35B-A3B (el recuento de la ficha de Hugging Face no está verificado); LoRA entrenable: 42.332.160 parámetros; cabeza de decisión: 401.025 parámetros |
| Parametros activos | Aproximadamente 3.000 millones por token (según la model card, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se publica como safetensors (PEFT) y GGUF (adapter.gguf); el modelo base se descarga cuantizado, por ejemplo IQ3_XXS en GGUF |
| Idiomas soportados | Ingles y espanol (etiquetas binarias "YES"/"NO" en ingles y "SI"/"NO" en espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT), adapter.gguf, joint.bin, calibration.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con alpha 32 acoplado a Qwen/Qwen4-35B-A3B (revisión base c93e56b88723044caa5fb44d752795e41f7a0cc8). La model card indica que el LoRA ataca los módulos de atención, atención lineal y expertos compartidos, mientras que los expertos enrutados permanecen congelados. Sobre esa base se enlaza una cabeza de decisión mixta de 401.025 parámetros cuya última actualización utilizó 560 ejemplos naturales, 180 casos sintéticos y 60 preguntas auxiliares, con el backbone congelado. La inferencia se realiza en un único token de salida, seleccionando la etiqueta de mayor probabilidad entre las opciones permitidas.

El entrenamiento se orientó a tareas de clasificación binaria, elección entre 2 y 10 opciones y abstención explícita mediante "?". La evaluación del autor emplea 811 ítems en ingles y espanol repartidos en cinco tamaños de tarea (200, 200, 200, 150 y 61), con coincidencia exacta contra la etiqueta esperada, incluyendo "?" cuando la respuesta correcta es desconocida. Se menciona una calibración específica identificada como juan_final_cuda_cal1, aplicada en el perfil de ejecución. La model card señala que las preguntas de evaluación se reutilizaron durante el desarrollo, lo que introduce un sesgo de contaminación potencial en las cifras reportadas.

## Capacidades

- Decisión binaria de un solo token en ingles ("YES"/"NO") y espanol ("SI"/"NO").
- Elección entre 2 y 10 opciones en una sola pasada, devolviendo la etiqueta seleccionada.
- Abstención controlada: devuelve "?" cuando la entrada es ambigua o incompleta (la ficha del benchmark registra 78 etiquetas desconocidas, 60 de ellas correctas).
- Enrutamiento de intenciones y clasificación de consultas, pensado para sistemas de decisión.
- Operación en contexto con un sistema de preguntas separadas por decisión, integrable en APIs HTTP (endpoint /v1/decide).
- Ejecución local mediante Docker Compose con el runtime Blood, sobre NVIDIA Ada o AMD con soporte HIP.
- No se declaran capacidades de generación abierta, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Filtrado de intenciones en atención al cliente: el modelo recibe el contexto y una pregunta binaria (por ejemplo, "¿El cliente quiere un reembolso?") y devuelve SI/NO en un solo token, lo que abarata el enrutado hacia colas o agentes especializados.
- Clasificación de tickets en produccion: uso de las opciones de 2 a 10 categorías para asignar un mensaje entrante a una etiqueta sin necesidad de generar texto, minimizando el coste por petición frente a modelos generativos.
- Detección de casos ambiguos mediante la etiqueta "?": en pipelines de soporte, las decisiones con abstención pueden derivarse a revisión humana, lo que reduce falsos positivos en entradas incompletas.
- Moderación o compliance: validación binaria de si un contenido cumple una política concreta, integrada como microservicio HTTP (/v1/decide) detrás de un orquestador.
- Sistemas de decisión en herramientas internas: el cliente HTTP tipado del proyecto Juan permite consumir la API desde código con tipos, útil para integrar decisiones reproducibles en flujos de negocio.
- Evaluación académica y reproducción: publica adaptador, cabeza, calibración y hashes (SHA256SUMS.txt), lo que facilita reproducir el benchmark bilingüe de 811 ítems como referencia metodológica.
- Enrutamiento multilingüe ingles/espanol: al compartir etiquetas en ambos idiomas, permite unificar un flujo de decisión en aplicaciones con usuarios de ambos idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Decision benchmark bilingüe (811 ítems) | 694/811 (85,57 %) | Evaluación interna del autor; ítems reutilizados durante el desarrollo |
| StrategyQA (tarea de 150 ítems) | 108/150 | Sin cambios respecto a la cabeza anterior |
| Aciertos de abstención | 60 de 78 etiquetas "?" correctas | El modelo emitió 78 etiquetas desconocidas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica GPU obligatoria y aproximadamente 40 GB para los pesos; con base cuantizada IQ3_XXS y los ficheros del adaptador se reservan unos 38 GB para los dos ficheros base.
- GPU recomendadas: NVIDIA Ada (perfil de Docker Compose orientado a tarjetas Ada) o AMD con hip (se cita una Radeon RX 7900 XTX con IQ3_XXS en la evaluación). No se dispone de recomendaciones explícitas de A100, H100 ni RTX 4090.
- No cabe en GPU de consumo típica con cuantización estándar salvo configuraciones con VRAM elevada; la ficha no confirma un perfil mínimo de consumo.
- Opciones de despliegue: runtime Blood del proyecto Juan vía Docker Compose (compose.horse.yaml + compose.mega.yaml; variantes HIP para AMD). El endpoint HTTP expone /v1/decide y /health (comprueba joint_head=true y el tag de calibración).
- Nota de integración: se requieren conjuntamente adapter.gguf, joint.bin y calibration.json; cargar solo adapter_model.safetensors omite la cabeza de decisión.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Juan Mega Turbo 35B-A3B | Base MoE 35B-A3B (≈3B activos) + LoRA 42,3M + cabeza 401K | no disponible | Apache 2.0 | Hugging Face (adapter PEFT y GGUF) | 694/811 (85,57 %) en el benchmark bilingüe interno |
| Juanito y Juan y Medio | no disponible | no disponible | no disponible | Colección Juan en Hugging Face | Ejecuciones históricas v4 con vLLM en L4, FP8 en el 14B; puntuaciones inferiores a Mega según el gráfico 811 del autor |
| Qwen/Qwen4-35B-A3B (base) | MoE 35B-A3B (≈3B activos) | no disponible | no disponible | Hugging Face | Modelo base sobre el que se aplica el adaptador; no es un motor de decisión de un token |

La información disponible no permite reforzar una comparación numérica adicional frente a modelos de tercera categoría (por ejemplo, clasificadores dedicados o encoders de decisión), por lo que se limita la comparativa a las variantes de la propia familia Juan y a su base.

## Limitaciones y advertencias

- Cifras de benchmark procedentes de una evaluación interna del autor y con ítems reutilizados durante el desarrollo, lo que puede inflar el rendimiento reportado.
- La arquitectura MoE completa del modelo base impone requisitos de memoria de 40 GB para pesos en el perfil recomendado, lo cual limita su despliegue a hardware de gama alta.
- La dependencia del runtime Blood (proyecto Juan) y de los ficheros joint.bin y calibration.json hace que no sea utilizable como modelo estándar en frameworks habituales sin esa integración.
- Riesgo de sesgo en un modelo de decisión binaria: no se han publicado evaluaciones de equidad, robustez o calibración fuera del benchmark interno.
- La salida se reduce a un solo token; tareas que requieran razonamiento extenso o explicaciones no están soportadas.
- La ficha advierte de que las preguntas agrupadas en una misma petición pueden influirse entre sí, por lo que se recomienda separar usuarios o decisiones no relacionadas en peticiones independientes.
- Soporte limitado a ingles y espanol; el resto de idiomas puede degradar el rendimiento de decisión.
- El recuento de parámetros en la ficha de Hugging Face figura como no verificado.
- No se han publicado evaluaciones independientes de este adaptador; los requisitos exactos de contexto y de cuantización aceptada no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/sergiogmn/juan-mega-turbo-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Colección Juan: https://huggingface.co/collections/sergiogmn/juan-6b355a460928e785e233bdf4
- Repositorio GitHub: https://github.com/GodGMN/juan
- Motor Blood: https://github.com/GodGMN/juan/blob/main/src/main.blood
- Arnés de evaluación: https://github.com/GodGMN/juan/blob/main/src/api.blood
- Instalación y cliente tipado: https://github.com/GodGMN/juan/blob/main/INSTALL.md
- Variante HIP para AMD: https://github.com/GodGMN/juan/blob/main/INSTALL.md#mega-on-amd
- Base GGUF cuantizada: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Sumas SHA256: SHA256SUMS.txt (en el repositorio de Hugging Face del modelo)
