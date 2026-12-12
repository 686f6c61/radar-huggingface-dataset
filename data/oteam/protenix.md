# oteam/protenix

## Resumen

Protenix es un modelo de prediccion de estructura biomolecular a nivel atomico, disenado para predecir la conformacion tridimensional de proteinas, acidos nucleicos (ADN y ARN), pequenas moleculas y sus complejos. La implementacion original corresponde al equipo AML AI4Science de ByteDance, mientras que el repositorio aqui descrito (`oteam/protenix`) es una implementacion no oficial publicada por el equipo OFoldX, que ha portado los pesos al formato safetensors y a su propia libreria `ofoldx`.

Se trata de una reproduccion abierta de AlphaFold3: combina embeddings de atomos y tokens con un tronco Pairformer condicionado por MSA, difusion de coordenadas EDM y cabezas de distograma y confianza. La variante por defecto (v1.0) cuenta con 368,6 millones de parametros, 48 bloques Pairformer, 4 etapas de MSA y 10 pasadas de tronco, con un tamano de representacion single de 384 y pair de 128.

Su relevancia radica en que ofrece una alternativa de codigo abierto (licencia AGPL-3.0) a AlphaFold3 para el modelado de complejos multimoleculares, incluyendo interacciones proteina-ligando y proteina-acido nucleico, con soporte para plantillas estructurales alineadas y variantes con condicionamiento por restricciones. El modelo no es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino estructuras moleculares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco condicionado por MSA, difusion de coordenadas EDM, cabezas de distograma y confianza |
| Parametros totales | 368.599.859 (368,6 M) en la variante v1.0 por defecto |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; la entrada es una estructura molecular, no una secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

## Arquitectura y entrenamiento

Protenix emplea una arquitectura de prediccion estructural inspirada en AlphaFold3. El modelo combina embeddings de atomos y tokens con un tronco Pairformer (48 bloques en la variante base) que se ejecuta de forma reciclada (10 pasadas de tronco) y esta condicionado por informacion de alineamiento multiple de secuencias (MSA, 4 etapas). Sobre esa representacion, una difusion de coordenadas de tipo EDM genera las posiciones atomicas, mientras que cabezas auxiliares de distograma y confianza estiman la calidad de la prediccion. Las representaciones internas usan dimensiones single de 384 y pair de 128.

El modelo acepta plantillas estructurales alineadas (tanto en los checkpoints v1.0 como en Protenix-v2) y dispone de variantes especificas con condicionamiento estructural o por restricciones, que incorporan evidencia estructural adicional. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset; unicamente referencia las publicaciones tecnicas del equipo original (Protenix, Protenix-Mini, Protenix-v1 y Protenix-v2) para los detalles de entrenamiento. Tampoco se especifica en la informacion disponible si se emplearon tecnicas de RLHF o DPO (no aplicables en el sentido habitual a un modelo de este tipo). Como innovaciones destacables, la familia incluye variantes Mini y Tiny con difusion de pocos pasos y un conmutador de modelo de lenguaje de proteinas (pLM, ESM2) para acelerar la inferencia, asi como guiado quimico sin entrenamiento (`ProtenixTfgGuidance`) durante el muestreo.

## Capacidades

- Prediccion de estructura tridimensional a nivel atomico de proteinas.
- Prediccion de estructura de acidos nucleicos (ADN y ARN).
- Prediccion de estructura de pequenas moleculas y ligandos.
- Modelado de complejos multimoleculares (proteina-proteina, proteina-ligando, proteina-acido nucleico).
- Uso de plantillas estructurales alineadas para mejorar la prediccion (v1.0 y v2).
- Condicionamiento por restricciones atomicas mediante registros `ProtenixAtomContact`.
- Condicionamiento por estructura de referencia en las variantes structure-conditioned.
- Guiado quimico sin entrenamiento durante el muestreo (`ProtenixTfgGuidance`), desactivado por defecto.
- Generacion de multiples muestras estructurales ordenadas junto con valores de confianza asociados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingues, al no ser un modelo linguistico.

## Casos de uso

