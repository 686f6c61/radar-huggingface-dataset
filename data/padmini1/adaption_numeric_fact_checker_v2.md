# Padmini1/adaption_numeric_fact_checker_v2

## Resumen

Numeric Fact-Checker v2 es un adaptador LoRA sobre el modelo base Qwen3-4B-Base, desarrollado por Matam Padmini en el marco de la Adaption Adaptive Intelligence Challenge (diciembre de 2026). El modelo resuelve un problema muy concreto: verificar si una cifra afirmada en un documento es correcta respecto a una fuente tabular o un pasaje de texto, recalculando el valor, emitiendo un veredicto (CORRECT o INCORRECT), clasificando el tipo de error cuando la afirmación es erronea y proporcionando el valor correcto.

El adaptador se entrena con datos sinteticos generados de forma determinista, lo que garantiza etiquetas correctas por construccion. Esta orientado a errores tipicos en informes financieros, facturas y documentos generados por IA: deslizamientos de calculo, porcentajes sobre base incorrecta, redondeos indebidos, confusion entre lakh/crore y millones, valores leidos de la fila equivocada y digitos transpuestos.

Con 4.000 millones de parametros en el modelo base y un adaptador de aproximadamente 0,3 GB, es un modelo ligero que puede desplegarse en GPU de consumo. Su relevancia actual reside en la verificacion automatica de cifras en pipelines de generacion de documentos, donde los errores numericos son frecuentes y costosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | Ingles (declarado); etiqueta multilingual en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parametros. El adaptador se entreno con la herramienta AutoScientist de Adaption. Al fusionarse con el modelo base mediante merge_and_unload, el resultado es un unico modelo denso de 4.000 millones de parametros.

Los datos de entrenamiento consisten en 8.000 ejemplos sinteticos verificados, generados por un script Python determinista (generator.py). Cada tabla fuente, pregunta y valor verdadero se calcula en codigo, y cada afirmacion incorrecta contiene exactamente un error inyectado de tipo conocido, por lo que todas las etiquetas son correctas por construccion. Un verificador independiente (verify.py) rederiva la aritmetica de cada explicacion, comprueba cada operando contra la fuente y valida la firma de cada tipo de error, con 0 problemas en las 8.000 filas de entrenamiento y las 600 de test. La distribucion de etiquetas es 40% afirmaciones correctas y 60% incorrectas, repartidas equitativamente entre los seis tipos de error (800 cada uno). Los documentos cubren resultados trimestrales, tablas de ventas, presupuestos, facturas con GST/VAT/sales tax, intereses de prestamos y EMI, y tablas censales o de encuestas. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Verificacion de afirmaciones numericas contra una tabla o pasaje fuente, con recalculo del valor.
- Emision de veredicto binario (CORRECT o INCORRECT) con formato de salida fijo y estructurado.
- Clasificacion del tipo de error en seis categorias: arithmetic, percentage_base, rounding, unit_scale, wrong_reference y digit_transposition.
- Calculo del valor correcto con unidad.
- Manejo de formatos de escala india (lakh/crore) frente a millones.
- Procesamiento de tablas en Markdown y pasajes cortos de texto.
- Generacion de explicacion del razonamiento antes del veredicto.
- Soporte de conversacion multi-turno via chat template (pipeline text-generation, conversational).
- Capacidades multilingues limitadas: el entrenamiento y la evaluacion son en ingles.

## Casos de uso

- Verificacion de informes financieros trimestrales: el modelo recibe la tabla de resultados y una cifra afirmada en el texto del informe, recalcula el valor y detecta errores de porcentaje o de escala antes de la publicacion.
- Validacion de facturas con impuestos: dada una factura con GST/VAT/sales tax y el total afirmado, comprueba la aritmetica y el tipo de impuesto aplicado, señalando redondeos o bases incorrectas.
- Control de calidad en documentos generados por IA: se inserta como paso de verificacion en pipelines de generacion de texto para detectar cifras alucinadas o mal calculadas antes de entregar el documento.
- Auditoria de tablas de ventas y presupuestos: compara cifras citadas en memorandos con las tablas de origen y detecta valores leidos de la fila equivocada (wrong_reference).
- Verificacion de calculos de prestamos e intereses (EMI): comprueba cuotas, tipos de interes y totales afirmados contra la tabla de amortizacion.
- Normalizacion de escalas en contextos internacionales: detecta confusiones entre lakh/crore y millones en documentos que mezclan convenciones indias y occidentales.
- Extraccion y validacion en encuestas y censos: verifica porcentajes y totales derivados de tablas estadisticas, comprobando la base del porcentaje.

## Benchmarks y rendimiento

