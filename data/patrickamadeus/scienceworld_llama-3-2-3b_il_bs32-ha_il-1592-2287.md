# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1592.2287

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1592.2287 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre indica que se trata de un entrenamiento sobre el entorno ScienceWorld, un benchmark de razonamiento científico interactivo basado en texto, con un esquema de entrenamiento por imitación (IL, *imitation learning*) con tamaño de batch 32 y un brazo experimental denominado "hA". El checkpoint corresponde al paso 1.592 de un total de 2.287 pasos de un schedule de entrenamiento.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.606.752.256 parámetros según los pesos en safetensors), por lo que hereda su ventana de contexto y sus capacidades lingüísticas. La relevancia de esta publicación es acotada: se trata de un artefacto de investigación reproducible, no de un modelo listo para producción. El autor indica que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento, y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

Al no existir descargas ni interacciones registradas, y al no haber una model card descriptiva más allá de la procedencia del checkpoint, esta ficha se apoya en los datos verificables del repositorio y en las características conocidas del modelo base. Cualquier dato no confirmado se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base soporta 128.000 tokens) |
| Tipos de cuantización | No disponible en la información proporcionada (el modelo base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad) |
| Idiomas soportados | No disponibles en la información proporcionada (el modelo base cubre 8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.592 de 2.287 |
| Tarea de entrenamiento | ScienceWorld, imitation learning, batch 32, brazo "hA" |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atención con GQA (*grouped-query attention*). El checkpoint no introduce cambios estructurales; el ajuste fino se aplica sobre los pesos del modelo instruct ya entrenado por Meta. El número de parámetros reportado (3.606.752.256) coincide con el del modelo base, lo que confirma que no se añadieron cabezas ni módulos adicionales.

El entrenamiento se realizó sobre el entorno ScienceWorld con aprendizaje por imitación, según se deduce del identificador del repositorio (`IL`), el tamaño de batch (`bs32`) y el brazo experimental (`hA`). La run se denomina `NR_RUN=srrswAil`, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El checkpoint publicado es intermedio (paso 1.592 de 2.287), por lo que no representa el estado final del schedule. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. El directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, que son los artefactos que permiten reproducir el entrenamiento.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del Llama-3.2-3B-Instruct.
- Razonamiento científico y toma de decisiones secuenciales en entornos textuales tipo ScienceWorld, objetivo del ajuste fino.
- Seguimiento de instrucciones y conversación multi-turno, gracias a la base instruct.
- Soporte de tool calling y function calling, heredado del modelo base (no verificado específicamente tras el ajuste).
- Capacidades multilingües del modelo base (no verificadas tras el ajuste fino).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Investigación en aprendizaje por imitación: el checkpoint sirve como punto de partida o de comparación en experimentos de IL sobre ScienceWorld, ya que reproduce un paso intermedio de un schedule documentado.
- Reproducibilidad de experimentos: el directorio `resume/` con configuración, hashes y commit permite replicar el entrenamiento y validar resultados frente a este checkpoint.
- Evaluación de agentes en entornos textuales: el modelo puede desplegarse como política de un agente que interactúa con ScienceWorld para medir tasas de éxito en tareas científicas.
- Estudio de degradación por ajuste fino: al ser un checkpoint intermedio, permite analizar cómo evoluciona el rendimiento del modelo base a lo largo del entrenamiento.
- Generación de texto asistida en dominios científicos: uso del modelo base subyacente para redacción técnica, con la advertencia de que el ajuste fino puede haber alterado el comportamiento general.
- Prototipado de pipelines de agentes con tool calling: integración en frameworks de agentes para pruebas de concepto, aprovechando el soporte heredado del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 4-5 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): en torno a 2,5-3,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4-8 bits; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1592.2287 | 3,6 B | No disponible (base: 128.000) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face, ampliamente adoptado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face |

La comparación directa con alternativas es limitada porque este checkpoint es un artefacto de investigación específico de ScienceWorld y no un modelo generalista. Frente al Llama-3.2-3B-Instruct original, la diferencia principal es el ajuste por imitación, que puede mejorar el rendimiento en la tarea objetivo a costa de un posible olvido catastrófico en capacidades generales. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la licencia llama3.2 es más restrictiva que Apache 2.0 o MIT, lo que condiciona su uso comercial.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.592 de 2.287, por lo que no es el estado final del entrenamiento y su rendimiento puede ser inferior al del modelo completado.
- Sin datos de evaluación: no se han publicado benchmarks que permitan cuantificar su rendimiento en ScienceWorld ni en tareas generales.
- Posible olvido catastrófico: el ajuste fino sobre una tarea concreta puede degradar las capacidades generales del modelo base.
- Sesgos: no documentados en la información disponible; se heredan los sesgos del Llama-3.2-3B-Instruct.
- Riesgo de alucinación: presente, como en cualquier modelo generativo de este tamaño; no se ha evaluado tras el ajuste.
- Idiomas: no se especifican los idiomas soportados tras el ajuste; el modelo base cubre 8 idiomas oficiales, pero el ajuste podría haber reducido el rendimiento multilingüe.
- Licencia llama3.2: impone restricciones de uso comercial y requiere el cumplimiento de la política de uso aceptable de Meta; no es una licencia de código abierto permisiva.
- Reproducibilidad: solo se publican los pesos; el estado del optimizador no está disponible, lo que limita la reanudación exacta del entrenamiento.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin validación por parte de la comunidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1592.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del autor: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
