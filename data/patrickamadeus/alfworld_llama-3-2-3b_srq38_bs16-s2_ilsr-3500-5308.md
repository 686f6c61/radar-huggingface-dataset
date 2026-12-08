# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3500.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3500.5308 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 3.500 de un calendario de entrenamiento de 5.308 pasos, dentro de una ejecución identificada como srralfq38_s2, brazo SRreal, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo hace referencia a ALFWorld, un entorno de referencia para tareas de agente basadas en texto, lo que sugiere que el ajuste está orientado a razonamiento multi-paso y toma de decisiones secuencial.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros en formato safetensors, con un repositorio de 7,2 GB. No se trata de un modelo nuevo entrenado desde cero, sino de una especialización sobre una base ya instruida, presumiblemente mediante aprendizaje por refuerzo o ajuste supervisado sobre trayectorias de ALFWorld, aunque la model card no detalla el algoritmo ni el dataset.

Su relevancia es acotada: es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, publicado sin pipeline declarado ni documentación de evaluación. Resulta útil como referencia para quienes reproduzcan el experimento imagined-experience, pero no está pensado como modelo de producción. La información disponible sobre su entrenamiento, datos y rendimiento es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Llama-3.2-3B-Instruct soporta 131.072 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3, sobre el que se ha aplicado un ajuste fino. El checkpoint publicado corresponde al paso 3.500 de un total de 5.308, por lo que no es el modelo final de la ejecución sino un estado intermedio. El nombre incluye los identificadores SRq38 y bs16-s2, que apuntan a un brazo de entrenamiento (SRreal) con batch size 16 y semilla o etapa 2, dentro del proyecto imagined-experience.

La model card indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento. El directorio resume/ del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otra técnica de alineación; el contexto de ALFWorld sugiere aprendizaje a partir de trayectorias de agente, pero es una inferencia y no un dato confirmado.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados de la base instruct.
- Razonamiento secuencial orientado a entornos de agente tipo ALFWorld (manipulación de objetos, navegación entre habitaciones, cumplimiento de instrucciones compuestas), según el propósito declarado por el nombre del modelo.
- Soporte de instrucciones en formato chat, al derivar de un modelo instruct.
- Capacidades multilingües: no documentadas en esta ficha; las de la base Llama-3.2 incluyen varios idiomas, pero no se confirma su preservación tras el ajuste.
- Tool calling y function calling: no documentado para este checkpoint.
- Modo thinking explícito, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de texto: el modelo puede emplearse como política entrenada para resolver episodios de ALFWorld, evaluando su tasa de éxito frente a la base sin ajustar.
- Reproducción de experimentos: al incluir configuración, hashes de dataset y commit en resume/, sirve para replicar la ejecución srralfq38_s2 y comparar checkpoints intermedios.
- Estudio de dinámica de entrenamiento: al ser un checkpoint en el paso 3.500 de 5.308, permite analizar cómo evoluciona la política antes de completar el calendario.
- Generación de trayectorias sintéticas: puede producir secuencias de acciones sobre entornos simulados para ampliar datasets de entrenamiento de otros agentes.
- Evaluación comparativa de ajustes finos: útil como punto de control para medir el efecto del ajuste sobre la base Llama-3.2-3B-Instruct en tareas de planificación.
- Docencia y experimentación académica: su tamaño de 3,6 mil millones de parámetros permite ejecutarlo en una sola GPU consumer para prácticas de ajuste fino y evaluación de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contextos moderados.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para uso individual en fp16.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en fp16 y en tarjetas de 8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque requerirían convertir los pesos safetensors a los formatos correspondientes, ya que el repositorio solo incluye safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3500.5308 | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 tokens | llama3.2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 131.072 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |

La comparación se limita a parámetros, contexto y licencia: no hay datos de rendimiento publicados para el modelo ajustado, por lo que no es posible contrastar calidad en tareas de agente frente a estas alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.308, por lo que no representa el estado final del entrenamiento y su rendimiento puede ser inferior al del modelo completado.
- Ausencia total de evaluación: no hay benchmarks, métricas de éxito en ALFWorld ni comparaciones con la base, lo que impide validar su utilidad real.
- Documentación mínima: la model card no describe el dataset, el algoritmo de ajuste ni la composición de las trayectorias, lo que dificulta evaluar sesgos y generalización.
- Riesgo de alucinación: al derivar de un modelo generativo de 3B, puede producir acciones o afirmaciones plausibles pero incorrectas, especialmente fuera del dominio de ALFWorld.
- Idiomas no documentados: no se confirma qué idiomas conserva tras el ajuste; el uso en castellano no está garantizado.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue.
- Sin pipeline declarado ni versiones cuantizadas: su integración en producción requeriría trabajo adicional de conversión y validación.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni de informes de terceros sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
