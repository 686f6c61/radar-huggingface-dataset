# oteam/esmfold2-experimental-fast-base600m-step750k

## Resumen

ESMFold2 Experimental Fast (base 600M, step 750k) es un checkpoint experimental de prediccion de estructura de proteinas a nivel atomico, implementado de forma no oficial por el equipo OFoldX a partir del trabajo oficial de Biohub. El modelo combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegado recurrente de 24 bloques y una cabeza de difusion que genera coordenadas atomicas, ademas de cabezas de distograma y confianza para puntuar la prediccion. Esta variante concreta corresponde a un paso intermedio (750k) del entrenamiento de los criticos de escalado base 600M, usados en el flujo de optimizacion de secuencias de binders.

La relevancia de esta ficha es doble: por un lado, muestra la arquitectura de ESMFold2 en su configuracion rapida (single-sequence, sin evidencia MSA), pensada para iteraciones de diseno rapido; por otro, permite seguir la progresion del entrenamiento a traves de los checkpoints intermedios publicados (250k, 500k, 750k, 1000k y 1500k). El modelo tiene 171,29 millones de parametros en sus pesos completos segun metadatos del Hub, aunque la model card declara 6.531 millones si se incluye el encoder ESMC-6B congelado. El repo ocupa 6,7 GB y la licencia es AGPL-3.0.

No es un modelo de lenguaje generalista: solo acepta secuencias o estructuras de proteinas y devuelve coordenadas atomicas y valores de confianza. No dispone de informacion publicada sobre idiomas, benchmarks ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMC-condicionada, tronco de plegado recurrente de 24 bloques + cabeza de difusion para coordenadas atomicas |
| Parametros totales | 6.531,003 M segun model card (incluye ESMC-6B congelado); 171.293.800 en pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: proteinas, no texto natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other (prediccion de estructura / diseno de binders) |
| Bloques de plegado | 24 |
| MSA | no (single-sequence) |
| Tamano single / pair / atom / token | 384 / 256 / 128 / 768 |
| Trunk passes | 4 |
| Sampling steps | 14 |
| Encoder congelado | MultiMolecule ESMC-6B |
| Paso de entrenamiento | 750k (base 600M) |
| Tamano del repo | 6,7 GB |
| Descargas / likes | 37 / 0 |

## Arquitectura y entrenamiento

ESMFold2 experimental-fast emplea un encoder de lenguaje de proteinas congelado (ESMC-6B, cargado desde `multimolecule/esmc-6b`) que produce representaciones de secuencia. Estas alimentan un tronco de plegado recurrente de 24 bloques (la mitad que la variante completa de 48 bloques) con 4 passes de tronco. A partir del estado del tronco, una cabeza de difusion genera coordenadas atomicas en 14 pasos de muestreo, y cabezas auxiliares de distograma y confianza puntuan la prediccion. La configuracion es single-sequence: no acepta evidencia MSA, lo que reduce coste y latencia a cambio de menor precision potencial frente a la variante completa.

El entrenamiento se estructura en tres etapas progresivas segun la model card: un stem de lenguaje congelado, generacion de coordenadas atomicas mediante difusion y cabezas de confianza supervisadas. Esta variante concreta es un checkpoint intermedio del escalado base 600M en el paso 750k; la serie completa incluye los pasos 250k, 500k, 750k, 1000k y 1500k, tanto para base 300M como para base 600M. Los criticos de escalado intermedios forman parte del flujo de diseno de binders en su variante experimental. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, algo esperable en un modelo de estructura y no de lenguaje conversacional.

Cabe destacar que ESMFold2 es una implementacion oficial de Biohub descrita en el paper "Language Modeling Materializes a World Model of Protein Biology"; el checkpoint aqui tratado es una implementacion no oficial (OFoldX) y su model card ha sido redactada por OFoldX, no por el equipo original.

## Capacidades

- Prediccion de estructura de proteinas a nivel atomico a partir de secuencia o estructura de entrada (CIF).
- Salida de coordenadas atomicas en el orden de muestreo junto con valores de confianza disponibles.
- Generacion de distogramas como salida auxiliar puntuada por la cabeza correspondiente.
- Estimacion de confianza de la prediccion (cabezas supervisadas).
- Compatible con proteinas como entrada directa (secuencia) o mediante lectura de ficheros CIF.
- Participa en diseno de binders en su variante experimental: optimizacion de secuencias de binder por gradientes con criticos de escalado y ranking de candidatos mediante predicciones de plegado.
- Deteccion de anticuerpos y scoring de CDR mediante ANARCI (requiere `hmmscan` de HMMER en `PATH`).
- No es un modelo de chat, no acepta texto libre ni tool calling, no es multi-idioma.

## Casos de uso

