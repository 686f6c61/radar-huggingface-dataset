# RentedNoodle/Qwen4-35B-A3B-Uncensored-GSQ-RCO-Down6

## Resumen

RentedNoodle/Qwen4-35B-A3B-Uncensored-GSQ-RCO-Down6 es una cuantizacion GGUF de un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4, con aproximadamente 35.900 millones de parametros totales y alrededor de 3.000 millones de parametros activos por token (la nomenclatura A3B asi lo indica). El modelo parte de la variante ya "uncensored" y "abliterated" publicada por tanarchy, sobre la que se ha aplicado un proceso de cuantizacion mixta etiquetado como GSQ-RCO con un ajuste adicional denominado "Down6", presumiblemente una reduccion de precision en determinadas capas o tensores para contener el tamano del repositorio (38,8 GB).

El modelo esta pensado para inferencia local mediante llama.cpp y herramientas compatibles con GGUF, con soporte declarado de contexto largo y de decodificacion especulativa mediante Multi-Token Prediction (MTP). Su orientacion es conversacional y de generacion de texto, y su principal atractivo es ofrecer un MoE de gran tamano total con un coste de computo por token reducido, en un formato que cabe en equipos de gama alta de consumo.

La relevancia en el momento actual radica en dos factores: por un lado, la posibilidad de ejecutar un modelo de casi 36.000 millones de parametros en hardware asequible gracias a la arquitectura MoE y a la cuantizacion mixta; por otro, la eliminacion de los mecanismos de rechazo del modelo original ("uncensored"/"abliterated"), lo que interesa a quienes necesitan respuestas sin filtros editoriales, con las advertencias que ello conlleva. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4, con Multi-Token Prediction (MTP) |
| Parametros totales | 35.896.231.808 (aprox. 35,9 B) |
| Parametros activos | aprox. 3 B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible (el tag "long-context" sugiere ventana extendida, sin cifra confirmada) |
| Tipos de cuantizacion | GGUF con cuantizacion mixta GSQ-RCO y variante "Down6"; niveles exactos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con enrutamiento por token, en la linea de la familia Qwen4. El modelo activa aproximadamente 3.000 millones de parametros por token de un total cercano a 35.900 millones, lo que reduce drasticamente el coste de inferencia frente a un modelo denso del mismo tamano. Incorpora Multi-Token Prediction (MTP), una cabeza auxiliar que permite decodificacion especulativa y por tanto acelerar la generacion, y el tag "long-context" indica soporte de ventanas de contexto extendidas, aunque no se especifica la cifra exacta.

El proceso de entrenamiento original del modelo base no se detalla en la informacion disponible: no se indica el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se conoce es la cadena de transformaciones: el modelo original fue sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir la variante uncensored de tanarchy, que posteriormente fue cuantizada por RentedNoodle con un esquema mixto GSQ-RCO y un ajuste "Down6". Se empleo una matriz de importancia (imatrix) para guiar la cuantizacion, lo que suele preservar mejor la calidad en los niveles bajos de bits.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base Qwen4.
- Generacion de codigo y matematicas (capacidad esperable del modelo base, sin benchmarks publicados que la confirmen en esta variante).
- Soporte de contexto largo, segun el tag "long-context" del repositorio.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Comportamiento sin filtros editoriales ("uncensored"/"abliterated"): responde a peticiones que el modelo original rechazaria.
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue como servicio.
- No se declara soporte explicito de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: al ser un MoE con unos 3 B de parametros activos, se puede ejecutar en una GPU de consumo de gama alta con cuantizacion agresiva, manteniendo la calidad de un modelo de 35,9 B totales.
- Generacion de texto creativo sin restricciones editoriales: util para escritura de ficcion, guiones o narrativa que requiera tematicas sensibles, gracias a la variante abliterated.
- Procesamiento de documentos largos en ingles o chino: el soporte de contexto extendido permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Asistente conversacional bilingue (en/zh): adecuado para aplicaciones de atencion al usuario en entornos donde se combine ingles y chino, con conversaciones multi-turno.
- Servicio self-hosted mediante llama.cpp o endpoints compatibles: el formato GGUF y el tag "endpoints_compatible" permiten montar una API de generacion de texto en infraestructura propia.
- Experimentacion en investigacion sobre alineacion y seguridad: la variante uncensored sirve como objeto de estudio para analizar como el abliteration afecta a la calidad y a los sesgos del modelo.
- Aceleracion de pipelines de generacion con MTP: en escenarios de alto throughput, la decodificacion especulativa reduce la latencia por token generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con un repositorio de 38,8 GB en GGUF, la inferencia completa requiere al menos unos 40 GB de VRAM si se carga todo en GPU; con cuantizaciones mas agresivas el peso puede reducirse, aunque no se detallan los niveles exactos.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU (por ejemplo, dos RTX 4090 de 24 GB) para carga completa en VRAM.
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar el modelo completo en VRAM, pero si es viable con offloading parcial a RAM del sistema o con cuantizaciones de muy bajos bits; el bajo numero de parametros activos (aprox. 3 B) hace que el computo por token sea asequible.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles; el uso de MTP deberia mejorar la velocidad de generacion respecto a un decodificado autoregresivo estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GSQ-RCO-Down6 (este) | 35,9 B | aprox. 3 B | no disponible | apache-2.0 | GGUF |
| Modelo base tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | no disponible | aprox. 3 B | no disponible | apache-2.0 | GGUF |
| Modelos MoE de la familia Qwen original | no disponible | no disponible | no disponible | no disponible | safetensors |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": no aplica los filtros de seguridad del modelo original, por lo que puede generar contenido danino, ofensivo o ilegal; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, citas o codigo; no hay evaluaciones publicadas de fidelidad en esta variante.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion mixta GSQ-RCO con ajuste "Down6" puede degradar la calidad respecto al modelo en precision completa; no se han publicado metricas de la perdida introducida.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- La licencia apache-2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal sobre el contenido generado.
- No se especifica la longitud exacta de contexto soportada; conviene validarla empiricamente antes de disenar aplicaciones que dependan de ventanas largas.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que indica ausencia de validacion comunitaria sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/RentedNoodle/Qwen4-35B-A3B-Uncensored-GSQ-RCO-Down6
- Modelo base (GGUF): https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
