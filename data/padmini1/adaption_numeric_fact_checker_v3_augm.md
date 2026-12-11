# Padmini1/adaption_numeric_fact_checker_v3_augm

## Resumen

Numeric Fact-Checker v3 es un adaptador LoRA sobre el modelo base Qwen3-4B-Base, desarrollado por Matam Padmini para el reto Adaptive Intelligence Challenge de Adaption (diciembre de 2026). Su propósito es verificar afirmaciones numéricas contra una tabla o pasaje fuente: recibe la fuente, una pregunta y una respuesta propuesta, recalcula la cifra, dictamina si la afirmación es correcta, identifica el tipo de error si la hay y proporciona el valor correcto. Está orientado a errores habituales en informes financieros, estadísticas oficiales, facturas y documentos generados por IA: fallos de cálculo, porcentajes sobre bases equivocadas, redondeos incorrectos, confusión entre lakh/crore y millones, valores leídos de filas o columnas erróneas y dígitos intercambiados.

El modelo se distribuye como adaptador PEFT (LoRA con r = 64 y alpha = 128) sobre Qwen3-4B-Base, con un tamaño de repositorio de aproximadamente 0,5 GB. Está pensado para ejecutarse en una única GPU de consumo, lo que lo hace adecuado para pipelines de verificación en producción con requisitos de hardware modestos.

La relevancia actual radica en su enfoque especializado: en lugar de un modelo generalista, ofrece una tarea acotada con métricas detalladas de precisión por tipo de error, y un script complementario de verificación aritmética (`calc_check.py`) que corrige los fallos de cálculo del propio modelo mediante aritmética exacta, elevando la precisión de dictamen hasta el 93-96 % en los conjuntos de prueba publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) con adaptador LoRA (r = 64, alpha = 128) |
| Parametros totales | 4B (modelo base); adaptador LoRA de ~0,5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh, multilingual (segun tags del repositorio); model card solo declara en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) con rango 64 y alpha 128 aplicado sobre Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó con la herramienta AutoScientist de Adaption, según indica la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no reside en la arquitectura del modelo base, sino en el enfoque de la tarea y en el ecosistema de evaluación: el modelo se entrena para producir un dictamen estructurado (correcto/incorrecto), una etiqueta de tipo de error y un valor corregido. Además, el repositorio incluye `calc_check.py`, un verificador aritmético externo que reejecuta cada paso del cálculo del modelo con aritmética exacta y corrige el resultado cuando detecta un desliz, usando únicamente el prompt y la salida del modelo, sin clave de respuestas. Esta combinación modelo + verificador es la configuración recomendada por el autor.

## Capacidades

- Verificación de afirmaciones numéricas contra una tabla o pasaje fuente: dictamina si la cifra es correcta o incorrecta.
- Clasificación del tipo de error: `unit_scale`, `rounding`, `percentage_base`, `wrong_reference`, `digit_transposition`, `arithmetic` y `none` (afirmación correcta).
- Cálculo del valor corregido cuando la afirmación es errónea.
- Manejo de formatos numéricos indios (lakh/crore) y su conversión a millones.
- Procesamiento de tablas en múltiples layouts: separadas por tabulaciones, alineadas por espacios, transpuestas, en formato de pasaje, con títulos eliminados o unidades desplazadas a una nota.
- Generación de texto conversacional y razonamiento numérico paso a paso.
- Capacidades multilingües limitadas según los tags (en, zh, multilingual), aunque la model card solo declara inglés.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Verificación de informes financieros: el modelo recibe una tabla de resultados trimestrales y una afirmación como "el margen neto fue del 12,3 %", recalcula la cifra y detecta si el porcentaje se calculó sobre la base equivocada o si el redondeo es incorrecto. Es adecuado por su entrenamiento específico en errores de `percentage_base` y `rounding`.
- Auditoría de estadísticas oficiales: para validar cifras publicadas por organismos como RBI, PIB/MoSPI o Economic Survey, el modelo contrasta la afirmación con la tabla fuente y señala confusiones entre lakh/crore y millones, un tipo de error en el que alcanza un 98,3 % de precisión de dictamen en el conjunto generado.
- Revisión de facturas y documentos contables: dado un desglose de partidas y un total afirmado, el modelo comprueba la aritmética y detecta dígitos intercambiados o valores leídos de la fila equivocada.
- Control de calidad de documentos generados por IA: integrado como paso de verificación en pipelines de generación, el modelo marca afirmaciones numéricas no respaldadas por la fuente antes de la publicación, reduciendo el riesgo de alucinaciones numéricas.
- Validación de respuestas en sistemas de preguntas y respuestas sobre datos tabulares: el modelo actúa como verificador posterior, comparando la respuesta del sistema con la tabla de referencia y devolviendo el valor correcto si hay discrepancia.
- Verificación en entornos con recursos limitados: al ser un adaptador de 0,5 GB sobre un modelo de 4B, puede desplegarse en una única GPU de consumo, lo que permite ejecutar la verificación en local o en entornos de borde sin depender de APIs externas.
- Análisis de prensa económica: para contrastar notas de prensa con las tablas publicadas, el modelo identifica valores leídos de la referencia equivocada (`wrong_reference`), un tipo de error en el que mejora del 16,7 % al 78,3 % de precisión de clasificación respecto al modelo base.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo base (con instrucciones y tres ejemplos resueltos) frente a v2 y v3 (solo con la pregunta). Decodificación greedy, evaluación automática con `eval_core.py`.