- Prediccion rapida de estructura para cribado de variantes: dada una secuencia de interes, la variante fast de 24 bloques y 14 pasos de muestreo devuelve estructura y confianza con menor coste que la variante completa de 48 bloques, adecuada para filtrar cientos de disenos antes de un analisis mas fino.
- Diseno de binders proteicos: a traves de la variante experimental, se optimizan por gradientes secuencias de binder frente a una diana y se clasifican los candidatos con predicciones de plegado, integrando la evaluacion de CDR con ANARCI y HMMER.
- Analisis de anticuerpos: deteccion de anticuerpos y puntuacion de regiones CDR mediante ANARCI sobre las estructuras predichas, util en pipelines de caracterizacion de repertorios.
- Filas de cribado para laboratorio: uso del modelo para priorizar construcciones antes de expresion y caracterizacion experimental, reduciendo el numero de experimentos necesarios.
- Investigacion en biologia computacional: reproduccion o contraste de resultados del paper "Language Modeling Materializes a World Model of Protein Biology" con un checkpoint intermedio concreto (750k) para estudiar la curva de aprendizaje de los criticos de escalado.
- Integracion en pipelines de diseno proteinico: como modulo dentro de un flujo mayor que combine generacion de candidatos, folding, ranking por confianza y filtrado por distancia/distograma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente estimaciones de coste computacional de una sola pasada para la arquitectura por defecto (variante ESMFold2 completa: 51,208 G FLOPs y 25,591 G MACs), pero no resultados de calidad de prediccion (RMSD, TM-score, lDDT) para esta variante fast ni para el checkpoint 750k. Tampoco hay comparativas numericas con otros modelos de prediccion de estructura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el repo pesa 6,7 GB por el encoder ESMC-6B y el resto de pesos; cargar el modelo completo en fp16 requiere aproximadamente 13-15 GB de VRAM, valor no confirmado por el autor.
- GPU recomendadas: no disponibles. Por tamano del modelo, previsiblemente GPU de gama alta consumer (RTX 4090 de 24 GB) o superiores (A100, H100), pero no hay recomendaciones publicadas.
- Compatibilidad con GPU consumer: probablemente cabe en GPU con 24 GB de VRAM en precision mixta, aunque no hay datos experimentales publicados.
- Opciones de despliegue: `ofoldx` (libreria oficial de la implementacion, instalacion via pip). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion fast (24 bloques, single-sequence) esta pensada para reducir coste frente a la variante completa, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Bloques / MSA | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast 750k (esta) | 24, sin MSA | 6.531 M (card) / 171,29 M (pesos Hub) | no disponible | AGPL-3.0 | oteam en Hugging Face |
| oteam/esmfold2-fast | 24, sin MSA | 6.533,862 M (card) | no disponible | AGPL-3.0 | Hugging Face |
| oteam/esmfold2 | 48, con MSA opcional | 6.579,881 M (card) | no disponible | AGPL-3.0 | Hugging Face |
| oteam/esmfold2-experimental | 48, con MSA | 6.577,468 M (card) | no disponible | AGPL-3.0 | Hugging Face |
| oteam/esmfold2-experimental-fast-base300m-step750k | 24, sin MSA | no disponible | no disponible | AGPL-3.0 | Hugging Face |

La comparativa directa se limita a los propios checkpoints de la serie OFoldX: la variante fast de 24 bloques duplica en velocidad esperada a la variante completa (mitad de bloques, sin MSA) a cambio de potencial perdida de precision. El checkpoint experimental-fast-base600m-step750k se diferencia del fast puro en estar optimizado para el flujo de diseno de binders y en corresponder a un paso intermedio de entrenamiento.

## Limitaciones y advertencias

- El modelo es una implementacion NO OFICIAL; la model card la ha redactado el equipo OFoldX, no los autores originales de Biohub.
- Licencia AGPL-3.0: cualquier uso en red o en producto derivado puede obligar a liberar el codigo; restriccion importante para produccion comercial.
- Es un checkpoint intermedio (750k) de una curva de entrenamiento; su calidad es inferior presumiblemente a los checkpoints finales de la serie.
- Configuracion single-sequence (sin MSA), lo que puede reducir la precision estructural en comparacion con la variante completa.
- Requiere HMMER (`hmmscan`) en el PATH para las funciones de deteccion de anticuerpos y CDR scoring.
- Depende de la libreria `ofoldx` y de descargar el encoder ESMC-6B desde `multimolecule/esmc-6b` (cache de Hugging Face).
- No se han publicado benchmark de calidad estructural, latencia ni sesgos.
- No es un modelo de lenguaje general: cualquier uso conversacional o de texto queda fuera de su proposito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base600m-step750k
- Model card oficial de referencia: https://huggingface.co/oteam/esmfold2-experimental-fast-base600m
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Repositorio oficial Biohub/esm: https://github.com/Biohub/esm
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Checkpoint del encoder: https://huggingface.co/multimolecule/esmc-6b
- Variantes del modelo: oteam/esmfold2, oteam/esmfold2-fast, oteam/esmfold2-experimental, oteam/esmfold2-experimental-fast (todas en Hugging Face).
