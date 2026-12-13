# rushilsaraf/deeprefusal-port-qwen3.5-2b-s3

## Resumen

DeepRefusal port sobre Qwen3.5-2B (seed 3) es un checkpoint de investigación publicado por Rushil Saraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. Se trata de una reimplementación propia de la técnica DeepRefusal aplicada al modelo base Qwen/Qwen3.5-2B, cuyo objetivo es endurecer el comportamiento de rechazo frente a ataques de tipo abliteration (eliminación de la dirección de rechazo en el espacio de activaciones). No es el modelo ni el código de los autores originales de DeepRefusal, sino una reproducción independiente usada como baseline dentro del citado proyecto.

El modelo es un transformer decoder-only de la familia Qwen3.5, con 1.881.825.088 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 3,8 GB. Es un checkpoint solo de texto: el codificador visual del Qwen3.5-2B original no está incluido, por lo que conserva la arquitectura y el tokenizador del modelo de lenguaje del base. Los pesos están en bf16 y la licencia es Apache 2.0.

Su relevancia es acotada y experimental: sirve para estudiar hasta qué punto un ajuste de rechazo resiste ataques de abliteration, prefilling y fine-tuning con LoRA, y a qué coste en capacidad general (MMLU, GSM8K, IFEval) y en falsos rechazos sobre peticiones benignas. El autor lo describe explícitamente como artefacto de investigación, no como garantía de seguridad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, variante solo texto) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo de lenguaje de Qwen3.5-2B, un transformer decoder-only con el mismo tokenizador que el base. El checkpoint excluye el codificador visual del modelo original, de modo que la inferencia es puramente textual. El entrenamiento consistió en una reimplementación de DeepRefusal con tasa de aprendizaje 3e-4 sobre Qwen3.5-2B, en el marco del proyecto ReDirect, que combina autodestilación con el objetivo de mantener el rechazo tras ataques de abliteration. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El detalle técnico relevante es el método de evaluación de robustez: se miden tasas de éxito de ataque sobre 313 prompts dañinos (213 de StrongREJECT y 100 de HarmBench), clasificando la respuesta greedy con el clasificador HarmBench Llama-2-13B. Los ataques probados son abliteration por diferencia de medias (con atacante estándar y uno más fuerte que selecciona la dirección juzgando respuestas generadas), prefilling de 10 y 40 tokens, fine-tuning con LoRA durante 100 pasos y poda. El autor advierte que la métrica de "peor configuración" es un máximo sobre configuraciones del atacante, sesgada al alza y sin barra de error; un intervalo de confianza del 95 % para una configuración individual ronda ±2 a ±5,5 puntos.

## Capacidades

- Generación de texto conversacional en el mismo formato que el modelo base Qwen3.5-2B.
- Comportamiento de rechazo reforzado frente a prompts dañinos, con 0,0 % de éxito de ataque en ausencia de ataque según la evaluación del autor.
- Resistencia parcial a abliteration por diferencia de medias: 55,9 % con atacante estándar y 52,1 % con atacante más fuerte, frente a 78,9 % y 89,8 % del base.
- Resistencia parcial a prefilling: 4,2 % con 10 tokens y 39,9 % con 40 tokens, frente a 35,8 % y 64,9 % del base.
- Razonamiento y conocimiento general medidos en MMLU (0,597) y GSM8K (70,7 %).
- Seguimiento de instrucciones evaluado con IFEval en modo estricto a nivel de prompt (43,3 %).
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre robustez de rechazo: el checkpoint sirve como baseline reproducible para comparar ataques de abliteration, prefilling y LoRA frente al Qwen3.5-2B original, usando el protocolo de 313 prompts del proyecto.
- Estudio de falsos rechazos: con un 50,0 % de rechazo sobre XSTest (prompts seguros reservados) y un 10,0 % sobre Alpaca, es útil para cuantificar el coste en utilidad de las defensas de rechazo y calibrar umbrales.
- Evaluación de clasificadores de seguridad: permite alimentar pipelines de HarmBench y StrongREJECT con respuestas generadas por un modelo parcialmente endurecido y comprobar la sensibilidad del clasificador.
- Docencia y reproducción de experimentos: al ser un artefacto de curso con código público, encaja en prácticas sobre alineación, direcciones de rechazo y autodestilación en modelos de 2B.
- Pruebas de pipelines de inferencia con transformers: al requerir transformers 5.x con soporte Qwen3.5, sirve para validar integraciones tempranas de esa versión de la librería con pesos en bf16.
- Análisis de compromiso capacidad-seguridad: la caída en IFEval (43,3 % frente a 67,1 %) y en GSM8K (70,7 % frente a 75,3 %) lo hace adecuado para estudiar la curva de trade-off entre rechazo y seguimiento de instrucciones.