Evaluacion sobre 600 afirmaciones reservadas (nunca usadas en entrenamiento), decodificacion greedy, comparando contra Qwen3-4B-Base con instrucciones y tres ejemplos resueltos:

| Metrica | Qwen3-4B-Base (instrucciones + 3 ejemplos) | Este modelo | Cambio |
|---|---|---|---|
| Precision del veredicto (CORRECT vs INCORRECT) | 71,5% | 85,8% | +14,3 |
| Precision del tipo de error (en afirmaciones incorrectas) | 32,8% | 55,6% | +22,8 |
| Precision del valor corregido | 48,7% | 65,3% | +16,6 |
| Tasa de falsa alarma (afirmaciones correctas marcadas) | 35,0% | 16,7% | −18,3 |
| Tasa de omision (afirmaciones erroneas aceptadas) | 24,2% | 12,5% | −11,7 |
| Formato de salida respetado | 98,8% | 100% | |

Desglose por tipo de error (base → este modelo):

| Etiqueta | n | Precision veredicto | Precision tipo de error | Precision valor |
|---|---|---|---|---|
| none (afirmacion correcta) | 240 | 65,0 → 83,3 | – | 65,0 → 83,3 |
| unit_scale | 60 | 46,7 → 100,0 | 36,7 → 95,0 | 20,0 → 76,7 |
| rounding | 60 | 66,7 → 78,3 | 31,7 → 63,3 | 46,7 → 61,7 |
| wrong_reference | 60 | 85,0 → 91,7 | 16,7 → 60,0 | 38,3 → 43,3 |
| digit_transposition | 60 | 75,0 → 83,3 | 0,0 → 36,7 | 45,0 → 56,7 |
| percentage_base | 60 | 95,0 → 98,3 | 83,3 → 50,0 | 46,7 → 48,3 |
| arithmetic | 60 | 86,7 → 73,3 | 28,3 → 28,3 | 30,0 → 33,3 |

La mejora en veredictos es estadisticamente significativa: 112 casos corregidos frente a 26 empeorados (test exacto de McNemar, p ≈ 6 × 10⁻¹⁴), con intervalo bootstrap del 95% para la mejora de +10,7 a +18,0 puntos.

## Requisitos de hardware

- VRAM estimada: el modelo fusionado en fp16 requiere aproximadamente 8 GB; en cuantizacion de 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers con peft (merge_and_unload), vLLM, llama.cpp u Ollama tras conversion a GGUF, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se recomienda decodificacion greedy y permitir unos 400 tokens nuevos por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Numeric Fact-Checker v2 (este) | 4.000 M (base) + LoRA | No disponible | Verificacion numerica especializada | Apache 2.0 | Hugging Face, Kaggle |
| Qwen3-4B-Base | 4.000 M | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4.000 M | No disponible | Modelo generalista con instrucciones | Apache 2.0 | Hugging Face |

La comparativa directa con otros verificadores numericos especializados no esta disponible en la informacion proporcionada. Frente a su modelo base, este adaptador mejora la precision del veredicto en 14,3 puntos y reduce la tasa de falsa alarma en 18,3 puntos en la tarea especifica de verificacion numerica.

## Limitaciones y advertencias

- Debil en errores aritmeticos pequeños: la precision del veredicto en la categoria arithmetic cae del 86,7% (base) al 73,3%, por debajo del modelo base.
- Nombra percentage_base con menos frecuencia que el modelo base (50,0% frente a 83,3%) aunque detecta el 98,3% de esas afirmaciones como incorrectas; el veredicto es fiable pero la clasificacion del tipo de error no.
- Precision limitada en digit_transposition (36,7%) y wrong_reference (60,0%) para la clasificacion del tipo de error.
- Entrenado exclusivamente con datos sinteticos: puede no generalizar bien a documentos reales con formatos, ruido o estructuras no representadas en el generador.
- Idioma: el entrenamiento y la evaluacion son en ingles; el soporte multilingue no esta validado.
- Requiere un formato de prompt estricto (SOURCE, QUESTION, CLAIMED ANSWER) y sin system prompt; desviarse del formato puede degradar el rendimiento.
- Riesgo de alucinacion en la explicacion del razonamiento, aunque el veredicto y el valor correcto se emiten como campos separados y parseables.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base tiene su propia licencia que debe verificarse por separado.
- No se han publicado datos sobre sesgos; al ser un modelo entrenado con datos sinteticos deterministas, el riesgo de sesgo social es bajo, pero no se ha evaluado formalmente.

## Enlaces

- Hugging Face: https://huggingface.co/Padmini1/adaption_numeric_fact_checker_v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de codigo, datos y evaluacion: https://github.com/Padmini-Matam/numeric-fact-checker
- Kaggle: https://www.kaggle.com/models/padminimatam/numeric-fact-checker-qwen3-4b
