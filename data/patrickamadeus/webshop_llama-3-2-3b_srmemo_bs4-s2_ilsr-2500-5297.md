# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.2500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.2500.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un experimento de entrenamiento orientado a la tarea WebShop (un entorno de compra simulada en el que un agente debe navegar por un sitio web y completar pedidos), combinado con una técnica denotada como SRmemo y una variante de aprendizaje por refuerzo o imitación etiquetada como ILSR. El checkpoint corresponde al paso 2.500 de un programa de 5.297 pasos.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer denso de aproximadamente 3.600 millones de parámetros, con licencia llama3.2 y pesos en formato safetensors. No se ha publicado información sobre el pipeline, los idiomas soportados ni los datos de entrenamiento más allá de las referencias al repositorio de GitHub del autor.

Se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva más allá de los metadatos YAML y una nota sobre el estado del entrenamiento. Su relevancia es, por tanto, experimental: sirve para reproducir o inspeccionar un punto intermedio de un estudio sobre agentes en entornos web, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se han subido variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 2.500 de 5.297 |
| Run / rama | NR_RUN=srrwsmemo_s2, arm SRmemo, branch repro/srreal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como se distribuye en el modelo base de Meta. El checkpoint no introduce cambios estructurales conocidos; el ajuste se aplica sobre los pesos preentrenados.

El entrenamiento se describe en la model card como un fine-tuning sobre la tarea WebShop, con una configuración identificada como SRmemo y una variante ILSR, ejecutada en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El checkpoint publicado corresponde al paso 2.500 de un total de 5.297, con batch size 4 y semilla 2 según la nomenclatura del nombre del repositorio. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por imitación más allá de la etiqueta ILSR. El estado del optimizador no se ha subido; solo los pesos. La carpeta resume/ contiene la configuración exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos web simulados (WebShop), presumiblemente con selección de acciones y navegación multi-paso.
- Soporte de instrucciones y formato de chat propio de la familia Llama 3.2 Instruct.
- Capacidad multilingüe: no documentada específicamente para este checkpoint; se desconoce si el ajuste degradó o preservó los idiomas del modelo base.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta una longitud de contexto efectiva tras el ajuste; se desconoce si se mantiene la ventana de 128.000 tokens del modelo base.

## Casos de uso

- Investigación en agentes web: el checkpoint permite reproducir el paso 2.500 de un experimento de entrenamiento sobre WebShop y comparar su comportamiento con el modelo base y con checkpoints posteriores del mismo run.
- Estudio de técnicas de memoria y refuerzo: la etiqueta SRmemo sugiere un mecanismo de memoria o resumen que puede analizarse comparando las respuestas del modelo ajustado frente al Instruct original en tareas de navegación.
- Evaluación de la degradación por fine-tuning: sirve para medir cuánto se pierde en capacidades generales (conversación, matemáticas, código) al especializar un modelo de 3B en una tarea concreta.
- Reproducibilidad de experimentos: al incluir la configuración, hashes y commit en resume/, es útil para replicar el pipeline de entrenamiento en la rama repro/srreal.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio, puede emplearse como inicialización para continuar el entrenamiento o para experimentar con variantes de la tarea WebShop.
- Docencia y divulgación: permite ilustrar cómo se publican checkpoints intermedios y cómo se documenta un run de fine-tuning en Hugging Face.
- No se recomienda su uso en producción, atención al cliente ni generación de código, dada la ausencia de evaluación publicada y su naturaleza experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB, aunque no se han publicado variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa; RTX 4090, RTX 4080 o RTX 3090 para uso en fp16 con margen.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16, y en tarjetas con 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque para llama.cpp/Ollama sería necesario convertir los safetensors a GGUF, ya que el repositorio no incluye ese formato.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.2500.5297 | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint experimental de WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, instrucciones generales |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | llama3.2 | Hugging Face | Alternativa más ligera de la misma familia |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con el modelo base es la más directa: este checkpoint añade un ajuste específico para WebShop pero no documenta mejoras medibles ni preservación de capacidades generales. Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0) y la ausencia de benchmarks publicados en este caso.

## Limitaciones y advertencias

- Modelo experimental sin evaluación publicada: no hay benchmarks, métricas de tarea ni comparaciones con el modelo base.
- Checkpoint intermedio (paso 2.500 de 5.297): no representa el resultado final del entrenamiento y puede mostrar un comportamiento inestable.
- Riesgo de olvido catastrófico: el ajuste sobre WebShop puede haber degradado capacidades generales del Instruct original (conversación, código, matemáticas).
- Riesgo de alucinación: inherente a los modelos de 3B y potencialmente agravado por la especialización en una tarea concreta.
- Idiomas soportados no documentados: se desconoce si el ajuste redujo el multilingüismo del modelo base.
- Contexto efectivo no documentado: no se confirma que se mantenga la ventana de 128.000 tokens del modelo base tras el fine-tuning.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- Sin variantes cuantizadas ni formato GGUF: requiere conversión manual para su uso en llama.cpp u Ollama.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.
- No apto para producción sin una evaluación propia y sin verificar la reproducibilidad del run.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.2500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Entorno WebShop: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