- Descubrimiento de farmacos: prediccion del modo de union de un ligando pequeno a una diana proteica para priorizar compuestos antes de la validacion experimental, aprovechando el modelado atomico de complejos proteina-ligando.
- Biologia estructural de complejos proteina-ADN/ARN: modelado de interacciones entre factores de transcripcion y sus sitios de union en el ADN, o de complejos ribonucleoproteicos, gracias al soporte nativo de acidos nucleicos.
- Prediccion de estructura de proteinas sin estructura experimental: generacion de modelos tridimensionales a partir de MSA para proteinas de las que no se dispone de estructura resuelta por cristalografia o criomicroscopia.
- Refinamiento con plantillas: uso de estructuras homologas conocidas como plantillas alineadas para mejorar la precision en familias proteicas con parientes estructurales caracterizados.
- Validacion experimental guiada: empleo de los valores de confianza y del distograma para seleccionar constructos o mutantes con mayor probabilidad de plegarse correctamente antes de sintetizarlos.
- Modelado con restricciones experimentales: incorporacion de contactos atomicos derivados de datos de reticulacion o mutagenesis mediante `ProtenixAtomContact` para restringir el espacio conformacional.
- Diseno de moleculas y biologia sintetica: evaluacion estructural de disenos de proteinas o nucleicos generados por otros metodos, usando Protenix-v2 para ampliar el alcance del diseno biomolecular.
- Analisis por lotes en pipelines bioinformaticos: integracion via la libreria `ofoldx` en flujos automatizados de prediccion estructural con semillas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 368,6 M de parametros (aproximadamente 1,5 GB en safetensors en precision de entrenamiento), el peso del modelo es modesto, pero el consumo real depende de la longitud de la secuencia, el tamano del MSA y el numero de muestras de difusion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el perfil de memoria de los modelos de plegamiento con MSA y difusion, se recomienda una GPU con memoria amplia (gama profesional tipo A100/H100) para complejos grandes, aunque no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada; el peso del modelo es reducido, pero el coste de memoria del tronco Pairformer y de la difusion crece con la longitud de la molecula.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (pip install ofoldx), con pipeline `ofoldx.pipeline("fold", model="oteam/protenix")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Protenix (v1.0, este repo) | 368,6 M | no aplica | Prediccion estructural atomica | AGPL-3.0 | Hugging Face (pesos) y GitHub (codigo) |
| AlphaFold3 | no disponible | no aplica | Prediccion estructural atomica | no disponible | no disponible |
| Protenix-v2 (misma familia) | 464,6 M | no aplica | Prediccion estructural atomica | AGPL-3.0 | Hugging Face (requiere conversion local a OFoldX) |
| Protenix-Mini (misma familia) | 134,1 M | no aplica | Prediccion estructural atomica | AGPL-3.0 | Hugging Face |

La comparativa con AlphaFold3 se limita a la referencia de la publicacion original; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. Las variantes de la propia familia Protenix (Mini, Tiny, v2) difieren en numero de bloques Pairformer, etapas de MSA y tamano de representacion pair, segun la tabla de especificaciones de la model card.

## Limitaciones y advertencias

- Implementacion no oficial: el repositorio `oteam/protenix` es una reproduccion de OFoldX, no la version publicada por ByteDance; los pesos han sido convertidos y pueden diferir del checkpoint original.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial en servicios en red requiere revisar el cumplimiento de la licencia y distribuir el codigo fuente correspondiente.
- Requisitos de entrada estrictos: los atomos deben tener elementos y cargas formales conocidos; entradas mal formateadas pueden producir resultados invalidos.
- Riesgo de predicciones erroneas: como todo modelo de plegamiento, puede generar estructuras plausibles pero incorrectas; es imprescindible consultar los valores de confianza y el distograma.
- Sesgos de los datos de entrenamiento: la model card no detalla la composicion del dataset, por lo que no puede evaluarse el sesgo hacia determinadas familias proteicas o tipos de ligando.
- Limitaciones de contexto: no se especifica el limite maximo de longitud de secuencia o de atomos soportado; los complejos grandes pueden exceder la memoria disponible.
- Variantes que requieren pasos adicionales: Protenix-v2, Mini, Tiny, Mini ESM y Mini ISM necesitan un repositorio OFoldX local convertido desde el checkpoint original; las variantes Mini ESM e ISM requieren ademas el checkpoint de ESM2.
- Sin soporte linguistico: no debe emplearse para tareas de texto, dialogo, codigo o agentes.
- Ausencia de benchmarks publicados en la informacion disponible: no es posible validar el rendimiento relativo frente a AlphaFold3 u otras alternativas con los datos aportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/protenix
- Variante con corte de datos posterior: https://huggingface.co/oteam/protenix-20250630
- Variante v0.5 base: https://huggingface.co/oteam/protenix-v0.5
- Variante v0.5 base (alias): https://huggingface.co/oteam/protenix-base
- Variante con restricciones: https://huggingface.co/oteam/protenix-constraint
- Variante mini con condicionamiento estructural: https://huggingface.co/oteam/protenix-mini-tmpl
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Repositorio oficial de Protenix: https://github.com/bytedance/Protenix
- Paper Protenix: https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini: https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
