# SXY7/X-VLA-Piper-food

## Resumen

X-VLA Piper: food es un ajuste fino completo (full-parameter fine-tuning) del modelo base X-VLA-Pt, desarrollado por el usuario SXY7 y publicado en Hugging Face. Se trata de un modelo de vision-lenguaje-accion (VLA) orientado a robotica manipulativa, concretamente a tareas de manipulacion de alimentos sobre una plataforma robotica Piper. El repositorio contiene 17 checkpoints de entrenamiento completos, desde el paso 40000 hasta el 200000, cada uno con pesos en safetensors, configuracion de modelo, procesador y tokenizador, un manifiesto de tarea (`piper_manifest.json`) y el estado de entrenamiento (optimizador AdamW, paso, RNG y argumentos).

El modelo parte de X-VLA-Pt, un VLA preentrenado por 2toINF, y lo especializa mediante ajuste fino supervisado sobre un dataset de tareas de alimentacion con el robot Piper. La relevancia de esta publicacion es doble: por un lado, ofrece una familia de checkpoints intermedios que permite estudiar la evolucion del entrenamiento y seleccionar el punto optimo; por otro, documenta de forma explicita el contrato de entrada y accion (dos vistas RGB de 224x224, siete valores de propiocepcion y treinta acciones absolutas de siete dimensiones), lo que facilita la reproducibilidad.

