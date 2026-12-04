# RCaz/solvmix-repro-b2-embeddings-composition

## Resumen

El modelo `RCaz/solvmix-repro-b2-embeddings-composition` no es un modelo de lenguaje, sino un artefacto de investigacion: un baseline de regresion supervisada para predecir conductividad ionica en mezclas de disolventes y electrolitos. Forma parte de una reproduccion a pequena escala del articulo arXiv:2504.18728 y sirve como ablacion para aislar el efecto del ponderado por ratio molar frente a una agregacion simple por media no ponderada. El autor es RCaz y el artefacto se genero con la herramienta ML Intern.

Tecnicamente es un modelo neuronal pequeno (146.561 parametros) que combina un codificador molecular con un MLP que mapea a log10(sigma). El repositorio pesa 0.0 GB y solo contiene checkpoints en formato PyTorch (`.pt`), uno por cada regimen de evaluacion: random, temp-OOD y solvent-OOD. No es un modelo generativo, no tiene tokenizador, no procesa lenguaje natural y no dispone de ventana de contexto en el sentido habitual.

Su relevancia es metodologica y acotada: documenta que el ponderado por ratio molar mejora la generalizacion fuera de distribucion (OOD) pero no dentro de distribucion (ID). Es material de referencia para quien reproduzca el paper o disene baselines de prediccion de propiedades fisicoquimicas, no una pieza lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador molecular + agregacion por media no ponderada + one-hot de composicion de disolventes + one-hot de sal + MLP |
| Parametros totales | 146.561 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (solo checkpoints PyTorch `.pt`) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo replica el mismo codificador molecular que el Modelo 1 de la reproduccion, pero cambia la etapa de agregacion: en lugar de ponderar las representaciones de los disolventes por su ratio molar, aplica una media aritmetica no ponderada sobre los disolventes presentes. A esa representacion agregada se le concatenan un one-hot de composicion de disolventes y un one-hot de la sal, y el vector resultante pasa por un MLP que regresa log10(sigma). El objetivo es aislar el efecto del ratio weighting mediante una ablacion controlada.

No se detallan en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento; el autor remite al articulo arXiv:2504.18728 y a su bucket de informes para la comparacion completa. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de regresion fisicoquimica. La innovacion tecnica es precisamente el diseno de la ablacion y la evaluacion separada en tres regimenes (random, temp-OOD, solvent-OOD).

## Capacidades

- Prediccion de conductividad ionica (log10 sigma) en mezclas de disolventes y electrolitos.
- Regresion sobre representaciones moleculares agregadas con informacion de composicion.
- Evaluacion controlada en tres regimenes: division aleatoria, OOD por temperatura y OOD por disolvente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesa lenguaje natural.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Ablacion metodologica: usar este checkpoint como referencia para cuantificar cuanto aporta el ponderado por ratio molar frente a la media no ponderada en un mismo codificador molecular.
- Reproduccion del paper arXiv:2504.18728: servir como Baseline 2 dentro de la comparativa de modelos del autor.
- Prediccion de conductividad en exploracion de electrolitos: aplicar el modelo a mezclas con composicion conocida para obtener una estimacion rapida de log10 sigma antes de simulacion o medida experimental.
- Deteccion de regimenes OOD: emplear los checkpoints `temp_ood` y `solvent_ood` para estudiar como degrada la prediccion al salir de la distribucion de entrenamiento.
- Docencia e investigacion en ML aplicado a quimica: ejemplo compacto (146.561 parametros) de pipeline codificador + one-hot + MLP para regresion de propiedades.
- Punto de partida para fine-tuning: reutilizar el codificador molecular y sustituir la cabeza de regresion para otras propiedades fisicoquimicas.
- Validacion de infraestructura de evaluacion: usar los tres checkpoints como caso de prueba de pipelines de evaluacion ID/OOD.

## Benchmarks y rendimiento

| Regimen de evaluacion | Test log-RMSE | Comparacion con Modelo 1 (ratio-weighted) |
|---|---|---|
| Random (ID) | 0.459 | Mejor que Modelo 1 en distribucion |
| Temp-OOD | 0.803 | Peor que Modelo 1 (0.618) |
| Solvent-OOD | 0.424 | Peor que Modelo 1 (0.406) |

Conclusion declarada por el autor: el ponderado por ratio compensa fuera de distribucion, no dentro de distribucion. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 146.561 parametros y los checkpoints son de tamano minimo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1060 en adelante) y en CPU sin problema.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre los `.pt`); no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, la inferencia por lote es practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Agregacion | Test log-RMSE random | Temp-OOD | Solvent-OOD | Licencia |
|---|---|---|---|---|---|---|
| Baseline 2 (este modelo) | 146.561 | Media no ponderada + one-hot | 0.459 | 0.803 | 0.424 | CC-BY-4.0 |
| Modelo 1 (ratio-weighted) | no disponible | Media ponderada por ratio molar | peor que 0.459 | 0.618 | 0.406 | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (codificador molecular + regresion de conductividad) mas alla del Modelo 1 de la propia reproduccion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite prompts en lenguaje natural.
- Solo disponible en formato PyTorch `.pt`; no hay versiones GGUF, safetensors ni cuantizadas.
- El repositorio pesa 0.0 GB y tiene 0 descargas y 0 likes: no hay evidencia de uso ni validacion externa.
- Los resultados reportados son de una reproduccion a pequena escala; no deben extrapolarse a rendimiento en produccion.
- Rendimiento degradado en regimenes OOD (temp-OOD 0.803, solvent-OOD 0.424) frente al modelo con ratio weighting.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenar sobre un dataset concreto de electrolitos, el modelo heredara sus sesgos de cobertura quimica.
- Riesgo de predicciones poco fiables fuera del espacio de composiciones y sales vistas en entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos exactos antes de integrarlo en un producto.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RCaz/solvmix-repro-b2-embeddings-composition
- Articulo de referencia: https://arxiv.org/abs/2504.18728
- Bucket de informes del autor: https://huggingface.co/buckets/RCaz/solvmix-repro
- ML Intern: https://hf.co/chat?mode=ml-intern
