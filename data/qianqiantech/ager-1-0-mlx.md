# QianqianTech/ager-1.0-mlx

## Resumen

ager 1.0 (MLX) es la version para Apple Silicon del modelo vertical Ager (安耕, "Guardian of Agriculture"), desarrollado por QianqianTech. Se trata de un ajuste fino sobre Qwen/Qwen3.5-9B orientado especificamente a escenarios de produccion agricola: cultivo de plantas, proteccion fitosanitaria, gestion de agua y fertilizantes, y analisis de tareas agricolas. El modelo esta publicado en formato MLX bfloat16 sin cuantizar, pensado para inferencia local en chips de Apple mediante la libreria `mlx-lm`, y la version equivalente para vLLM/Transformers se distribuye en el repositorio `ager-1.0` de la misma cuenta.

El modelo tiene aproximadamente 9.000 millones de parametros (heredados del Qwen3.5-9B base, aunque el recuento no esta verificado en la ficha de Hugging Face) y soporta chino e ingles. Su relevancia radica en ofrecer un modelo de dominio especializado en agricultura, con licencia Apache 2.0, que puede desplegarse en portatiles y estaciones de trabajo con Apple Silicon sin depender de servicios en la nube, lo que resulta util en entornos rurales o con conectividad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de la arquitectura base no disponibles) |
| Parametros totales | no disponible (recuento sin verificar; tamano del repo: 17,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 sin cuantizar (pesos MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Qwen/Qwen3.5-9B, un modelo transformer de aproximadamente 9.000 millones de parametros. La model card no documenta la arquitectura interna del modelo base (atencion, capas, dimensiones, tipo de atencion, etc.), ni el numero de tokens de entrenamiento, ni la composicion del dataset utilizado en el ajuste fino. Tampoco se especifica si se aplicaron tecnicas de RLHF, DPO u otras tecnicas de alineacion durante el ajuste.

La innovacion principal es el dominio vertical: el modelo esta especializado en tareas agricolas (cultivo, proteccion de plantas, gestion de agua y fertilizantes, analisis agronomico) en lugar de ser un modelo de proposito general. La version publicada en este repositorio usa pesos MLX en bfloat16, lo que permite ejecucion nativa en Apple Silicon mediante `mlx-lm`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de pensamiento.

## Capacidades

- Generacion de texto conversacional en chino e ingles, orientada a escenarios agricolas.
- Razonamiento y asesoria sobre cultivo de plantas, proteccion fitosanitaria, gestion de agua y fertilizantes.
- Analisis de tareas agricolas y apoyo a la toma de decisiones agronomicas.
- Soporte de conversaciones multi-turno (pipeline text-generation, tag conversational).
- Capacidad de ajuste fino adicional sobre el modelo base Qwen3.5-9B.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistencia agronomica en campo: el modelo puede responder consultas sobre cultivo, plagas y fertilizacion en chino o ingles, ejecutandose localmente en un portatil Apple Silicon para tecnicos que trabajan en zonas rurales sin conectividad estable.
- Recomendacion de tratamiento fitosanitario: dado un problema descrito por el usuario (sintomas de una planta, condiciones climatologicas), el modelo puede sugerir diagnosticos y opciones de manejo basandose en su ajuste fino en proteccion de plantas.
- Gestion de riego y fertilizacion: el modelo puede ayudar a interpretar parametros de suelo, agua y nutrientes y proponer planes de aplicacion, integrándose en herramientas de gestion agricola.
- Chatbot de atencion al agricultor: despliegue de un asistente conversacional multi-turno en una aplicacion movil o web para responder dudas frecuentes sobre practicas agricolas, con la ventaja de funcionar sin envio de datos a la nube.
- Generacion de informes agronomicos: a partir de notas de campo o datos estructurados, el modelo puede redactar resumenes y recomendaciones en chino o ingles para cooperativas y asesores.
- Analisis de tareas agricolas en investigacion: uso del modelo como base para experimentos de ajuste fino adicional o evaluacion en tareas de dominio agricola, aprovechando su licencia Apache 2.0.
- Soporte educativo y de formacion: generacion de material didactico y respuestas a preguntas de estudiantes de agronomia en chino e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 17,9 GB en bfloat16, lo que da una referencia del orden de magnitud de memoria necesaria para cargar los pesos sin cuantizar (aproximadamente 18 GB de memoria unificada en Apple Silicon).
- GPU recomendadas: no se documentan GPU NVIDIA; el modelo esta publicado en formato MLX, orientado a chips Apple (series M1/M2/M3/M4 y variantes Pro/Max/Ultra).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (se recomienda al menos 24-32 GB para bfloat16 con margen para el contexto).
- Opciones de despliegue: `mlx-lm` (libreria indicada en la model card). Para vLLM/Transformers existe la version `ager-1.0` en el mismo repositorio de autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ager 1.0 (MLX) | ~9B (sin verificar) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| ager-1.0 (vLLM/Transformers) | ~9B (sin verificar) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (misma cuenta) |

El modelo se compara directamente con su base Qwen3.5-9B (mismo tamano y arquitectura, pero sin especializacion agricola) y con la version vLLM/Transformers del mismo ajuste fino, destinada a entornos de servidor en lugar de Apple Silicon. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de dominio agricola.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar ajustado sobre Qwen3.5-9B y entrenado principalmente en chino e ingles, puede presentar sesgos propios del modelo base y del dataset de ajuste.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; en un dominio tecnico como la agricultura, las recomendaciones sobre tratamientos fitosanitarios o dosis de fertilizantes deben validarse con fuentes expertas antes de aplicarse.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; no se documenta la longitud de contexto maxima ni el comportamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, deben respetarse las condiciones de la licencia del modelo base Qwen3.5-9B.
- Caveats para produccion: el repositorio esta en formato MLX bfloat16 sin cuantizar, lo que implica requisitos de memoria elevados para Apple Silicon; no se han publicado benchmarks ni evaluaciones de seguridad, y el numero de descargas (78) y likes (0) indica una adopcion muy limitada, por lo que conviene realizar evaluaciones propias antes de un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/QianqianTech/ager-1.0-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version vLLM/Transformers: repositorio `ager-1.0` de la misma cuenta QianqianTech (enlace directo no disponible en la informacion proporcionada)
