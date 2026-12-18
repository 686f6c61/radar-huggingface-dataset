# VibeHash/laya-ledgar

## Resumen

laya-ledgar es un modelo de clasificacion de texto afinado sobre Laya (convaiinnovations/laya) para etiquetar provisiones contractuales dentro de las 100 categorias del conjunto de datos LEDGAR, parte del benchmark legal LexGLUE. Lo desarrolla VibeHash y esta pensado para el analisis de contratos presentados ante la SEC de Estados Unidos. El modelo asigna una probabilidad a cada una de las 100 etiquetas en un unico pase hacia delante y, a diferencia de la mayoria de clasificadores legales publicados, su salida esta calibrada: el autor reporta un error de calibracion esperado (ECE) de 0.0418, lo que permite usar umbrales de confianza para derivar automaticamente las predicciones seguras y enviar el resto a revision humana.

Con 421 millones de parametros, un contexto de 768 tokens y licencia Apache-2.0, laya-ledgar alcanza un micro-F1 de 87.0 y un macro-F1 de 81.4 en el conjunto de test de LEDGAR, empatando con el SVM TF-IDF de referencia de LexGLUE pero por detras de los modelos BERT-style (Legal-BERT, CaseLaw-BERT, RoBERTa-large) en 0.6 a 1.6 puntos de micro-F1. Su valor diferencial no es el rendimiento bruto, sino la confianza calibrada y el umbral de selective prediction (0.9806) que permite etiquetar automaticamente el 36.4% de las provisiones con un 98.4% de acierto.

Es relevante ahora porque la clasificacion de clausulas contractuales a escala es una tarea de alto volumen en legal tech, compliance y due diligence, y la mayoria de los modelos publicados no ofrecen probabilidades fiables para automatizar el triaje con garantias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de Laya, transformer; detalles de Laya no especificados en la informacion disponible) |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 768 tokens (286 reservados a las 100 etiquetas, 481 para la provision) |
| Tipos de cuantizacion | BF16 y Q8_0 (GGUF); pesos originales en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo VibeHash/laya-ledgar-GGUF) |

## Arquitectura y entrenamiento

laya-ledgar es un fine-tune de convaiinnovations/laya, un modelo de 421 millones de parametros. La informacion disponible no detalla la arquitectura interna de Laya (si es un transformer encoder, decoder o hibrido), solo que la libreria de inferencia es `laya` y que el modelo consume 768 tokens por ejemplo, de los cuales 286 se emplean para representar las 100 opciones de etiqueta y 481 para el texto de la provision.

El entrenamiento se realizo sobre el conjunto de datos LEDGAR (config `ledgar` de `coastalcph/lex_glue`), compuesto por provisiones de contratos reales presentados ante la SEC. El autor indica un unico fine-tune con semilla 0, ejecutado en una RTX 4070 SUPER entre el 18 y el 19 de noviembre de 2026. El umbral de selective prediction (0.9806) se ajusto sobre 2.000 provisiones de entrenamiento que el modelo nunca vio durante el fine-tune, aplicando la regla propia de Laya para alcanzar un 99% de acierto entre las respuestas por encima del umbral. No se menciona el uso de RLHF, DPO ni datos adicionales fuera de LEDGAR.

La innovacion tecnica destacable es la calibracion de la confianza y la integracion de un umbral de selective prediction en la configuracion del modelo, algo que LexGLUE no evalua en sus benchmarks publicados.

## Capacidades

- Clasificacion de provisiones contractuales en 100 categorias (governing law, indemnification, confidentiality, termination, etc.) en un unico pase hacia delante.
- Salida de probabilidad calibrada por cada una de las 100 etiquetas.
- Selective prediction: con el umbral 0.9806, etiqueta automaticamente el 36.4% de las provisiones con un 98.4% de acierto y deriva el resto a revision humana con la mejor prediccion del modelo.
- Procesamiento de provisiones en ingles procedentes de contratos reales de la SEC.
- Capacidad de procesar lotes (batch de 32) con un rendimiento de aproximadamente 19 ms por provision.
- No se mencionan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; el modelo es exclusivamente de clasificacion.

## Casos de uso

