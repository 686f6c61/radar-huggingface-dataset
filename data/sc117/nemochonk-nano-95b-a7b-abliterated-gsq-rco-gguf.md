# SC117/NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF es una distribucion cuantizada en GGUF del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario SC117. Se trata de un modelo de mezcla de expertos (MoE) con 95.192.439.439 parametros totales y, segun el nombre, 7.000 millones de parametros activos por token. La publicacion aplica una "abliteracion" (eliminacion de la direccion de rechazo) sobre 45 tensores densos no expertos del modelo base, lo que da lugar a una variante sin los filtros de seguridad habituales del modelo original.

La relevancia de esta ficha reside en dos factores: primero, la cuantizacion en cinco niveles con precision mixta GSQ-RCO procedente de la coleccion oficial de ISTA-DASLab, que permite ejecutar un modelo de casi 95.000 millones de parametros en hardware mas modesto que el necesario para los pesos originales; segundo, la naturaleza abliterated, que lo orienta a tareas de red teaming, evaluacion de sesgos y escenarios donde se necesita un modelo sin rechazos sistematicos.

El repositorio ocupa 181,0 GB y esta etiquetado con la licencia mistral-5-ecosystem-open-weight-license. Soporta modalidad image-text-to-text (vision) e idiomas chino e ingles, y el pipeline declarado en el Hub es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con vision y MTP (multi-token prediction) segun las etiquetas del repositorio |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7.000 millones (deducido del sufijo A7B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible (el tag "long-context" sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantizacion | GGUF con precision mixta GSQ-RCO en 5 niveles (tiers); 45 tensores densos re-cuantizados in-place respecto a la coleccion GSQ-RCO |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE con aproximadamente 95.200 millones de parametros totales y 7.000 millones activos por token, heredera de la familia Mistral. Las etiquetas del repositorio indican soporte de vision (pipeline image-text-to-text) y de prediccion multi-token (MTP), asi como ventana de contexto extendida. No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si el modelo base empleo RLHF o DPO.

La tecnica destacable de esta publicacion es el proceso de abliteracion: se identificaron 45 de los 1048 tensores del modelo (los correspondientes a capas densas no pertenecientes a expertos) y se re-cuantizaron in-place dentro de cada uno de los cinco niveles de precision de la coleccion GSQ-RCO, de modo que el tamano de archivo, la cabecera GGUF, el padding y el resto de tensores permanecen identicos byte a byte a la version oficial. Esto minimiza el riesgo de regresiones de rendimiento por manipulacion del formato y hace que la variante abliterated sea directamente sustituible por la coleccion original. El proceso se asistio con una matriz de importancia (imatrix) para proteger los tensores mas sensibles de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Comprension de imagenes (image-text-to-text) gracias a la componente de vision del modelo base.
- Razonamiento de multiples pasos y soporte de contexto largo (tag long-context, sin cifra publicada).
- Prediccion multi-token (MTP), orientada a acelerar la decodificacion.
- Modo "uncensored": al haberse eliminado la direccion de rechazo mediante abliteration, el modelo no aplica los filtros de seguridad habituales, lo que lo hace apto para red teaming y evaluacion adversarial.
- No se documenta en la informacion disponible si soporta tool calling o function calling de forma nativa.

## Casos de uso

- Red teaming y evaluacion de seguridad: al tratarse de una variante abliterated, permite probar prompts adversarios y analizar como responderian modelos sin alineacion de seguridad, sin que el propio modelo intervenido rechace la tarea.
- Investigacion sobre robustez de filtros: comparar las respuestas de esta version abliterated frente al modelo base (NemoChonk-Nano-95B-A7B-Preview) para medir el efecto de la eliminacion de la direccion de rechazo en distintos dominios.
- Evaluacion de alineacion y sesgos: el formato GGUF de precision mixta facilita ejecutar el modelo en estaciones de una sola GPU (con descarga de expertos) para analisis comparativos en chino e ingles.
- Asistente multilingue chino-ingles auto-hospedado: con un modelo MoE de 7.000 millones de parametros activos, el coste por token es inferior al de un modelo denso de 95.000 millones, lo que permite desplegar respuesta conversacional a bajo coste.
- Analisis de imagenes en entornos controlados: por su pipeline image-text-to-text, puede usarse en pipelines internos de descripcion o inspeccion visual sin politicas de rechazo.
- Soporte de generacion de codigo y razonamiento tecnico: el modelo hereda las capacidades del base Mistral y puede emplearse como asistente en entornos de desarrollo internos donde no se necesiten filtros de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no especificada por el autor. Como referencia, el repositorio GGUF completo ocupa 181,0 GB, repartido entre los cinco niveles de precision; un nivel individual debe cargarse entero en memoria, con descarga de expertos posible si no cabe.
- Para una ejecucion completa en GPU se necesitaria memoria equivalente al limite superior de la coleccion cuantizada (del orden de decenas de GB por nivel, cifra exacta no disponible); no cabe en GPU de consumo tipo RTX 4090 (24 GB) sin descarga parcial de expertos.
- GPU sugeridas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para los niveles superiores; en configuraciones de menor precision podria requerirse 48-80 GB de VRAM, no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, y servidores GGUF compatibles (vLLM segun soporte de GGUF del autor); no se documentan configuraciones especificas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF (este) | 95,2 B / 7 B (aprox.) | no disponible (long-context) | mistral-5-ecosystem-open-weight-license | GGUF mixto (5 niveles) | no disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2 B / 7 B (aprox.) | no disponible | mistral-5-ecosystem-open-weight-license | safetensors y cuantizaciones oficiales | no disponible |
| SC117/NemoChonk-Nano-95B-A7B-abliterated-Strata | mismo tamano del base | no disponible | mistral-5-ecosystem-open-weight-license | Strata (otro formato) | no disponible |

No se dispone de datos suficientes para comparar contra otros modelos MoE similares de la familia Mistral o de terceros.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o inseguro sin advertir. No es apto para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de alucinacion; el uso en produccion debe acompañarse de validacion.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta evaluado ni garantizado.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones especificas de uso comercial (incluidas, potencialmente, restricciones y obligaciones de atribucion); debe revisarse el archivo LICENSE.md antes de cualquier despliegue comercial.
- La cuantizacion en cinco niveles con precision mixta introduce perdida de calidad respecto al modelo base sin cuantizar; la magnitud de la degradacion no esta medida en la informacion disponible.
- El proceso de abliteration se aplica solo sobre 45 tensores densos; la efectividad de la eliminacion de rechazo en todas las capas y en todos los dominios no esta verificada.
- El repositorio no incluye informacion sobre contexto maximo real, requisitos de hardware por nivel ni benchmarque comparativos; cualquier plan de produccion requerira mediciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Strata: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-Strata
- Model card en chino: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
- Documento tecnico: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF/blob/main/TECHNICAL.md
- Checksums: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF/blob/main/LICENSE.md
