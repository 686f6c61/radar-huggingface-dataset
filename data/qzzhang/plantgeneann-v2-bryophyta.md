# qzzhang/PlantGeneAnn-v2-Bryophyta

## Resumen

PlantGeneAnn-v2-Bryophyta es un checkpoint de PlantGeneAnn (Plant Gene Annotator), una herramienta de anotacion de estructura genica de genes codificantes de proteinas *ab initio* en genomas de plantas. Lo desarrolla el grupo hu-lab (Zhang et al.) y esta especializado en briofitas: musgos, hepaticas y antocerotas. El modelo predice estados de genes a nivel de nucleotido en ambas hebras del genoma a partir de un modelo fundacional de genoma (GFM) de tipo Caduceus-PH, y despues convierte esas predicciones en modelos geneticos biologicamente validos mediante decodificacion con un modelo semi-Markov (SMM).

La relevancia practica esta en que combina un encoder de ADN con capa de atencion bidireccional por hebras y una capa de decodificacion estructurada que impone la gramatica de exones, intrones y fases de lectura, en lugar de limitarse a etiquetar nucleotidos de forma independiente. El repo ocupa 0,8 GB y requiere `custom_code` para cargarse, ademas de los pesos y el codigo de inferencia del repositorio GitHub asociado.

El modelo cuenta con 31 descargas y 0 likes en Hugging Face, fecha de creacion en septiembre de 2026 y ultima actualizacion en diciembre de 2026. No se publican datos de tamano de parametros, ventana de contexto ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo fundacional de genoma basado en Caduceus-PH (encoder de ADN con atencion bidireccional y sesgo por hebra) mas decodificacion con modelo semi-Markov (SMM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplicable; entrada de secuencias genomicas (nucleotidos), sin soporte de lenguaje natural |
| Licencia | MIT |
| Formato de pesos | no disponible explicitamente; el repo Hugging Face usa PyTorch con `custom_code` y ocupa 0,8 GB |

## Arquitectura y entrenamiento

PlantGeneAnn se construye sobre un modelo fundacional de genoma (GFM) del linaje Caduceus-PH, un encoder de secuencias de ADN que aplica atencion bidireccional y sesgos especificos de hebra para representar el genoma. Sobre esas representaciones, el modelo predice estados de genes a nivel de nucleotido en las dos hebras y la decodificacion con un modelo semi-Markov (SMM) transforma la salida en modelos geneticos coherentes con la estructura biologica (inicio y fin de exones, intrones y marco de lectura). Este checkpoint corresponde a la variante v2 ajustada para briofitas (Bryophyta sensu lato: musgos, hepaticas y antocerotas).

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste por preferencias como RLHF o DPO, algo poco habitual en este dominio. El articulo de referencia es Zhang et al. (2026), *PlantGeneAnn: a high-accuracy ab initio angiosperm gene annotation tool fine-tuned from a genome foundation model*, publicado como preprint en bioRxiv, donde se describe el pipeline completo y el ajuste desde el modelo fundacional.

## Capacidades

- Prediccion *ab initio* de estructura de genes codificantes de proteinas en genomas de briofitas, sin necesidad de evidencia transcripcional o proteica externa.
- Prediccion a nivel de nucleotido en ambas hebras del ADN.
- Traduccion de predicciones en modelos geneticos biologicamente validos mediante decodificacion semi-Markov.
- Inferencia sobre regiones genomicas (scaffolds o cromosomas) usando un modelo fundacional de genoma como backbone.
- Uso como herramienta de linea de comandos dentro de un pipeline de anotacion completo distribuido en GitHub.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes ni conversacion multilingue, por tratarse de un modelo especializado de genomica.

## Casos de uso

- Anotacion de genomas de musgos recien ensamblados: procesar scaffolds de un ensamblaje draft con el pipeline de PlantGeneAnn para obtener un GFF3 con genes, transcritos y coordenadas de exones sin disponer de datos de ARN-seq del organismo.
- Proyectos de genomas de hepaticas y antocerotas: aprovechar el ajuste especifico a briofitas para reducir falsos positivos en genomas con alta densidad genica y estructura compacta.
- Evaluacion comparative de ensamblajes: anotar dos versiones de un mismo genoma (por ejemplo, antes y despues de pulir con lecturas largas) y comparar modelos geneticos para detectar cambios de estructura o genes rotos por errores de ensamblaje.
- Anotacion de genomas de especies no modelo en filogenetica comparativa de plantas: obtener conjuntos de proteinas predichas para construir ortologos y arboles filogeneticos en linajes de briofitas poco estudiados.
- Generacion de catalogos de proteinas para busqueda de genes de interes: usadas como entrada de busquedas BLAST/HMMER para identificar familias genicas (por ejemplo, factores de transcripcion o enzimas de rutas secundarias) en genomas sin anotacion previa.
- Integracion en pipelines de bioinformatica reproducibles: invocar el pipeline de GitHub dentro de flujos Nextflow o Snakemake en HPC, anotando lotes de genomas de forma automatizada.
- Analisis de genomas de organelas o regiones pequeñas: aplicar el modelo sobre contigs cortos en los que el SMM ayuda a imponer coherencia estructural donde los metodos basados en alineamiento fracasan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo de pesos ocupa 0,8 GB, lo que indica un modelo de tamano moderado; no obstante, el tamano en parametros no esta confirmado en la informacion disponible.
- VRAM estimada para inferencia: no disponible explicitamente; por el tamano del repo, en torno a 1-3 GB en precision completa cabria en GPUs de consumo, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles; para inferencia sobre regiones genomicas largas y en lotes se recomiendan GPUs con >=16 GB de VRAM (RTX 4090, A10, L4, A100) si el backbone Caduceus-PH tiene cientos de millones de parametros.
- Cabe en GPU de consumo si el checkpoint se mantiene en FP16/BF16 o cuantizado; no hay datos de cuantizacion oficiales en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch y `trust_remote_code=True` para el `custom_code` del repo, y ejecucion del pipeline del GitHub del autor; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| PlantGeneAnn-v2-Bryophyta | modelo fundacional de genoma + SMM | briofitas (musgos, hepaticas, antocerotas) | MIT | checkpoint en Hugging Face y pipeline en GitHub |
| PlantGeneAnn (variante para angiospermas) | modelo fundacional de genoma + SMM | angiospermas | no disponible | referenciado en el preprint bioRxiv |
| Caduceus / Caduceus-PH | encoder de ADN | secuencias genomicas generales | no disponible | publicado por el equipo original de Caduceus |
| Metodos *ab initio* clasicos (AUGUSTUS, BRAKER) | modelo oculto de Markov / entrenamiento supervisado | plantas en general | no disponible | ampliamente distribuidos |

No se dispone de metricas comparativas publicadas en la informacion proporcionada para cuantificar el rendimiento relativo frente a alternativas.

## Limitaciones y advertencias

- Especializado exclusivamente en briofitas: su uso en angiospermas u otros grupos de plantas no esta garantizado y probablemente degrade el rendimiento.
- Requiere `custom_code` para cargarse en Hugging Face, lo que implica ejecutar codigo del autor (`trust_remote_code=True`); conviene auditar el repositorio antes de usarlo en produccion.
- Necesita el pipeline completo del GitHub (no solo el checkpoint) para generar anotaciones; el checkpoint por si solo produce predicciones a nivel de nucleotido, no modelos geneticos validos.
- La decodificacion SMM impone restricciones estructurales que pueden descartar genes atipicos, transcritos con stop codons prematuros o genes con splicing no canonico.
- Como toda anotacion *ab initio*, puede generar falsos positivos y falsos negativos; se recomienda validacion con ARN-seq o proteomica cuando este disponible.
- La licencia MIT permite uso comercial, pero no se exime de la obligacion de atribucion y de citar el preprint.
- El modelo tiene un uso experimental (31 descargas, 0 likes); no hay garantias de mantenimiento ni soporte.
- Los datos sobre sesgos, alucinacion, longitud maxima de entrada y versiones de dependencias no estan publicados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qzzhang/PlantGeneAnn-v2-Bryophyta
- Repositorio GitHub del pipeline: https://github.com/qzzhang0131/PlantGeneAnn
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.06.25.733695v2
- Contacto del autor: qzzhang@webmail.hzau.edu.cn
