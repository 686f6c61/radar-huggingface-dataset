# psychometrics-ai/seedling-124m-llama-seed2012

## Resumen

seedling-124m-llama-seed2012 es un modelo de generacion de texto en ingles publicado por psychometrics-ai, identificado por su nombre como un transformer de tipo Llama con aproximadamente 124 millones de parametros y entrenado con la semilla 2012 como parte de la suite Seedling. El unico caso de uso confirmado por el autor es la generacion de texto mediante la libreria transformers y el pipeline text-generation.

La model card es minima: indica que el entrenamiento estaba en curso en el momento de la publicacion y que se completara con informacion cuando termine, un estado coherente con las fechas de creacion y actualizacion del repositorio (25 de diciembre de 2026). No hay datos publicados sobre datos de entrenamiento, contexto, cuantizaciones ni resultados de evaluacion.

Su relevancia actual es limitada fuera de experimentos controlados de investigacion: se distribuye bajo licencia MIT, esta etiquetado como compatible con endpoints y ocupa un repositorio de 19,0 GB, un tamano desproporcionado respecto a un modelo denso de 124M que apunta a la presencia de multiplos checkpoints o pesos en varios formatos no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (inferida del nombre; no detallada por el autor) |
| Parametros totales | ~124 millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 19,0 GB; libreria transformers) |

## Arquitectura y entrenamiento

El nombre del modelo y las etiquetas del repositorio indican un transformer decoder-only de la familia Llama con unos 124M de parametros, entrenado desde cero o con inicializacion derivada de Llama, asociado a la semilla 2012 de una serie experimental denominada Seedling. La model card no especifica numero de capas, dimensiones ocultas, cabezas de atencion, tamano de vocabulario ni funcion de activacion.

No hay informacion sobre el corpus de entrenamiento (tokens totales, composicion, ratio de codigo o datos sinteticos), sobre el metodo de ajuste (por ejemplo, RLHF o DPO) ni sobre innovaciones tecnicas como atencion lineal o decodificacion especulativa. El autor declara explicitamente que el entrenamiento sigue en curso.

## Capacidades

- Generacion de texto en ingles mediante la libreria transformers (pipeline text-generation).
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- No hay evidencia publicada de razonamiento avanzado, generacion de codigo, matematicas, vision, audio ni capacidades multilingues mas alla del ingles.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento (etiquetas think).
- Estado de entrenamiento incompleto: no se garantiza que las capacidades de generacion sean estables.

## Casos de uso

- Experimentos de investigacion controlada: al estar etiquetado con una semilla concreta (seed2012), puede utilizarse para reproducir variabilidad de entrenamiento entre semillas dentro de la suite Seedling, comparando metricas de perplejidad y calidad de generacion entre ejecuciones.
- Ajuste fino ligero en tareas de NLP en ingles: con ~124M de parametros es viable aplicar LoRA o ajuste completo sobre GPU de consumo para clasificacion, extraccion de informacion o resumenes de dominio especifico.
- Pruebas de integracion de la libreria transformers y de endpoints: el tag endpoints_compatible permite validar despliegues end-to-end en infraestructura propia antes de migrar a modelos mayores, con coste computacional reducido.
- Entorno de pruebas de cuantizacion: un modelo denso pequeno sirve como banco de pruebas para comparar cuantizaciones dinamicas o estaticas en la libreria transformers, aunque el autor no publica cuantizaciones precalculadas.
- Prototipado de pipelines de generacion de texto: generacion de continuaciones y completado de plantillas en ingles para demos internas, con la advertencia de que la licencia MIT permite uso comercial pero el modelo no tiene evaluacion publicada.
- Estudio de codigos de licencia y trazabilidad de artefactos: el repositorio, de 19,0 GB con licencia MIT y una etiqueta de semilla explicita, puede emplearse como caso practico en auditorias de linaje de modelos y gestion de artefactos en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 500 MB solo para pesos (124M x 4 bytes), mas overhead de activaciones y cache de atencion; en BF16, en torno a 250 MB.
- Con cuantizacion INT8/INT4 (si se aplica en carga con transformers), la huella de pesos baja a decenas de MB, pero el autor no distribuye archivos cuantizados.
- GPU recomendadas: innecesarias para este tamano; funciona en CPU con transformers para generacion de pocos tokens. Cualquier GPU de consumo (por ejemplo, RTX 4090, RTX 3060, o incluso integradas) es sobrada.
- Cabe en GPU de consumo y en entornos con menos de 2 GB de VRAM, incluidos portatiles.
- Opciones de despliegue: transformers (unico formato confirmado por la libreria declarada); no se confirma disponibilidad de GGUF para llama.cpp/Ollama ni de configuracion para vLLM/TGI, aunque vLLM podria soportar arquitecturas Llama si los pesos siguen ese esquema no verificado.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 124M, en CPU de escritorio el coste por token suele ser de milisegundos, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

No hay datos de rendimiento de seedling-124m-llama-seed2012 que permitan una comparacion cuantitativa. Como referencia estructural del mismo orden de tamano, se listan alternativas conocidas:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| seedling-124m-llama-seed2012 | ~124M (segun nombre) | no disponible | MIT | Entrenamiento en curso; sin benchmarks |
| GPT-2 small | 124M | 1024 | MIT | Referencia historica; ampliamente evaluada |
| SmolLM2-135M | 135M | 8192 (segun documentacion publica) | Apache 2.0 | Modelo pequeno moderno con card completa |
| GPT-Neo 125M | 125M | 2048 | MIT | Alternativa de EleutherAI |

La comparativa de rendimiento no disponible se debe a que el autor no publica evaluaciones; solo se confirma la coincidencia de orden de magnitud en parametros.

## Limitaciones y advertencias

- Entrenamiento en curso: la model card advierte de que se completara al terminar, por lo que los pesos pueden representar un estado intermedio y no una version final.
- Sesgos conocidos: no disponibles; no hay analisis de sesgo ni de seguridad.
- Riesgo de alucinacion: no evaluado. Un modelo de 124M entrenado en ingles suele producir texto plausible pero factualmente poco fiable.
- Limitaciones de idioma: solo ingles etiquetado; el soporte de castellano no esta declarado.
- Limitaciones de contexto: longitud no especificada; no se debe asumir mas de 1024-2048 tokens sin verificar la configuracion.
- Licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; el repositorio, de 19,0 GB, puede contener artefactos adicionales no documentados que conviene revisar antes de redistribuir.
- Caveat de produccion: sin benchmarks ni card tecnica, no es recomendable desplegarlo en produccion; su uso razonable es experimental.
- El tamano de 19,0 GB para 124M parametros sugiere checkpoints intermedios o formatos duplicados; verificar el contenido del repositorio antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2012
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
