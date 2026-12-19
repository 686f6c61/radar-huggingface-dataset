# xkucht04/AF-3B-research-checkpoints

## Resumen

AF-3B es un modelo de lenguaje de 3.000 millones de parametros desarrollado por Ondrej Kuchta (usuario xkucht04) como parte de un proyecto de investigacion titulado "Backprop, Occasionally". El objetivo del proyecto es estudiar si es viable entrenar un modelo de este tamano repartiendo cada copia entre cuatro GPU de consumo (RTX 4090) y entrenando ocho replicas en paralelo dentro de un mismo centro de datos, con sincronizacion periodica en lugar de retropropagacion completa en cada paso.

El modelo emplea un esquema de entrenamiento denominado Anticipated Feedback (AF), en el que cada grupo de capas aprende localmente entre pasadas completas de retropropagacion que ocurren cada diez pasos. Las ocho replicas se sincronizan cada 50 pasos, frente a las cuatro replicas cada 200 pasos del control de retropropagacion ordinaria (DiLoCo). Ambos entrenamientos completaron 46.400 pasos, equivalentes a 3.040.870.400 tokens cada uno.

El repositorio contiene exclusivamente checkpoints de investigacion (estados de entrenamiento en PyTorch, no pesos listos para inferencia) y el autor advierte explicitamente de que no son aptos para despliegue ni para uso conversacional. Su relevancia es metodologica: documenta una comparativa controlada entre un esquema de retropropagacion diferida y retropropagacion ordinaria sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles) |
| Parametros totales | 3.000 millones (aproximadamente, segun el nombre AF-3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en estado PyTorch, no cuantizados) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | no disponible; el autor indica que no se concede licencia para redistribuir los datos de entrenamiento subyacentes |
| Formato de pesos | Estados de entrenamiento PyTorch (no safetensors ni GGUF); pesos embebidos en training states |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer (numero de capas, dimensiones, mecanismo de atencion). Lo que si se documenta es el regimen de entrenamiento: cada copia del modelo se reparte en cuatro etapas (stages) distribuidas entre cuatro RTX 4090, y se entrenan ocho replicas en paralelo. Con el metodo Anticipated Feedback, cada grupo de capas actualiza localmente entre pasadas completas de retropropagacion que se ejecutan cada diez pasos; las ocho replicas se sincronizan cada 50 pasos.

El entrenamiento cubrio 46.400 pasos y 3.040.870.400 tokens por run. El control de retropropagacion ordinaria uso DiLoCo con cuatro replicas sincronizadas cada 200 pasos, por lo que la comparacion no aisla unicamente el metodo de retropropagacion. La evaluacion se realizo en CPU en float32 sobre los mismos 250 documentos, midiendo bits per byte (BPB). No se menciona RLHF, DPO ni datos de composicion del dataset; el autor indica que la release excluye intencionadamente los documentos fuente, el flujo de entrenamiento y los logs de infraestructura.

## Capacidades

- Generacion de texto en ingles: el modelo es un modelo de lenguaje entrenado sobre texto en ingles (tag `en`).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling ni agentes.
- No hay evidencia de modo de razonamiento extendido, vision, audio ni capacidades multimodales.
- No hay evidencia de capacidades multilingues mas alla del ingles.
- El autor declara explicitamente que los checkpoints son para estudiar el entrenamiento y no son aptos para despliegue ni chat.

## Casos de uso

- Estudio de metodos de entrenamiento distribuido: el repositorio permite reproducir y analizar la comparativa entre Anticipated Feedback y retropropagacion ordinaria (DiLoCo) sobre hardware de consumo, usando los estados completos y los scripts de reconstruccion.
- Investigacion sobre retropropagacion diferida: los checkpoints intermedios y el indice `complete.json` permiten inspeccionar la evolucion del entrenamiento y medir el impacto de la frecuencia de sincronizacion.
- Analisis de eficiencia en GPU de consumo: el montaje de cuatro RTX 4090 por copia y ocho replicas sirve como referencia para disenar experimentos de entrenamiento de modelos de 3B en infraestructura no empresarial.
- Validacion de pipelines de recuperacion de checkpoints: el script `af3b_public_read.py` y los manifiestos con checksums permiten practicar la verificacion integra de estados de entrenamiento antes de cargarlos.
- Reproduccion de metricas de evaluacion: la evaluacion en CPU float32 sobre 250 documentos con BPB es un protocolo concreto y replicable para comparar esquemas de entrenamiento.
- Formacion e investigacion academica: el material (paper, PDF, BibTeX, guia de RunPod) esta orientado a documentar y ensenar el metodo, no a servir inferencia en produccion.

