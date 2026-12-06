# syntheticgestalt/zao

## Resumen

Zao es un modelo de representacion molecular desarrollado por SyntheticGestalt, disenado especificamente para tareas de quimica computacional y descubrimiento de farmacos. A diferencia de los modelos de lenguaje generalistas, Zao se centra en la extraccion de caracteristicas (feature extraction) a partir de estructuras moleculares, incluyendo conformeros, lo que lo hace adecuado para pipelines de quimica medicinal donde se necesita una representacion densa y aprendida de moleculas.

El modelo cuenta con aproximadamente 222 millones de parametros en formato safetensors y se distribuye bajo la licencia propietaria sg-tvar-1.0, con acceso restringido que requiere aceptar condiciones en Hugging Face. Su libreria asociada es `zao-lib`, lo que sugiere un ecosistema propio de herramientas para cargar y utilizar el modelo en flujos de trabajo quimicos.

Por su naturaleza de modelo de embeddings moleculares, Zao no es un modelo generativo de texto ni un asistente conversacional: su funcion es transformar moleculas en vectores utiles para tareas posteriores como prediccion de propiedades, busqueda de similitud, filtrado virtual o modelos de scoring en drug discovery. Es relevante para equipos que trabajan en quimioinformatica y necesitan alternativas a descriptores tradicionales o a modelos de grafos neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 222.692.501 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de representacion molecular, no linguistico) |
| Licencia | sg-tvar-1.0 (acceso restringido, requiere aceptacion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (si es un transformer, un GNN, un modelo hibrido o una arquitectura especifica para moleculas). Los tags indican que trabaja con "conformers" y "molecular-representation", lo que sugiere que el modelo procesa no solo la topologia molecular (grafo de atomos y enlaces) sino tambien informacion conformacional 3D. El pipeline declarado es `feature-extraction`, coherente con un modelo que produce embeddings en lugar de predicciones directas.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje contrastivo. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El tamano del repositorio (0.9 GB) es consistente con un modelo de ~222M de parametros en precision completa o mixta, sin pesos cuantizados publicados.

## Capacidades

- Extraccion de caracteristicas moleculares: genera representaciones vectoriales densas a partir de estructuras quimicas.
- Manejo de conformeros: segun los tags, el modelo contempla informacion conformacional, util para distinguir estados 3D de una misma molecula.
- Representacion para drug discovery: orientado a tareas de descubrimiento de farmacos.
- Integracion via `zao-lib`: libreria propia para cargar el modelo y ejecutar inferencia.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues (no es un modelo linguistico).
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Filtrado virtual en drug discovery: usar los embeddings de Zao para puntuar y priorizar grandes librerias de compuestos antes de sintesis o ensayos, reduciendo el espacio de busqueda mediante similitud en el espacio latente.
- Busqueda de similitud molecular: indexar embeddings de una quimioteca y recuperar compuestos estructural o conformacionalmente proximos a una molecula de referencia.
- Modelos de scoring aguas abajo: emplear las representaciones como entrada de clasificadores o regresores para predecir propiedades ADMET, actividad biologica o toxicidad.
- Agrupamiento y diversidad quimica: agrupar compuestos por similitud en el espacio de embeddings para seleccionar subconjuntos diversos en campanas de cribado.
- Analisis conformacional: aprovechar la informacion de conformeros para distinguir moleculas flexibles que comparten topologia pero difieren en su geometria 3D.
- Integracion en pipelines de quimioinformatica: conectar `zao-lib` con herramientas existentes (RDKit, pipelines de ML) para generar descriptores aprendidos en lugar de descriptores manuales.
- Recuperacion aumentada en quimica: usar los embeddings como base de un sistema de recuperacion de compuestos similares para asistir a quimicos medicinales en la exploracion de series.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 222,7M de parametros, en fp32 ocupa aproximadamente 0,9 GB de pesos; en fp16 unos 0,45 GB. Sumando activaciones y overhead, cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia comoda. Para lotes grandes, A100 o H100 aportan mayor throughput.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 4 GB o mas.
- Opciones de despliegue: la libreria oficial es `zao-lib`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas concretas (por ejemplo, modelos de embeddings moleculares de otros autores), ya que no se han publicado benchmarks ni detalles de arquitectura en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Zao (syntheticgestalt) | 222,7M | no disponible | sg-tvar-1.0 | Restringido |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de la licencia sg-tvar-1.0 en Hugging Face antes de descargar los pesos.
- Licencia propietaria: es necesario revisar los terminos de sg-tvar-1.0 para confirmar si se permite uso comercial, redistribucion o modificacion; no se documenta en la informacion disponible.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento frente a alternativas, lo que dificulta la validacion previa a produccion.
- Arquitectura y datos de entrenamiento no documentados: la ausencia de detalle sobre el dataset y el proceso de entrenamiento limita la evaluacion de sesgos y generalizacion.
- Dominio acotado: el modelo esta especializado en moleculas; no debe emplearse para tareas de lenguaje natural, vision u otras modalidades.
- Riesgo de sesgo quimico: al no conocerse la composicion del dataset, puede estar sesgado hacia ciertos espacios quimicos (por ejemplo, quimiotecas comerciales) y generalizar peor en quimica inusual.
- Sin informacion sobre cuantizacion ni formatos alternativos: solo se distribuyen pesos safetensors, lo que puede limitar el despliegue en entornos con restricciones de memoria muy estrictas.

## Enlaces

- Hugging Face: https://huggingface.co/syntheticgestalt/zao
