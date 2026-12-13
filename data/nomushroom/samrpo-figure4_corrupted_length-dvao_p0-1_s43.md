# noMushroom/samrpo-figure4_corrupted_length-dvao_p0.1_s43

## Resumen

samrpo-figure4_corrupted_length-dvao_p0.1_s43 es un checkpoint experimental de investigacion publicado por el usuario noMushroom en Hugging Face. Se trata de un ajuste fino por aprendizaje por refuerzo del modelo Qwen2.5-3B-Instruct, entrenado con el metodo denominado DVAO dentro de los experimentos SA-MRPO (multi-reward reinforcement learning). El checkpoint corresponde concretamente a la Figura 4 de dichos experimentos, centrada en el estudio de una recompensa de longitud corrupta.

El modelo parte de la arquitectura transformer densa de Qwen2.5-3B-Instruct, con 3.397.103.616 parametros totales y una ventana de contexto nativa de 32.768 tokens en el modelo base. El entrenamiento se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4.096 tokens por respuesta. Los pesos se distribuyen en float32 y el repositorio ocupa 13,6 GB.

Su relevancia es puramente academica: no es un modelo de proposito general ni un producto listo para produccion, sino un artefacto reproducible para estudiar como afecta la corrupcion de la recompensa de longitud (con probabilidad 0,1) al comportamiento de un modelo de razonamiento matematico entrenado con RL multiobjetivo. No dispone de descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con ajuste por RL |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con limite de respuesta de 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5, no documentados en esta ficha) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE, con 3.397 millones de parametros. Sobre esta base se aplica un ajuste fino por aprendizaje por refuerzo con el metodo DVAO, dentro del marco SA-MRPO, que combina multiples recompensas: una de correccion (correctness) y una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1000, 4000) tokens. En esta variante concreta, la recompensa de longitud se corrompe con probabilidad 0,1, lo que permite estudiar la robustez del entrenamiento frente a senales de recompensa ruidosas.

El entrenamiento se ejecuto durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6, semilla 43 y un limite de generacion de 4.096 tokens. El checkpoint publicado es la politica final en float32. La configuracion exacta esta disponible en el codigo del proyecto como `samrpo/configs/figure4_corrupted_length.yaml`. No se documentan en la informacion disponible detalles sobre tecnicas adicionales como RLHF con preferencias, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y de razonamiento, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matematico y resolucion de problemas paso a paso, reforzado especificamente mediante RL sobre DeepScaleR-Preview.
- Generacion de cadenas de razonamiento extensas (hasta 4.096 tokens por respuesta durante el entrenamiento).
- Capacidad de control de longitud de respuesta, objeto central del experimento (recompensa cuadratica entre 1000 y 4000 tokens).
- Soporte de conversacion multi-turno en formato chat de Qwen2.5.
- Capacidades de tool calling y function calling heredadas del modelo base (no revalidadas tras el ajuste RL).
- Capacidades multilingues heredadas de Qwen2.5 (no documentadas ni evaluadas en este checkpoint).
- No se documenta modo thinking explicito con etiquetas think, vision, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre robustez de RL con recompensas ruidosas: el checkpoint sirve como referencia reproducible para analizar como la corrupcion de la recompensa de longitud (p=0,1) afecta a la politica aprendida, comparandola con las variantes no corruptas del mismo experimento.
- Estudio del control de longitud en modelos de razonamiento: permite medir empiricamente si el modelo respeta el rango de 1000 a 4000 tokens y como distribuye sus respuestas en tareas matematicas.
- Reproduccion de resultados academicos: con el codigo `samrpo.evaluate` se puede replicar la Figura 4 del articulo y verificar las curvas de recompensa y longitud reportadas.
- Analisis de sesgos inducidos por la recompensa: util para examinar si el modelo aprende atajos (por ejemplo, respuestas artificialmente largas o cortas) cuando la senal de longitud es parcialmente incorrecta.
- Baseline para comparativas de metodos de RL multiobjetivo: sirve como punto de comparacion frente a DVAO sin corrupcion, PPO, GRPO u otras variantes SA-MRPO.
- Experimentos de destilacion o inicializacion: al ser un modelo de 3B en float32, puede emplearse como punto de partida para ajustes posteriores en entornos de investigacion con recursos moderados.
- Evaluacion de tecnicas de alineacion en modelos pequenos: permite estudiar como se comporta un modelo de 3B tras RL centrado en matematicas en tareas generales de conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 13,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-20 GB para inferencia comoda.
- VRAM estimada en bfloat16 (si se convierte): alrededor de 6,8 GB de pesos, apto para GPU de 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB de pesos, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o evaluacion a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en float32 o bf16.
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se proporcionan pesos GGUF).
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-dvao_p0.1_s43 | 3,4 B | 32.768 (base) | Ajuste RL experimental | qwen-research | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Instruct generalista | qwen-research | Hugging Face, ampliamente usado |
| Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 (nativo ampliable) | Matematicas | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,8 B | 32.768 (base) | Razonamiento destilado | MIT | Hugging Face |

La comparacion con Qwen2.5-3B-Instruct es la mas directa, ya que este checkpoint deriva de el; las diferencias se limitan al ajuste RL sobre matematicas. Frente a Qwen2.5-Math-7B-Instruct, el modelo aqui descrito es mas pequeno y esta orientado a investigacion, no a uso general. DeepSeek-R1-Distill-Qwen-1.5B ofrece una licencia mas permisiva (MIT) y un enfoque de razonamiento similar, aunque con menos parametros. No se dispone de datos de rendimiento comparativo para este checkpoint.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas generales; su proposito es reproducir un experimento academico concreto.
- Entrenamiento especializado en matematicas: el ajuste RL sobre DeepScaleR-Preview puede degradar capacidades generales de conversacion, creatividad o codigo no matematico.
- Recompensa corrupta por diseno: la senal de longitud se corrompe con probabilidad 0,1, lo que puede inducir comportamientos suboptimos o atajos en la generacion.
- Riesgo de alucinacion: como todo modelo de 3B, puede generar razonamientos plausibles pero incorrectos, especialmente en problemas matematicos complejos.
- Sesgos: no se documentan evaluaciones de sesgo; se heredan los del modelo base Qwen2.5-3B-Instruct.
- Idiomas: no se documenta que idiomas mantiene tras el ajuste RL; el entrenamiento se realizo sobre un dataset predominantemente en ingles.
- Licencia restrictiva: la Qwen Research License limita el uso comercial; es necesario revisar sus terminos antes de cualquier despliegue.
- Sin cuantizaciones oficiales: solo se publican pesos en float32, lo que encarece el despliegue en hardware modesto.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento final del checkpoint.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-dvao_p0.1_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Configuracion del experimento: `samrpo/configs/figure4_corrupted_length.yaml` (referenciada en la model card; no se proporciona URL directa)
- Codigo de evaluacion: `python -m samrpo.evaluate --model noMushroom/samrpo-figure4_corrupted_length-dvao_p0.1_s43` (referenciado en la model card; no se proporciona URL del repositorio)
