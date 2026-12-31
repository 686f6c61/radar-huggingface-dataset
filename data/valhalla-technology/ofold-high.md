# valhalla-technology/ofold-high

## Resumen

OFold-High es un modelo preentrenado para la prediccion de estructuras biomoleculares con representacion atomica completa (all-atom), desarrollado por Valhalla Technology. Cubre proteinas, acidos nucleicos (RNA y DNA), moleculas pequenas y sus complejos, tarea que suele requerir modelos especializados separados. La arquitectura combina embeddings de atomos y tokens con un tronco Pairformer con reciclado y condicionado por alineamiento multiple de secuencias (MSA), embeddings de plantillas, difusion de coordenadas y cabezas de confianza.

El checkpoint publica 2.457.937.280 parametros en formato safetensors y ocupa aproximadamente 9,8 GB en el repositorio de Hugging Face. Es la variante "High" de la familia OFold, que comparte arquitectura y numero de parametros con OFold-Medium; ambas usan expertos compartidos y enrutados en el tronco y en el modelo de difusion.

Su relevancia actual es que llega con licencia MIT y pesos abiertos que reproducen el instantanea original de OFold-High, lo que permite reutilizar el modelo en investigacion y en pipelines de diseno de farmacos y biologia estructural sin las restricciones habituales de otras herramientas de prediccion de estructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con reciclado condicionado por MSA, embeddings de atomos y tokens, difusion de coordenadas y cabezas de confianza, con expertos compartidos y enrutados |
| Parametros totales | 2.457.937.280 |
| Parametros activos | no disponible (el numero de parametros activos tras el enrutado de expertos no se detalla) |
| Longitud de contexto | no disponible (el entrenamiento usa recortes de 512 tokens por estructura) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico: entrada en formato mmCIF) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 9,8 GB) |

## Arquitectura y entrenamiento

OFold combina embeddings de atomos y de tokens con un tronco Pairformer que incorpora reciclado e informacion condicionada por MSA. Sobre esa representacion se anaden embeddings de plantillas (template embeddings), un modulo de difusion de coordenadas para generar posiciones atomicas y cabezas de confianza que estiman la fiabilidad de la prediccion. OFold-Medium y OFold-High comparten arquitectura y numero de parametros, y ambos emplean expertos compartidos y enrutados tanto en el tronco como en el modelo de difusion, con enrutado de expertos consciente de la modalidad.

El entrenamiento se realiza con objetivos de denoising de coordenadas, geometricos y de distogramas para prediccion all-atom. Los datos provienen de estructuras biomoleculares del PDB y de estructuras de destilacion de MGnify, BindingDB y AlphaFold DB. El procedimiento usa recortes de 512 tokens y 64 muestras de difusion por estructura, optimizadores Muon y AdamW con una tasa de aprendizaje que sube con calentamiento hasta 0,001 en 1.000 pasos y luego se mantiene constante, medias moviles exponenciales de los parametros y ponderacion de dominios ERMA con gamma1=0,01 y gamma2=0,05.

## Capacidades

- Prediccion de estructura all-atom de proteinas, RNA, DNA y moleculas pequenas, asi como de sus complejos.
- Condicionamiento por MSA y por plantillas estructurales para mejorar la exactitud en regiones con homologos conocidos.
- Generacion de coordenadas atomicas mediante difusion, con muestreo estocastico (el ejemplo de la documentacion usa seed=1016).
- Cabezas de confianza que acompanan al resultado de inferencia.
- Enrutado de expertos por modalidad (proteinas, acidos nucleicos, moleculas pequenas) dentro del tronco y del modelo de difusion.
- Uso mediante CLI (`ofold pred`) y mediante API de Python (`ofold.pipeline` y `ofold.io.read_structure`).
- Sin soporte documentado de tool calling, agentes, conversacion ni capacidades linguisticas: el pipeline declarado es `other` y la entrada es un fichero mmCIF.

## Casos de uso

