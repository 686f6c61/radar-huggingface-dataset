# willyb23/Ergo-NVFP4

## Resumen

Ergo-NVFP4 es una compilación cuantizada a 4 bits en formato NVFP4 del modelo Amazon Ergo, un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parámetros totales y aproximadamente 55.000 millones de parámetros activos por token. La desarrolla el usuario willyb23 como build no oficial de la comunidad, a partir de la versión BF16 original de Amazon (Amazon-FMR/Ergo-bf16), y no está afiliada ni respaldada por Amazon.

El modelo resuelve el problema de servir un MoE de escala de billón de parámetros con un presupuesto de memoria mucho menor: los 16.128 expertos enrutados se almacenan en NVFP4 con redondeo compensado de error (GPTQ) calibrado sobre las activaciones del propio modelo original, mientras que el resto de tensores se conserva tal cual lo publicó Amazon. El resultado ocupa 660 GB frente a los 2.216 GB del BF16 y los 626 GB de la release MXFP4 de Amazon, con una divergencia KL un 30% menor respecto al original en textos fuera de calibración.

Es relevante ahora porque publica tensores con los nombres que espera el cargador de vLLM (desde el 24 de diciembre de 2026 se carga sin parche), lo que permite desplegar el modelo en infraestructura de gama workstation y multi-nodo con ventanas de contexto de hasta 400.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 16.128 expertos enrutados |
| Parametros totales | 632.030.821.632 (metadatos del Hub; la model card cita ~1,1 billones) |
| Parametros activos | ~55.000 millones por token |
| Longitud de contexto | Hasta 400.000 tokens en el despliegue del autor |
| Tipos de cuantizacion | NVFP4 (FP4 con escala cada 16 valores) en expertos; resto de tensores sin cuantizar respecto al BF16 original; etiquetado como 8-bit / modelopt_mixed |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (licencia "other" con nombre propio) |
| Formato de pesos | safetensors, libreria vllm |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos de gran escala: 16.128 expertos enrutados y unos 55.000 millones de parámetros activos por token sobre un total de aproximadamente 1,1 billones. La cuantizacion NVFP4 se aplica exclusivamente a los expertos, con redondeo compensado de error mediante GPTQ y calibracion realizada sobre las activaciones del modelo BF16 original de Amazon. Todos los demás tensores se mantienen exactamente como los publico Amazon. La release usa escalas mas finas que MXFP4 (una cada 16 valores en lugar de una cada 32), lo que explica su menor divergencia respecto al original.

El entrenamiento y el proceso de alineacion (RLHF/DPO, composicion del dataset, numero de tokens) corresponden al modelo base Amazon Ergo y no se detallan en la informacion disponible; la model card remite a la ficha original. La innovacion destacable de este build es metodologica: la evaluacion de fidelidad respecto al BF16 original mediante divergencia KL y coincidencia del token mas probable, y la compatibilidad directa con el cargador de vLLM sin parche desde la revision actual.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de problemas matematicos (GSM8K, MATH-500 evaluados).
- Generacion y comprension de codigo, con documentacion tecnica de referencia (Rust, Go, JavaScript, PostgreSQL).
- Soporte de modo de razonamiento con etiquetas think (heredado del modelo base, segun la ficha original).
- Despliegue con decodificacion especulativa usando el modelo draft de Amazon.
- Capacidades multilingues limitadas al ingles.
- Serving compatible con vLLM y transformers.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente de codigo en produccion: el modelo mantiene una fidelidad alta respecto al BF16 en documentacion tecnica (KL de 0,0084 en referencias de Rust, Go, JavaScript y PostgreSQL), por lo que es adecuado para autocompletado y explicacion de codigo en pipelines de desarrollo.
- Razonamiento matematico asistido: con resultados de 85,9% en GSM8K por evaluador estricto, sirve para tutoria y resolucion de problemas paso a paso, preferiblemente con evaluadores tolerantes a unidades al final de la respuesta.
- Documentacion y soporte tecnico: su ventana de hasta 400.000 tokens permite analizar repositorios completos o manuales extensos en una sola pasada.
- Investigacion sobre cuantizacion: el build publica metricas detalladas de KL y coincidencia de token frente al BF16 y frente a MXFP4, lo que lo convierte en material de referencia para estudiar el impacto de NVFP4 en modelos MoE de gran escala.
- Despliegue en hardware de gama workstation: el autor lo ejecuta con dos RTX PRO 6000, cuatro DGX Sparks y la RAM del sistema, lo que abre la inferencia de un modelo de billon de parametros fuera de clusters de datacenter.
- Servicio de chat de baja latencia en contexto corto: alrededor de 40 tokens por segundo por peticion con prompt corto y unos 34 con 100.000 tokens de contexto.
- Evaluacion comparativa de releases cuantizadas: util para equipos que deciden entre NVFP4 y MXFP4 antes de fijar una version en produccion.

## Benchmarks y rendimiento

Evaluacion de fidelidad respecto al BF16 original en 120 paginas aleatorias fuera del texto de calibracion (116.849 posiciones):