- Triaje de contratos en due diligence: el modelo clasifica automaticamente las provisiones de un lote de contratos y, usando el umbral 0.9806, marca sin intervencion humana el 36.4% de las provisiones con un 98.4% de acierto, reduciendo la carga de revision manual.
- Revision legal asistida: las provisiones por debajo del umbral se envian a un revisor junto con la mejor prediccion del modelo, lo que acelera la revision y reduce el tiempo de clasificacion manual.
- Control de cumplimiento normativo: permite localizar rapidamente clausulas de indemnizacion, confidencialidad o ley aplicable en contratos registrados ante la SEC para auditorias o analisis de riesgo.
- Extraccion de metadatos contractuales: como paso previo a pipelines de extraccion de informacion, el modelo etiqueta cada parrafo con su tipo de provision para indexar y buscar contratos por categoria.
- Analisis de carteras de contratos: con un rendimiento de unos 19 ms por provision en lotes de 32, puede procesar decenas de miles de provisiones en minutos sobre una sola GPU consumer.
- Integracion en herramientas de legal tech: el modelo puede desplegarse via llama.cpp (endpoint `/v1/systemone`) sin dependencias de Python, lo que facilita su integracion en productos de gestion contractual.
- Filtrado previo a revision humana en flujos de compliance: las provisiones con alta confianza se archivan automaticamente y solo las dudosas consumen tiempo de abogados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de LEDGAR (10.000 provisiones, semilla 0, sin seleccion de semilla):

| Metrica | Laya sin afinar | laya-ledgar |
|---|---|---|
| Micro-F1 (igual a accuracy) | 39.1% (3.912/10.000) | 87.0% (8.700/10.000) |
| Intervalo de confianza al 95% | 38.2-40.1% | 86.3-87.6% |
| Macro-F1 | 0.312 | 0.814 |
| Confianza media declarada | 0.807 | 0.907 |
| Error de calibracion (ECE, 15 bins) | 0.416 | 0.0418 |

Resultados de selective prediction con el umbral 0.9806 aplicado una vez al test:

| Cobertura | Provisiones etiquetadas | Acierto |
|---|---|---|
| Umbral 0.9806 (ajustado en 2.000 provisiones de entrenamiento) | 36.4% (3.639/10.000) | 98.4% (3.582/3.639) |
| Umbral ajustado sobre el propio test (optimista) | 76.0% | 95% |
| Umbral ajustado sobre el propio test (optimista) | 44.2% | 98% |
| Umbral ajustado sobre el propio test (optimista) | 21.7% | 99% |

Comparacion con resultados publicados en LexGLUE (Chalkidis et al. 2022, Tabla 3, test set, mejor de cinco semillas):

| Modelo | Micro-F1 | Macro-F1 |
|---|---|---|
| SVM TF-IDF | 87.0 | 81.4 |
| BERT | 87.6 | 81.8 |
| Legal-BERT | 88.2 | 83.0 |
| CaseLaw-BERT | 88.3 | 83.0 |
| RoBERTa-large (Tabla 8) | 88.6 | 83.6 |
| laya-ledgar (una semilla, sin seleccion) | 87.0 | 81.4 |

