# Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-7B-GSM8K

## Resumen

DTLR-DeepSeek-R1-Distill-Qwen-7B-GSM8K es un ajuste fino del modelo destilado DeepSeek-R1-Distill-Qwen-7B (7.615.616.512 parametros) desarrollado por el usuario Seaofstarstc. El modelo aplica la tecnica DTLR (Differentiable Soft-Token Latent Reasoning), que entrena al modelo para razonar mediante trayectorias de tokens suaves diferenciables en lugar de tokens discretos, optimizando la entropia cruzada de la respuesta final a traves de esas trayectorias. El ajuste se realizo sobre el conjunto de datos GSM8K con aumento de razonamiento inverso y las actualizaciones LoRA se fusionaron en el backbone.

La relevancia de este checkpoint radica en que explora una linea de investigacion emergente: el razonamiento latente con tokens suaves, que busca reducir la longitud de las cadenas de razonamiento manteniendo la precision en tareas matematicas. Sin embargo, el modelo requiere un motor de inferencia modificado (SGLang con soporte de Soft Thinking) para aprovechar su modo de decodificacion con tokens suaves; con Transformers estandar solo realiza generacion discreta. Es un modelo de nicho orientado a investigacion, con 74 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors; compatible con cuantizacion estandar de Transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (con avisos upstream de DeepSeek MIT y Qwen2.5 Apache 2.0) |
| Formato de pesos | safetensors (formato Transformers estandar, tokenizer incluido) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only denso de 7.615.616.512 parametros derivado de Qwen2.5 y destilado por DeepSeek. Sobre esa base se aplico un ajuste fino con LoRA cuyas actualizaciones se fusionaron posteriormente en el backbone, dando lugar a un checkpoint completo en formato Transformers.

El entrenamiento utiliza GSM8K con aumento de razonamiento inverso y una funcion objetivo de entropia cruzada sobre la respuesta final propagada a traves de trayectorias de tokens suaves diferenciables (DTLR). La innovacion tecnica principal es el uso de tokens suaves (soft tokens) en lugar de tokens discretos durante el razonamiento, lo que permite gradientes diferenciables a lo largo de la trayectoria de razonamiento. Para la inferencia en modo soft-token se emplea un motor SGLang modificado del proyecto Soft Thinking, con decodificacion Gumbel soft-token configurada con temperatura de distribucion 0.6, temperatura Gumbel 0.5 y top-k 50. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con soporte conversacional.
- Razonamiento matematico orientado a problemas de aritmetica de primaria (GSM8K), con modo de razonamiento latente mediante tokens suaves.
- Razonamiento multi-paso mediante trayectorias de tokens suaves diferenciables (requiere el motor SGLang modificado).
- Generacion discreta estandar mediante `generate()` de Transformers.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de vision, audio u otras modalidades.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Investigacion en razonamiento latente: el modelo sirve como checkpoint de referencia para reproducir y evaluar la tecnica DTLR sobre GSM8K, comparando la precision del razonamiento con tokens suaves frente a tokens discretos mediante el script `eval_softthinking.sh`.
- Evaluacion de tecnicas de decodificacion Gumbel soft-token: permite experimentar con temperatura de distribucion, temperatura Gumbel y top-k en el motor Soft Thinking para medir su efecto en la precision aritmetica.
- Linea base en estudios de destilacion de razonamiento: al derivar de DeepSeek-R1-Distill-Qwen-7B, sirve para comparar el efecto del ajuste DTLR frente al modelo base en tareas de matematicas de primaria.
- Prototipado de pipelines de evaluacion con SGLang: el launcher incluido en el repositorio DTLR facilita integrar el modelo en flujos de evaluacion automatizada sobre GSM8K con salidas en `outputs/eval`.
- Experimentos academicos reproducibles: la ficha y el repositorio proporcionan configuracion exacta de inferencia y citation BibTeX, adecuado para trabajos que necesiten reproducir resultados de AAAI.
- Generacion de texto en ingles de proposito general: con Transformers estandar puede usarse como modelo conversacional de 7.6B parametros, aunque su ajuste especifico esta orientado a matematicas y su rendimiento fuera de GSM8K no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,2 GB en bfloat16 (tamano del repo); en cuantizacion de 8 bits rondaria 8 GB y en 4 bits unos 4-5 GB, aunque no se proporcionan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o GPU con al menos 16 GB de VRAM para bfloat16; RTX 4090 (24 GB) es adecuada para inferencia en bfloat16.
- Cabe en GPU consumer con 16 GB o mas en bfloat16; en cuantizacion 4/8 bits podria caber en GPU de 8-12 GB, sin datos oficiales.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y SGLang modificado del proyecto Soft Thinking para el modo soft-token.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DTLR-DeepSeek-R1-Distill-Qwen-7B-GSM8K | 7,6B | No disponible | Razonamiento latente con tokens suaves (GSM8K) | MIT | Hugging Face (74 descargas) |
| DeepSeek-R1-Distill-Qwen-7B (base) | 7,6B | No disponible en esta ficha | Destilado de razonamiento de DeepSeek-R1 | MIT | Hugging Face |
| Qwen2.5-7B | 7,6B | No disponible en esta ficha | Modelo generalista de Qwen | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modo de razonamiento con tokens suaves requiere un motor SGLang modificado (Soft Thinking); con Transformers estandar solo se obtiene generacion discreta y no se aprovecha el ajuste DTLR.
- El ajuste esta especializado en GSM8K con aumento de razonamiento inverso; el rendimiento fuera de tareas matematicas de primaria no esta documentado.
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- No se documentan datos sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad.
- La longitud de contexto no esta especificada en la informacion disponible.
- Aunque la licencia es MIT, el checkpoint deriva de DeepSeek (MIT) y Qwen2.5 (Apache 2.0), por lo que deben respetarse los avisos upstream incluidos en NOTICE y LICENSE-DeepSeek/LICENSE-Qwen.
- El modelo tiene muy poca traccion (74 descargas, 0 likes) y una unica version; no hay evidencia de mantenimiento continuado.
- La citation hace referencia a una publicacion de AAAI 2027, lo que indica que el trabajo aun no ha sido publicado en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-7B-GSM8K
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio DTLR: https://github.com/yuyao-cs/DTLR
- Instrucciones de inferencia DTLR: https://github.com/yuyao-cs/DTLR/blob/main/docs/inference.md#install-the-inference-environment
- Motor Soft Thinking: https://github.com/UCSB-AI/Soft-Thinking
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