## Benchmarks y rendimiento

| Metodo | Validation BPB | Loss sobre retropropagacion |
|---|---:|---:|
| AF-3B | 1,09142 | 10,46 % |
| Retropropagacion ordinaria (control) | 0,98809 | — |

Ambos modelos se evaluaron en los mismos 250 documentos en CPU en float32 tras 46.400 pasos (3.040.870.400 tokens cada uno). El control sincronizo cuatro replicas cada 200 pasos, mientras que AF sincronizo ocho replicas cada 50 pasos, por lo que las diferencias de sincronizacion tambien afectan a la comparacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los checkpoints son estados de entrenamiento, no pesos de inferencia. Como referencia de entrenamiento, cada copia se reparte entre cuatro RTX 4090 (24 GB cada una).
- GPU recomendadas: el entrenamiento se realizo en RTX 4090; no hay datos de despliegue en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, el propio entrenamiento se ejecuto en RTX 4090, aunque repartido en cuatro etapas por copia.
- Opciones de despliegue: no disponibles; el autor indica que los checkpoints no son aptos para despliegue. No hay pesos GGUF, safetensors ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco: cada slot requiere aproximadamente 23-26 GB libres; cada generacion del control de retropropagacion ocupa unos 177 GB; el repositorio completo ocupa 5.303,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| AF-3B | ~3B | no disponible | BPB 1,09142 (250 docs) | no disponible | Checkpoints de investigacion |
| Control BP (mismo repo) | ~3B | no disponible | BPB 0,98809 (250 docs) | no disponible | Checkpoints de investigacion |
| Modelos 3B de referencia (p. ej. Llama 3.2 3B, Qwen2.5 3B) | 3B | no disponible en esta ficha | no comparable (no hay benchmarks comunes) | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa rigurosa con modelos de produccion de tamano similar; la unica comparacion documentada es interna, entre AF-3B y su control de retropropagacion ordinaria.

## Limitaciones y advertencias

- Los checkpoints son estados de entrenamiento en PyTorch, no pesos listos para inferencia; el autor los declara no aptos para despliegue ni chat.
- El modelo solo esta entrenado en ingles (tag `en`); no hay soporte multilingue documentado.
- No se concede licencia para redistribuir los datos de entrenamiento subyacentes; la licencia del modelo en si figura como no disponible.
- Los pesos estan embebidos en estados de entrenamiento PyTorch; solo deben cargarse ficheros de confianza tras verificar los checksums, ya que el lector no ejecuta datos pickleados del modelo.
- Las revisiones intermedias pueden contener generaciones parciales; solo deben usarse generaciones con indice `complete.json` y fijar la revision completa de 40 caracteres.
- La comparacion con el control de retropropagacion esta confundida por diferencias en el numero de replicas y la frecuencia de sincronizacion (8 replicas/50 pasos frente a 4 replicas/200 pasos).
- Un solo slot no es suficiente para una ejecucion completa; se necesita un trainer compatible y suministrar de forma independiente la configuracion y los datos.
- No hay evidencia de soporte de tool calling, agentes, vision ni razonamiento extendido.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xkucht04/AF-3B-research-checkpoints
- Pesos finales para evaluacion: https://huggingface.co/xkucht04/AF-3B-research-checkpoints/tree/1854bcbdc34d897f470510873c666938147b1952/eval/af/step-046400
- Checkpoint completo de entrenamiento: https://huggingface.co/xkucht04/AF-3B-research-checkpoints/tree/1854bcbdc34d897f470510873c666938147b1952/af/step-046400
- Modelo pequeno y experimentos: https://huggingface.co/xkucht04/backprop-occasionally
- Paper: https://ondrejkuchta.github.io/backprop-occasionally/
- PDF: https://ondrejkuchta.github.io/backprop-occasionally/backprop-occasionally.pdf
- GitHub: https://github.com/OndrejKuchta/backprop-occasionally
- Network trainer: https://github.com/OndrejKuchta/backprop-occasionally/blob/main/core/README.md#running
- Guia de RunPod: https://github.com/OndrejKuchta/backprop-occasionally/blob/main/deploy/README.md#runpod
- BibTeX: https://ondrejkuchta.github.io/backprop-occasionally/backprop-occasionally.bib
