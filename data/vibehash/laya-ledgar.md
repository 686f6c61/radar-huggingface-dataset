# VibeHash/laya-ledgar

## Resumen

laya-ledgar es un modelo de clasificación de texto especializado en derecho contractual, desarrollado por VibeHash como un fine-tune del modelo base Laya de convaiinnovations. Su tarea concreta es asignar a un párrafo de un contrato una de las 100 categorías de provisiones definidas en la tarea LEDGAR del benchmark LexGLUE: ley aplicable, indemnización, confidencialidad, terminación y 96 tipos más. El modelo está entrenado sobre provisiones extraídas de contratos reales presentados ante la SEC de Estados Unidos.

El modelo tiene 421 millones de parámetros, lo que lo sitúa por encima de los modelos BERT-style evaluados originalmente en LexGLUE (110-149 millones), y está diseñado con un enfoque explícito en la calibración de la confianza. Esto permite aplicar selective prediction: el modelo etiqueta automáticamente solo las provisiones en las que su confianza supera un umbral preajustado (0.9806) y deriva el resto a un revisor humano junto con su mejor predicción.

La relevancia de este modelo radica en que no solo compite en métricas de clasificación (87.0 micro-F1, 81.4 macro-F1 en el test de LEDGAR), sino que añade una capa de confianza calibrada (ECE de 0.042) que los modelos comparables de LexGLUE no ofrecen. Está publicado con licencia Apache 2.0, solo en inglés, y pensado como herramienta de triaje documental, no como asesoramiento legal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de convaiinnovations/laya) |
| Parámetros totales | 421.293.830 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 768 tokens (481 disponibles para la provisión tras reservar 286 para las 100 opciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Laya (convaiinnovations/laya), un modelo de 421 millones de parámetros. La información disponible no detalla la arquitectura interna del modelo base (si es transformer denso, híbrido u otra variante), por lo que este dato se marca como no disponible. El fine-tune se realizó sobre la tarea LEDGAR del dataset LexGLUE (coastalcph/lex_glue, configuración ledgar), que contiene provisiones contractuales de contratos presentados ante la SEC de Estados Unidos, clasificadas en 100 categorías.

El entrenamiento se ejecutó en una única RTX 4070 SUPER entre el 18 y el 19 de noviembre de 2026, con una sola semilla (seed 0). No se menciona el uso de RLHF ni DPO; se trata de un ajuste supervisado de clasificación. La innovación técnica destacable es el tratamiento de la calibración: el autor reporta un ECE de 0.042 frente al 0.416 del Laya sin ajustar, y un umbral de selective prediction de 0.9806 ajustado sobre 2.000 provisiones de entrenamiento no vistas por el modelo, con el objetivo de alcanzar un 99% de acierto entre las respuestas que superan el umbral. El modelo reserva 286 de sus 768 tokens para representar las 100 opciones de clasificación, dejando 481 tokens para el texto de la provisión.

## Capacidades

- Clasificación de provisiones contractuales en 100 categorías (ley aplicable, indemnización, confidencialidad, terminación, definiciones, etc.).
- Salida de probabilidad calibrada para cada una de las 100 categorías en un único forward pass.
- Selective prediction: etiquetado automático de las provisiones con confianza superior al umbral (0.9806) y derivación del resto a revisión humana.
- Confianza calibrada utilizable para priorizar revisión (ECE de 0.042).
- Procesamiento de provisiones de hasta 481 tokens; las más largas se truncan y solo se lee su inicio.
- Inferencia rápida: mediana de 22 ms por provisión individual y unos 19 ms por provisión en lotes de 32.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de contratos en despachos jurídicos: el modelo clasifica automáticamente las provisiones de un contrato por tipo y deriva solo las de baja confianza a un abogado, reduciendo el tiempo de revisión manual. Con un umbral de 0.9806 etiqueta por sí solo el 36,4% de las provisiones con un 98,4% de acierto.
- Construcción de índices y bases de datos contractuales: permite etiquetar grandes volúmenes de contratos de la SEC por tipo de provisión para facilitar búsquedas y análisis posteriores, gracias a su throughput de aproximadamente 19 ms por provisión en lotes.
- Extracción de cláusulas críticas en due diligence: identificación automatizada de provisiones de indemnización, terminación o ley aplicable en procesos de fusión y adquisición, con revisión humana concentrada en los casos dudosos.
- Control de calidad de plantillas contractuales: comparación de contratos nuevos contra plantillas estándar para detectar qué tipos de provisión están presentes o ausentes en cada documento.
- Automatización de flujos de revisión con confianza: integración en pipelines donde el modelo actúa como primer filtro y solo escala a revisión humana las provisiones por debajo del umbral, con la mejor predicción adjunta para acelerar la decisión del revisor.
- Análisis de riesgo contractual a escala: clasificación masiva de carteras de contratos para cuantificar la presencia de cláusulas de indemnización, confidencialidad o ley aplicable por contraparte o tipo de acuerdo.
- Enrutamiento documental: asignación automática de fragmentos de contratos a los equipos o sistemas correspondientes según el tipo de provisión detectado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test set completo de LEDGAR (10.000 provisiones), una semilla, sin selección sobre validación:

| Métrica | Laya sin ajustar | laya-ledgar |
|---|---|---|
| Micro-F1 (aciertos sobre 10.000) | 3.912 (39,1%) | 8.700 (87,0%) |
| Intervalo de confianza al 95% (micro-F1) | 38,2-40,1% | 86,3-87,6% |
| Macro-F1 | 0,312 | 0,814 |
| Confianza media declarada | 0,807 | 0,907 |
| Error de calibración (ECE, 15 bins) | 0,416 | 0,042 |

Resultados de selective prediction con umbral 0.9806 (ajustado sobre 2.000 provisiones de entrenamiento no vistas):

| Umbral / criterio | Cobertura | Acierto entre las etiquetadas |
|---|---|---|
| Umbral 0.9806 (config del modelo) | 36,4% (3.639 de 10.000) | 98,4% (3.582 de 3.639) |
| Corte al 95% elegido sobre el test (optimista) | 76,0% | 95% |
| Corte al 98% elegido sobre el test (optimista) | 44,2% | 98% |
| Corte al 99% elegido sobre el test (optimista) | 21,7% | 99% |

Comparación con resultados publicados en LexGLUE (Chalkidis et al. 2022, Tabla 3, test set, mejor de cinco semillas):

| Modelo | Micro-F1 | Macro-F1 |
|---|---|---|
| TF-IDF SVM | 87,0 | 81,4 |
| BERT | 87,6 | 81,8 |
| Legal-BERT | 88,2 | 83,0 |
| CaseLaw-BERT | 88,3 | 83,0 |
| RoBERTa-large (Tabla 8) | 88,6 | 83,6 |
| laya-ledgar (una semilla) | 87,0 | 81,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 421 millones de parámetros en fp32 se requieren aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y de las 100 opciones de clasificación.
- GPU recomendadas: el autor reporta entrenamiento e inferencia en una RTX 4070 SUPER (12 GB), por lo que cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí; el autor valida RTX 4070 SUPER y es previsible que funcione en GPUs con 8 GB o más, aunque este dato no se confirma en la información disponible.
- Opciones de despliegue: la librería oficial es `laya` (versión 0.4.31), con carga mediante `laya.load(REPO)` y pesos en safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 22 ms por provisión individual (percentil 95 de 26 ms) y aproximadamente 19 ms por provisión en lotes de 32, medidos en una GPU inactiva. El autor advierte que `eval.json` registra 47 ms por provisión cuando la GPU estaba ocupada con otro proceso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Micro-F1 / Macro-F1 (LEDGAR) | Confianza calibrada | Licencia |
|---|---|---|---|---|---|
| laya-ledgar | 421 M | 768 tokens (481 para el texto) | 87,0 / 81,4 | Sí (ECE 0,042) | Apache 2.0 |
| TF-IDF SVM (LexGLUE) | no disponible | no disponible | 87,0 / 81,4 | No | no disponible |
| BERT (LexGLUE) | 110-149 M | hasta 512 tokens | 87,6 / 81,8 | No | no disponible |
| Legal-BERT (LexGLUE) | 110-149 M | hasta 512 tokens | 88,2 / 83,0 | No | no disponible |
| CaseLaw-BERT (LexGLUE) | 110-149 M | hasta 512 tokens | 88,3 / 83,0 | No | no disponible |
| RoBERTa-large (LexGLUE) | no disponible | hasta 512 tokens | 88,6 / 83,6 | No | no disponible |

laya-ledgar iguala al SVM en ambas métricas y queda entre 0,6 y 1,6 puntos por debajo de los modelos BERT-style en micro-F1 y entre 0,4 y 2,2 en macro-F1. Su ventaja diferencial es la calibración de la confianza y el umbral de selective prediction, que LexGLUE no evalúa.

## Limitaciones y advertencias

- No es asesoramiento legal: indica qué tipo de provisión es un párrafo, no si es justa, válida o estándar.
- Riesgo de confusión entre tipos casi idénticos: "applicable laws" solo acierta 10 de 53 veces (18,9%), "indemnity" 14 de 29 (48,3%) y "venues" 8 de 20 (40%); las categorías genéricas ("general", "agreements", "miscellaneous") rondan el 53-54% de acierto.
- El modelo es ligeramente sobreconfiado: declara 0,907 de media y acierta el 87,0%; las provisiones puntuadas entre 0,95 y 0,98 aciertan el 93,8% y las de 0,98 o más el 98,4%.
- El umbral de selective prediction (0.9806) se ajustó sobre 2.000 provisiones de entrenamiento; el propio autor señala que los cortes elegidos sobre el test (95%, 98%, 99%) son optimistas para provisiones nuevas.
- Contaminación por duplicados: 282 de las 10.000 provisiones del test aparecen literalmente en el entrenamiento (acierto del 97,9% en ellas frente al 86,7% en las 9.718 restantes).
- Truncamiento: 253 provisiones del test (2,5%) superan los 481 tokens disponibles y solo se lee su inicio.
- Solo inglés; no soporta otros idiomas.
- Un solo fine-tune con una sola semilla, sin selección sobre validación, lo que limita la robustez de la comparación con los resultados de LexGLUE (mejor de cinco semillas).
- No dispone de tool calling, agentes, visión ni otras capacidades generativas; es exclusivamente un clasificador.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-ledgar
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset LexGLUE: https://huggingface.co/datasets/coastalcph/lex_glue
- Sitio del autor: https://vibehash.org
- Paper de LexGLUE (Chalkidis et al. 2022): no disponible en la información proporcionada
