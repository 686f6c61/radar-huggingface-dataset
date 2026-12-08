# richmondsin/grpo-posterior-no-belief-score-qwen3-vl-4b-thinking

## Resumen

grpo-posterior-no-belief-score-qwen3-vl-4b-thinking es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-4B-Thinking, desarrollado por Richmond Sin Jing Xuan (usuario richmondsin) en el marco de una investigacion sobre aprendizaje por refuerzo con creencias verificables (RLVB). El modelo se obtiene fusionando un adaptador LoRA sobre la base Qwen3-VL-4B-Thinking, un transformer multimodal de aproximadamente 4.400 millones de parametros que procesa imagen y texto para generar respuestas razonadas.

La relevancia del modelo es experimental: forma parte del articulo arXiv:2611.32884, que estudia por que los agentes "perezosos" responden en contra de sus propias creencias y como el entrenamiento con GRPO (Group Relative Policy Optimization) y recompensas verificables puede corregir ese comportamiento. Esta variante concreta es una ablacion sin puntuacion de creencia (belief score none), es decir, se elimina la recompensa asociada a la linea de creencia durante el entrenamiento.

Se trata de un modelo de investigacion, no de un producto listo para produccion: el repositorio tiene 52 descargas y 2 likes, la licencia no esta declarada y no se publican idiomas soportados. Su interes principal es reproducir o analizar los resultados del paper sobre un modelo base ya capaz de razonamiento multimodal con modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje con modo thinking |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 8,9 GB |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |
| Tipo de ajuste | LoRA fusionado (r 16, alpha 32, escala 2.0) |
| Modulos fusionados | 252 |
| Precision de fusion | calculo en fp32, almacenamiento en bf16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL en su variante de 4.000 millones de parametros con modo thinking, un transformer multimodal disenado para tareas image-text-to-text. Sobre esa base se aplico un adaptador LoRA de rango 16 y alpha 32, con la regla de fusion W <- W + (lora_alpha / r) * B @ A (escala 2.0) aplicada a 252 modulos y calculada en fp32 antes de almacenar el resultado en bf16. Segun el informe de fusion del autor, el resto de tensores (461) permanecen identicos byte a byte al modelo base, y los ficheros de configuracion, tokenizer, plantilla de chat y configuracion de generacion son los del modelo original sin modificar.

El entrenamiento se enmarca en el metodo RLVB (Reinforcement Learning with Verifiable Beliefs) descrito en arXiv:2611.32884, que utiliza GRPO con recompensas verificables. Esta variante concreta es una ablacion: linea de creencia activa pero sin puntuacion de creencia (line_score none, sin recompensa de creencia), con fase 25, phase_set 300, set_keep 200 y update 50. No se detallan en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del propio GRPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa pares imagen-texto y produce respuestas con cadena de razonamiento, gracias al modo thinking heredado de Qwen3-VL-4B-Thinking.
- Comprension de imagenes: respuesta a preguntas visuales, descripcion y razonamiento sobre contenido grafico.
- Razonamiento de multiples pasos: el modo thinking permite descomponer problemas antes de emitir la respuesta final (con etiquetas think).
- Conversacion multiturno: pipeline conversational con plantilla de chat del modelo base.
- Capacidades de codigo y matematicas: heredadas del modelo base Qwen3-VL, aunque no se documentan resultados especificos en esta variante.
- Comportamiento orientado a creencias: el ajuste busca que el agente actue conforme a lo que cree, en lugar de contradecir su propia creencia (objetivo del paper RLVB).
- Tool calling y function calling: no documentado en la model card; se desconoce si el ajuste preserva esta capacidad del base.
- Capacidades de agente multi-paso: no documentadas explicitamente para esta variante.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: reproducir la ablacion sin belief score del paper RLVB y comparar el comportamiento del agente frente a la variante con recompensa de creencia, usando el modelo como checkpoint de referencia.
- Analisis de coherencia creencia-accion: evaluar en entornos simulados si el agente responde de forma consistente con la informacion que ha inferido previamente, que es el fenomeno central del articulo.
- Experimentos de vision-lenguaje: utilizar el modelo en tareas de VQA y razonamiento visual donde se quiera estudiar el efecto del ajuste GRPO sobre el modelo base Qwen3-VL-4B-Thinking.
- Docencia y divulgacion: ilustrar como se fusiona un adaptador LoRA (r 16, alpha 32, 252 modulos) y como verificar la integridad de la fusion comparando tensores byte a byte con el modelo base.
- Prototipado de asistentes multimodales: construir demos de chat imagen-texto con cadena de razonamiento, aprovechando la plantilla de chat y el pipeline conversational del base.
- Evaluacion comparativa de tecnicas de RL: servir como uno de los brazos de comparacion en estudios que midan el impacto de distintas senales de recompensa (creencia frente a solo verificacion) en modelos de 4.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 9-10 GB en bf16 (pesos de 8,9 GB mas overhead de activaciones y cache KV); en cuantizacion de 8 bits aproximadamente 5-6 GB y en 4 bits alrededor de 3-4 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en bf16 con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- GPU de consumo: cabe en GPUs consumer de 16 GB o mas en bf16; en 8 GB solo con cuantizacion agresiva no oficial.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servidores compatibles con Qwen3-VL; llama.cpp u Ollama solo si se generan GGUF a partir de los safetensors, ya que el repo no incluye pesos GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de la cadena de razonamiento, que en modo thinking incrementa el numero de tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-posterior-no-belief-score-qwen3-vl-4b-thinking | 4.437.815.808 | no disponible | imagen-texto | no disponible | Hugging Face, 52 descargas |
| Qwen/Qwen3-VL-4B-Thinking (base) | ~4.000 millones | no disponible en esta ficha | imagen-texto | licencia Qwen (segun repositorio oficial) | Hugging Face, ampliamente distribuido |
| Qwen3-VL-4B-Instruct | ~4.000 millones | no disponible en esta ficha | imagen-texto | licencia Qwen | Hugging Face |
| Otros ajustes LoRA de Qwen3-VL-4B | ~4.000 millones | no disponible | imagen-texto | variable segun autor | Hugging Face |

La comparacion directa de rendimiento no es posible porque esta variante no publica benchmarks propios; su unica diferencia verificable frente al base es la fusion de 252 modulos LoRA, con el resto de tensores identicos byte a byte.

## Limitaciones y advertencias

- Modelo de investigacion: es una ablacion de un paper, no un modelo validado para produccion; no hay evaluacion publicada de calidad, seguridad ni robustez.
- Licencia no declarada: al no indicarse licencia en el repositorio, no se puede asumir permiso para uso comercial; ademas, hereda las condiciones del modelo base Qwen3-VL-4B-Thinking, que deben consultarse por separado.
- Idiomas no documentados: se desconoce que cobertura multilingue conserva el ajuste, aunque el base Qwen3-VL es multilingue.
- Riesgo de alucinacion: como todo modelo generativo multimodal, puede producir descripciones o razonamientos incorrectos sobre imagenes; el modo thinking no elimina este riesgo.
- Deriva por fusion en bf16: el autor advierte que las salidas pueden diferir ligeramente respecto a ejecutar base + adaptador en tiempo de ejecucion, por el redondeo a bf16.
- Sesgos: no se documenta ninguna evaluacion de sesgos; se heredan los del corpus de entrenamiento del modelo base.
- Contexto y tool calling sin confirmar: la model card no detalla la longitud de contexto efectiva ni si el ajuste preserva las capacidades de function calling del base.
- Madurez: 52 descargas y 2 likes en el momento de la consulta; sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-no-belief-score-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
