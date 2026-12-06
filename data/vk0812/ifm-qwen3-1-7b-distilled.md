# vk0812/ifm-qwen3-1.7b-distilled

## Resumen

IFM Qwen3-1.7B Math-Distilled es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base orientado especificamente a la resolucion de problemas matematicos. Lo desarrolla el usuario vk0812 y emplea destilacion de conocimiento: un modelo profesor de mayor tamano (Qwen3-4B-Instruct-2507) genera trazas de solucion que se filtran por correccion de la respuesta final y se usan para entrenar al modelo estudiante mediante QLoRA supervisado. El resultado es un checkpoint fusionado en FP16 con 1.720.574.976 parametros.

El modelo resuelve el problema de mejorar el razonamiento matematico de un modelo pequeno sin recurrir a un profesor del mismo tamano ni a un entrenamiento masivo. Sobre el conjunto de evaluacion MATH-500 pasa del 47,8% al 55,6% de acierto, una mejora de 7,8 puntos porcentuales con un intervalo de confianza del 95% de +3,0 a +12,4 puntos. Es relevante porque demuestra que la destilacion filtrada con datos escasos (690 ejemplos de entrenamiento) puede producir ganancias medibles en un modelo de 1,7B parametros.

La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer denso de la familia Qwen3. La licencia es Apache 2.0 y los pesos se publican en safetensors. El proyecto incluye el dataset de entrenamiento y el codigo en repositorios publicos, lo que facilita su reproduccion y auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado FP16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer denso de 1,7B parametros. El ajuste se realiza mediante QLoRA supervisado con atencion solo a la completion (completion-only), rango 32 y alpha 64, sobre el modelo base cargado en 4 bits NF4. El profesor es Qwen/Qwen3-4B-Instruct-2507, tambien cargado en 4 bits NF4 para generar las trazas.

Los datos de entrenamiento proceden del split de entrenamiento original de MATH: 690 pares pregunta/solucion. Se generaron trazas con el profesor y se conservaron 705 que superaron las comprobaciones de respuesta final (coincidencia con la referencia en formato boxed), ausencia de truncamiento y un test de repeticion. Se excluyeron 15 trazas por exceder el limite de longitud de entrenamiento. La seleccion de epoch (epoch 1) se hizo con un conjunto de desarrollo de 80 ejemplos. MATH-500 no se uso ni para entrenamiento ni para seleccion de checkpoint. La innovacion principal es el filtrado estricto de trazas por correccion de la respuesta final, aunque el autor advierte que no se verifica cada paso de razonamiento.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos con trazas de solucion paso a paso.
- Razonamiento aritmetico y algebraico orientado a problemas tipo MATH.
- Formato de respuesta con respuesta final en caja (boxed), heredado del profesor.
- Generacion en modo greedy reproducible (el ejemplo de uso emplea `do_sample=False`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingues: no disponibles (la model card no las documenta).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de destilacion de conocimiento: el modelo sirve como caso de estudio reproducible para medir el impacto de un profesor de 4B sobre un estudiante de 1,7B con datos filtrados; el dataset y el codigo estan publicados.
- Generacion de soluciones matematicas en entornos educativos: puede producir trazas paso a paso para problemas de nivel MATH, util en tutoria automatizada o generacion de material de practica, con la salvedad de que no se verifica cada paso.
- Baseline para experimentos de ajuste fino: al ser un fine-tune pequeno y de licencia permisiva, es un punto de partida comodo para comparar tecnicas de QLoRA o de filtrado de datos.
- Prototipado de pipelines de razonamiento matematico: con 1,7B parametros y pesos FP16 de unos 3,5 GB, se puede desplegar en hardware modesto para pruebas de integracion antes de pasar a modelos mayores.
- Investigacion sobre calidad de datos de destilacion: permite reproducir el filtrado por respuesta final y medir su efecto sobre MATH-500 con el mismo prompt, decodificacion y grader.
- Generacion de conjuntos de problemas resueltos: puede emplearse para sintetizar pares problema/solucion que luego se revisen manualmente antes de incorporarlos a un corpus de entrenamiento.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre los 500 problemas de MATH-500, decodificacion greedy, limite de 1024 tokens de generacion y correccion con `math-verify`.

| Modelo | MATH-500 (aciertos) | Precision | IC 95% (Wilson) |
|---|---:|---:|---:|
| Qwen3-1.7B-Base | 239/500 | 47,8% | 43,5–52,2% |
| IFM Qwen3-1.7B Math-Distilled | 278/500 | 55,6% | 51,2–59,9% |

La ganancia pareada es de +7,8 puntos porcentuales, con un intervalo de bootstrap pareado del 95% de +3,0 a +12,4 puntos sobre 10.000 remuestreos. El profesor (Qwen3-4B-Instruct-2507) genero las trazas de entrenamiento pero no fue evaluado en MATH-500; el autor no reclama una puntuacion del profesor.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica conviene disponer de 6-8 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para FP16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), y previsiblemente vLLM, llama.cpp u Ollama si se generan conversiones GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| IFM Qwen3-1.7B Math-Distilled | 1,72B | no disponible | 55,6% | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base | 1,72B | no disponible | 47,8% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | no evaluado | no disponible | Hugging Face |

La comparativa se limita al modelo base y al profesor, los unicos con los que la model card establece relacion directa. No se dispone de datos de otros fine-tunes matematicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un ajuste fino de una sola semilla y con datos escasos (690 ejemplos), evaluado en un unico benchmark; los resultados no deben interpretarse como medida general de competencia matematica.
- El estudiante alcanzo el limite de generacion de 1024 tokens en el 29,2% de los problemas de MATH-500, lo que puede penalizar problemas largos.
- La precision es menor en los niveles de dificultad mas altos de MATH-500.
- El filtrado de trazas solo verifica la respuesta final, no cada paso de razonamiento; pueden existir cadenas de razonamiento incorrectas que conduzcan a la respuesta correcta.
- Riesgo de alucinacion y de razonamiento superficial no cuantificado en la model card.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados; el uso parece orientado al ingles de los problemas de MATH.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso en decisiones de alto impacto.
- No se documentan cuantizaciones oficiales ni soporte de tool calling, agentes o vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vk0812/ifm-qwen3-1.7b-distilled
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/vk0812/ifm-qwen3-4B-instruct-math
- Codigo y memoria del proyecto: https://github.com/vk0812/IFM-Math-Distillation/
