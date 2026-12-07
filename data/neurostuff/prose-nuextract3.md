# neurostuff/prose-nuextract3

## Resumen

prose-nuextract3 es un ajuste fino (fine-tune) del modelo numind/NuExtract3, desarrollado por el equipo de neurostuff, especializado en la extraccion de informacion estructurada a partir de prosa cientifica en el dominio de la neuroimagen. Su tarea concreta es identificar las coordenadas cerebrales (picos de activacion) que aparecen descritas en el texto de un articulo, junto con sus estadisticos, tamanos de cluster y espacio de referencia, y devolverlos como analisis estructurados en JSON.

El modelo hereda la arquitectura de NuExtract3, construida sobre la familia Qwen3.5 con capas de atencion lineal de tipo Mamba, y cuenta con 4.539 millones de parametros totales. Se distribuye como pesos fusionados (merged weights) en formato safetensors, con licencia Apache 2.0. El repositorio ocupa aproximadamente 9,1 GB.

Su relevancia radica en que automatiza una parte tediosa y propensa a errores de la meta-analisis en neuroimagen: la extraccion manual de coordenadas de los articulos. Forma parte de un pipeline mayor (ns-pond) junto con un modelo hermano para tablas de resultados, y su version v3 incorpora mejoras notables en el tratamiento de resultados nulos, semillas (seeds) y pruebas post hoc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion lineal tipo Mamba (base Qwen3.5, via NuExtract3) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados, no adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo parte de numind/NuExtract3 (revision c99dc8f5641b866aa0192b6ea78f84bf9f3535f1), un modelo de extraccion de informacion estructurada construido sobre la arquitectura Qwen3.5, que combina capas de atencion convencional con mezcladores de atencion lineal de tipo Mamba. El ajuste fino se realizo mediante LoRA con rangos diferenciados (16 para los mezcladores de atencion lineal, 32 para la atencion y 12 para los MLP), ademas de tensores entrenados directamente, ya que el LoRA no cubre las capas Mamba. Se uso una tasa de aprendizaje de 1e-4, batch global de 33, sobre 3 GPU A100. El entrenamiento estaba previsto para 2 epocas (924 pasos) y los pesos publicados corresponden al paso 700, elegido como el mejor del rango 300-924.

Los datos de entrenamiento constan de 15.259 pasajes (sha256 c6b680f0...), de los cuales el 44% son reales. Los pasajes reales son borradores generados por modelo y auditados contra las reglas de anotacion por Claude Sonnet, verificando que cada coordenada, valor y tamano de cluster aparezca impreso en el pasaje. Incluyen 3.500 pasajes seleccionados para casos dificiles: resultados nulos, pruebas post hoc, semillas, conjunciones, correlaciones con signo, covariables y unidades. Los datos no se publican por proceder de articulos cientificos. El prompt emplea el modo de plantilla nativo de NuExtract3 (instruction_v3.txt mas template.json como esquema JSON), con decodificacion greedy y salida estructurada.

## Capacidades

- Extraccion de coordenadas cerebrales descritas en prosa cientifica, con su estadistico, tamano de cluster y espacio de referencia.
- Agrupacion de coordenadas por contraste o analisis, nombrando cada analisis segun el contexto del pasaje.
- Tratamiento de resultados nulos nombrados explicitamente ("el contraste inverso no mostro clusters significativos"), que se conservan como analisis sin puntos.
- Gestion de semillas (seeds): el centro de una semilla se registra como su propio analisis con el nombre "Seed: <nombre>".
- Duplicacion de coordenadas compartidas por varios resultados (por ejemplo, una prueba F y sus post hoc).
- Uso de contexto anterior y posterior al pasaje para nombrar correctamente los analisis.
- Salida estructurada en JSON conforme a un esquema (template.json), compatible con decodificacion restringida.
- Capacidad multimodal declarada en los tags (image-text-to-text), aunque la tarea descrita es exclusivamente textual.
- Soporte de conversacion y endpoints compatibles segun los tags del repositorio.

## Casos de uso

