# Synth-NLP/laya-multilingual-massive-sint-v1-D1

## Resumen

Laya multilingual massive sint v1 D1 es un ajuste fino del checkpoint `multilingual` de Laya (Convai Innovations) para clasificacion de intenciones en portugues de Brasil. Forma parte de un experimento controlado que compara el rendimiento de datos sinteticos generados por una pipeline agentica frente a datos reales, tomando como referencia el brazo `Synth-NLP/laya-multilingual-massive-real`. El modelo se distribuye como un artefacto de investigacion, no como un producto listo para produccion.

Arquitectonicamente hereda la base de Laya, un modelo de 321,9 millones de parametros (segun los pesos en safetensors del repositorio) que no sigue la interfaz clasica de transformers sino una API propia de agente conversacional (`laya.load`, `agente.predict`). El ajuste se realiza sobre la tarea de eleccion de intencion entre un conjunto de opciones candidatas, con una formulacion de tipo multiple choice.

Su relevancia es metodologica: publica resultados de validacion sobre conjuntos `vistas` y `nao_vistas` (escenarios reservados nunca usados en la generacion sintetica) y los compara con el brazo real, lo que permite evaluar hasta que punto el dato sintetico reproduce la senal del dato humano en una tarea concreta de comprension del lenguaje. El modelo esta marcado como privado y con solo 2 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laya (modelo base `convaiinnovations/laya`, checkpoint `multilingual`); no se detalla la arquitectura interna en la model card |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `multilingual` de Laya, un modelo de 321,9 millones de parametros orientado a interaccion conversacional con agentes. La model card no detalla la arquitectura interna (tipo de transformer, atencion, tokenizador) ni la longitud de contexto del modelo base. La interfaz de uso no es la de `transformers` sino la libreria `laya`, que expone un objeto agente con el metodo `predict` sobre estructuras de pregunta y criterios.

El entrenamiento se realizo sobre el fichero `train_laya_D1.jsonl` del dataset `Synth-NLP/massive-pt-br-sintetico-v1` (carpeta `treino_laya/`), que combina datos reales con datos sinteticos de 30 vistas y 30 escenarios nuevos. La configuracion replica la del modelo real: valores por defecto de `laya.train.finetune` 0.4.14, 4 epocas, lote efectivo de 64, objetivo `rlcd`, semilla 0, mas `shuffle_options=("choice",)`. Los pesos del primer entrenamiento no se conservaron y el modelo publicado es un reentrenamiento con los mismos datos y configuracion. Los datos sinteticos se generaron con Gemma 4 12B y Qwen3.5-9B, y parte de las frases derivan de MASSIVE (CC BY 4.0).

## Capacidades

- Clasificacion de intenciones en portugues de Brasil mediante eleccion entre opciones candidatas.
- Formulacion de tipo multiple choice con criterios definidos por el usuario (`type: "choice"`, `instructions`, `criteria`).
- Prediccion sobre frases de usuario en el dominio de asistentes conversacionales (clima, agenda, control de dispositivos, etc., segun los ejemplos de la model card).
- Generalizacion a escenarios no vistos durante la generacion de datos sinteticos (conjunto `nao_vistas`).
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutado de intenciones en asistentes de voz o chat en portugues: el modelo recibe la frase del usuario y un conjunto de intenciones candidatas, y devuelve la etiqueta elegida; encaja en un pipeline de NLU previo a la logica de negocio.
- Investigacion sobre calidad de datos sinteticos: sirve como brazo experimental para comparar, con la misma configuracion de entrenamiento, el efecto de entrenar con dato sintetico frente a dato real (brazo `laya-multilingual-massive-real`).
- Evaluacion de robustez ante escenarios no vistos: el conjunto `nao_vistas` permite medir la degradacion del modelo cuando las intenciones no aparecieron en la generacion sintetica, util para estudiar sesgos de la pipeline de sintesis.
- Prototipado rapido de clasificadores de intencion en dominios acotados: al formular la tarea como eleccion entre opciones, se puede reutilizar el modelo sin reentrenar para nuevos conjuntos de etiquetas definidos en tiempo de inferencia.
- Reproduccion de experimentos academicos: la publicacion de hashes (`results/treino.json`) y predicciones por frase (`results/`) facilita la replicacion de los resultados.
- Docencia y formacion en NLP: ejemplo compacto (321,9 M de parametros, 0,7 GB de repositorio) de ajuste fino con datos sinteticos y evaluacion controlada.

## Benchmarks y rendimiento

Validacion sobre `Synth-NLP/massive-pt-br-avaliacao`, con 20 opciones sorteadas entre las intenciones del conjunto, media de las semillas 0, 1 y 2 (azar = 0,050).

| Conjunto | Acurácia | Macro-F1 | Acurácia en el entrenamiento original |
|---|---:|---:|---:|
| `vistas` | 0.896 | 0.865 | 0.892 |
| `nao_vistas` | 0.737 | 0.694 | 0.739 |

Referencia del brazo real: 0,889 en `vistas` y 0,728 en `nao_vistas`. El modelo sintetico queda ligeramente por encima en ambos conjuntos, aunque la diferencia (0,007 y 0,009) es del orden de la variabilidad entre semillas y no permite concluir superioridad del dato sintetico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 321,9 M de parametros, en fp32 ocuparia aproximadamente 1,3 GB de pesos, y en fp16 unos 0,65 GB, a lo que hay que sumar el overhead del runtime y del tokenizador.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojar los pesos en fp16.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque no hay confirmacion oficial.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria `laya` (`laya.load` y `agente.predict`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza del modelo (interfaz de agente, no transformers estandar) hace incierta su compatibilidad con esos runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v1-D1 | 321,9 M | no disponible | 0,896 (`vistas`) / 0,737 (`nao_vistas`) | Apache 2.0 | Publico en HF (marcado como privado por el autor) |
| Synth-NLP/laya-multilingual-massive-real | no disponible | no disponible | 0,889 (`vistas`) / 0,728 (`nao_vistas`) | no disponible | Referencia del mismo experimento |
| convaiinnovations/laya (base) | no disponible | no disponible | no disponible para esta tarea | no disponible | Modelo base en HF |

No se dispone de datos de otros clasificadores de intenciones en portugues comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion en estado "resultado en marcha"; el propio autor lo marca como privado y no lo presenta como listo para produccion.
- Solo soporta portugues (pt, pt-br); no hay evidencia de comportamiento multilingue pese al nombre del checkpoint base.
- La evaluacion se limita a una tarea de clasificacion de intenciones con 20 opciones sorteadas; no hay benchmarks de generacion, codigo ni razonamiento.
- El conjunto `nao_vistas` muestra una caida de unos 16 puntos de accuracy respecto a `vistas`, lo que indica menor robustez ante escenarios fuera de la distribucion de generacion.
- Riesgo de alucinacion y sesgos: no evaluado en la model card; los datos sinteticos pueden heredar sesgos de Gemma 4 12B y Qwen3.5-9B, y las frases derivadas de MASSIVE estan sujetas a CC BY 4.0.
- Los pesos publicados corresponden a un reentrenamiento, no al entrenamiento original; las diferencias con la columna "entrenamiento original" son minimas pero existen.
- La licencia Apache 2.0 permite uso comercial, pero la atribucion a Convai Innovations (Laya) y a Amazon (MASSIVE, CC BY 4.0) debe mantenerse.
- No se documentan requisitos de hardware, cuantizaciones ni compatibilidad con runtimes estandar, lo que complica su integracion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v1-D1
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Brazo de comparacion real: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v1
- Dataset de evaluacion: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
