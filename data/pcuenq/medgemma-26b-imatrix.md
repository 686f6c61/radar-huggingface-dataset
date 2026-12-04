# pcuenq/medgemma-26b-imatrix

## Resumen

MedGemma 2 26B-A4B-it imatrix no es un modelo entrenado, sino un artefacto auxiliar de cuantizacion: una matriz de importancia (`imatrix.gguf`) publicada por el usuario pcuenq para cuantizar con `llama.cpp` el modelo medico `google/medgemma-2-26B-A4B-it`. Su funcion es mejorar la calidad de las cuantizaciones de baja precision (tipicamente Q4_K_M y similares) ponderando cada tensor segun su relevancia real, calculada a partir de datos de calibracion representativos.

La matriz se genero con 250 fragmentos de 512 tokens extraidos de una mezcla intercalada 70/30 entre los datos de calibracion v6 de bartowski y un corpus biomedico de preguntas y respuestas (180 muestras de PubMedQA y 180 de MedQA-USMLE). Ese sesgo hacia dominio clinico es lo que diferencia este imatrix de uno generico: la cuantizacion resultante preserva mejor los pesos relevantes para terminologia y razonamiento medico.

El modelo base es un Mixture of Experts de aproximadamente 26 000 millones de parametros totales con unos 4000 millones activos por token (sufijo A4B), en su variante instruction-tuned. El repositorio en si pesa unos 0,1 GB y no contiene pesos del modelo, solo el fichero de matriz de importancia. Es relevante para quien quiera desplegar MedGemma en hardware limitado sin degradar en exceso el rendimiento clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz de importancia (imatrix) para cuantizacion; modelo base MoE transformer |
| Parametros totales | 28 444 095 (dato del repo, corresponde al artefacto imatrix, no al modelo base) |
| Parametros activos | no disponible (el modelo base usa esquema A4B, ~4B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Destinada a Q4_K_M y otras cuantizaciones de `llama.cpp`; el ejemplo usa q8_0 para atencion y FFN |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (terminos de Google Health AI Developer Foundations) |
| Formato de pesos | GGUF (fichero `imatrix.gguf`) |

## Arquitectura y entrenamiento

El artefacto es una matriz de importancia, un tensor por capa que pondera el error de cuantizacion durante el proceso de `llama-quantize`. No implica entrenamiento de red neuronal: se calcula ejecutando el modelo base en BF16 sobre un corpus de calibracion y acumulando estadisticas de activacion. La calibracion combina 250 chunks de 512 tokens con una mezcla 70/30 de los datos v6 de bartowski y Q&A biomedico (180 PubMedQA + 180 MedQA-USMLE), lo que sesga la matriz hacia el dominio medico.

El modelo base, `google/medgemma-2-26B-A4B-it`, es un Mixture of Experts de la familia Gemma con unos 26 000 millones de parametros totales y aproximadamente 4000 millones activos por token, ajustado para uso clinico e instruction-tuned. El comando de ejemplo aplica q8_0 a las proyecciones de atencion y a las FFN (gate, up, down) y Q4_K_M al resto, una receta habitual para conservar calidad en capas sensibles.

## Capacidades

- Generacion de texto y razonamiento en dominio biomedico y clinico, heredado del modelo base.
- Respuesta a preguntas medicas (PubMedQA, MedQA-USMLE) como dominio de calibracion prioritario.
- Cuantizacion de alta calidad: produce GGUF Q4_K_M y otras variantes con menor perdida que una cuantizacion sin imatrix.
- Integracion directa con el ecosistema `llama.cpp` (llama-quantize, llama-server, Ollama via importacion de GGUF).
- Soporte de recetas por tipo de tensor (`--tensor-type`) para mezclar precisiones por capa.
- No aporta capacidades propias: todas las del modelo base dependen de este.

## Casos de uso

- Cuantizacion de MedGemma para despliegue local: usar el imatrix con `llama-quantize` para generar un Q4_K_M que quepa en GPU de consumo manteniendo calidad clinica aceptable.
- Despliegue en entornos sanitarios con hardware limitado: un MoE con ~4B activos cuantizado a 4 bits permite inferencia en una sola GPU de 24 GB con el modelo completo en memoria.
- Investigacion en NLP clinico: reproducir evaluaciones sobre PubMedQA y MedQA con pesos cuantizados y comparar la degradacion frente a BF16.
- Prototipado de asistentes medicos: servir el GGUF con `llama-server` para pruebas de concepto de triaje o resumen de historiales.
- Generacion de variantes de cuantizacion: reutilizar la matriz para producir Q5_K_M, Q6_K u otras combinaciones por tensor segun el presupuesto de VRAM.
- Pipelines de publicacion de modelos: integrar el imatrix en un flujo automatizado de cuantizacion y validacion antes de distribuir GGUF medicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto imatrix es minimo: ~0,1 GB en disco y sin requisitos de VRAM para almacenarse.
- Para generar la cuantizacion se necesita cargar el modelo base en BF16, lo que exige del orden de 50-55 GB de VRAM o RAM; es viable en CPU con suficiente memoria o en una A100 80 GB / H100.
- Para inferencia del GGUF Q4_K_M resultante, un MoE de ~26B con ~4B activos requiere aproximadamente 15-18 GB, por lo que cabe en una RTX 4090 (24 GB) o RTX 3090.
- Despliegue recomendado con `llama.cpp` (llama-server) u Ollama; vLLM y TGI no consumen GGUF de `llama.cpp` de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it imatrix (este) | Artefacto imatrix; base ~26B MoE | no disponible | health-ai-developer-foundations | Hugging Face |
| google/medgemma-2-26B-A4B-it (BF16) | ~26B MoE | no disponible | health-ai-developer-foundations | Hugging Face |
| Cuantizaciones GGUF sin imatrix del mismo base | ~26B MoE | no disponible | health-ai-developer-foundations | Hugging Face |

## Limitaciones y advertencias

- No es un modelo utilizable por si mismo: sin el GGUF BF16 del modelo base no sirve para inferencia.
- La licencia health-ai-developer-foundations impone restricciones especificas para uso comercial y clinico; revisar los terminos de Google antes de desplegar.
- Uso medico: no es un dispositivo medico ni sustituye el criterio profesional; riesgo de alucinacion en recomendaciones clinicas.
- La calibracion con solo 250 chunks puede no cubrir todos los subdominios; la calidad de la cuantizacion depende de esa muestra.
- Sesgos del modelo base (datos de entrenamiento, sesgo demografico en literatura medica) se heredan intactos.
- El dato de parametros del repo (28 444 095) corresponde al artefacto, no al modelo base; no debe citarse como tamano del modelo.
- Idiomas y contexto no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pcuenq/medgemma-26b-imatrix
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Datos de calibracion v6 de bartowski: https://gist.github.com/bartowski1182/e26453c0404e24eb317543ec5360f87a
