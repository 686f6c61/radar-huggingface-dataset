# NicoStellwag/sigmi

## Resumen

SigMI (Sigmoid Contrastive Models Estimate Pointwise Mutual Information) es un codificador convolucional 3D completamente convolucional desarrollado por Nicolas Stellwag y colaboradores (Aramis Lab, Inria/Paris Brain Institute, con participacion de William M. Wells III del MIT). Su objetivo es estimar informacion mutua puntual (PMI, pointwise mutual information) local entre dos volumenes de imagen medica mediante productos escalares escalados y corregidos por sesgo entre embeddings.

El modelo se entrena exclusivamente con imagenes sinteticas de dominio aleatorizado generadas a partir de cinco mapas de etiquetas cerebrales, lo que lo convierte en una medida de similitud agnostica a la modalidad. Se emplea como funcion de coste diferenciable para registro de imagenes medicas, tanto en metodos de registro basados en gradiente como en solvers discretos que buscan sobre un volumen de coste de desplazamientos.

El repositorio contiene tres variantes que difieren en el campo receptivo de la ventana cubica sobre la que se calcula cada embedding: R9 (9³ voxeles), R17 (17³) y R33 (33³), todas con dimension de embedding de 128. La relevancia actual radica en que sustituye medidas clasicas como la informacion mutua normalizada (NMI) por una medida aprendida, diferenciable y mas rapida de evaluar, sin necesidad de datos reales etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional 3D completamente convolucional (inspirado en SigLIP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; campo receptivo de 9³, 17³ o 33³ voxeles segun variante |
| Tipos de cuantizacion | no disponible (solo se documenta inferencia en bfloat16 y float32) |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

SigMI es un codificador convolucional 3D completamente convolucional que produce un embedding de 128 dimensiones por cada ventana cubica del volumen de entrada. La similitud entre dos embeddings se calcula como `temperature * cosine + bias`, con temperatura y sesgo aprendidos, y se interpreta como una estimacion de PMI local en nats. El entrenamiento es de tipo contrastivo sigmoide (estilo SigLIP), de ahi el nombre del modelo.

Las tres variantes (R9, R17 y R33) se entrenaron durante 100.000 pasos con tamano de lote 32 y una probabilidad de mascara de campo de vision de 0,7. El entrenamiento utiliza unicamente imagenes sinteticas de dominio aleatorizado derivadas de cinco mapas de etiquetas cerebrales, lo que explica su caracter agnostico a la modalidad. El codificador opera por defecto en bfloat16 mediante autocast interno, con opcion de retropropagacion eficiente en memoria que procesa las dos ramas del codificador de forma secuencial.

## Capacidades

- Extraccion de caracteristicas 3D: genera un embedding de 128 dimensiones por ventana cubica del volumen, con opciones de relleno (`pad=True`) y stride configurable.
- Estimacion de PMI local entre dos volumenes alineados (`pmi_map`, `similarity`), en nats.
- Funcion de perdida diferenciable respecto a ambos volumenes (`loss`), apta para registro basado en gradiente.
- Cache del codificador del volumen fijo (`prepare_fixed`) para acelerar optimizaciones iterativas.
- Construccion de volumenes de coste de desplazamiento (`cost_volume`) para solvers discretos como ConvexAdam, con modos `negative_pmi` y `negative_softmax_pmi`.
- Soporte de mascaras booleanas opcionales que marcan voxeles validos sin modificar las intensidades.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Registro rigido y deformable de imagenes cerebrales: el modelo proporciona una funcion de similitud diferenciable que puede integrarse en un bucle de optimizacion con un modelo de transformacion (por ejemplo, campos de desplazamiento), usando `loss` y `prepare_fixed` para codificar una sola vez el volumen fijo.
- Registro multimodal (RM-TC, PET-TC): al entrenarse con imagenes sinteticas de dominio aleatorizado, la medida de similitud no depende de la modalidad, lo que permite alinear volumenes con contrastes distintos sin recalibrar la metrica.
- Solvers discretos de registro: `cost_volume` genera un volumen de coste sobre una rejilla de desplazamientos (por ejemplo, `grid_spacing=4`, `max_displacement=8`, `step=4`) que alimenta directamente algoritmos como ConvexAdam.
- Evaluacion de calidad de alineamiento: `similarity` devuelve la PMI media sobre la region valida, util como metrica cuantitativa para comparar transformaciones candidatas.
- Preprocesado para pipelines de segmentacion o analisis: los embeddings 3D por ventana pueden reutilizarse como caracteristicas para tareas posteriores de extraccion o comparacion de parches.
- Investigacion en metricas de similitud aprendidas: el modelo sirve como referencia para estudiar la relacion entre objetivos contrastivos sigmoides y estimacion de informacion mutua puntual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo opera en bfloat16 por defecto para mantener volumenes completos en memoria GPU, y admite `memory_efficient_backward=True` para reducir el pico de memoria durante el entrenamiento.
- GPU recomendadas: no disponible. El codigo usa `torch` y `transformers` y funciona en CPU (con `inference_dtype="float32"`, ya que las convoluciones en bfloat16 son muy lentas en CPU) y en GPU.
- Cabe en GPU de consumo: no disponible; depende del tamano del volumen de entrada y de la variante (R9, R17 o R33).
- Opciones de despliegue: carga mediante `AutoModel.from_pretrained("NicoStellwag/sigmi", subfolder="r17", trust_remote_code=True)` en la libreria transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de SigMI ni de modelos comparables en la informacion proporcionada. Como referencia cualitativa, las medidas clasicas de registro multimodal (informacion mutua normalizada, correlacion cruzada normalizada, MIND) no son aprendidas y no ofrecen una funcion de coste diferenciable con la misma formulacion; sin embargo, no se aportan numeros para comparar.

| Modelo | Parametros | Contexto / campo receptivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| SigMI-R9 | no disponible | 9³ voxeles | MIT | Hugging Face |
| SigMI-R17 | no disponible | 17³ voxeles | MIT | Hugging Face |
| SigMI-R33 | no disponible | 33³ voxeles | MIT | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo con imagenes sinteticas de cinco mapas de etiquetas cerebrales; su generalizacion a otras anatomias o modalidades no esta documentada.
- Las intensidades de entrada deben normalizarse a `[0, 1]` por volumen; no hacerlo invalida la estimacion de PMI.
- Las formas de volumen deben ser divisibles por `grid_spacing` cuando se usa `cost_volume`.
- En CPU, bfloat16 es muy lento; es obligatorio pasar `inference_dtype="float32"`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio (`modeling_sigmi.py`); conviene auditar dicho codigo antes de usarlo en produccion.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni soporte del autor.
- No se han publicado benchmarks ni datos de sesgo o alucinacion (no aplica al no ser un modelo generativo de texto).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el paper asociado es un preprint de arXiv; no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/NicoStellwag/sigmi
- Paper (arXiv): https://arxiv.org/abs/2612.00292
- Project page: https://nicostellwag.github.io/sigmi
- Codigo: https://github.com/aramis-lab/SigMI
