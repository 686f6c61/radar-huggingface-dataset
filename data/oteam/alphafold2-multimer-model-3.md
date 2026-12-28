# oteam/alphafold2-multimer-model-3

## Resumen

`oteam/alphafold2-multimer-model-3` es una implementación no oficial de AlphaFold 2 en su variante Multimer, publicada por el equipo OFoldX (OTeam-AI4S) en formato safetensors y con la librería de inferencia `ofoldx`. El modelo predice estructuras tridimensionales de complejos proteicos multi-cadena a partir de secuencias de aminoácidos, alineamientos múltiples (MSA) y plantillas estructurales opcionales, y corresponde al checkpoint `model_1_multimer_v3` del linaje AlphaFold-Multimer.

La arquitectura reproduce el diseño original de DeepMind: un Evoformer de 48 bloques que actualiza de forma conjunta las representaciones de MSA y de pares de residuos, seguido de un módulo estructural de atención en puntos invariantes que predice marcos de backbone, ángulos de cadena lateral, coordenadas atómicas y confianza. La variante Multimer añade MSAs emparejados y características relativas entre cadenas para resolver complejos proteicos.

Es relevante porque ofrece una alternativa abierta y reempaquetada (pesos en safetensors, integración con la API de `ofoldx`) frente al repositorio oficial de DeepMind, con unas 93,31 millones de parámetros y un tamaño de repositorio de 0,4 GB. El modelo no es un modelo de lenguaje: su pipeline es `other` y su dominio es la biología estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + 4 bloques extra-MSA + modulo estructural de 8 bloques con invariant point attention |
| Parametros totales | 93.310.091 (~93,31 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de prediccion estructural; MSA de 256, representacion de pares de 128 y single de 384) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura AlphaFold 2 descrita por Jumper et al. (2021). El tronco (trunk) procesa la MSA y la representacion de pares de residuos a traves de 48 bloques Evoformer, con 4 bloques adicionales para el modulo extra-MSA y 8 bloques en el modulo estructural con atención en puntos invariantes. La configuracion por defecto establece MSA de tamaño 256, pair de 128 y single de 384. En la variante Multimer el tronco admite hasta 21 pasadas (20 mas la inicial), con parada temprana cuando la estructura predicha converge; las variantes monomero usan 4 pasadas segun la tabla de especificaciones del autor. El checkpoint corresponde a `model_1_multimer_v3`.

El entrenamiento emplea MSAs emparejados y características relativas entre cadenas para modelar interfases de complejos, y la librería `ofoldx` incluye una funcion de perdida especifica para preentrenamiento con MSA enmascarado (`AlphaFold2MaskedMsaLoss`). No se documenta en la informacion disponible el numero de tokens, la composicion del dataset, ni el uso de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se publican en la informacion proporcionada datos de FLOPs o MACs para la variante Multimer (solo se reportan 1,654 GFLOPs y 0,823 GMACs para la variante Monomer pTM).

## Capacidades

- Prediccion de estructura 3D de complejos proteicos multi-cadena a partir de secuencias, MSA y plantillas opcionales.
- Prediccion conjunta de marcos de backbone, angulos de cadena lateral y coordenadas atomicas.
- Estimacion de confianza de la prediccion (pLDDT en el modulo estructural; pTM y PAE presentes en la variante `alphafold2-ptm`).
- Incorporacion de MSAs emparejados y características relativas entre cadenas para modelar la interfase del complejo.
- Parada temprana del tronco cuando la estructura converge, reduciendo el coste de las pasadas adicionales (hasta 21 pasadas en Multimer).
- Soporte de evaluacion con estructura inicial aproximada (initial guess), utilizado en diseño de binders proteicos, mediante las clases `AlphaFold2InitialGuessModel`, `AlphaFold2InitialGuessProcessor` y `AlphaFold2InitialGuessPipeline`.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, vision, audio, tool calling ni agentes: es un modelo especifico de biologia estructural.

## Casos de uso

