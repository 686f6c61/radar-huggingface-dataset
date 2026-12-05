# RiderJones/Qwen3.8-27b-merged-qwopus-thinkingcap-swift1.5

## Resumen

Qwen3.8-27b-merged-qwopus-thinkingcap-swift1.5 es un modelo de lenguaje de 27.781 millones de parámetros creado por el usuario RiderJones mediante la técnica de fusión de pesos DARE-TIES con mergekit. Parte del modelo base Qwen/Qwen3.8-27B y combina tres fine-tunes complementarios orientados a código y razonamiento: Qwopus3.8-27B-Coder-Flash (Jackrong), Swift-1.5-Qwen3.8-27b (ukisai) y ThinkingCap-Qwen3.8-27B (bottlecapai). El objetivo declarado es resolver problemas típicos del base, como los bucles circulares en las etiquetas think, la deriva lógica a mitad de generación y la incapacidad de completar aplicaciones complejas en un solo paso.

La innovación principal es la preservación de las 15 cabezas nativas de Multi-Token Prediction (MTP) del modelo Qwen original, extraídas y registradas en el índice de safetensors. Esto permite decodificación especulativa sin modelo draft separado, con velocidades reportadas de 40-60 tokens por segundo en generación de código y 25-40 t/s en texto general dentro de llama.cpp.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors con pesos en bfloat16, y está etiquetado como image-text-to-text, aunque la model card se centra exclusivamente en generación de código, razonamiento y tareas conversacionales. Es relevante para desarrolladores que buscan un modelo local de 27B con razonamiento estructurado y aceleración MTP integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ3_S, Q4, Q5, Q6, Q8_0, BF16 (repo GGUF separado); pesos originales en bfloat16 |
| Idiomas soportados | en (segun etiquetas; no se declaran otros) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF en repo secundario |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento desde cero. Se aplicó el método DARE-TIES con el base Qwen/Qwen3.8-27B como ancla neutra, normalización activada y máscara int8. Los tres modelos fusionados aportan pesos con densidades y coeficientes distintos: Qwopus3.8-27B-Coder-Flash al 60% de peso y 0.75 de densidad (aporta razonamiento estructural y estética front-end), Swift-1.5-Qwen3.8-27b al 25% y 0.45 de densidad (estabiliza la ejecución y evita bucles de autocorrección) y ThinkingCap-Qwen3.8-27B al 15% y 0.35 de densidad (regulariza la verbosidad del chain-of-thought).

Tras la fusión se realizaron dos pasos: inyección de la plantilla ChatML con etiquetas think en tokenizer_config.json, y trasplante de las 15 cabezas MTP (tensores mtp.* y blk.64.nextn.*) desde el modelo Qwen original a model-mtp-head.safetensors. La arquitectura subyacente es un transformer denso de la familia Qwen3.5, con decodificación especulativa nativa vía MTP. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset de los modelos originales.

## Capacidades

- Generación de código en un solo paso para aplicaciones complejas (juegos tipo Choplifter, Space Invaders, utilidades multi-herramienta) con física 2D y máquinas de estado.
- Razonamiento estructurado con etiquetas think, con un uso reportado de 20-30% más tokens de pensamiento que fine-tunes podados, orientado a planificación arquitectónica.
- Generación de interfaces HTML/CSS/JS con estética cuidada sin necesidad de prompting explícito de estilo.
- Decodificación especulativa nativa mediante cabeza MTP, sin modelo draft externo.
- Capacidades conversacionales multi-turno mediante plantilla ChatML.
- Soporte declarado de image-text-to-text en el pipeline (aunque la model card no detalla capacidades de visión).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible explícitamente, aunque el razonamiento estructurado lo sugiere.
- Multilingüe: solo inglés declarado.

## Casos de uso

