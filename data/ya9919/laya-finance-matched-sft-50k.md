# ya9919/laya-finance-matched-sft-50k

## Resumen

Laya-finance-matched-sft-50k (denominación interna YN-421m-sft-50k) es un checkpoint de ajuste supervisado (SFT) construido sobre el modelo base convaiinnovations/laya, un encoder de decisión orientado a preguntas financieras de hogar. Lo desarrolla el autor ya9919 en el marco del proyecto S²-MAS, un framework de simulación multiagente a escala social para estudiar decisiones de consumo, reservas de efectivo y pagos de hogares sintéticos. El modelo no es un generador de texto conversacional: es un encoder con una cabeza de decisión de dos capas que puntúa opciones candidatas dentro de un menú cerrado.

El checkpoint adapta el encoder nativo y su cabeza de decisión original sobre 50.000 filas del particionado de entrenamiento de decisión QA, partiendo del checkpoint oficial de Laya. Su relevancia es metodológica: forma parte de una comparativa de presupuesto fijo entre rutas de decisión (scoring de opciones por encoder, modelos de lenguaje con cabeza aprendida, SFT next-token, clasificación dinámica, encoder multimodal e interfaces de proveedor) sobre un mismo test retenido de 240.458 registros.

Con 421.293.830 parámetros reales en safetensors y un repositorio de 0,8 GB, es un modelo compacto y de uso muy específico. La licencia es restrictiva (solo investigación no comercial, sin redistribución), lo que limita su explotación fuera del ámbito científico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base answerdotai/ModernBERT-large) con cabeza de decisión de dos capas del framework Laya |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; inferencia reportada en BF16 nativo de PyTorch |
| Idiomas soportados | Inglés (en) |
| Licencia | S²-MAS Controlled Model Research License v1.2 (other): uso científico no comercial, sin redistribución |
| Formato de pesos | safetensors |
| Libreria | laya |
| Tamano del repositorio | 0,8 GB |
| Modelo base | convaiinnovations/laya |
| Precision de inferencia reportada | BF16 nativo (PyTorch) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de ModernBERT-large como columna vertebral y conserva la cabeza de decisión de dos capas original de Laya. La inferencia puntúa conjuntamente el estado del hogar, la pregunta y el menú completo de candidatos, y selecciona la opción con mayor puntuación. No genera texto libre: produce una decisión sobre un conjunto cerrado de alternativas, lo que explica que el número de decisiones inválidas sea cero en el test reportado.

El entrenamiento consiste en un SFT sobre 50.000 filas distintas del particionado de decisión QA, con inicialización desde el checkpoint oficial convaiinnovations/laya. La selección del checkpoint se hace con un conjunto de desarrollo fijo de 20.000 ejemplos, y las exposiciones acumuladas a filas coinciden con las 50.000 del presupuesto. El diseño forma parte de un esquema anidado 50k/200k que mide el efecto de la adaptación supervisada con presupuesto pequeño. No se documentan en la información disponible detalles sobre composición del dataset más allá de su origen en encuestas reales, ni sobre uso de RLHF o DPO.

## Capacidades

- Clasificación de decisión financiera de hogar sobre menús cerrados de opciones (por ejemplo, uso de tarjeta de crédito, cuentas de depósito a la vista, cuentas de valores, depósitos a plazo no vencidos).
- Puntuación de opciones candidatas mediante cabeza de decisión, no generación de texto.
- Procesamiento de estado del hogar, pregunta y menú completo de candidatos en una sola pasada de scoring.
- Cobertura de 119 versiones de pregunta en el test común, con clases candidatas definidas por versión.
- Idioma: únicamente inglés.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión, audio ni modo de razonamiento extendido, según la información disponible.
- Salida estructurada como etiqueta de opción; el modelo no produce explicaciones ni justificaciones textuales.

## Casos de uso