Notas del autor sobre el rendimiento: en las 282 provisiones del test que aparecen literalmente en el entrenamiento (boilerplate repetido), el acierto es del 97.9%; en las otras 9.718 es del 86.7%. En las 253 provisiones mas largas que el limite de 481 tokens (2.5% del test), el modelo solo lee el inicio y acierta el 88.1%. Las categorias mas debiles son tipos casi identicos y comodines: Applicable laws (18.9%, 10 de 53), Indemnity (48.3%, 14 de 29), Venues (40%, 8 de 20), General (54.2% de 203), Agreements (54.2%) y Miscellaneous (53.2%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 421 millones de parametros, en BF16 rondaria los 0.85 GB de pesos y en Q8_0 aproximadamente 0.45 GB, mas overhead de contexto y activaciones.
- GPU recomendadas: el autor entreno el modelo en una RTX 4070 SUPER; para inferencia cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: llama.cpp mediante el endpoint `/v1/systemone` usando el repo GGUF (BF16 y Q8_0), con el comando `llama-server -hf VibeHash/laya-ledgar-GGUF:Q8_0 -c 4096 -b 4096 -ub 4096`; tambien disponible en safetensors con la libreria `laya`.
- Latencia y throughput: 22 ms de mediana y 26 ms en el percentil 95 para una provision aislada; aproximadamente 19 ms por provision en lotes de 32 (medido en una GPU ociosa con el codigo de timing del scorer; `eval.json` registra 47 ms para una provision aislada medida con la GPU ocupada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Micro-F1 / Macro-F1 (LEDGAR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-ledgar | 421 M | 768 tokens | 87.0 / 81.4 | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| BERT | 110-149 M | 512 tokens | 87.6 / 81.8 | Apache-2.0 (BERT) | Hugging Face |
| Legal-BERT | 110-149 M | 512 tokens | 88.2 / 83.0 | Apache-2.0 | Hugging Face |
| CaseLaw-BERT | 110-149 M | 512 tokens | 88.3 / 83.0 | no disponible en la informacion | Hugging Face |
| RoBERTa-large | no disponible en la informacion | 512 tokens | 88.6 / 83.6 | MIT (RoBERTa) | Hugging Face |
| SVM TF-IDF | no aplica | no aplica | 87.0 / 81.4 | no aplica | implementacion propia |

laya-ledgar empata con el SVM TF-IDF en ambas metricas y queda por detras de los modelos BERT-style en 0.6 a 1.6 puntos de micro-F1 y 0.4 a 2.2 de macro-F1, segun los datos del propio autor. Su ventaja frente a todos ellos es la calibracion de la confianza (ECE 0.0418) y el umbral de selective prediction, que LexGLUE no evalua. Los modelos BERT-style tienen entre 110 y 149 millones de parametros, frente a los 421 millones de laya-ledgar.

## Limitaciones y advertencias

- Es una ayuda de clasificacion, no asesoramiento legal: indica el tipo de provision, no si es justa, valida o estandar.
- El modelo es ligeramente sobreconfiado: declara 0.907 de confianza media y acierta el 87.0%; las provisiones con puntuacion 0.95-0.98 aciertan el 93.8% y las de 0.98 o mas el 98.4%.
- Debilidad en tipos casi identicos y comodines: Applicable laws (18.9%), Indemnity (48.3%), Venues (40%), General (54.2%), Agreements (54.2%) y Miscellaneous (53.2%). Los errores mas frecuentes son Definitions por Defined terms (37), Applicable laws por Governing laws (35), Tax withholdings por Withholdings (20) y Waivers y No waivers entre si (20 y 19).
- Contexto limitado a 768 tokens, de los cuales solo 481 son para la provision; el 2.5% de las provisiones del test son mas largas y el modelo solo lee su inicio.
- El conjunto de test contiene 282 provisiones que aparecen literalmente en el entrenamiento (boilerplate); se dejan dentro como en el split oficial, lo que infla ligeramente la metrica global (97.9% de acierto en esas frente a 86.7% en el resto).
- El resultado del modelo procede de una unica semilla sin seleccion, a diferencia de los resultados publicados de LexGLUE (mejor de cinco semillas); el autor indica que su numero viene de un test leido dos veces.
- Solo soporta ingles.
- El umbral de selective prediction (0.9806) se ajusto sobre 2.000 provisiones de entrenamiento; los umbrales ajustados sobre el propio test (95% a 76.0% de cobertura, 98% a 44.2%, 99% a 21.7%) son optimistas para provisiones nuevas.
- El modelo base Laya tiene 421 millones de parametros frente a los 110-149 millones de los modelos BERT-style comparados, con mayor coste de inferencia.
- No se dispone de informacion sobre sesgos especificos mas alla de los errores por categoria reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-ledgar
- Version GGUF para llama.cpp: https://huggingface.co/VibeHash/laya-ledgar-GGUF
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset LexGLUE (coastalcph/lex_glue): https://huggingface.co/datasets/coastalcph/lex_glue
- Sitio del autor: https://vibehash.org
- Referencia de LexGLUE (Chalkidis et al. 2022): no se proporciona enlace directo en la informacion disponible