El tamano del repositorio es de 147,8 GB, coherente con 17 checkpoints de aproximadamente 10,56 GB cada uno. La libreria declarada es `piper` y la licencia no esta especificada en la informacion disponible, lo que constituye una limitacion importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (X-VLA), basada en transformer multimodal |
| Parametros totales | no disponible (pesos de ~10,56 GB por checkpoint en safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, con configuracion de modelo, procesador y tokenizador |
| Modelo base | 2toINF/X-VLA-Pt |
| Numero de checkpoints | 17 (pasos 40000 a 200000, en incrementos de 10000) |
| Entradas | RGB superior y RGB de muneca derecha, 224x224; tercera vista enmascarada |
| Propiocepcion | 7 valores medidos de articulacion/pinza |
| Acciones | 30 acciones absolutas predichas de 7 dimensiones (articulacion/pinza) |
| Configuracion de accion | `action_mode=auto`, `real_action_dim=7`, `max_action_dim=20` |
| Commit de referencia | `6c4ecfb8be458ae7c0c96094e4b0add4174f4fe2` (X-VLA upstream) |
| Version de Transformers | 4.51.3 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos sobre X-VLA-Pt, un modelo de vision-lenguaje-accion que combina percepcion visual (dos camaras RGB de 224x224, con una tercera vista enmascarada) con propiocepcion del robot (siete valores de articulacion y pinza) para predecir secuencias de acciones motoras. La configuracion guardada especifica `action_mode=auto`, `real_action_dim=7` y `max_action_dim=20`, lo que indica que el modelo predice acciones de siete dimensiones en un espacio de accion de hasta veinte dimensiones. La informacion disponible no detalla la arquitectura interna (numero de capas, dimensiones ocultas, mecanismo de atencion ni estrategia de fusion multimodal).

El entrenamiento consistio en un ajuste fino supervisado sobre un dataset de tareas de alimentacion con el robot Piper, del que no se especifica el numero de episodios ni de tokens. Cada checkpoint incluye el estado completo del optimizador AdamW, el paso, el estado del generador aleatorio y los argumentos de entrenamiento, lo que permite reanudar el entrenamiento. El autor advierte que el entrenador de recuperacion no preservo un cursor exacto del dataset iterable, lo que puede introducir pequenas discrepancias al reanudar. La normalizacion de datos y el `domain_id` deben conservarse desde `piper_manifest.json` para reproducir el comportamiento del modelo.

## Capacidades

- Prediccion de acciones motoras de siete dimensiones (articulaciones y pinza) para manipulacion robotica.
- Percepcion visual multimodal a partir de dos vistas RGB (camara superior y muneca derecha) a 224x224.
- Integracion de propiocepcion del robot (siete valores medidos) como entrada adicional.
- Generacion de secuencias de treinta acciones absolutas por inferencia.
- Especializacion en tareas de manipulacion de alimentos con la plataforma Piper.
- Compatibilidad con la integracion X-VLA y el procesador XVLAProcessor del repositorio upstream.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Manipulacion de alimentos en robotica de servicio: el modelo predice secuencias de acciones de siete dimensiones para tareas como coger, colocar o servir alimentos con el robot Piper, usando las dos vistas RGB y la propiocepcion como entrada.
- Investigacion en aprendizaje por imitacion: los 17 checkpoints intermedios permiten analizar la evolucion del aprendizaje y comparar el rendimiento en distintos pasos de entrenamiento para estudiar dinamicas de ajuste fino en VLA.
- Reproduccion de experimentos: la inclusion de `piper_manifest.json`, configuracion y estado de entrenamiento permite reproducir el pipeline completo y verificar resultados con los hashes SHA256 publicados.
- Reanudacion de entrenamiento: el estado de AdamW, el paso y los argumentos de entrenamiento permiten continuar el ajuste fino desde cualquier checkpoint, util para experimentos de curriculum o ajuste adicional.
- Seleccion de checkpoint para despliegue: dado que se ofrecen diez checkpoints entre 40000 y 200000 pasos, es posible evaluar cual ofrece mejor equilibrio entre rendimiento y sobreajuste antes de desplegar en el robot.
- Benchmarking de modelos VLA: sirve como referencia especializada en tareas de alimentacion para comparar con otros VLA preentrenados o ajustados, siempre que se respete el contrato de entrada y accion.
- Desarrollo de pipelines de robotica con Hugging Face: la integracion con la libreria `piper` y Transformers 4.51.3 facilita incorporar el modelo en flujos de inferencia estandarizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint ocupa aproximadamente 10,56 GB en safetensors, por lo que se requiere al menos 11-12 GB de VRAM en precision completa (fp16/bf16) solo para los pesos, mas el overhead de activaciones y buffers visuales.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en fp16. Para entrenamiento o ajuste fino adicional se recomienda A100/H100 por el estado del optimizador AdamW incluido.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en fp16; en GPUs de 16 GB podria requerir cuantizacion, aunque no se documentan tipos de cuantizacion soportados.
- Opciones de despliegue: la model card indica el uso de la integracion X-VLA con `XVLA` y `XVLAProcessor` desde el codigo fuente correspondiente al commit `6c4ecfb8be458ae7c0c96094e4b0add4174f4fe2` y Transformers 4.51.3. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-VLA Piper: food (SXY7) | no disponible (~10,56 GB por checkpoint) | no disponible | 2 RGB 224x224 + 7 propiocepcion | no disponible | Hugging Face, 17 checkpoints |
| X-VLA-Pt (2toINF) | no disponible | no disponible | multimodal VLA general | no disponible | Hugging Face (modelo base) |
| Otros VLA roboticos (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | vision + lenguaje + accion | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion de dependencia con el modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor; es un riesgo relevante para produccion.
- Modelo altamente especializado: entrenado exclusivamente para tareas de alimentacion con el robot Piper; su generalizacion a otras plataformas, tareas o dominios no esta documentada.
- Contrato de entrada estricto: requiere dos vistas RGB de 224x224 (la tercera enmascarada), siete valores de propiocepcion y el `domain_id` y estadisticas de normalizacion de `piper_manifest.json`; alterar estos elementos puede degradar el comportamiento.
- Dependencia de versiones concretas: exige Transformers 4.51.3 y el commit upstream `6c4ecfb8be458ae7c0c96094e4b0add4174f4fe2`; otras versiones pueden no ser compatibles.
- Cursor de dataset no preservado: el entrenador de recuperacion no conservo un cursor exacto del dataset iterable, lo que puede afectar a la reproducibilidad exacta de la reanudacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de accion, los errores se manifiestan como acciones fisicas incorrectas, con riesgo de dano en el robot o el entorno.
- Idiomas: no se especifica ningun soporte linguistico; el modelo opera sobre instrucciones y acciones, no sobre texto general.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que permita validar su calidad frente a alternativas.
- Repositorio de gran tamano (147,8 GB): requiere espacio de almacenamiento considerable y descarga de checkpoints individuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SXY7/X-VLA-Piper-food
- Modelo base X-VLA-Pt: https://huggingface.co/2toINF/X-VLA-Pt
- Checkpoints individuales: https://huggingface.co/SXY7/X-VLA-Piper-food/tree/main/checkpoint-200000 (y equivalentes para cada paso)
- Repositorio upstream X-VLA (commit de referencia): `6c4ecfb8be458ae7c0c96094e4b0add4174f4fe2` (no se proporciona URL en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
