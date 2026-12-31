# valhalla-technology/ofold-medium

## Resumen

OFold-Medium es un modelo preentrenado para la prediccion de estructura atomica completa (all-atom) de proteinas, acidos nucleicos (RNA y DNA), moleculas pequenas y sus complejos. Lo publica Valhalla Technology bajo licencia MIT, con una arquitectura propia de difusion de coordenadas combinada con un tronco Pairformer que incorpora informacion de alineamiento multiple de secuencias (MSA) y plantillas estructurales. El checkpoint y la configuracion corresponden a la instantanea original de OFold-Medium alojada en el repositorio oteam/ofold-medium.

El modelo cuenta con 2.457.937.280 parametros (aproximadamente 2,46 mil millones) y se distribuye en formato safetensors, con un repositorio de 9,8 GB. Comparte arquitectura y numero de parametros con la variante OFold-High, diferenciandose en el regimen de entrenamiento y en el uso de expertos compartidos y enrutados tanto en el tronco como en el modelo de difusion.

Su relevancia actual radica en que ofrece una alternativa abierta (MIT) a los sistemas cerrados de prediccion estructural que cubren simultaneamente proteinas, acidos nucleicos y ligandos, lo que facilita su integracion en pipelines academicos e industriales de biologia estructural, diseno de farmacos y anotacion funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco Pairformer condicionado por MSA con reciclado, embeddings de atomos y tokens, embeddings de plantillas, difusion de coordenadas y cabezas de confianza; expertos compartidos y enrutados (MoE) en tronco y difusion |
| Parametros totales | 2.457.937.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los entrenamientos usan recortes de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en datos biomoleculares, no en texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

OFold combina embeddings de atomos y de tokens con un tronco Pairformer condicionado por MSA y con reciclado iterativo, al que se anaden embeddings de plantillas, un modulo de difusion de coordenadas y cabezas de prediccion de confianza. El modelo emplea expertos compartidos y enrutados (mixture of experts) tanto en el tronco como en el modulo de difusion, con enrutamiento de expertos consciente de la modalidad (proteinas, RNA, DNA y ligandos). OFold-Medium y OFold-High comparten esta arquitectura y el mismo recuento de parametros.

El entrenamiento se realiza con objetivos de denoising de coordenadas, objetivos geometricos y de distogramas para la prediccion all-atom. Los datos proceden de estructuras biomoleculares del PDB y de estructuras destiladas de MGnify, BindingDB y AlphaFold DB. El procedimiento utiliza recortes de 512 tokens y 64 muestras de difusion por estructura, optimizadores Muon y AdamW con una tasa de aprendizaje con warmup hasta 0,001 durante 1.000 pasos y mantenida constante despues, medias moviles exponenciales de los parametros del modelo y ponderacion de dominios ERMA con gamma1=0,01 y gamma2=0,05.

## Capacidades

- Prediccion de estructura atomica completa (all-atom) de proteinas.
- Prediccion de estructura de acidos nucleicos: RNA y DNA.
- Modelado de moleculas pequenas y ligandos.
- Prediccion de complejos multimoleculares (proteinas con acidos nucleicos, proteinas con ligandos, etc.).
- Cabezas de confianza que acompanan a la estructura predicha para evaluar la calidad del resultado.
- Condicionamiento por MSA y por plantillas estructurales (templates).
- Difusion de coordenadas con muestreo controlado por semilla (por ejemplo, `seed=1016` en el ejemplo de la model card).
- El modelo no es multilingue ni un modelo de lenguaje: no genera texto libre ni realiza tool calling.

## Casos de uso