- Prediccion de interfases y ensamblados proteicos: dado un conjunto de secuencias de cadenas que forman un complejo, el modelo genera una estructura candidate con estimaciones de confianza (pLDDT/pTM) para priorizar interacciones en estudios de biologia estructural.
- Seleccion de candidatos en diseño de proteinas: combinado con el modo initial guess, permite evaluar binders diseñados de novo y filtrar los que forman complejos plausibles antes de pasar a validacion experimental.
- Anotacion funcional de genomas para organismos poco estudiados: la dependencia de MSA permite incorporar homologia de bases de datos existentes para proponer estructuras de proteinas nuevas, acelerando la priorizacion experimental.
- Analisis de variantes y mutaciones en complejos: ejecutando predicciones con y sin una mutacion concreta se comparan confianzas y se identifican cambios en la interfase que pueden correlacionarse con fenotipos.
- Uso en pipelines bioinformaticos de investigacion: la API de `ofoldx` (configuracion, procesador, modelo y pipeline) se integra en flujos automatizados con entrada en tensores crudos (`AlphaFold2MultimerInput`) y salida estructurada (`AlphaFold2Output`), lo que facilita el procesado por lotes.
- Docencia y replicacion cientifica: sirve para reproducir las predicciones del paper original sin depender del repositorio oficial, comparando resultados con la implementacion de referencia.
- Evaluacion comparativa de arquitecturas: el checkpoint permite medir el impacto de distintas configuraciones (numero de reciclados, MSA enmascarado) en la calidad estructural antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como GDT-TS, lDDT, RMSD ni comparaciones cuantitativas con AlphaFold-Multimer oficial u otros modelos, y solo reporta estimaciones de FLOPs/MACs para la variante Monomer pTM.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial en la informacion proporcionada. Con ~93,31 millones de parametros, los pesos en fp32 ocupan aproximadamente 0,37 GB y en fp16 aproximadamente 0,19 GB; a esto hay que sumar los tensores intermedios del Evoformer, que dominan el consumo y crecen con la longitud de la secuencia y el tamaño de la MSA (256) y de la representacion de pares (128).
- GPU recomendadas: no se especifican en la model card. Por el perfil de AlphaFold 2 y el tamaño del modelo, el despliegue tipico se realiza en GPUs de datacenter como A100 o H100, aunque el modelo puede ejecutarse en GPUs de consumo como RTX 4090 o RTX 3090 con secuencias y complejos de tamaño moderado.
- Cabe en GPU de consumo: si, segun el tamano de la secuencia y de la MSA; el limite practico lo marca la memoria de activaciones y la longitud total del complejo, no el tamano de los pesos.
- Opciones de despliegue: la libreria `ofoldx` (modelos `AlphaFold2MultimerModel`, `AlphaFold2MultimerProcessor` y `AlphaFold2MultimerPipeline`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que Multimer puede detener el tronco antes de completar las 21 pasadas cuando la estructura converge, lo que reduce el coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / escala de entrada | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-multimer-model-3 | ~93,31 M | MSA 256, pair 128, single 384; hasta 21 pasadas | Complejos multi-cadena | AGPL-3.0 | Hugging Face (22 descargas, 0 likes) |
| oteam/alphafold2-multimer | ~93,31 M | Misma arquitectura Multimer | Complejos multi-cadena | no disponible en la informacion | Hugging Face |
| oteam/alphafold2-ptm | ~93,32 M | Misma arquitectura Monomer | Monomero con pTM y PAE | no disponible en la informacion | Hugging Face |
| oteam/alphafold2 | ~93,32 M | Misma arquitectura Monomer | Monomero con pLDDT | no disponible en la informacion | Hugging Face |
| AlphaFold 2 oficial (google-deepmind/alphafold) | ~93 M | Configuracion equivalente | Monomero y Multimer (v3) | no disponible en la informacion | GitHub (repositorio oficial) |

No se dispone de datos cuantitativos de rendimiento para comparar con modelos de otras familias (por ejemplo AlphaFold 3 o predicciones basadas en protein language models), por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- No es una implementacion oficial: la model card advierte explicitamente de que el equipo de DeepMind no redacto esta ficha y de que el repositorio oficial es `google-deepmind/alphafold`. La equivalencia numerica con los pesos originales no esta documentada en la informacion disponible.
- Licencia AGPL-3.0: impone obligaciones de copyleft e distribucion de codigo fuente a los derivados que se distribuyan o se ofrezcan como servicio en red; conviene revisar el uso comercial con atencion antes de productos derivados.
- Dependencia de MSA y plantillas: la calidad de la prediccion depende de la profundidad del alineamiento multiple; sin MSA suficiente el rendimiento cae, aunque no se documentan en la ficha cuantificaciones concretas.
- No se documentan sesgos especificos ni riesgos de alucinacion en el sentido de modelos de lenguaje; el riesgo aqui es una confianza pLDDT/pTM demasiado optimista en regiones desordenadas, que debe interpretarse con cautela.
- Limitaciones de longitud: el uso de MSA de 256 y pair de 128 limita implicitamente el detalle en complejos muy grandes; no se especifica un limite maximo de residuos en la informacion disponible.
- No es multilingue ni generativo: no debe emplearse fuera de su dominio de prediccion estructural, y su pipeline_tag es `other`.
- Pocos datos de uso publico: 22 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de validacion comunitaria.
- La compatibilidad con `ofoldx` condiciona el despliegue: no hay variantes GGUF ni cuantizaciones publicadas, y la integracion con otros frameworks de inferencia no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-multimer-model-3
- Repositorio de codigo de OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial de AlphaFold 2: https://github.com/google-deepmind/alphafold
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper de initial guess (diseño de binders): https://doi.org/10.1038/s41467-023-38328-5
- Variantes de la familia:
  - https://huggingface.co/oteam/alphafold2
  - https://huggingface.co/oteam/alphafold2-ptm
  - https://huggingface.co/oteam/alphafold2-multimer