- Generación de videojuegos en un solo archivo: el modelo completa implementaciones con física de inercia, colisiones y máquinas de estado en una sola pasada, adecuado para prototipado rápido de juegos 2D en HTML5/Canvas.
- Desarrollo de dashboards y paneles front-end: genera HTML, CSS y JS responsivos con proporciones limpias sin ingeniería de prompts, útil para maquetación rápida de interfaces internas.
- Asistente de programación local con razonamiento visible: las etiquetas think permiten auditar el plan arquitectónico antes del código, útil en revisión de diseños técnicos.
- Despliegue en llama.cpp con cuantización Q8_0: gracias a la cabeza MTP preservada alcanza 40-60 t/s en código, adecuado para asistentes interactivos en hardware de consumo alto o servidores con GPU única.
- Generación de utilidades CLI multi-herramienta: el modelo completa scripts con varias funciones y manejo de casos límite en una pasada, útil para automatización interna.
- Razonamiento paso a paso en problemas de lógica y matemáticas aplicadas: el balance entre ThinkingCap (poda) y Qwopus (profundidad) permite cadenas de pensamiento más largas cuando el problema lo exige.
- Estabilización de pipelines de código en producción: la componente Swift-1.5 reduce deriva de coordenadas y bucles a mitad de archivo, útil en generación de archivos largos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad (PPL) | 3,4195 ± 0,02407 | Q8_0 imatrix, calibracion BF16, llama.cpp |
| Velocidad generacion de codigo/HTML | 40-60 t/s | llama.cpp Q8_0 imatrix, con MTP nativo |
| Velocidad texto general | 25-40 t/s | llama.cpp Q8_0 imatrix, con MTP nativo |
| Uso de tokens think | +20-30% vs fine-tunes podados | Comparado con variantes podadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos cualitativos de la model card indican que supera a Qwen3.8-27B base y a Qwen 3.8 Flash Next en tareas de construcción de aplicaciones de un solo paso.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB de pesos, requiere 2x A100 40GB, 1x A100 80GB, 1x H100 80GB o 2x RTX 4090 24GB con offloading.
- VRAM estimada en Q8_0: aproximadamente 28-30 GB, requiere A100 40GB, H100 o 2x RTX 4090.
- VRAM estimada en Q4: aproximadamente 15-17 GB, cabe en una RTX 4090 24GB, RTX 4080 16GB (ajustado) o RTX 3090.
- VRAM estimada en IQ3_S: aproximadamente 12-13 GB, cabe en RTX 4070 Ti 12GB, RTX 3060 12GB y similares.
- Despliegue recomendado: llama.cpp (con soporte MTP para aprovechar la decodificación especulativa), Ollama y vLLM/TGI para el formato transformers.
- Latencia y throughput: 40-60 t/s en código y 25-40 t/s en texto con Q8_0 imatrix en llama.cpp según el autor; no se especifica el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27b-merged (este) | 27,78B | no disponible | Apache 2.0 | Fusion DARE-TIES con MTP nativo |
| Qwen/Qwen3.8-27B | 27B aprox. | no disponible | Apache 2.0 | Base; bucles think y deriva reportados |
| Jackrong/Qwopus3.8-27B-Coder-Flash | 27B aprox. | no disponible | no disponible | Fine-tune de código, sin MTP garantizado |
| ukisai/Swift-1.5-Qwen3.8-27b | 27B aprox. | no disponible | no disponible | RL para eliminar bucles de autocorrección |
| bottlecapai/ThinkingCap-Qwen3.8-27B | 27B aprox. | no disponible | no disponible | Poda de chain-of-thought verboso |

No se dispone de datos de benchmarks comparativos cuantitativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de fusión no validado por benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K publicados, por lo que el rendimiento relativo frente a alternativas es difícil de verificar.
- Idioma declarado únicamente inglés: no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no especificada: no se puede confirmar si conserva la ventana del base Qwen3.8-27B ni si la fusión la altera.
- Riesgo de alucinación inherente a modelos de 27B: la model card no reporta mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- El pipeline declarado es image-text-to-text, pero la model card no detalla capacidades de visión; posible etiqueta heredada del base y no verificada.
- Las velocidades reportadas dependen de la cuantización Q8_0 imatrix y de llama.cpp con soporte MTP; otros runtimes pueden no aprovechar la cabeza MTP.
- Licencia Apache 2.0 permite uso comercial, pero al ser una fusión de terceros conviene verificar las licencias de los modelos componentes (Qwopus, Swift-1.5, ThinkingCap) antes de producción.
- El autor es un usuario individual (RiderJones) y no un laboratorio consolidado; no hay garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/RiderJones/Qwen3.8-27b-merged-qwopus-thinkingcap-swift1.5
- GGUF: https://huggingface.co/RiderJones/Qwen3.8-27b-merged-Qwopus-Thinkingcap-Swift1.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Qwopus3.8-27B-Coder-Flash: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash
- Swift-1.5-Qwen3.8-27b: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- ThinkingCap-Qwen3.8-27B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- mergekit: https://github.com/arcee-ai/mergekit