| Conjunto de prueba | Métrica | Qwen3-4B-Base | v2 | v3 (este modelo) |
|---|---|---|---|---|
| Generated (600 afirmaciones) | Precisión de dictamen | 71,5 % | 85,8 % | 87,0 % |
| | Precisión de tipo de error | 32,8 % | 55,6 % | 74,7 % |
| | Precisión de valor corregido | 48,7 % | 65,3 % | 70,0 % |
| | Falsas alarmas ↓ | 35,0 % | 16,7 % | 14,6 % |
| | Omisiones ↓ | 24,2 % | 12,5 % | 11,9 % |
| New layouts (600 afirmaciones) | Precisión de dictamen | 80,0 % | 85,8 % | 89,8 % |
| | Precisión de tipo de error | 36,9 % | 55,3 % | 73,9 % |
| | Precisión de valor corregido | 57,2 % | 65,0 % | 70,7 % |
| | Falsas alarmas ↓ | 22,9 % | 18,3 % | 12,1 % |
| | Omisiones ↓ | 17,8 % | 11,4 % | 8,9 % |
| Real-world (26 afirmaciones) | Precisión de dictamen | 80,8 % | 88,5 % | 88,5 % |
| | Precisión de tipo de error | 42,9 % | 57,1 % | 64,3 % |
| | Precisión de valor corregido | 73,1 % | 65,4 % | 76,9 % |
| | Falsas alarmas ↓ | 8,3 % | 16,7 % | 0,0 % |
| | Omisiones ↓ | 28,6 % | 7,1 % | 21,4 % |

Con el verificador aritmético (`calc_check.py`) añadido:

| Conjunto de prueba | Dictamen | Tipo de error | Valor corregido | Falsas alarmas ↓ | Omisiones ↓ |
|---|---|---|---|---|---|
| Generated (600) | 87,0 → 93,0 | 74,7 → 78,3 | 70,0 → 86,7 | 14,6 → 6,2 | 11,9 → 7,5 |
| New layouts (600) | 89,8 → 94,3 | 73,9 → 77,2 | 70,7 → 86,8 | 12,1 → 5,4 | 8,9 → 5,8 |
| Real-world (26) | 88,5 → 96,2 | 64,3 → 71,4 | 76,9 → 92,3 | 0,0 → 0,0 | 21,4 → 7,1 |

Resultados por tipo de error en el conjunto generado (base → v3), precisión de dictamen:

