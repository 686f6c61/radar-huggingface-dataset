# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigación centrado en el entorno WebShop (un benchmark de compras online con agentes de lenguaje), entrenado con una metodología que el autor denomina "imagined-experience" y que se enmarca en la rama de trabajo "repro/srreal" de su repositorio en GitHub.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso) y sus 3.212.749.824 parámetros, por lo que no introduce cambios estructurales respecto al modelo base. Lo relevante de esta publicación no es el rendimiento general, sino que documenta un punto intermedio del entrenamiento: los pesos corresponden al paso 2.000 de un calendario de 5.297 pasos, con el estado del optimizador retenido en la máquina de entrenamiento y no incluido en el repositorio.

Por su naturaleza, es un artefacto de investigación reproducible más que un modelo listo para producción. El repositorio incluye la carpeta `resume/` con la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento. No cuenta con descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 131.072 tokens, pero este checkpoint no lo especifica) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.212.749.824 parámetros con atención por grupos (GQA) y las innovaciones propias de la familia Llama 3.2. No se han modificado la arquitectura ni la tokenización; el ajuste fino se aplica sobre los pesos del modelo base.

El entrenamiento se realizó sobre el entorno WebShop con la configuración identificada como run NR_RUN=srrwsmemo, arm SRmemo, branch repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El checkpoint publicado corresponde al paso 2.000 de un total de 5.297 pasos, con batch size 4 (bs4) según la nomenclatura del nombre del modelo. El estado del optimizador no se incluye en el repositorio; solo se publican los pesos y, en la carpeta `resume/`, la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones conversacionales, al estar ajustado sobre una variante Instruct.
- Capacidad potencial para tareas de agente en entornos de compra online (WebShop), que es el dominio del ajuste fino.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint concreto.
- Razonamiento multi-paso y comportamiento de agente: no verificado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de lenguaje para entornos de compra online: el checkpoint permite reproducir y analizar el comportamiento del modelo en WebShop en el paso 2.000 del entrenamiento, útil para estudiar la dinámica de aprendizaje.
- Reproducibilidad de experimentos: la carpeta `resume/` con configuración, hashes de dataset y commit de git permite replicar el entrenamiento y comparar resultados con otros checkpoints de la misma ejecución.
- Análisis de puntos intermedios de entrenamiento: al ser un checkpoint a mitad de calendario, sirve para estudiar cómo evoluciona el rendimiento de un modelo Instruct al ajustarse en una tarea concreta.
- Base para ajustes finos posteriores: al conservar la arquitectura Llama 3.2 3B, puede servir como punto de partida para experimentos que requieran un modelo pequeño ya expuesto a datos de WebShop.
- Evaluación de metodologías de "imagined experience": el modelo permite comparar la rama SRmemo con otras variantes del repositorio del autor.
- Docencia y divulgación: útil para ilustrar cómo se publican checkpoints intermedios y qué información debe acompañarlos para garantizar reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 8-10 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16; RTX 4090, RTX 4080 o RTX 3090 para inferencia en consumer.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2000.5297 | 3.212.749.824 | No disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 131.072 tokens | llama3.2 | Hugging Face (ampliamente disponible) |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | ~3.820 millones | 128.000 tokens | MIT | Hugging Face |

La comparación con el modelo base es la más directa: este checkpoint es una variante ajustada del mismo, por lo que comparte arquitectura, tokenizador y licencia, pero difiere en el dominio de especialización y en el estado de entrenamiento (paso 2.000 de 5.297). Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la orientación experimental del checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 2.000 de 5.297, por lo que no representa el estado final del entrenamiento ni el mejor rendimiento esperado.
- Sin estado del optimizador: el repositorio no incluye el optimizer state, lo que impide reanudar el entrenamiento exactamente desde este punto sin acceso a la máquina original.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros y no mitigado específicamente en este checkpoint.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no especificadas para este checkpoint; conviene asumir las del modelo base.
- Sin métricas publicadas: no hay benchmarks ni evaluaciones que permitan valorar su calidad frente a alternativas.
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la confianza en su robustez.
- Uso en producción desaconsejado sin evaluación previa: al ser un artefacto de investigación, no debería desplegarse en entornos productivos sin una validación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2000.5297
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