- Meta-analisis de neuroimagen a gran escala: el modelo extrae automaticamente las coordenadas de activacion de cientos de articulos, sustituyendo la transcripcion manual y reduciendo errores de copia en estudios como Neurosynth o BrainMap.
- Construccion de bases de datos de coordenadas: integrado en el pipeline ns-pond, alimenta un repositorio estructurado de picos de activacion con sus contrastes y estadisticos, listo para analisis cuantitativos.
- Revision sistematica asistida: procesa la seccion de resultados de cada articulo candidato y devuelve los analisis en JSON, que el revisor puede validar rapidamente en lugar de leer cada parrafo.
- Extraccion de resultados nulos: conserva las afirmaciones de ausencia de efecto significativo, un dato habitualmente descartado y relevante para evaluar sesgo de publicacion.
- Normalizacion de informes heterogeneos: unifica la forma en que distintos articulos reportan coordenadas, estadisticos y tamanos de cluster en un esquema comun.
- Integracion en pipelines de publicacion o repositorios: al servirse con vLLM bajo un nombre versionado, puede desplegarse como servicio interno que procese lotes de PDFs convertidos a texto y valide la salida contra el esquema JSON.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre conjuntos retenidos, con decodificacion greedy y salida restringida por esquema. Los puntos se comparan con redondeo de xyz; un analisis coincide cuando comparte al menos la mitad de sus puntos.

| Conjunto | Metrica | v2 (nu-prose-norole) | v3 |
|---|---|---|---|
| gold (78 pasajes) | puntos encontrados / analisis emparejados | 98,7% / 88,8% | 100% / 91,4% |
| NMB (111 pasajes) | puntos encontrados / analisis emparejados | 98,2% / 89,9% | 97,7% / 92,3% |
| gold | resultados nulos nombrados conservados (de 39) | 0 | 32 |
| gold | analisis "Seed:" (de 15) | 0 | 14 |
| sintetico dificil (200) | puntos encontrados / analisis emparejados | 96,1% / 94,2% | 100% / 100% |

La precision se situa entre el 97% y el 100% en ambos modelos. En el conjunto sintetico dificil, v2 obtiene el 69% de los puntos de pruebas F y post hoc frente al 100% de v3. Las claves de referencia fueron reauditadas bajo las reglas de v3, por lo que v2 no puede puntuar en resultados nulos ni en nombres "Seed:".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.539 millones de parametros, en fp16 requiere aproximadamente 9 GB de pesos; en cuantizacion de 8 bits unos 4,5 GB y en 4 bits unos 2,3 GB, mas overhead de contexto y cache KV (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: el autor entreno sobre 3 A100; para inferencia se sirve con vLLM, lo que sugiere GPU de datacenter (A100, H100) para produccion. No se especifican requisitos minimos.
- GPU de consumo: por tamano, cabe en GPU consumer con 12-16 GB o mas en fp16, y en 8 GB con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: vLLM con salida estructurada (structured_outputs) y decodificacion greedy, tal como lo usa ns-pond. Compatible con transformers (library_name declarado). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prose-nuextract3 (este) | 4.539 M | no disponible | Extraccion de coordenadas en prosa de neuroimagen | Apache 2.0 | Hugging Face (55 descargas) |
| numind/NuExtract3 (base) | no disponible | no disponible | Extraccion de informacion estructurada generica | Apache 2.0 (heredada) | Hugging Face |
| neurostuff/table-peak-plucker-nuextract3 | no disponible | no disponible | Extraccion de coordenadas desde tablas de resultados | no disponible | Hugging Face |

La comparativa con alternativas de proposito general no esta disponible en la informacion proporcionada; el modelo hermano de tablas y el base son los unicos comparables directos documentados.

## Limitaciones y advertencias

- Las claves de referencia de los benchmarks son auditorias realizadas por modelo (Claude), no etiquetas manuales, lo que introduce incertidumbre en las metricas.
- v3 a veces anade un analisis nulo que la clave de referencia no recoge; los revisados resultaron ser reales, pero indica posibles diferencias de criterio.
- Se pierde uno de los 15 analisis "Seed:" en el conjunto gold.
- El modelo esta especializado exclusivamente en prosa de neuroimagen; su rendimiento fuera de ese dominio no esta documentado.
- Los datos de entrenamiento no se publican por proceder de articulos cientificos, lo que limita la reproducibilidad.
- Los pesos son fusionados; cargar solo un adaptador LoRA produciria resultados silenciosamente incorrectos.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su comportamiento multilingue o con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento (textos de articulos) puede plantear dudas sobre derechos de terceros.
- Riesgo de alucinacion no cuantificado; la model card indica que se verifico que cada valor de salida aparezca impreso en el pasaje, pero no se reporta una tasa de error en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neurostuff/prose-nuextract3
- Modelo base: https://huggingface.co/numind/NuExtract3
- Modelo hermano para tablas: https://huggingface.co/neurostuff/table-peak-plucker-nuextract3
- Pipeline ns-pond: https://github.com/neurostuff/ns-pond-ingestion-workflow