| Etiqueta | n | Dictamen | Tipo de error | Valor |
|---|---|---|---|---|
| `none` (correcta) | 240 | 65,0 → 85,4 | – | 65,0 → 85,4 |
| `unit_scale` | 60 | 46,7 → 98,3 | 36,7 → 98,3 | 20,0 → 80,0 |
| `rounding` | 60 | 66,7 → 85,0 | 31,7 → 81,7 | 46,7 → 70,0 |
| `percentage_base` | 60 | 95,0 → 91,7 | 83,3 → 85,0 | 46,7 → 50,0 |
| `wrong_reference` | 60 | 85,0 → 90,0 | 16,7 → 78,3 | 38,3 → 48,3 |
| `digit_transposition` | 60 | 75,0 → 81,7 | 0,0 → 53,3 | 45,0 → 58,3 |
| `arithmetic` | 60 | 86,7 → 81,7 | 28,3 → 51,7 | 30,0 → 51,7 |

Los tests de McNemar pareados confirman que la mejora sobre el modelo base es significativa en los conjuntos de 600 filas (dictamen p ≈ 9 × 10⁻¹⁵ en generado; p ≈ 3 × 10⁻⁸ en nuevos layouts). La mejora de v3 sobre v2 en dictamen no es significativa en el conjunto generado (p = 0,44), pero sí en nuevos layouts (p = 0,003) y en tipo de error y valor corregido en ambos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B en precisión de 16 bits requiere del orden de 8-10 GB de VRAM para pesos y overhead, y menos de 4 GB en cuantización de 4 bits, aunque estas cifras no están confirmadas en la documentación del modelo.
- GPU recomendadas: el autor indica que funciona en "una única GPU gratuita", lo que sugiere GPUs de consumo como RTX 3090, RTX 4090 o instancias gratuitas de T4 en entornos cloud. No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, según la afirmación del autor de que se ejecuta en una sola GPU gratuita.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-4B-Base, puede cargarse con la librería `peft` y `transformers`. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de verificación numérica especializada en la documentación proporcionada. La comparativa más directa disponible es con su propio modelo base y la versión anterior:

| Modelo | Parámetros | Contexto | Dictamen (Generated) | Tipo de error (Generated) | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Base (con few-shot) | 4B | No disponible | 71,5 % | 32,8 % | Apache 2.0 |
| Numeric Fact-Checker v2 | 4B + LoRA | No disponible | 85,8 % | 55,6 % | Apache 2.0 |
| Numeric Fact-Checker v3 | 4B + LoRA | No disponible | 87,0 % | 74,7 % | Apache 2.0 |
| v3 + calc_check | 4B + LoRA + verificador | No disponible | 93,0 % | 78,3 % | Apache 2.0 |

## Limitaciones y advertencias

- El propio modelo comete errores aritméticos: la model card reconoce que a veces plantea bien el cálculo pero escribe un resultado incorrecto (por ejemplo, `(812.9 - 728.6) / 812.9 x 100 = 10.4098 %` cuando el valor real es 10.3703 %). Se recomienda usar siempre junto con `calc_check.py`.
- Los errores aritméticos pequeños siguen siendo el punto más débil: en el conjunto generado, la precisión de dictamen para la etiqueta `arithmetic` baja de 86,7 % (base) a 81,7 % (v3), y la de tipo de error solo alcanza el 51,7 %.
- El conjunto de prueba real-world es muy pequeño (26 afirmaciones), por lo que sus diferencias no son estadísticamente significativas y deben interpretarse como una comprobación de cordura, no como evidencia robusta.
- La model card solo declara inglés como idioma; los tags del repositorio incluyen zh y multilingual, pero no se documenta el rendimiento en otros idiomas.
- No se documentan sesgos conocidos, riesgos de alucinación general ni limitaciones de contexto en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B-Base, también Apache 2.0.
- El modelo está especializado en verificación numérica; no debe esperarse un rendimiento generalista en otras tareas de generación de texto.
- No se documenta el comportamiento del modelo ante tablas con formatos muy alejados de los vistos en entrenamiento, más allá de los conjuntos "new layouts" evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Padmini1/adaption_numeric_fact_checker_v3_augm
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de código, datos y evaluación: https://github.com/Padmini-Matam/numeric-fact-checker
- Script de verificación aritmética: https://github.com/Padmini-Matam/numeric-fact-checker/blob/main/calc_check.py
- Modelo en Kaggle: https://www.kaggle.com/models/padminimatam/numeric-fact-checker-qwen3-4b
