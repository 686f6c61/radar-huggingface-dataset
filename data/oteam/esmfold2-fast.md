# oteam/esmfold2-fast

## Resumen

ESMFold2 Fast es una implementacion no oficial del modelo ESMFold2 de prediccion de estructura proteica atomica completa, publicada por el equipo OFoldX bajo el identificador `oteam/esmfold2-fast`. Se apoya en el modelo de lenguaje ESMC-6B (congelado) para generar representaciones de secuencia y las pasa por un tronco recurrente de plegado de 24 bloques acoplado a una cabeza de difusion que produce coordenadas atomicas. El modelo predice estructura sin necesidad de alineamiento multiple de secuencias (MSA), lo que simplifica considerablemente la inferencia frente a variantes como AlphaFold2.

La relevancia de esta variante radica en su coste: al reducir el tronco de plegado de 48 a 24 bloques y eliminar la condicion de MSA, el checkpoint ocupa 0,8 GB y declara 188,7 millones de parametros en los metadatos del Hub. Permite plegar secuencias aisladas con una unica pasada de inferencia y se integra en flujos de disenio de binders mediante variantes experimentales con inversion diferenciable.

El modelo forma parte del ecosistema OFoldX y se distribuye bajo licencia AGPL-3.0, lo que condiciona su uso en entornos comerciales cerrados. Su publicacion es reciente (diciembre de 2026) y el repositorio acumula 38 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegado recurrente condicionado por ESMC con cabeza de difusion para generacion de coordenadas atomicas |
| Parametros totales | 188.694.167 (metadatos del Hub); la model card declara 6.533,862 M incluyendo el codificador ESMC-6B congelado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de prediccion estructural, no generativo de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada: secuencias de aminoacidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos arquitectonicos adicionales de la variante Fast: 24 bloques de plegado, sin condicionamiento por MSA, codificador ESMC de 6B, tamano de representacion single 384, pair 256, atom 128, token 768, 4 pasadas de tronco y 14 pasos de muestreo.

## Arquitectura y entrenamiento

ESMFold2 Fast es un modelo de plegado de proteinas de grano atomico completo. El codificador ESMC-6B, congelado durante todo el entrenamiento, convierte la secuencia de aminoacidos en representaciones. Esas representaciones alimentan un tronco recurrente de 24 bloques que itera cuatro veces y mantiene representaciones de pares, atomos y tokens. Una cabeza de difusion genera las coordenadas atomicas con 14 pasos de muestreo, y cabezas separadas de distograma y confianza puntuan la prediccion resultante. En la variante Fast se elimina la entrada de evidencia MSA, de modo que el modelo trabaja con secuencia unica.

Segun la model card, el entrenamiento se organiza en tres etapas progresivas con el tallo ESMC-6B congelado, generacion de coordenadas por difusion y cabezas de confianza supervisadas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del conjunto de datos ni el uso de tecnicas de alineamiento como RLHF o DPO, dado que no se trata de un modelo de lenguaje generativo. La model card cita como referencia el articulo "Language Modeling Materializes a World Model of Protein Biology", de Candido, Hayes, Derry, Rao y Lin, entre otros autores.

## Capacidades

- Prediccion de estructura proteica atomica completa a partir de una secuencia, sin requerir MSA en la variante Fast.
- Generacion de coordenadas atomicas mediante difusion con 14 pasos de muestreo configurables.
- Valores de confianza por residuo y por prediccion a traves de cabezas de distograma y confianza.
- Acepta estructuras en formato CIF (funcion `read_structure`) o secuencias de proteinas directamente.
- Integracion con el pipeline `fold` de la libreria `ofoldx`, que devuelve estructuras en orden de muestreo.
- Soporte en variantes experimentales de disenio de binders con inversion diferenciable y optimizacion por gradientes.
- Deteccion de anticuerpos y puntuacion de CDR mediante ANARCI (requiere el ejecutable `hmmscan` de HMMER en el `PATH`).
- No dispone de capacidades de generacion de texto, razonamiento general, codigo ni vision.

## Casos de uso

