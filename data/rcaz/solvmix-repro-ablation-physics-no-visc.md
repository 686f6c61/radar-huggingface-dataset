# RCaz/solvmix-repro-ablation-physics-no-visc

## Resumen

Solvmix-repro-ablation-physics-no-visc es un checkpoint de ablacion de un modelo de regresion fisico-quimica a pequena escala, publicado por el usuario RCaz en Hugging Face. Se trata del "modelo 2" de una reproduccion a pequena escala del articulo arXiv:2504.18728, en el que se ha eliminado el termino de viscosidad de Walden/Arrhenius (-ln η_mix) del bloque fisico del modelo, con el objetivo de aislar la contribucion de ese componente concreto. El modelo tiene 154.860 parametros y esta orientado a la prediccion de conductividad de electrolitos.

El modelo no es un LLM ni un modelo generativo: es un modelo cientifico de regresion entrenado sobre datos de electrolitos, con tres checkpoints correspondientes a los regimenes de evaluacion random, temp-OOD (out-of-distribution en temperatura) y solvent-OOD (out-of-distribution en disolvente). Su relevancia es metodologica: sirve como evidencia experimental de que el termino de viscosidad del bloque fisico mejora la prediccion en todas las particiones evaluadas, lo que respalda la tesis del articulo original.

Al tratarse de un artefacto de ablacion de un experimento de reproduccion, su interes es acotado: no esta pensado para uso en produccion ni como modelo general, sino como material complementario del estudio y del informe comparativo alojado en el bucket del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de regresion con bloque fisico; no se detalla la topologia) |
| Parametros totales | 154.860 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | checkpoints en `.pt` (PyTorch): `ablation_novisc__{random,temp_ood,solvent_ood}.pt` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por la model card se deduce que se trata de un modelo de regresion con un "physics head" (cabeza fisica) que incorpora un bloque informado por la fisica, del cual se ha eliminado el termino -ln η_mix correspondiente al mezclado de viscosidad segun Walden/Arrhenius. Este checkpoint es la variante ablacionada de dicha cabeza fisica, frente a la version completa que si incluye el termino de viscosidad.

El modelo se enmarca en una reproduccion a pequena escala del articulo arXiv:2504.18728 sobre prediccion de conductividad de electrolitos. No se especifican en la informacion proporcionada el numero de tokens o muestras de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino adicionales. La unica innovacion documentada es precisamente la ablacion del termino de viscosidad para medir su contribucion aislada.

## Capacidades

- Prediccion de conductividad de electrolitos (regresion sobre propiedades fisico-quimicas).
- Evaluacion en tres regimenes: random split, temp-OOD y solvent-OOD.
- Integracion del termino de viscosidad de Walden/Arrhenius en la variante completa (ausente en esta ablacion).
- No dispone de generacion de texto, razonamiento, codigo ni matematicas simbolicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no es un modelo de lenguaje).
- Sin modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de experimentos cientificos: permite replicar la ablacion del articulo arXiv:2504.18728 y verificar la contribucion del termino de viscosidad en la prediccion de conductividad.
- Investigacion en modelos informados por la fisica: sirve como referencia para comparar arquitecturas que incorporan terminos fisicos frente a las que no lo hacen.
- Analisis de abladacion controlada: los tres checkpoints permiten estudiar el efecto del termino eliminado en regimenes de distribucion normal y fuera de distribucion (temperatura y disolvente).
- Docencia y divulgacion: ejemplo minimo (154.860 parametros) de como se aisla un componente fisico en un pipeline de machine learning cientifico.
- Validacion metodologica: util para comprobar que las mejoras reportadas en el articulo original se sostienen en una reproduccion a pequena escala.
- Base para extensiones: punto de partida para reincorporar el termino de viscosidad o probar variantes del bloque fisico en experimentos propios.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son los errores log-RMSE de test reportados en la model card, comparando la ablacion (sin viscosidad) con la variante completa (con viscosidad):

| Particion | Ablacion sin viscosidad (log-RMSE) | Variante con viscosidad (log-RMSE) |
|---|---|---|
| Random | 0.629 | 0.436 |
| Temp-OOD | 4.201 | 3.134 |
| Solvent-OOD | 0.558 | 0.493 |

La conclusion del autor es que el termino de viscosidad mejora en todas las particiones, lo que respalda la afirmacion del articulo de que el bloque informado por la fisica mejora la prediccion.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; con 154.860 parametros el modelo cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas; tambien en CPU.
- Opciones de despliegue: carga directa de los checkpoints `.pt` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; por el tamano del modelo se espera un coste de inferencia despreciable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| solvmix-repro-ablation-physics-no-visc | 154.860 | no aplica | log-RMSE random 0.629 / temp-OOD 4.201 / solvent-OOD 0.558 | cc-by-4.0 | Hugging Face |
| Variante completa con viscosidad (mismo estudio) | no disponible | no aplica | log-RMSE random 0.436 / temp-OOD 3.134 / solvent-OOD 0.493 | cc-by-4.0 (segun el estudio) | Hugging Face (bucket del autor) |
| Otros modelos de prediccion de conductividad de electrolitos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de ablacion, no un modelo listo para produccion; carece de pipeline declarado y de documentacion de uso.
- Entrenado especificamente para prediccion de conductividad de electrolitos; no generaliza a otras tareas.
- El rendimiento en regimen temp-OOD es notablemente peor (log-RMSE 4.201), lo que indica fragilidad fuera de la distribucion de temperatura de entrenamiento.
- Al haberse eliminado el termino de viscosidad, su precision es inferior a la variante completa en todas las particiones evaluadas.
- No se documentan sesgos, composicion del dataset ni procedencia de los datos, lo que limita la evaluacion de riesgos.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero la ausencia de documentacion sobre los datos de entrenamiento puede plantear dudas sobre su reutilizacion.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los checkpoints podrian no estar disponibles o ser de tamano despreciable; conviene verificar su descarga real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RCaz/solvmix-repro-ablation-physics-no-visc
- Articulo de referencia: https://arxiv.org/abs/2504.18728
- Bucket con el informe comparativo completo: https://huggingface.co/buckets/RCaz/solvmix-repro
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
