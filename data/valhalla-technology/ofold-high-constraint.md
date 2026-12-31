# valhalla-technology/ofold-high-constraint

## Resumen

OFold-High-Constraint es un modelo preentrenado de prediccion de estructura atomica completa (all-atom) para proteinas, acidos nucleicos (ADN y ARN), moleculas pequenas y sus complejos. Lo publica Valhalla Technology bajo licencia MIT y se distribuye en formato safetensors con la libreria `ofold`. El checkpoint cuenta con aproximadamente 2.458 millones de parametros y un tamano de repositorio de 9,8 GB.

El modelo resuelve el problema de la prediccion estructural biomolecular incorporando condicionamiento de interacciones aprendido en el tronco Pairformer: canales dirigidos `SITE` de pertenencia a interfaz y canales simetricos `CONTACT` (distancia minima entre atomos pesados inferior o igual a 4,5 A) se inyectan en la representacion inicial de pares mediante capas de proyeccion inicializadas a cero y sin sesgo (`interaction_site`, `interaction_contact`).

Su relevancia reside en que permite introducir restricciones experimentales o de diseno (sitios de interaccion y contactos conocidos) en el proceso de prediccion, algo util en biologia estructural y diseno de moleculas. Cuando no se aportan restricciones, las caracteristicas de interaccion son todo ceros y el tronco base de OFold-High permanece inalterado. La ficha se basa unicamente en la informacion disponible del repositorio; no hay datos publicados de benchmarks, idiomas ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco condicionado por MSA y reciclado, embeddings de atomos y tokens, embeddings de plantilla, difusion de coordenadas y cabezas de confianza |
| Parametros totales | 2.457.938.816 (aproximadamente 2,46 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de prediccion estructural, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `ofold`) |

## Arquitectura y entrenamiento

OFold combina embeddings de atomos y de tokens con un tronco Pairformer condicionado por MSA y con reciclado, embeddings de plantilla, difusion de coordenadas y cabezas de confianza. La variante High-Constraint extiende OFold-High con condicionamiento de interacciones aprendido en el tronco: canales `SITE` (membresia de interfaz, dirigidos) y canales `CONTACT` (simetricos, con umbral de 4,5 A de distancia minima entre atomos pesados) se inyectan en la representacion inicial de pares a traves de proyecciones sin sesgo inicializadas a cero. La configuracion `model.json` activa el condicionamiento con `"interactions": {"enabled": true, "schema_version": 1, "threshold": 4.5, ...}` y `processor.json` fija `"interactions": true`.

El entrenamiento emplea objetivos de denoising de coordenadas, geometricos y de distograma para la prediccion de estructura atomica completa. Los datos proceden de estructuras biomoleculares del PDB y de estructuras de destilacion de MGnify, BindingDB y AlphaFold DB. No se especifican en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Prediccion de estructura atomica completa de proteinas, ARN, ADN y moleculas pequenas.
- Prediccion de complejos biomoleculares (proteinas con acidos nucleicos y ligandos).
- Condicionamiento por restricciones de interaccion: sitios de interfaz (`SITE`) y contactos (`CONTACT`) con umbral de 4,5 A.
- Uso de embeddings de plantilla y tronco condicionado por MSA con reciclado.
- Difusion de coordenadas para generacion de conformaciones.
- Cabezas de confianza para estimar la fiabilidad de la prediccion.
- No dispone de tool calling, agentes, capacidades multilingues de texto ni modo de razonamiento conversacional.

## Casos de uso

- Prediccion de estructura de proteinas a partir de un archivo mmCIF: se ejecuta `ofold pred -i input.cif -m valhalla-technology/ofold-high-constraint -o output` para obtener la estructura atomica completa y un informe de confianza, adecuado para analisis estructural rutinario.
- Modelado de complejos proteina-ligando: el modelo predice estructuras all-atom incluyendo moleculas pequenas, util en cribado estructural y analisis de sitios de union.
- Prediccion de complejos proteina-ADN o proteina-ARN: al soportar acidos nucleicos, permite estudiar interfaces de union con acidos nucleicos.
- Incorporacion de restricciones experimentales: usando los canales `SITE` y `CONTACT` se pueden imponer contactos conocidos (por ejemplo, de mutagensis o cross-linking) para guiar la prediccion hacia conformaciones compatibles.
- Diseno computacional con restricciones de interfaz: el condicionamiento dirigido `SITE` permite especificar que residuos participan en una interfaz, util en diseno de proteinas y complejos.
- Validacion de modelos estructurales: las cabezas de confianza y el informe asociado permiten priorizar predicciones para validacion experimental posterior.
- Integracion en pipelines de biologia estructural: la API de Python (`ofold.pipeline` y `ofold.io.read_structure`) facilita la ejecucion por lotes sobre conjuntos de estructuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 2,46 mil millones de parametros y pesos en safetensors de 9,8 GB, se requiere memoria suficiente para cargar el checkpoint completo (del orden de decenas de GB en funcion de la precision y del pipeline de difusion).
- GPU recomendadas: no disponible en la informacion; por el tamano del modelo se orienta a GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio (9,8 GB) y la ausencia de cuantizaciones documentadas hacen improbable su ejecucion comoda en GPU de consumo sin reducir precision.
- Opciones de despliegue: libreria `ofold` (instalable desde `git+https://github.com/valhalla-technology/OFold.git`), con CLI `ofold pred` y API de Python.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como AlphaFold o modelos de prediccion estructural similares. La informacion disponible solo indica que el checkpoint y la configuracion coinciden con el snapshot original de `oteam/ofold-high-constraint`.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OFold-High-Constraint | 2.457.938.816 | no disponible | no disponible | MIT | Hugging Face (valhalla-technology) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay datos publicados de benchmarks en la informacion disponible, por lo que no se puede verificar su precision frente a otros predictores estructurales.
- Sesgos conocidos: no disponibles; el modelo se entrena con PDB y estructuras de destilacion de MGnify, BindingDB y AlphaFold DB, lo que puede sesgar su cobertura hacia tipos de estructura sobrerrepresentados en esas fuentes.
- Riesgo de alucinacion estructural: como todo predictor de estructuras, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones desordenadas o sin homologia; se recomienda usar las cabezas de confianza.
- Limitaciones de contexto o idioma: no aplica en el sentido de texto; no se documentan limites de longitud de secuencia o de tamano de complejo.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; el autor publica las condiciones en `license.md`.
- Caveats para produccion: el modelo depende de la libreria `ofold` y de archivos mmCIF de entrada; no se documentan cuantizaciones ni requisitos de hardware concretos, lo que complica el despliegue en entornos con recursos limitados. El condicionamiento de interacciones solo tiene efecto si se proporcionan restricciones; sin ellas el comportamiento es el del tronco base OFold-High.

## Enlaces

- Hugging Face: https://huggingface.co/valhalla-technology/ofold-high-constraint
- Snapshot original: https://huggingface.co/oteam/ofold-high-constraint/tree/a3dabcfdc854968b46594a4710ab0fdc9d56aa07
- Codigo fuente OFold: https://github.com/valhalla-technology/OFold
- Informe tecnico (PDF): https://github.com/valhalla-technology/OFold/blob/main/report/OFold-Technical-Report.pdf
- Ejemplos de restricciones de interaccion: https://github.com/valhalla-technology/OFold/blob/main/examples/README.md
- Preguntas e incidencias: https://github.com/valhalla-technology/OFold/issues
