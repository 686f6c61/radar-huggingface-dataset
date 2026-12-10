# ya9919/laya-finance-matched-sft-200k

## Resumen

YN-421m-sft-200k (publicado originalmente como `laya-finance-matched-sft-200k` y antes como `sharp-421m-sft-200k`) es un checkpoint de 421 millones de parámetros desarrollado por el autor `ya9919` en el marco del proyecto S²-MAS, un entorno de simulación multiagente a escala social para estudiar decisiones financieras de hogares. El modelo parte de `convaiinnovations/laya` y se adapta mediante SFT supervisado sobre 200.000 filas del conjunto de decisión financiera, con el objetivo de servir como referencia de presupuesto fijo en la ruta de "encoder option scoring" dentro de la comparativa común del paper.

No es un modelo generativo de texto libre: es un encoder (ModernBERT-large) con una cabeza de decisión de dos capas que puntúa opciones de menús de respuesta en preguntas financieras de tipo encuesta. Dado un estado del hogar, una pregunta y un menú completo de candidatos, el modelo asigna puntuaciones y selecciona una opción. Su relevancia es metodológica: proporciona un punto de comparación reproducible frente a modelos de lenguaje con cabezas de decisión y frente a SFT de decisión por siguiente token.

El checkpoint se seleccionó sobre un conjunto de desarrollo fijo de 20.000 ejemplos y se evalúa sobre un test retenido de 240.458 registros con 119 versiones de pregunta y 8.275 grupos de hogar. La licencia es de investigación controlada y no permite uso comercial ni redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-large) con cabeza de decisión Laya de dos capas |
| Parámetros totales | 421.293.830 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (inferencia reportada en BF16 nativo de PyTorch) |
| Idiomas soportados | Inglés (en) |
| Licencia | S²-MAS Controlled Model Research License v1.2 (solo investigación no comercial, sin redistribución) |
| Formato de pesos | safetensors |
| Modelo base | convaiinnovations/laya |
| Librería | laya |
| Tamaño del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder `answerdotai/ModernBERT-large` y conserva la cabeza de decisión original de Laya de dos capas. La inferencia puntúa conjuntamente el estado completo del hogar, la pregunta y el menú completo de candidatos, y emite una decisión válida entre las opciones definidas. No genera texto: la salida es una puntuación por clase candidata.

El entrenamiento consistió en SFT supervisado sobre 200.000 filas distintas de la partición de entrenamiento de decisión-QA, partiendo del checkpoint oficial `convaiinnovations/laya` ya entrenado en la tarea. La exposición terminal de filas de esta etapa es de 200.000 y la exposición acumulada del checkpoint seleccionado es también de 200.000 filas distintas. La selección del checkpoint se hizo con un conjunto de desarrollo fijo de 20.000 ejemplos, separado del test común. Los datos de decisión provienen de encuestas reales según el paper, aunque los registros de entrenamiento y evaluación no se distribuyen. Este checkpoint es además el padre común de las comparativas emparejadas RLCD200 y CE-continuation.

## Capacidades

- Clasificación de opciones en preguntas financieras de encuesta con menús de candidatos cerrados (por ejemplo, sí/no sobre uso de tarjetas de crédito, cuentas de depósito a la vista, cuentas de valores o depósitos a plazo).
- Puntuación de todas las opciones de un menú, no solo de una respuesta binaria; permite obtener distribuciones sobre clases candidatas.
- Condicionamiento sobre el estado completo del hogar además de la pregunta, requisito explícito para la inferencia.
- Cero decisiones inválidas reportadas en el test común (0 sobre 240.458 registros).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo es un clasificador puntuador, no un agente.
- Capacidades multilingües: limitadas a inglés.
- Capacidades especiales: ninguna más allá de la cabeza de decisión; no hay modo thinking, visión ni audio.

## Casos de uso

- Evaluación comparativa de métodos de decisión financiera: sirve como referencia de presupuesto fijo (200k filas) para medir la ganancia de rutas alternativas como SFT por siguiente token o cabezas de decisión sobre modelos de lenguaje, usando el mismo test de 240.458 registros.
- Simulación de decisiones de hogar en el motor S²-MAS: el checkpoint puede sustituir a la política Fin-Laya completa en experimentos de bajo presupuesto para estudiar consumo, reservas de efectivo y pagos en los 12 millones de agentes sintéticos del paper.
- Clasificación de respuestas de encuesta financiera: dado un estado de hogar y una pregunta con menú cerrado, el modelo selecciona la opción más probable; útil para imputación o enriquecimiento de datos de encuesta.
- Estudio de sensibilidad al presupuesto de datos: al ser el padre común de RLCD200 y CE-continuation, permite aislar el efecto de cada técnica de adaptación manteniendo constante el punto de partida.
- Investigación sobre calibración en decisiones discretas: la métrica question-macro F1 (35,99 %) frente a accuracy (73,88 %) evidencia un desequilibrio de clases útil para estudiar calibración por versión de pregunta.
- Reproducibilidad de resultados del paper: permite a terceros investigadores verificar las cifras reportadas (+13,68 puntos de accuracy con IC 95 % 13,47–13,89) sin acceso a los datos originales.