- Investigación sobre simulación de hogares sintéticos: el modelo actúa como política de decisión dentro del motor de transición de estados de S²-MAS para evaluar 12 millones de agentes sintéticos en condiciones emparejadas. Es adecuado porque su salida es una decisión discreta y consistente, sin decisiones inválidas en el test.
- Estudio comparativo de rutas de decisión: sirve como representante de la ruta de scoring de opciones por encoder en comparativas de presupuesto fijo frente a modelos de lenguaje con cabeza aprendida o SFT next-token.
- Réplica de encuestas financieras: dado un estado de hogar y un cuestionario con opciones, el modelo predice la respuesta registrada, útil para imputación controlada en entornos de investigación con datos autorizados.
- Evaluación de sesgo y calibración en decisiones de consumo: al puntuar todas las opciones del menú, permite analizar distribuciones de probabilidad por clase y detectar desviaciones sistemáticas en subpoblaciones.
- Docencia y reproducción académica: checkpoint ligero (0,8 GB) que cabe en una GPU de consumo para reproducir los resultados del paper en entornos docentes, siempre bajo la licencia de investigación.
- Generación de datos sintéticos etiquetados para pipelines de simulación: las decisiones del modelo pueden alimentar el motor GENESE/MAS en experimentos de política financiera, dado que el motor es privado y el modelo actúa como sustituto de la política de decisión.
- Análisis de sensibilidad al presupuesto de entrenamiento: al ser la variante de 50k del diseño anidado, permite medir cuánto rinde la adaptación con pocos datos frente a la variante de 200k.

## Benchmarks y rendimiento

Test común retenido: 240.458 registros QA, 119 versiones de pregunta y 8.275 grupos de encuestado/hogar. Selección de checkpoint con datos de desarrollo previos al test.

| Checkpoint / referencia | Accuracy (%) | Question-macro F1 (%) | Decisiones inválidas |
|---|---:|---:|---:|
| Este checkpoint | 72,6942 | 34,8511 | 0 |
| Laya nativo original, referencia BF16 emparejada | 60,1972 | 29,5995 | 0 |

Mejora relativa al nativo: +12,4970 puntos de accuracy (IC 95 %: 12,2933–12,7005) y +5,2516 puntos de question-macro F1 (IC 95 %: 4,8365–5,7448). La accuracy pondera por igual cada registro; las decisiones inválidas cuentan como incorrectas. El question-macro F1 promedia sobre cada clase candidata definida dentro de cada versión de pregunta y luego pondera las 119 versiones por igual.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 0,9 GB para pesos (421 M de parámetros) más activaciones y el menú de candidatos; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU de datacenter (A100, H100) no necesarias; útiles solo para procesar lotes muy grandes en paralelo.
- Despliegue: interfaz de inferencia nativa de Laya con la configuración de encoder, tokenizer y cabeza de decisión suministradas. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Precisión recomendada: BF16 nativo de PyTorch, tal como se reporta en el test.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy en test común | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Laya SFT 50k) | 421 M | No disponible | 72,6942 % | S²-MAS v1.2 (solo investigación) | Hugging Face, 20 descargas |
| Laya nativo (convaiinnovations/laya) | No disponible | No disponible | 60,1972 % | No disponible | Hugging Face |
| Variantes Qwen del benchmark S²-MAS (5 variantes de presupuesto fijo) | No disponible | No disponible | No disponible en esta ficha | No disponible | Repositorios del proyecto |

La información disponible no detalla los resultados individuales de las variantes Qwen ni de las demás rutas de decisión, por lo que la comparativa cuantitativa completa no puede reproducirse aquí. El paper S²-MAS contiene la comparación completa de las seis rutas.

## Limitaciones y advertencias

- Licencia estrictamente restrictiva: uso científico no comercial, sin redistribución y sin ingeniería inversa, extracción o destilación no autorizadas. No apta para producción comercial sin permiso explícito (contacto: yli9919@hku.hk).
- Solo inglés; no soporta otros idiomas.
- No es un modelo generativo: no responde preguntas abiertas ni produce texto libre, solo etiquetas de opción sobre menús predefinidos.
- Requiere proporcionar el estado del hogar en la inferencia; sin él, las predicciones no son válidas.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de decisión incorrecta en estados de hogar fuera de la distribución de entrenamiento.
- Los registros de entrenamiento y evaluación no se distribuyen; el acceso a los datos de origen requiere autorización del proveedor.
- El motor GENESE/MAS es privado, lo que limita la reproducibilidad completa del pipeline de simulación.
- El question-macro F1 de 34,85 % indica un rendimiento moderado en clases poco frecuentes; la accuracy agregada oculta ese desequilibrio.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de encuestas reales, puede heredar sesgos de la muestra original.
- Repositorio con 20 descargas y 0 likes: validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/laya-finance-matched-sft-50k
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-421m-sft-50k/blob/main/LICENSE
- Ejemplos QA en JSON: qa_examples.json (referenciado en la model card del repositorio)
- Encoder base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
