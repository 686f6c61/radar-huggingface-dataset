# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.5308

## Resumen

`alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.5308` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. Se trata de un artefacto de investigación: concretamente, los pesos correspondientes al paso 500 de un programa de entrenamiento de 5.308 pasos, obtenidos dentro de un brazo experimental denominado "MemoSim" del repositorio `github.com/patrickamadeus/imagined-experience`, en la rama `repro/srreal`. El nombre del modelo sugiere un entrenamiento orientado a tareas de agente en el entorno ALFWorld (simulador textual de tareas domésticas), combinado con alguna variante de "memoria" y "simulación" (MemoSim).

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso, 3.606.752.256 parámetros reales según los safetensors), por lo que su comportamiento base es el de un modelo de 3B con ventana de contexto de 128.000 tokens y capacidades de instrucción. No obstante, al ser un checkpoint intermedio de un entrenamiento experimental, no debe considerarse un modelo listo para producción: no hay model card descriptiva, no se publican métricas, no se documentan los datos de entrenamiento y el repositorio tiene cero descargas y cero likes en el momento de redactar esta ficha.

Su relevancia es, por tanto, la de un objeto de estudio para reproducibilidad de experimentos de ajuste fino sobre agentes: permite inspeccionar cómo evoluciona un modelo de 3B a lo largo de un entrenamiento de 5.308 pasos en un brazo concreto (MemoSim, batch size 16, semilla 1). Para cualquier uso distinto de la investigación, es preferible acudir al modelo base original o a un fine-tune con documentación completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tune no lo documenta) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 500 de 5.308 |
| Run / brazo experimental | NR_RUN=srralfmemos1, arm MemoSim, branch repro/srreal |
| Contenido adicional | carpeta `resume/` con config de entrenamiento, hashes del dataset y commit git |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con 3.606.752.256 parámetros. El checkpoint no modifica la arquitectura; solo actualiza los pesos mediante ajuste fino supervisado (o el esquema de entrenamiento que implemente el repositorio `imagined-experience`). El nombre del run (`ILSR.500.5308`) indica que se trata del paso 500 de una programación total de 5.308 pasos, con batch size 16 y semilla 1.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o preferencias. El autor indica que los pesos se publican solos: el estado del optimizador permanece en la máquina de entrenamiento, y la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit git, lo que permite reproducir el experimento pero no auditar los datos desde el propio repositorio de Hugging Face. El nombre "MemoSim" y la referencia a ALFWorld apuntan a un entrenamiento orientado a agentes con memoria y simulación de trayectorias, pero es una inferencia a partir de la nomenclatura, no un dato documentado.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento de varios pasos y resolución de tareas en formato de diálogo, presumiblemente reforzado por el entrenamiento en ALFWorld (no verificado).
- Soporte de tool calling y function calling heredado del modelo base (Llama 3.2 Instruct incluye plantillas para ello), aunque el fine-tune no lo documenta explícitamente.
- Capacidades de agente: el nombre del run sugiere entrenamiento sobre tareas de manipulación de objetos y navegación en entornos textuales tipo ALFWorld.
- Multilingüismo: no documentado; se hereda el soporte del modelo base (8 idiomas oficiales en Llama 3.2), sin garantías tras el fine-tune.
- No se documentan modos de razonamiento extendido (thinking), visión, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en reproducibilidad de fine-tuning: cargar el checkpoint en el paso 500 y comparar su comportamiento con el paso 0 y con el modelo base para estudiar la dinámica de aprendizaje del brazo MemoSim.
- Estudio de agentes en ALFWorld: evaluar la tasa de éxito en tareas domésticas simuladas y contrastarla con la del modelo base sin ajustar.
- Análisis de olvido catastrófico: medir la degradación en benchmarks generales (MMLU, GSM8K) respecto al Llama 3.2 3B Instruct original tras 500 pasos de ajuste.
- Ablación de hiperparámetros: usar la carpeta `resume/` para reanudar el entrenamiento con variaciones de batch size, semilla o brazo experimental y comparar curvas.
- Docencia y formación: ejemplo práctico de cómo se publica un checkpoint intermedio con metadatos de reproducibilidad (config, hashes, commit) en Hugging Face.
- Depuración de pipelines de entrenamiento: verificar que la carga de pesos safetensors y la tokenización del modelo base funcionan correctamente antes de escalar a runs más largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits (si se generan pesos GGUF/AWQ, no publicados), unos 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, siempre en fp16 o cuantizado; en 8 GB solo con cuantización a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), Transformers con `accelerate`.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, en una RTX 4090 se espera un throughput del orden de decenas a centenares de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.5308 | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento en código y matemáticas |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia muy permisiva y buen razonamiento |

## Limitaciones y advertencias

- Checkpoint intermedio (paso 500 de 5.308): el modelo no ha completado su programación de entrenamiento, por lo que su rendimiento puede ser inferior al de un fine-tune terminado.
- Ausencia total de benchmarks: no hay evidencia publicada de mejora sobre el modelo base en ninguna tarea.
- Sin model card descriptiva: no se documentan datos de entrenamiento, composición del dataset ni metodología de alineación, lo que impide evaluar sesgos y riesgos.
- Riesgo de alucinación heredado del modelo base y potencialmente agravado por el ajuste fino en un dominio estrecho (ALFWorld).
- Idiomas soportados no documentados; el fine-tune puede haber degradado el multilingüismo del modelo original.
- Licencia Llama 3.2: restricciones de uso comercial, obligación de incluir el aviso "Built with Llama" y límites de usuarios mensuales para despliegues a gran escala; revisar los términos completos antes de cualquier uso productivo.
- No apto para producción: cero descargas, cero validación comunitaria y estado del optimizador no incluido (solo pesos), lo que limita la reproducibilidad exacta del entrenamiento sin acceso a la máquina original.
- El nombre del repositorio incluye referencias a un run y brazo experimentales que solo tienen sentido dentro del proyecto `imagined-experience`; fuera de ese contexto, su valor es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
