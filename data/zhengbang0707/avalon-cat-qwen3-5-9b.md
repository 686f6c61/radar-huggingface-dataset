# zhengbang0707/AVALON-CAT-Qwen3.5-9B

## Resumen

AVALON-CAT-Qwen3.5-9B es un checkpoint de ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario zhengbang0707 en Hugging Face. El modelo se presenta como un artefacto de investigacion orientado a la alineacion de seguridad multimodal, entrenado con el esquema de VLGuard (conjunto de datos de ajuste de seguridad para modelos vision-lenguaje) y evaluado en VLGuard y HarmBench multimodal. Su pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada y genera texto.

El checkpoint corresponde al paso de optimizador 450 de un entrenamiento con DeepSpeed, cuyo directorio de reanudacion se incluye en `training_state/resume/`. Los pesos en formato Transformers se encuentran en la raiz del repositorio. El modelo base, Qwen3.5-9B, aporta la arquitectura y las capacidades generales; este ajuste anade comportamiento de rechazo y alineacion ante peticiones potencialmente daninas en contextos multimodales.

Su relevancia actual es acotada: se trata de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados en la informacion disponible. Resulta util como referencia metodologica para estudiar como el ajuste de seguridad sobre modelos vision-lenguaje afecta al comportamiento del modelo, pero no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) heredada de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text con aproximadamente 9,4 mil millones de parametros. No se dispone de informacion detallada sobre el numero de capas, dimensiones, mecanismo de atencion ni del componente de vision en la informacion proporcionada.

El ajuste se realizo con el esquema de entrenamiento de VLGuard, un procedimiento de alineacion de seguridad para modelos vision-lenguaje. El checkpoint corresponde al paso de optimizador 450 y se distribuye junto con el directorio de reanudacion de DeepSpeed en `training_state/resume/`. No se especifican el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el artefacto fue evaluado en VLGuard y HarmBench multimodal, pero no se publican las metricas obtenidas.

## Capacidades

- Generacion de texto condicionada por imagenes (pipeline image-text-to-text).
- Razonamiento multimodal y respuesta conversacional, segun los tags `conversational` e `image-text-to-text`.
- Comportamiento de alineacion de seguridad: rechazo o redireccion de peticiones potencialmente daninas, entrenado con VLGuard.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas no esta informado.

## Casos de uso

- Investigacion en alineacion de seguridad multimodal: el checkpoint permite reproducir y analizar el efecto del ajuste VLGuard en un modelo de 9,4 mil millones de parametros, comparando respuestas antes y despues del ajuste en peticiones con imagenes.
- Evaluacion comparativa de guardrails: sirve como linea base para medir tasas de rechazo y falsos positivos en VLGuard y HarmBench multimodal frente a otros checkpoints de seguridad.
- Estudio de transferencia de seguridad texto a vision: al partir de un modelo base multimodal, permite analizar si la alineacion aprendida en texto se generaliza a entradas con imagen.
- Analisis de artefactos de entrenamiento: el directorio `training_state/resume/` facilita inspeccionar el estado de optimizador y continuar el entrenamiento en entornos de investigacion con DeepSpeed.
- Prototipado de asistentes visuales con filtro de seguridad: en un entorno controlado, puede emplearse para validar flujos de moderacion de contenido generado a partir de imagenes.
- Docencia y formacion: util como ejemplo practico de un checkpoint de ajuste de seguridad publicado en Hugging Face con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion en VLGuard y HarmBench multimodal, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 9,4 mil millones de parametros en precision completa (fp16/bf16), se requieren aproximadamente 19 GB solo para pesos, mas memoria para el codificador visual, el KV cache y activaciones; en cuantizacion de 4 bits el requisito de pesos baja a unos 5-6 GB, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPU de datacenter como A100 40/80 GB o H100, y potencialmente en GPU de consumo de gama alta (RTX 4090 de 24 GB) en precision reducida o cuantizada.
- Cabe en consumer GPU: probable en RTX 4090 (24 GB) con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: Transformers (formato publicado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AVALON-CAT-Qwen3.5-9B | 9,4 B | No disponible | Ajuste de seguridad multimodal (VLGuard) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9,4 B | No disponible | Modelo multimodal general | No disponible en la informacion | Hugging Face (modelo base referenciado) |
| Otros checkpoints VLGuard | No disponible | No disponible | Ajuste de seguridad multimodal | No disponible | No disponible |

La unica comparacion directa posible es con el modelo base Qwen/Qwen3.5-9B, del que este checkpoint deriva. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo describe como "research artifact", sin garantias de robustez en produccion.
- Sin metricas publicadas: no hay resultados numericos de VLGuard ni de HarmBench multimodal, por lo que su eficacia real en seguridad no esta cuantificada.
- Dependencia del contexto: la model card advierte de que los resultados de seguridad dependen de la peticion, la imagen y el contexto de decodificacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de lenguaje multimodal, el riesgo persiste.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no informados, lo que impide garantizar un comportamiento adecuado fuera del idioma de entrenamiento.
- Longitud de contexto: no disponible, lo que limita la planificacion de casos de uso con entradas largas.
- Repositorio de gran tamano (146 GB) por incluir el estado de reanudacion de DeepSpeed, lo que complica la descarga y el despliegue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que deben verificarse antes de un uso comercial.
- Sin senales de adopcion (0 descargas, 0 likes): no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zhengbang0707/AVALON-CAT-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision concreta del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
