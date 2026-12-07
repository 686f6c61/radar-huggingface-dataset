# qzzhang/PlantGeneAnn-v2-preview

## Resumen

PlantGeneAnn-v2-preview es un checkpoint de vista previa del modelo PlantGeneAnn-v2-Angiospermae, una herramienta de anotacion ab initio de estructura genica codificante de proteinas en genomas de plantas. Lo desarrolla el grupo hu-lab y se distribuye bajo licencia MIT. El modelo predice estados genicos a nivel de nucleotido en ambas hebras del genoma a partir de un modelo fundacional de genoma (GFM) y convierte esas predicciones en modelos genicos biologicamente validos mediante decodificacion con un modelo semi-Markov (SMM).

El repositorio identificado como qzzhang/PlantGeneAnn-v2-preview es un preview con 52 descargas y 0 likes, creado el 25 de agosto de 2026 y actualizado el 16 de octubre de 2026, con un tamano de 0,8 GB. La model card enlaza como checkpoint principal a PlantGeneAnn-v2-Angiospermae, por lo que este preview debe considerarse una version intermedia orientada a validacion y no el artefacto de referencia para produccion.

La relevancia del modelo esta en su enfoque: sustituir pipelines de anotacion heuristica por un modelo fundacional afinado con decodificacion estructurada, de modo que las predicciones respeten la sintaxis genica (marco de lectura, sitios donador y aceptador de splicing, fases de intron). No es un modelo de lenguaje general: es una herramienta de bioinformatica especializada en genomas de angiospermas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | caduceus_ph (modelo fundacional de genoma, segun el tag del repositorio); decodificacion posterior con modelo semi-Markov (SMM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; opera sobre secuencias de ADN) |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (tag pytorch, custom_code); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags del repositorio es caduceus_ph, una familia de modelos fundacionales de genoma basada en transformadores con atencion bidireccional adaptada a secuencias genomicas largas y a la doble hebra. Sobre esa base, PlantGeneAnn anade una cabeza de prediccion de estados genicos a nivel de nucleotido para ambas hebras y un decodificador de modelo semi-Markov que impone restricciones biologicas al ensamblado de exones e intrones, evitando transiciones de estado invalidas que un decodificador independiente por posicion produciria.

El modelo se presenta como afinado (fine-tuned) a partir de un modelo fundacional de genoma, segun el titulo del articulo asociado. La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus de genomas de plantas utilizado, ni si hubo etapas de RLHF o DPO; al tratarse de una tarea de etiquetado estructurado, el entrenamiento supervisado sobre anotaciones de referencia es el regimen esperable, pero no se confirma en la informacion disponible. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion linear.

## Capacidades

- Prediccion de estructura genica codificante de proteinas a nivel de nucleotido en ambas hebras del genoma.
- Anotacion ab initio, es decir, sin depender de evidencia transcriptomica externa (ARN-seq) ni de proteinas homologas.
- Decodificacion con modelo semi-Markov que produce modelos genicos biologicamente validos (respeto de marcos de lectura y fases de intron).
- Especializacion en angiospermas (plantas con flor) en la version v2-Angiospermae.
- Integracion en un pipeline de anotacion completo distribuido en el repositorio de GitHub del autor.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento; no aplican a esta tarea.
- Capacidades multilingues: no aplica; la entrada es secuencia genomica, no texto en lenguaje natural.

## Casos de uso

