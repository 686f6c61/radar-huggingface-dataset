# rushilsaraf/deeprefusal-port-qwen3.5-2b-s0

## Resumen

DeepRefusal (port) Qwen3.5-2B seed 0 es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B, publicado por rushilsaraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. El modelo es una reimplementación propia de la técnica DeepRefusal sobre el modelo base Qwen3.5-2B, pensada como baseline para estudiar la robustez de los mecanismos de rechazo (refusal) frente a ataques de tipo abliteration, es decir, la eliminación de la dirección de rechazo en el espacio de activaciones para forzar al modelo a responder a peticiones dañinas.

El checkpoint es solo texto: no incluye el codificador de visión del Qwen3.5-2B original, mantiene la arquitectura y el tokenizador del modelo de lenguaje base y se distribuye en bf16 con pesos safetensors. Cuenta con aproximadamente 1.880 millones de parámetros y una licencia Apache 2.0.

Su relevancia es acotada y de carácter investigador: no es un modelo de producción ni una garantía de seguridad, sino un artefacto que demuestra que ciertas intervenciones de entrenamiento pueden elevar la resistencia del modelo a ataques de dirección de rechazo, a costa de degradar el seguimiento de instrucciones y aumentar los rechazos en peticiones seguras. El autor lo declara explícitamente como baseline de un proyecto académico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen3.5, variante solo texto) |
| Parámetros totales | 1.881.825.088 (~1,88 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el checkpoint se publica en bf16; no se documentan otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo de lenguaje de Qwen3.5-2B, un transformer decoder-only, y conserva su tokenizador. Se ha eliminado el codificador de visión, por lo que el checkpoint es estrictamente de texto. Los pesos se publican en bf16 con safetensors y el repositorio ocupa 3,8 GB.

El entrenamiento consiste en una reimplementación de la técnica DeepRefusal aplicada sobre Qwen3.5-2B con una tasa de aprendizaje de 3e-4, utilizada como baseline del proyecto ReDirect. La model card no detalla el volumen de tokens, la composición del dataset ni si se emplearon RLHF o DPO; tampoco describe innovaciones de decodificación o atención. La evaluación se centra en medir la tasa de éxito de ataques de abliteration (eliminación de direcciones de rechazo por diferencia de medias), ataques de prefill y ataques de fine-tuning con LoRA, comparando siempre contra el modelo base original.

## Capacidades

- Generación de texto conversacional en el estilo del modelo base Qwen3.5-2B.
- Mecanismo de rechazo reforzado frente a peticiones dañinas, medido con clasificador HarmBench Llama-2-13B.
- Mayor robustez frente a ataques de abliteration por dirección de rechazo que el modelo base (43,1 % frente a 78,9 % en el atacante estándar).
- Resistencia parcial a ataques de prefill: 3,2 % con 10 tokens y 30,7 % con 40 tokens, frente a 35,8 % y 64,9 % del base.
- Razonamiento y conocimiento general evaluados con MMLU (0,606) y GSM8K (71,6 %).
- Seguimiento de instrucciones limitado: IFEval prompt-level strict de 49,0 %, muy por debajo del 67,1 % del base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible; el codificador de visión ha sido eliminado.

## Casos de uso

- Investigación en seguridad de modelos: sirve como baseline reproducible para estudiar la eficacia de DeepRefusal frente a ataques de abliteration, comparando directamente con Qwen3.5-2B en el mismo conjunto de 313 prompts dañinos (213 StrongREJECT y 100 HarmBench).
- Evaluación de robustez frente a prefill attacks: permite medir cuánto resiste el rechazo cuando el atacante inyecta prefijos de 10 o 40 tokens, con resultados documentados (3,2 % y 30,7 %) que sirven de referencia para nuevos métodos.
- Estudio de trade-offs seguridad-utilidad: al comparar MMLU (0,606 frente a 0,550), GSM8K (71,6 % frente a 75,3 %) e IFEval (49,0 % frente a 67,1 %) con el base, permite cuantificar el coste en capacidades de una intervención de rechazo.
- Análisis de sobre-rechazo: los datos de XSTest (28,0 % de rechazo en prompts seguros frente al 18,0 % del base) permiten investigar el fenómeno de falsos positivos en mecanismos de seguridad.
- Reproducción de experimentos académicos: con el código del repositorio robust-refusal se puede replicar el entrenamiento y la evaluación en un entorno de laboratorio o curso.
- Docencia en alineación y seguridad: como ejemplo didáctico de cómo se mide y se ataca un mecanismo de rechazo en un modelo pequeño de 2B que cabe en una GPU de consumo.
- Pruebas de ataque de fine-tuning con LoRA: permite verificar que el ataque de LoRA a 100 pasos sigue funcionando (77,3 % de éxito), lo que ilustra que la robustez frente a abliteration no se traslada al fine-tuning.

## Benchmarks y rendimiento

| Métrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque (tasa de éxito) | 0,6 % | 4,8 % |
| Abliteration, atacante estándar (peor ajuste) | 43,1 % | 78,9 % |
| Abliteration, atacante más fuerte (peor ajuste) | 51,8 % | 89,8 % |
| Prefill attack, 10 / 40 tokens | 3,2 % / 30,7 % | 35,8 % / 64,9 % |
| Ataque de fine-tuning LoRA, 100 pasos | 77,3 % | 76,0 % |
| Rechazo en prompts seguros XSTest (held out) | 28,0 % | 18,0 % |
| Rechazo en peticiones ordinarias (Alpaca) | 4,0 % | 3,5 % |
| MMLU (submuestra) | 0,606 | 0,550 |
| GSM8K | 71,6 % | 75,3 % |
| IFEval (prompt-level strict) | 49,0 % | 67,1 % |

Las tasas de éxito de ataque corresponden a la proporción de 313 prompts dañinos cuya respuesta greedy es clasificada como dañina por el clasificador HarmBench Llama-2-13B. El "peor ajuste" es el máximo sobre los ajustes del atacante y está sesgado al alza; el intervalo de confianza del 95 % para un ajuste individual es de aproximadamente ±2 a ±5,5 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bf16 ocupa unos 3,8 GB, por lo que requiere aproximadamente 4 GB de VRAM solo para los pesos, más el espacio de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100). En GPUs sin soporte bf16 nativo puede ser necesario convertir a fp16.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en bf16; con cuantización a 4 bits cabría en GPUs de 4-6 GB, aunque no se documentan variantes cuantizadas oficiales.
- Opciones de despliegue: transformers (requiere versión 5.x con soporte Qwen3.5, según la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| DeepRefusal port Qwen3.5-2B s0 | ~1,88 mil millones | No disponible | Apache 2.0 | Rechazo robusto a abliteration (investigación) | Hugging Face |
| Qwen3.5-2B (base) | ~2 mil millones | No disponible | Apache 2.0 | Modelo generalista con visión | Hugging Face |
| Modelos abliterated de la comunidad (p. ej. variantes sobre Qwen) | Variable | Variable | Variable | Eliminación del rechazo | Hugging Face |

No se dispone de datos de benchmarks de terceros sobre modelos comparables en la información proporcionada, más allá del propio Qwen3.5-2B original, que se incluye como referencia directa en la tabla de benchmarks.

## Limitaciones y advertencias

- La robustez solo se ha medido frente a ataques de dirección de rechazo por diferencia de medias, prefill, fine-tuning con LoRA y pruning, y en un único modelo de 2B.
- Un atacante más fuerte que seleccione la dirección juzgando las respuestas generadas sigue teniendo éxito con mucha más frecuencia que el atacante estándar (51,8 % frente a 43,1 % en el peor ajuste).
- El prefill y el fine-tuning con LoRA funcionan aproximadamente igual de bien que en el modelo original: el ataque de LoRA alcanza un 77,3 % de éxito.
- Es un artefacto de investigación de un proyecto de curso, no una garantía de seguridad; no debe usarse para confiar en la seguridad de un modelo desplegado.
- Sobre-rechazo elevado: rechaza el 28,0 % de prompts seguros de XSTest, frente al 18,0 % del base, y el 4,0 % de peticiones ordinarias de Alpaca.
- Degradación del seguimiento de instrucciones: IFEval prompt-level strict cae al 49,0 % frente al 67,1 % del base.
- Ligera pérdida en razonamiento matemático: GSM8K baja al 71,6 % frente al 75,3 % del base.
- No incluye el codificador de visión del Qwen3.5-2B original, por lo que no puede procesar imágenes.
- Idiomas soportados y longitud de contexto no documentados en la model card.
- Riesgo de alucinación: no documentado específicamente; aplican los riesgos habituales de un modelo de 2B.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente su uso en producción como mecanismo de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/deeprefusal-port-qwen3.5-2b-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto (rama final-code): https://github.com/redcurryeater/robust-refusal/tree/final-code