- Prediccion de estructuras proteicas a partir de secuencias: se ejecuta el pipeline sobre una estructura de entrada en formato mmCIF y se obtiene un modelo atomico con informe de confianza, util para analisis estructural rapido antes de experimentos de laboratorio.
- Modelado de complejos proteina-ligando: dado un complejo con moleculas pequenas, el modelo puede predecir la conformacion y las interacciones atomica a atomica, lo que ayuda a priorizar candidatos en cribado virtual.
- Prediccion de complejos proteina-RNA o proteina-DNA: el enrutamiento consciente de la modalidad permite modelar interfaces con acidos nucleicos, util en estudios de regulacion transcripcional y ribonucleoproteinas.
- Anotacion estructural de metagenomas: al haberse entrenado con estructuras destiladas de MGnify, resulta adecuado para asignar estructura a proteinas de origen metagenomico sin homologo estructural conocido.
- Modelado de union en farmacos: el uso de datos de BindingDB durante el entrenamiento lo orienta a la prediccion de estructuras de union de ligandos farmacologicos.
- Integracion en pipelines de biologia estructural: el modelo se invoca desde CLI (`ofold pred`) o desde Python (`ofold.pipeline`), por lo que puede automatizarse en flujos de anotacion masiva de estructuras.
- Comparacion y refinado de modelos de AlphaFold DB: las estructuras destiladas de AlphaFold DB forman parte del entrenamiento, lo que permite contrastar y refinar predicciones existentes con una prediccion de coordenadas atomica completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 2,46 mil millones de parametros en precision de 16 bits requiere en torno a 5 GB solo para los pesos, sin contar las activaciones del tronco Pairformer, la MSA y el modulo de difusion, que suelen dominar el consumo de memoria.
- GPU recomendadas: no disponible. Por el tamano del modelo y la naturaleza de la prediccion estructural, se espera que las GPUs de clase A100, H100 o L40S sean el entorno natural, pero la model card no lo especifica.
- Compatibilidad con GPU de consumo: no disponible. El repositorio ocupa 9,8 GB, por lo que los modelos en precision reducida podrian caber en GPUs de 24 GB o mas, pero no hay datos confirmados.
- Opciones de despliegue: el paquete oficial OFold (instalable con `pip install git+https://github.com/valhalla-technology/OFold.git`), con interfaz CLI y API de Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de OFold-Medium en benchmarks ni de comparativas publicadas en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable con otros modelos de prediccion estructural.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OFold-Medium | 2.457.937.280 | no disponible | no disponible | MIT | safetensors, Hugging Face, codigo en GitHub |
| OFold-High | mismo recuento de parametros (no disponible el numero exacto) | no disponible | no disponible | MIT | no disponible |
| oteam/ofold-medium | mismo checkpoint (instantanea original) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No se han publicado datos de sesgo, calidad de prediccion ni evaluacion por tipo de molecula; no pueden verificarse afirmaciones sobre el rendimiento relativo frente a otros predictores.
- Al ser un modelo de difusion de coordenadas, la salida es estocastica y depende de la semilla; no se documenta la variabilidad entre ejecuciones.
- Los resultados se basan en recortes de 512 tokens durante el entrenamiento; el comportamiento con complejos mucho mayores no esta documentado, por lo que puede degradarse o requerir estrategias de particion.
- Licencia MIT: permisiva y compatible con uso comercial, sin restricciones de atribucion mas alla de la propia licencia. Requiere conservar el aviso de copyright.
- El repositorio figura con 0 descargas y 0 likes en Hugging Face y fue creado/actualizado el mismo dia (31 de diciembre de 2026), por lo que no existe validacion comunitaria ni evidencia publica de uso en produccion.
- Es un modelo especializado en biologia estructural: no procesa lenguaje natural, no soporta tool calling ni agentes, y no debe emplearse en tareas de texto.
- Riesgo de alucinacion estructural: como todo predictor, puede generar conformaciones plausibles pero incorrectas en regiones desordenadas o sin soporte en la MSA o en las plantillas; se recomienda revisar las cabezas de confianza y validar experimentalmente.
- No se dispone de informacion sobre privacidad, generacion de contenido bioseguro ni Politica de uso responsable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/valhalla-technology/ofold-medium
- Instantanea original del checkpoint: https://huggingface.co/oteam/ofold-medium/tree/a342bc2c340196e75dc25e78763adfc2f5cd98cd
- Codigo fuente de OFold: https://github.com/valhalla-technology/OFold
- Informe tecnico: https://github.com/valhalla-technology/OFold/blob/main/report/OFold-Technical-Report.pdf
- Issues y preguntas: https://github.com/valhalla-technology/OFold/issues