- Anotacion de genomas de plantas recien ensamblados: dado un ensamblado draft de una angiosperma sin anotacion previa, el pipeline predice modelos genicos completos sin necesidad de ARN-seq, lo que acelera la publicacion de genomas en bases de datos publicas.
- Curado de anotaciones existentes: comparar las predicciones ab initio con anotaciones depositadas para detectar genes omitidos, exones mal definidos o modelos con marcos de lectura rotos, usando el decodificador SMM como filtro de validez biologica.
- Genomas de especies no modelo: para especies ornamentales, forestales o de interes agronomico sin recursos transcriptomicos, el modelo ofrece una primera anotacion utilizable como base para refinamiento manual.
- Mejora de la prediccion de genes en regiones repetitivas o densas en genes: al operar a nivel de nucleotido en ambas hebras con un GFM, puede resolver casos donde los pipelines basados en HMM clasicos fallan por falta de senal.
- Generacion de conjuntos de entrenamiento para otros modelos: las anotaciones producidas pueden servir como etiquetas pseudo-reales para entrenar clasificadores de elementos genomicos o modelos de splicing en plantas.
- Analisis comparativo de estructura genica entre especies: anotar de forma homogenea varios genomas con el mismo modelo permite comparar numero de exones, longitudes de intron y fases sin el sesgo de pipelines distintos.
- Integracion en flujos de anotacion automatizados: el pipeline de GitHub permite encadenar el modelo con pasos de filtrado y formateo (GFF3) en entornos de bioinformatica reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0,8 GB, lo que sugiere un checkpoint de dimensiones moderadas, pero no se especifica el numero de parametros ni el pico de memoria durante la decodificacion SMM.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es plausible que quepa en GPU de consumo, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: no confirmado; el dato de 0,8 GB de repositorio es compatible con ello, pero debe validarse.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de genomica con custom_code, el despliegue previsible es via PyTorch y el pipeline de GitHub del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantGeneAnn-v2-preview | GFM + decodificacion SMM para anotacion genica en plantas | no disponible | no disponible | MIT | Hugging Face (preview) |
| PlantGeneAnn-v2-Angiospermae | Checkpoint principal del mismo pipeline | no disponible | no disponible | MIT | Hugging Face |
| Herramientas ab initio clasicas (p. ej. Augustus, GeneMark) | HMM y modelos estadisticos con entrenamiento por especie | no aplica (no neuronal) | no aplica | variable | Amplia trayectoria, requieren entrenamiento por genoma |
| Modelos fundacionales de genoma generales (familia Caduceus) | Transformer bidireccional sobre ADN | no disponible en esta ficha | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Version preview: el repositorio es un checkpoint de vista previa; la model card remite a PlantGeneAnn-v2-Angiospermae como modelo de referencia. No debe usarse el preview como artefacto de produccion sin validacion.
- Ambito taxonomico restringido a angiospermas; el rendimiento en gimnospermas, helechos, musgos o genomas muy atipicos no esta documentado.
- Anotacion ab initio: sin evidencia transcriptomica, es esperable un cierto porcentaje de modelos genicos erroneos (fusiones, genes divididos, exones fantasma); se recomienda validacion con ARN-seq cuando exista.
- Riesgo de alucinacion estructural: el modelo puede generar modelos genicos sintacticamente validos pero biologicamente falsos; el decodificador SMM garantiza coherencia de estados, no veracidad biologica.
- Sesgos de entrenamiento: no se documenta la composicion del corpus de genomas, por lo que se desconoce el sesgo hacia determinados linajes, tamanos de genoma o densidades genicas.
- Idiomas: no aplica; no es un modelo de lenguaje natural.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero debe conservarse el aviso de copyright; conviene verificar la licencia de los datos de entrenamiento y de las anotaciones de referencia, no detallada.
- Requiere codigo personalizado (tag custom_code): la carga del modelo depende del repositorio del autor, lo que anade riesgo de mantenimiento y de compatibilidad con versiones futuras de PyTorch.
- Sin datos de benchmarks publicados en la informacion disponible, no es posible comparar su precision con herramientas establecidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qzzhang/PlantGeneAnn-v2-preview
- Checkpoint principal: https://huggingface.co/qzzhang/PlantGeneAnn-v2-Angiospermae
- Repositorio GitHub del pipeline: https://github.com/qzzhang0131/PlantGeneAnn
- Articulo (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.25.733695v2
- DOI: 10.64898/2026.06.25.733695