- Prediccion de complejos proteina-ligando: dado un mmCIF con la proteina y la molecula pequena, OFold-High genera coordenadas atomicas del complejo gracias a su modelado all-atom y a los expertos enrutados por modalidad.
- Modelado de acido nucleico y complejos nucleoproteicos: cubre RNA y DNA en la misma arquitectura, lo que evita encadenar modelos distintos para proteinas y acidos nucleicos.
- Reconstruccion de regiones sin homologos claros: el modulo de difusion de coordenadas y las cabezas de confianza permiten generar y puntuar conformaciones alternativas cuando el MSA es pobre.
- Generacion de plantillas para modelado por comparacion: las coordenadas predichas pueden reutilizarse como plantillas en pipelines posteriores de prediccion o refinamiento.
- Cribado estructural en descubrimiento temprano: la licencia MIT y los pesos safetensors permiten ejecutar inferencia por lotes sobre candidatos de BindingDB sin restricciones comerciales.
- Validacion de estructuras experimentales: comparar la prediccion con la estructura resuelta y usar las cabezas de confianza para detectar dominios mal depositados o regiones flexibles mal modeladas.
- Integracion en un pipeline de Python: `ofold.pipeline(model="valhalla-technology/ofold-high")` expone una funcion invocable sobre objetos de estructura, apta para automatizacion en un flujo de biologia computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors suman 2.457.937.280 parametros; en precision de 32 bits son unos 9,8 GB, en 16 bits unos 4,9 GB y en 8 bits unos 2,5 GB, sin contar activaciones, MSA, plantillas ni las 64 muestras de difusion. No se publican cifras de memoria pico ni cuantizaciones soportadas.
- GPU recomendadas: no disponible. Por tamano de pesos, una GPU de 24 GB (RTX 4090, A10G) o superior es el punto de partida razonable en 16 bits, y una A100/H100 de 40-80 GB ofrece margen para lotes grandes y complejos con muchos tokens; esta recomendacion es una estimacion propia y no aparece en la documentacion.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas de 24 GB o mas con precision reducida; no hay confirmacion del autor ni requisitos de hardware publicados.
- Opciones de despliegue: la via documentada es el paquete OFold (`pip install git+https://github.com/valhalla-technology/OFold.git`), con CLI `ofold pred` y API de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusion estructural.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / recorte | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OFold-High | 2.457.937.280 | recortes de 512 tokens en entrenamiento; longitud de contexto no disponible | proteinas, RNA, DNA, moleculas pequenas y complejos | MIT | Hugging Face y GitHub |
| OFold-Medium | mismo recuento que OFold-High (arquitectura y parametros compartidos) | recortes de 512 tokens en entrenamiento | proteinas, RNA, DNA, moleculas pequenas y complejos | MIT | no disponible en la informacion proporcionada |
| AlphaFold DB (origen de datos de destilacion) | no disponible | no disponible | proteinas | no disponible | base de datos publica citada como fuente de datos |
| Otros modelos de prediccion all-atom | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa del rendimiento de OFold-High frente a alternativas.
- El entrenamiento usa recortes de 512 tokens; la longitud de contexto real en inferencia y el comportamiento en estructuras muy grandes no se documentan.
- No se detallan sesgos conocidos ni el sesgo de composicion del PDB, MGnify, BindingDB y AlphaFold DB usado para entrenar; el sesgo hacia familias sobredocumentadas en el PDB es un riesgo esperable no cuantificado.
- Las predicciones de difusion pueden producir conformaciones plausibles pero incorrectas; se recomienda usar las cabezas de confianza y no tratar la salida como estructura experimental.
- El estado del repositorio sugiere un lanzamiento reciente (0 descargas y 0 likes en el momento de la consulta), con ecosistema y validacion externa todavia escasos.
- La licencia MIT permite uso comercial, pero el README remite a `./license.md` y no se especifican condiciones adicionales sobre los datos de entrenamiento.
- No se documentan tipos de cuantizacion ni requisitos de memoria, lo que complica el despliegue en hardware limitado.
- El formato de entrada es mmCIF: no acepta secuencias en texto plano ni peticiones en lenguaje natural directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/valhalla-technology/ofold-high
- Checkpoint original de referencia: https://huggingface.co/oteam/ofold-high/tree/f1f1e85865a2cd621ee65bcedf4ed5c8d7ac02d4
- Codigo fuente de OFold: https://github.com/valhalla-technology/OFold
- Informe tecnico: https://github.com/valhalla-technology/OFold/blob/main/report/OFold-Technical-Report.pdf
- Preguntas e incidencias: https://github.com/valhalla-technology/OFold/issues
