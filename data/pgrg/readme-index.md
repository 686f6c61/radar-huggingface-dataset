# PGRG/README-index

## Resumen

PGRG/README-index es un repositorio indice publicado por el usuario PGRG en Hugging Face que agrupa los pesos de inferencia obtenidos en una serie de experimentos de ajuste fino con gradientes de prompt y de respuesta sobre Qwen3-8B. No se trata de un modelo unico, sino de un catalogo de checkpoints (variantes Gp, Gr, GrNew, Joint, Alpha y restricciones Route y Drop) entrenados con datos de matematicas (DeepMath), finanzas (FinQA con MMOPD Finance) y logica (Knights and Knaves). Cada entrada enlaza a una revision verificada del repositorio del checkpoint y, en algunos casos, a un estado de entrenamiento en el espacio G-P-R.

El interes Practico del indice reside en que permite reproducir y comparar metodos de entrenamiento alternativos sobre una misma base de 8.000 millones de parametros. Las variantes cubren tanto el entrenamiento con gradientes de respuesta (Gr) como con gradientes de prompt (Gp), el uso de Split Adam con un peso alfa para el prompt, la combinacion de ambos gradientes en una unica actualizacion (Joint) y restricciones que limitan los gradientes de respuesta a respuestas completadas (Route) o a ambos lados (Drop). Ademas, GrNew excluye las respuestas inacabadas del entrenamiento solo con respuestas.

