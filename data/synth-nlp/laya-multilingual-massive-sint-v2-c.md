# Synth-NLP/laya-multilingual-massive-sint-v2-C

## Resumen

Laya multilingual massive sint v2 C es un modelo de clasificación de intenciones en portugués de Brasil, resultado de un fine-tuning del checkpoint `multilingual` de Laya (Convai Innovations) sobre datos sintéticos generados por una pipeline agéntica. Forma parte de un experimento controlado que compara el rendimiento de datos sintéticos frente a datos reales en tareas de comprensión de intenciones, y su grupo de comparación directo es el modelo entrenado con datos reales `Synth-NLP/laya-multilingual-massive-real`.

El modelo tiene 321.908.998 parámetros (aproximadamente 322 M) y se distribuye en formato safetensors con un tamaño de repositorio de 0,7 GB. Está etiquetado con la librería `laya` y la tarea `text-classification`, y se carga mediante la API propia de Laya con `laya.load()`, no mediante `transformers` estándar. El checkpoint se entrenó con la mitad de las frases del brazo B más 30 intenciones nuevas sintéticas, manteniendo el mismo total de ejemplos que dicho brazo.

Este brazo C es relevante porque aísla el efecto de introducir intenciones nuevas generadas sintéticamente frente a reutilizar frases del conjunto anterior, dentro de una comparación más amplia entre datos sintéticos y reales. El autor lo declara explícitamente como modelo de investigación con resultado en curso y repositorio privado, por lo que no debe tratarse como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de `convaiinnovations/laya`, checkpoint multilingual) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `multilingual` de Laya, un modelo base de Convai Innovations orientado a interacción conversacional y clasificación de intenciones. No se dispone de la arquitectura interna del modelo base en la información proporcionada (número de capas, dimensión oculta, mecanismo de atención o tipo de tokenizador). El fine-tuning se realizó con la librería `laya` versión 0.4.14, usando los valores por defecto de `laya.train.finetune`: 4 épocas, lote efectivo de 64, objetivo `rlcd` y semilla 0, más la opción `shuffle_options=("choice",)`.

Los datos de entrenamiento provienen del fichero `train_laya_C_v2.jsonl` del dataset `Synth-NLP/massive-pt-br-sintetico-v2` (carpeta `treino_laya/`), con verificación sha256 registrada en `results/treino.json`. El conjunto combina la mitad de las frases del brazo B con 30 intenciones nuevas generadas sintéticamente, manteniendo el total de ejemplos de B. Los datos sintéticos se generaron con Gemma 4 12B y Qwen3.5-9B. El autor indica que los pesos del primer entrenamiento de este brazo no se conservaron y que el checkpoint publicado corresponde a un nuevo entrenamiento con los mismos datos y configuración.

## Capacidades

- Clasificación de intenciones en portugués de Brasil mediante elección entre opciones discretas.
- Predicción de etiqueta de intención a partir de una frase de usuario y un conjunto de criterios definidos en la llamada.
- Soporte de la interfaz de agente de Laya: entrada con `type: "choice"`, instrucciones y diccionario de criterios, salida en `answers["intent"]["choice"]`.
- Manejo de conjuntos de opciones barajadas gracias a `shuffle_options=("choice",)` durante el entrenamiento.
- Evaluación con 20 opciones sorteadas entre las intenciones del conjunto (tasa de acierto aleatoria de 0,050).
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales en portugués: el modelo recibe la frase del usuario y un conjunto cerrado de intenciones candidatas, y devuelve la etiqueta elegida mediante la API `predict` de Laya.
- Enrutamiento de consultas en sistemas de atención al cliente: dado un catálogo de intenciones como "consultar clima", "consultar agenda" o "ligar luz", el modelo selecciona la categoría adecuada para derivar la petición al flujo correspondiente.
- Investigación sobre datos sintéticos: sirve como brazo de comparación para medir cuánta precisión se pierde al sustituir parte de los datos reales por ejemplos generados con Gemma 4 12B y Qwen3.5-9B.
- Evaluación de pipelines de generación de datos: al contrastar sus resultados con el modelo real (`laya-multilingual-massive-real`), permite cuantificar el coste de usar datos sintéticos en tareas de clasificación con etiquetas cerradas.
- Prototipado de clasificadores de intención de bajo coste: con 322 M parámetros y 0,7 GB de pesos, puede desplegarse en entornos con recursos limitados para experimentos internos.
- Análisis de generalización a intenciones no vistas: el conjunto `nao_vistas` permite estudiar el comportamiento del modelo ante escenarios reservados que nunca se usaron durante la generación de datos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación `Synth-NLP/massive-pt-br-avaliacao`, con 20 opciones sorteadas entre las intenciones del conjunto y media de las semillas 0, 1 y 2 (acierto aleatorio = 0,050). La columna "treino original" refleja el entrenamiento previo cuyos pesos no se conservaron.

| Conjunto | Acurácia | Macro-F1 | Acurácia no treino original |
|---|---:|---:|---:|
| `vistas` | 0,792 | 0,769 | 0,792 |
| `nao_vistas` | 0,716 | 0,676 | 0,716 |

Referencia del modelo entrenado con datos reales: 0,889 en `vistas` y 0,728 en `nao_vistas`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,3 GB solo para pesos, más memoria para activaciones y tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 0,65 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para fp32 se recomienda al menos 6 GB.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU dedicadas modernas.
- Opciones de despliegue: la API propia de la librería `laya` (`laya.load` y `agente.predict`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acurácia `vistas` | Acurácia `nao_vistas` | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| laya-multilingual-massive-sint-v2-C (este) | 321.908.998 | no disponible | 0,792 | 0,716 | Apache 2.0 | público |
| Synth-NLP/laya-multilingual-massive-real | no disponible | no disponible | 0,889 | 0,728 | no disponible | público (referencia del autor) |
| Brazo B de la pipeline sintética v2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo real supera al brazo C en 9,7 puntos de accuracy en `vistas` y en 1,2 puntos en `nao_vistas`, lo que sugiere que la sustitución de datos reales por sintéticos penaliza especialmente el rendimiento sobre intenciones ya cubiertas en entrenamiento. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con resultado en curso y repositorio declarado privado por el autor; no está validado para producción.
- Solo soporta portugués de Brasil; no se documenta cobertura multilingüe efectiva pese al nombre del checkpoint base.
- El modelo está diseñado exclusivamente para elección entre opciones cerradas; no genera texto libre ni admite instrucciones abiertas.
- La accuracy en `nao_vistas` (0,716) es 17,3 puntos inferior a la de `vistas` (0,792), lo que indica degradación ante escenarios no cubiertos durante el entrenamiento.
- Los pesos publicados corresponden a un segundo entrenamiento, no al original; aunque las métricas coinciden, no se conservan los artefactos del primer entrenamiento.
- Riesgo de sesgo y alucinación: no evaluado en la información disponible; al tratarse de un clasificador de opciones cerradas, el riesgo de alucinación se limita a elegir una etiqueta incorrecta.
- Los datos sintéticos se generaron con Gemma 4 12B y Qwen3.5-9B, por lo que pueden heredar sesgos de esos modelos generadores.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero el estado de investigación del artefacto desaconseja su despliegue sin validación adicional.
- No se documentan requisitos de contexto, límites de longitud de entrada ni comportamiento ante frases fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v2-C
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Modelo de comparación con datos reales: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento sintético: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v2
- Dataset de evaluación: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
