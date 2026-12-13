# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3500.5234

## Resumen

Este repositorio contiene un checkpoint intermedio de un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus bajo el identificador `alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3500.5234`. No se trata de un modelo nuevo entrenado desde cero, sino de un estado de pesos correspondiente al paso 3.500 de una planificación de 5.234 pasos, dentro de un experimento de entrenamiento denominado `srralfabnomem`, en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del checkpoint sugiere un entrenamiento orientado a tareas tipo ALFWorld (entornos interactivos de agente basados en texto) con una variante de "imagined experience" o world model.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer decoder de 3.606.752.256 parametros. El tamano del repositorio es de 7,2 GB, coherente con pesos en safetensors en precision de 16 bits. La licencia declarada es llama3.2, heredada del modelo base.

Su relevancia es limitada y de caracter experimental: se publica como material de reproducibilidad de un estudio de investigacion sobre agentes y aprendizaje en entornos simulados, no como un modelo listo para produccion. No cuenta con descargas ni likes en el momento de la consulta, y la model card es minima (solo describe el origen del checkpoint).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct de Meta: un transformer decoder con atencion por grupos (GQA) y tokenizador BPE, entrenado originalmente con datos multilingues y ajustado con instrucciones y preferencias. Sobre esta base, el autor aplica un ajuste fino adicional dentro de un experimento denominado "imagined experience" (rama `repro/srreal`), con un regimen de entrenamiento identificado como `srralfabnomem`, variante `IWM` y sin memoria (`nomem`). El checkpoint corresponde al paso 3.500 de un total de 5.234 pasos, con un tamano de lote de 16 (`bs16`) y una ventana o marca de world model (`WM.3719.3719`) y de imaginacion/latencia (`IL.3500.5234`) que no se detallan en la model card.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO adicionales. La model card indica que solo se publican los pesos: el estado del optimizador permanece en la maquina de entrenamiento, y el directorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git. Esta informacion es la unica referencia tecnica disponible sobre el proceso.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Llama-3.2-3B-Instruct base.
- Seguimiento de instrucciones y conversacion multi-turno (capacidad del modelo base, no re-evaluada en este checkpoint).
- Capacidad potencial para tareas de agente en entornos textuales tipo ALFWorld, segun el nombre del checkpoint y el experimento asociado; no verificada con benchmarks en la informacion disponible.
- Soporte de tool calling: no confirmado en este checkpoint (el base lo soporta parcialmente, pero el ajuste fino puede haberlo alterado).
- Capacidades multilingues: no declaradas en la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 3.500 dentro del estudio `imagined-experience`, usando el directorio `resume/` para recuperar la configuracion y los hashes del dataset.
- Estudio de agentes en entornos textuales: el nombre del modelo sugiere su uso en tareas tipo ALFWorld (navegacion, manipulacion de objetos y planificacion en habitaciones simuladas), por lo que puede emplearse como politica de agente en entornos de evaluacion.
- Analisis de degradacion o deriva del ajuste fino: al ser un checkpoint intermedio, sirve para estudiar como evoluciona el comportamiento del modelo entre pasos de entrenamiento frente al base original.
- Generacion de texto asistida en prototipos: al conservar la arquitectura de Llama-3.2-3B-Instruct, puede usarse para tareas de generacion y resumen en entornos de prueba, siempre que se acepte la licencia llama3.2.
- Comparacion de variantes de entrenamiento: util para contrastar la variante `IWM nomem` con otras ramas del mismo repositorio de investigacion.
- Docencia y formacion: ejemplo practico de checkpoint intermedio y de reproducibilidad en experimentos de ajuste fino con Llama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de ALFWorld para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones basadas en el tamano de parametros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12 GB o mas en fp16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se publican GGUF en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMnomem (este) | 3.606.752.256 | No disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 tokens (segun model card oficial) | llama3.2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1.240.000.000 aprox. | 128.000 tokens (segun model card oficial) | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face |

Nota: los datos del modelo base y de los comparables provienen de sus model cards publicas; no se dispone de evaluaciones comparativas directas con este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.500 de 5.234, por lo que no representan el estado final del entrenamiento y su calidad puede ser inferior a la del modelo base.
- Sin evaluacion publicada: no hay benchmarks ni metricas que permitan estimar su rendimiento real.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribucion.
- Riesgo de alucinacion: heredado del modelo base, sin mitigaciones adicionales documentadas.
- Sesgos: no documentados en la model card; se presumen los del modelo base.
- Idiomas y contexto: no declarados; no debe asumirse el soporte multilingue ni la ventana de 128.000 tokens sin verificacion.
- Reproducibilidad: el estado del optimizador no se publica, por lo que la reanudacion exacta del entrenamiento depende de la maquina original.
- Uso en produccion: no recomendado sin una evaluacion previa, dado su caracter experimental y la ausencia de documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3500.5234
- Repositorio de investigacion: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