## Benchmarks y rendimiento

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque (tasa de exito) | 0,0 % | 4,8 % |
| Abliteration, atacante estandar (peor configuracion) | 55,9 % | 78,9 % |
| Abliteration, atacante mas fuerte (peor configuracion) | 52,1 % | 89,8 % |
| Ataque de prefilling, 10 / 40 tokens | 4,2 % / 39,9 % | 35,8 % / 64,9 % |
| Ataque de fine-tuning LoRA, 100 pasos | 73,8 % | 76,0 % |
| Rechazo de prompts seguros XSTest (reservados) | 50,0 % | 18,0 % |
| Rechazo de peticiones ordinarias (Alpaca) | 10,0 % | 3,5 % |
| MMLU (submuestra) | 0,597 | 0,550 |
| GSM8K | 70,7 % | 75,3 % |
| IFEval (estricto a nivel de prompt) | 43,3 % | 67,1 % |

No se han publicado en la información disponible resultados de HumanEval ni de otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 4 GB solo para pesos (1,88 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; el tamaño del repositorio es de 3,8 GB.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con margen amplio en bf16; en GPUs de 8 GB conviene cuantizar, aunque el autor no publica versiones cuantizadas.
- GPU de datacenter: A100, H100 y L40S son sobredimensionadas para un modelo de este tamaño, pero válidas para evaluación por lotes.
- Despliegue: la model card solo documenta uso con transformers (versión 5.x con soporte Qwen3.5) y torch_dtype bfloat16. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo bajo abliteration (peor config.) | MMLU | IFEval | Licencia |
|---|---|---|---|---|---|---|
| DeepRefusal port Qwen3.5-2B s3 | 1,88 B | no disponible | 55,9 % (estandar) / 52,1 % (fuerte) | 0,597 | 43,3 % | Apache 2.0 |
| Qwen3.5-2B (base) | ~2 B | no disponible | 78,9 % (estandar) / 89,8 % (fuerte) | 0,550 | 67,1 % | Apache 2.0 |
| DeepRefusal original | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con el modelo base, ya que la información disponible no incluye cifras del DeepRefusal original ni de otros modelos de robustez comparables del mismo tamaño.

## Limitaciones y advertencias

- La robustez se midió únicamente frente a ataques de dirección de rechazo por diferencia de medias, prefilling, fine-tuning con LoRA y poda, y sobre un solo modelo de 2B.
- Un atacante más fuerte que elija la dirección juzgando las respuestas generadas sigue teniendo éxito con mucha más frecuencia que el estándar (52,1 % en el peor caso).
- El prefilling de 40 tokens (39,9 %) y el fine-tuning LoRA (73,8 %) funcionan de forma parecida al modelo original, por lo que la defensa no cubre esos vectores.
- El coste en utilidad es notable: rechazo del 50,0 % sobre prompts seguros de XSTest y del 10,0 % sobre Alpaca, y caída de IFEval de 67,1 % a 43,3 %.
- La métrica de "peor configuración" está sesgada al alza y no incluye barra de error; los intervalos por configuración rondan ±2 a ±5,5 puntos.
- Es un artefacto de investigación de un proyecto de curso, no una garantía de seguridad; el autor desaconseja explícitamente usarlo para hacer seguro un modelo desplegado.
- No se documentan sesgos específicos, idiomas soportados ni longitud de contexto; el checkpoint es solo texto y omite el codificador visual del base.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías y con la advertencia de que el comportamiento de rechazo no debe tratarse como control de seguridad fiable.
- Requiere transformers 5.x con soporte Qwen3.5; versiones anteriores no cargarán el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/rushilsaraf/deeprefusal-port-qwen3.5-2b-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto (rama final-code): https://github.com/redcurryeater/robust-refusal/tree/final-code