- Anotacion estructural a gran escala: el modelo pliega secuencias individuales sin MSA, por lo que puede procesar catalogos de proteinas orfas o metagenomicas donde construir alineamientos multiples seria prohibitivo.
- Diseno de proteinas de novo: la variante experimental expone inversion diferenciable, lo que permite optimizar secuencias de binder contra un objetivo y clasificar candidatos con predicciones de plegado.
- Ingenieria de anticuerpos: la integracion con ANARCI y la puntuacion de CDR facilitan la evaluacion de regiones determinantes de complementariedad en flujos de humanizacion o maduracion de afinidad.
- Filtrado previo en cribados virtuales: dado el bajo coste del checkpoint (0,8 GB), el modelo sirve como primera etapa para descartar candidatos mal plegados antes de ejecutar metodos mas costosos como AlphaFold-Multimer o simulaciones de dinamica molecular.
- Validacion de mutaciones: permite comparar estructuras predichas de variantes puntuales para estimar el impacto de mutaciones en la arquitectura de la proteina.
- Educacion e investigacion reproducible: al ser una implementacion abierta en Python con safetensors, encaja en cuadernos y pipelines docentes donde se necesita un modelo de plegado ligero y auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta estimaciones teoricas de coste computacional para la arquitectura por defecto: la variante completa ESMFold2 declara 51,208 GFLOPs y 25,591 GMACs en una pasada con la entrada sintetica pequena usada en los ejemplos de la API. Para la variante Fast estos valores no estan disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de pesos ocupa 0,8 GB, pero el codificador ESMC-6B congelado (descargado aparte desde `multimolecule/esmc-6b`) es el componente dominante y no aparece su tamano en la informacion proporcionada. Se recomienda una GPU con al menos 16 GB de VRAM para el flujo completo en precision mixta; 24 GB o mas para margen con secuencias largas.
- GPU recomendadas: NVIDIA A100 o H100 para lotes grandes en entornos de investigacion; RTX 4090 o L40S para uso individual.
- GPU de consumo: cabe previsiblemente en tarjetas consumer de 16-24 GB (RTX 4080, RTX 4090) siempre que se cargue solo el checkpoint Fast y el ESMC-6B en precision reducida; en tarjetas de 8-12 GB la viabilidad no esta confirmada.
- Opciones de despliegue: la libreria oficial de inferencia es `ofoldx` (`pip install ofoldx`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, algo esperable dado que el modelo no es autoregresivo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Condicion MSA | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/esmfold2-fast | 188,7 M (188,7 M en Hub; 6.533,862 M con ESMC-6B) | No | No aplica | AGPL-3.0 | Hugging Face |
| oteam/esmfold2 | 6.579,881 M (con ESMC-6B) | Si | No aplica | AGPL-3.0 | Hugging Face |
| oteam/esmfold2-experimental | 6.577,468 M (con ESMC-6B) | Si | No aplica | AGPL-3.0 | Hugging Face |
| oteam/esmfold2-experimental-fast | 6.531,003 M (con ESMC-6B) | No | No aplica | AGPL-3.0 | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento frente a modelos de la misma categoria como AlphaFold2, AlphaFold3 o Boltz, por lo que la comparativa se limita a especificaciones publicadas por el propio repositorio.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo de Biohub que publico ESMFold2 no participa en esta model card ni la ha revisado; los resultados pueden diferir de la implementacion de referencia en `Biohub/esm`.
- Licencia AGPL-3.0: cualquier uso comercial o despliegue en red obliga a distribuir el codigo fuente derivado bajo la misma licencia, lo que puede ser incompatible con productos cerrados.
- Riesgo de alucinacion estructural: como todo predictor de plegado, puede producir estructuras plausibles pero incorrectas en regiones desordenadas, bucles o proteinas con dominios no vistos en entrenamiento; es obligatorio revisar los valores de confianza antes de usar la salida en decisiones experimentales.
- Sin MSA en la variante Fast: la ausencia de evidencia de alineamiento multiple puede degradar la precision en proteinas con homologos informativos, en comparacion con `oteam/esmfold2` que si acepta MSA.
- Dependencia externa de ESMC-6B: el checkpoint no es autocontenido; requiere descargar `multimolecule/esmc-6b`, lo que incrementa los requisitos de almacenamiento y red.
- Dependencia de ANARCI y HMMER para el flujo de anticuerpos: el disenio de binders con puntuacion de CDR falla si `hmmscan` no esta en el `PATH`.
- Sesgos: no se documentan sesgos en la informacion disponible; sin embargo, la cobertura del conjunto de entrenamiento condiciona la precision por familia de proteinas.
- Ecosistema inmaduro: el modelo se publico en diciembre de 2026 y la libreria `ofoldx` es especifica de este ecosistema, con una comunidad pequenia (38 descargas, 0 likes en el momento de redactar la ficha).

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-fast
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
- Variante experimental rapida: https://huggingface.co/oteam/esmfold2-experimental-fast
- Codigo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Articulo: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial de ESMFold2: https://github.com/Biohub/esm
- Biblioteca: https://ofoldx.valtech.ai/
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