## Benchmarks y rendimiento

Test común retenido: 240.458 registros QA, 119 versiones de pregunta y 8.275 grupos de hogar. Inferencia en BF16 nativo.

| Checkpoint / referencia | Accuracy (%) | Question-macro F1 (%) | Decisiones inválidas |
|---|---:|---:|---:|
| Este checkpoint | 73,8753 | 35,9949 | 0 |
| Laya nativo original (referencia BF16 emparejada) | 60,1972 | 29,5995 | 0 |

Ganancia relativa al Laya nativo: +13,6781 puntos de accuracy (IC 95 % 13,4662–13,8857) y +6,3953 puntos de question-macro F1 (IC 95 % 5,9603–6,9003). La accuracy pondera cada registro por igual y cuenta las decisiones inválidas como incorrectas; el question-macro F1 promedia sobre todas las clases candidatas definidas por versión de pregunta y luego pondera las 119 versiones por igual.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,9 GB en BF16 para los 421 millones de parámetros, más el overhead de activaciones y del tokenizador; el repo completo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: la model card indica usar la interfaz de inferencia nativa de Laya con la configuración de encoder, tokenizador y cabeza de decisión suministrados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estas herramientas no son aplicables directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy en test común | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| YN-421m-sft-200k (este) | 421 M | No disponible | 73,88 % | S²-MAS v1.2 (solo investigación) | Hugging Face, 21 descargas |
| Laya nativo (`convaiinnovations/laya`) | No disponible | No disponible | 60,20 % | No disponible | Hugging Face |
| Variantes Qwen de presupuesto fijo (5 en el benchmark) | No disponible | No disponible | No disponible | No disponible | No disponibles en la información proporcionada |
| Rutas RLCD200 y CE-continuation (emparejadas) | Derivadas de este checkpoint | No disponible | No disponible | S²-MAS v1.2 | No disponibles en la información proporcionada |

El paper agrupa doce sistemas en seis rutas de modelo de decisión y describe 17 entradas de repositorio: 10 variantes entrenadas con presupuesto fijo (cinco Laya y cinco Qwen), seis entradas de checkpoint/runtime y un alias de compatibilidad. Los resultados individuales de esas variantes no se detallan en la información disponible.

## Limitaciones y advertencias

- El modelo solo emite decisiones sobre menús cerrados de opciones; no genera explicaciones ni texto libre, por lo que no debe presentarse como un asistente financiero conversacional.
- Requiere obligatoriamente un estado de hogar como entrada; sin él, la inferencia no es válida. Los ejemplos de QA de la model card omiten los estados completos.
- El question-macro F1 de 35,99 % es bajo en términos absolutos, lo que indica un rendimiento desigual entre versiones de pregunta y posibles problemas de calibración en clases minoritarias.
- Solo soporta inglés, aunque las preguntas de ejemplo mencionan cuentas en renminbi, lo que sugiere un desajuste entre el idioma de entrenamiento y el dominio de origen de los datos.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí riesgo de decisiones sistemáticamente erróneas en subpoblaciones poco representadas en el conjunto de entrenamiento; no se documentan análisis de sesgo.
- Licencia restrictiva: uso científico no comercial, sin redistribución y sin ingeniería inversa, extracción ni destilación no autorizadas. No apto para producción comercial.
- Los registros de entrenamiento y evaluación no se distribuyen y el acceso a los datos fuente requiere autorización del proveedor.
- El motor GENESE/MAS permanece privado, lo que limita la reproducción completa del entorno de simulación.
- El repositorio tiene 21 descargas y 0 likes; no hay validación independiente de las cifras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/laya-finance-matched-sft-200k
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-421m-sft-200k/blob/main/LICENSE
- Ejemplos de QA en JSON: https://huggingface.co/ya9919/laya-finance-matched-sft-200k/blob/main/qa_examples.json
- Contacto para permisos: yli9919@hku.hk