El indice se creo y actualizo el 25 de diciembre de 2026 y no declara pipeline, licencia ni idiomas asociados en sus metadatos. La ficha describe, por tanto, el indice y las propiedades heredadas de la familia Qwen3-8B, explicitando que cualquier dato no documentado en la informacion disponible figura como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3-8B base); variantes derivadas mediante ajuste fino supervisado con gradientes de prompt y respuesta |
| Parametros totales | Aproximadamente 8.000 millones (heredados de Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del indice (depende de la configuracion de Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (se infiere safetensors por la familia, pero el indice no lo declara) |

## Arquitectura y entrenamiento

La familia de checkpoints se construye sobre Qwen3-8B, un transformer denso de aproximadamente 8.000 millones de parametros. El indice documenta unicamente los metodos de ajuste fino aplicados y el numero de pasos de cada variante. Las variantes Gp emplean gradientes de prompt, las Gr utilizan gradientes de respuesta, las GrNew excluyen respuestas inacabadas del entrenamiento solo con respuestas y las Joint combinan ambos gradientes en una unica actualizacion de Adam. Las variantes Alpha parametrizan con un coeficiente alfa el peso del prompt en Split Adam (se observan Alpha0.3 y Alpha0.5 a 150 pasos sobre FinQA). Route restringe los gradientes de respuesta a respuestas completadas y Drop aplica la misma restriccion a ambos lados.

Los conjuntos de datos citados en el indice son DeepMath (matematicas), FinQA con MMOPD Finance para los experimentos financieros y Knights and Knaves (KK) para logica. Los experimentos continuos concatenan etapas y el numero de pasos indicado corresponde a la ultima etapa. El indice certifica que los enlaces de la ultima columna apuntan a estados de entrenamiento existentes en el espacio G-P-R identificados a partir de manifiestos de ficheros, pero no certifica la restauracion del optimizador. No consta informacion sobre tokens de entrenamiento, composicion completa del dataset, RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva heredada de Qwen3-8B.
- Razonamiento matematico reforzado mediante ajuste fino sobre DeepMath en los checkpoints etiquetados DeepMath.
- Razonamiento financiero y respuesta sobre documentos mediante ajuste con FinQA y MMOPD Finance.
- Resolucion de problemas de logica del tipo knights and knaves en los checkpoints etiquetados KK.
- Modos de entrenamiento especializados: solo prompt (Gp), solo respuesta (Gr, GrNew), combinado (Joint) y Split Adam con alfa (Alpha0.3, Alpha0.5).
- Restricciones especificas de gradiente para respuestas completadas (Route) y para ambos lados (Drop), segun la definicion de la model card.
- Capacidades de tool calling, agentes, vision, audio o modo think: no disponibles en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos de ajuste fino: los enlaces a revisiones verificadas y estados de entrenamiento en G-P-R permiten reconstruir las trayectorias de DeepMath, FinQA y KK y comparar metodos Gp, Gr, Joint y Alpha bajo las mismas condiciones.
- Estudio de la señal de gradiente en ajuste supervisado: las variantes GrNew y Route/Drop sirven para analizar el efecto de excluir respuestas inacabadas o de restringir los gradientes de respuesta, un escenario util en investigacion academica.
- Aplicaciones de razonamiento matematico: los checkpoints DeepMath pueden emplearse en tareas de resolucion de problemas compuestos de varios pasos, comparando el impacto de cada metodo de entrenamiento sobre la exactitud final.
- Analisis financiero sobre documentos: los checkpoints FinQA (Alpha, Joint, Gp, Gr) son adecuados para prototipos de respuesta sobre informes financieros, evaluando el efecto de Split Adam frente a actualizaciones conjuntas.
- Evaluacion de metodos con conjuntos de control: la combinacion DeepMath, FinQA y KK en un mismo indice permite disenar estudios de transferencia entre dominios y medir degradacion por olvido catastrofico.
- Docencia y formacion tecnica: el indice ofrece un ejemplo real y rastreable de como organizar pesos de inferencia derivados de experimentos de optimizacion, incluyendo checksums y revisiones.
- Comparativa de estrategias de entrenamiento en produccion: antes de fijar un esquema de ajuste, un equipo puede evaluar empíricamente variantes Alpha0.3 frente a Alpha0.5 sobre FinQA con un mismo numero de pasos (150) y presupuesto de computo equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision BF16/FP16: aproximadamente 16 GB de pesos, con overhead de activaciones y cache KV; en la practica, se requieren alrededor de 20-24 GB para secuencias largas, cifra estimada a partir del tamano de 8.000 millones de parametros y no publicada en el indice.
- VRAM estimada con cuantizacion de 8 bits: en torno a 8-9 GB de pesos; con 4 bits, en torno a 4-5 GB, sujeto a la disponibilidad de ficheros cuantizados (no disponible en el indice).
- GPU recomendadas para inferencia en BF16: A100 40 GB, H100 80 GB, L40S, A6000; en consumer, la familia RTX 4090 (24 GB) puede albergar el modelo en BF16 con margen limitado.
- Caben en GPU de consumo con cuantizacion: RTX 3090/4090 (24 GB) en BF16 o 8 bits, y gamas de 12-16 GB (RTX 4070 Ti, RTX 5080) solo con cuantizacion de 4-8 bits no confirmada para estos checkpoints.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Qwen3 en formato Hugging Face; la disponibilidad de GGUF para estos checkpoints concretos es no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG (checkpoints sobre Qwen3-8B) | ~8B | No disponible | No disponible | No disponible | Publicados en Hugging Face con revisiones verificadas |
| Qwen3-8B base | ~8B | No disponible en este indice | No disponible en este indice | No disponible en este indice | Disponible en Hugging Face |
| Alternativas de 8B tipo Llama 3.1 8B | ~8B | No disponible en este indice | No disponible en este indice | No disponible en este indice | Disponible en Hugging Face |

La comparativa se limita a la dimension de parametros y a la disponibilidad formal, ya que el indice no incluye datos de contexto, benchmarks ni licencias de ninguna de las variantes ni de los modelos de referencia.

## Limitaciones y advertencias

- El repositorio es un indice, no un modelo ejecutable: no contiene pesos propios, solo enlaces a checkpoints y revisiones.
- La licencia no esta especificada en el indice; debe verificarse en cada repositorio hijo y en la licencia original de Qwen3-8B antes de cualquier uso comercial.
- No consta informacion sobre cuantizacion, idiomas, contexto efectivo tras el ajuste fino ni formato de pesos de los checkpoints, lo que impide garantizar compatibilidad directa con marcos de inferencia sin inspeccionar los repositorios hijos.
- Los experimentos usan conjuntos reducidos y especificos (DeepMath, FinQA, KK); no hay datos de evaluacion general y es previsible sobreajuste al dominio de entrenamiento.
- Riesgo de alucinacion propio de cualquier modelo de 8B ajustado sobre tareas especificas; no se reportan evaluaciones de fidelidad.
- El indice no certifica la restauracion del optimizador en G-P-R, por lo que la continuidad de entrenamientos desde esos estados no esta garantizada.
- Los experimentos se limitan a 50-150 pasos, por lo que el impacto de los metodos puede ser dependiente del regimen corto de entrenamiento.
- No se documentan sesgos conocidos; esta ausencia de informacion no implica ausencia de sesgos.

## Enlaces

- Repositorio indice: https://huggingface.co/PGRG/README-index
- Qwen3-8B-DeepMath-Gp-step100: https://huggingface.co/PGRG/Qwen3-8B-DeepMath-Gp-step100 (revision 0b07ed6b2a)
- Qwen3-8B-DeepMath-Gr-step100: https://huggingface.co/PGRG/Qwen3-8B-DeepMath-Gr-step100 (revision d1cab2cda6)
- Qwen3-8B-DeepMath-GrNew-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMath-GrNew-step50 (revision 20f266ada1)
- Qwen3-8B-DeepMath-GrNew-step60: https://huggingface.co/PGRG/Qwen3-8B-DeepMath-GrNew-step60 (revision b6d8ec873f)
- Qwen3-8B-DeepMath-Joint-step100: https://huggingface.co/PGRG/Qwen3-8B-DeepMath-Joint-step100 (revision 920b28a6f7)
- Qwen3-8B-DeepMathJoint100-FinQA-Gp-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA-Gp-step50 (revision 71a5cbc759)
- Qwen3-8B-DeepMathJoint100-FinQA-Gr-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA-Gr-step50 (revision b28df85312)
- Qwen3-8B-DeepMathJoint100-FinQA-Joint-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA-Joint-step50 (revision 348765b011)
- Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gp-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gp-step50 (revision 77ebdf080c)
- Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gr-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gr-step50 (revision 09230a40ad)
- Qwen3-8B-DeepMathJoint100-FinQA50-KK-Joint-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Joint-step50 (revision 8284e5f3f7)
- Qwen3-8B-DeepMathJoint100-KK-Gp-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50 (revision ac975ce72d)
- Qwen3-8B-DeepMathJoint100-KK-Gr-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK-Gr-step50 (revision c657b4c9a7)
- Qwen3-8B-DeepMathJoint100-KK-Joint-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK-Joint-step50 (revision 13749e44ba)
- Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gp-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gp-step50 (revision e8e1cdfe95)
- Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gr-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gr-step50 (revision c6df31bf8b)
- Qwen3-8B-DeepMathJoint100-KK50-FinQA-Joint-step50: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK50-FinQA-Joint-step50 (revision 350e0cb971)
- Qwen3-8B-FinQA-Alpha0.3-step150: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Alpha0.3-step150 (revision 92cd2ede7f; estado en https://huggingface.co/G-P-R/FinQA-Qwen3-8B-Full-SplitAdam-a03-lr1e-6-Step150)
- Qwen3-8B-FinQA-Alpha0.5-step150: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Alpha0.5-step150 (revision a863f3bc43)