| Textos | KL, este build | KL, MXFP4 de Amazon | Mismo top token, este build | Mismo top token, MXFP4 |
|---|---|---|---|---|
| Wikipedia, 40 paginas | 0,0140 | 0,0205 | 95,9% | 95,2% |
| QA (Stack Exchange), 40 paginas | 0,0106 | 0,0129 | 95,1% | 94,7% |
| Documentacion de referencia, 25 paginas | 0,0084 | 0,0158 | 98,8% | 98,2% |
| Arch Linux wiki, 15 paginas | 0,0295 | 0,0398 | 94,4% | 93,4% |
| Total, 120 paginas | 0,0137 | 0,0195 | 96,1% | 95,4% |

Entropia cruzada por token en el conjunto total: 0,987 nats para el original, 0,993 para este build y 0,997 para MXFP4. Divergencia un 30% menor que MXFP4 (ratio 0,70; intervalo del 95%: 0,65 a 0,76) y closer build en 111 de 120 paginas.

Textos del dominio de calibracion:

| Textos | KL, este build | KL, MXFP4 de Amazon | Mismo top token, este build | Mismo top token, MXFP4 |
|---|---|---|---|---|
| Codigo y documentacion, 10 extractos (23.520 posiciones) | 0,0092 | 0,0132 | 96,9% | 96,3% |
| GSM8K con respuestas, 150 textos (43.039 posiciones) | 0,119 | 0,192 | 90,9% | no disponible |

Rendimiento en tareas finales (temperatura 0, misma configuracion que MXFP4): sin diferencias significativas en cinco benchmarks comparados (p = 0,58 en el conjunto). GSM8K por evaluador estricto: 85,9% frente a 89,2% de MXFP4. MATH-500 por respuesta final: 2,8 puntos por debajo, diferencia no significativa con 500 preguntas.

## Requisitos de hardware

- Tamanio en disco: 660 GB en NVFP4, frente a 2.216 GB en BF16 y 626 GB en MXFP4.
- Despliegue de referencia del autor: dos RTX PRO 6000, cuatro DGX Sparks y la RAM del sistema, con ventana de 400.000 tokens y modelo draft.
- Rendimiento medido: aproximadamente 40 tokens por segundo por peticion en prompt corto y unos 34 con 100.000 tokens de contexto.
- Inferencia en GPU consumer: no disponible; el modelo completo no cabe en una RTX 4090 por el volumen de pesos.
- Opciones de despliegue: imagen oficial de Ergo para vLLM (necesita un parche incluido para el despliegue multi-maquina del autor); vLLM sin parche carga los archivos actuales tal cual; una version reducida de los archivos se ha ejecutado en una sola GPU con la imagen estandar de vLLM.
- Codigo de serving multi-maquina de expertos: no publicado.

## Comparativa con modelos similares

| Aspecto | Ergo-NVFP4 | Ergo MXFP4 (Amazon) | Ergo BF16 (Amazon) |
|---|---|---|---|
| Tamano en disco | 660 GB | 626 GB | 2.216 GB |
| Cuantizacion | NVFP4, escala cada 16 valores | MXFP4, escala cada 32 valores | BF16 sin cuantizar |
| Divergencia KL frente al BF16 (120 paginas) | 0,0137 | 0,0195 | 0 (referencia) |
| GSM8K evaluador estricto | 85,9% | 89,2% | no disponible |
| Contexto | hasta 400.000 tokens | no disponible | no disponible |
| Licencia | amazon-ergo-open-weight-license | amazon-ergo-open-weight-license | amazon-ergo-open-weight-license |
| Origen | build comunitario no oficial | release oficial | release oficial |

## Limitaciones y advertencias

- Build no oficial: no esta afiliado ni respaldado por Amazon; usar en produccion implica asumir un artefacto comunitario.
- Regresion en evaluadores estrictos: el modelo anade unidades o simbolos de moneda tras el numero final mas a menudo que la release oficial, lo que penaliza en GSM8K con evaluador exacto (85,9% frente a 89,2%) y en MATH-500 (2,8 puntos por debajo).
- Solo ingles: el modelo no esta evaluado ni declarado para otros idiomas.
- Sesgos y alucinacion: no hay datos publicados especificos de sesgos, pero al ser un MoE de billon de parametros cuantizado a 4 bits es esperable riesgo de alucinacion en dominios fuera de la distribucion de calibracion; la divergencia KL es mayor en textos de wiki (0,0295 frente a 0,0084 en documentacion tecnica).
- Licencia: amazon-ergo-open-weight-license con restricciones propias; revisar el archivo LICENSE.md antes de uso comercial.
- Requisitos de despliegue complejos: el ajuste fino de rendimiento del autor depende de codigo de serving multi-maquina no publicado y de un parche sobre la imagen oficial de vLLM.
- Consistencia de metadatos: el Hub informa 632.030.821.632 parametros de pesos, mientras que la model card cita 1,1 billones; conviene verificar el recuento real antes de planificar capacidad.
- Coincidencia de nombres de tensores: las revisiones antiguas (revision v1) usan nombres distintos de tensor; fijar la revision correcta al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willyb23/Ergo-NVFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: LICENSE.md en el repositorio del modelo en Hugging Face
