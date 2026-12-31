# yyuanuw/PEAR9B-LIBERO-objrel-Fall-epoch2

## Resumen
PEAR9B-LIBERO-objrel-Fall-epoch2 es un checkpoint de investigacion publicado en Hugging Face por el usuario yyuanuw. Se trata de un export en formato safetensors de un run de entrenamiento interno llamado `small9b/s9_objrel_fail`, en su epoca 2, orientado a la tarea LIBERO de robotica (manipulacion de objetos) con relaciones objeto-objeto (objrel) y una configuracion de "Fall". El modelo se describe como una politica PEAR LIBERO afinada con perdidas de prediccion de observacion y rejection sampling, disenada para evaluarse con el arnes PEAR en LIBERO-Plus/PRO (ext3500_p3k) con bajo esfuerzo de razonamiento.

El checkpoint tiene aproximadamente 9.410 millones de parametros y ocupa 18,8 GB en el repositorio. La etiqueta `qwen3_5` sugiere que parte de una base de la familia Qwen 3.5, lo que lo situa como un modelo de lenguaje de gran tamano adaptado a un dominio de control robotico de horizonte largo en simulacion. No hay datos publicos sobre licencia, idiomas, pipeline ni capacidades generales, ya que la model card se limita a describir el proposito de evaluacion.

Es relevante en el contexto de investigacion de agentes roboticos porque ejemplifica la tendencia a construir politicas de manipulacion sobre modelos de lenguaje preentrenados, usando perdidas auxiliares de prediccion de observaciones para mejorar la coherencia de las trayectorias. Al ser un checkpoint de investigacion de las primeras horas de publicacion, sin descargas ni validacion comunitaria, debe tratarse como material experimental.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (etiqueta `qwen3_5`), adaptada como politica PEAR LIBERO |
| Parametros totales | 9.409.813.744 (~9,41 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (solo pesos, sin estado del optimizador) |

## Arquitectura y entrenamiento
El modelo se construye sobre la etiqueta de arquitectura `qwen3_5`, lo que indica una base de transformer de la familia Qwen 3.5 con aproximadamente 9,4 mil millones de parametros. Sobre esa base se aplica un esquema PEAR LIBERO (politica de agente para tareas LIBERO) combinado con perdidas de prediccion de observacion y rejection sampling, segun indica la model card. Esta combinacion busca que el modelo no solo prediga acciones, sino tambien las observaciones futuras, lo que actua como senal de regularizacion y mejora la consistencia de las trayectorias en episodios largos.

El run de origen se denomina `small9b/s9_objrel_fail`, y el checkpoint corresponde a la epoca 2. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles de los objetivos auxiliares. Se menciona que la evaluacion debe hacerse con el arnes PEAR en LIBERO-Plus/PRO con configuracion `ext3500_p3k` y bajo esfuerzo de razonamiento, lo que sugiere que el modelo puede emitir cadenas de razonamiento (etiquetas think) aunque se recomienda truncarlas para esta evaluacion.

## Capacidades
- Generacion de acciones y trayectorias para tareas de manipulacion robotica en el entorno LIBERO.
- Prediccion de observaciones futuras como senal auxiliar de entrenamiento (no confirmada como capacidad de inferencia).
- Razonamiento de bajo esfuerzo; compatible con arnes PEAR en LIBERO-Plus y LIBERO-PRO.
- Tarea especifica de relaciones objeto-objeto (`objrel`).
- Capacidades generales de lenguaje de la base Qwen 3.5, no documentadas para este checkpoint.
- Soporte de tool calling, agentes y multi-paso: no disponible; el checkpoint esta orientado a control robotico.

## Casos de uso
- Evaluacion de politicas en LIBERO-Plus y LIBERO-PRO: usar el checkpoint como baseline en tareas de manipulacion con configuracion `ext3500_p3k` y bajo esfuerzo de razonamiento, permitiendo comparar el efecto de las perdidas de prediccion de observacion.
- Estudio de rejection sampling en entrenamiento de politicas: reproducir el run `small9b/s9_objrel_fail` y analizar curvas de exito por epoca.
- Ablacion de relaciones objeto-objeto: la variante `objrel` permite aislar el impacto de la tarea de relaciones frente a otras configuraciones PEAR.
- Investigacion de razonamiento en agentes roboticos: comparar el rendimiento con y sin etiquetas think bajo la recomendacion de bajo esfuerzo.
- Integracion en pipelines de simulacion: servir el checkpoint con un servidor de inferencia compatible con safetensors y connectarlo a un entorno LIBERO para colectar metricas.
- Generacion de trayectorias para distillation: usar las salidas del modelo como datos para entrenar politicas mas pequenas en tiempo real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16/FP16: ~18,8 GB solo de pesos, mas KV cache y overhead; recomendado >=24 GB para FP16.
- En cuantizacion 8 bits: ~9,4 GB de pesos; en 4 bits: ~4,7 GB, aunque no se ofrecen ficheros cuantizados en el repositorio.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB o una RTX 4090 de 24 GB para FP16 con contexto corto.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con FP16 y longitud de contexto limitada; en GPUs de 16 GB solo con cuantizacion no oficial.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se convierten los pesos a GGUF; al no haber cuantizaciones oficiales, la conversion es manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de informacion suficiente para comparar este checkpoint con alternativas publicas especificas de LIBERO; la model card no lista experimentos comparativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PEAR9B-LIBERO-objrel-Fall-epoch2 | ~9,41 mil millones | no disponible | no disponible | Hugging Face (0 descargas) |
| Alternativas LIBERO/PEAR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Checkpoint de investigacion en epoca 2; los autores lo etiquetan como `fail` en el nombre del run, por lo que su rendimiento puede ser bajo o inestable.
- Repositorio sin descargas ni likes; no hay validacion de la comunidad ni documentacion adicional.
- Licencia no especificada: no puede asumirse uso comercial sin contacto con el autor.
- Idioma no documentado; el checkpoint esta orientado a control, no a dialogo general.
- Recomendacion explicita de evaluar con bajo esfuerzo de razonamiento; un uso fuera de ese regimen puede degradar el rendimiento.
- Riesgo de alucinacion: en tareas de control, el modelo puede generar acciones plausibles pero fisicamente invalidas; la validacion debe hacerse en simulacion.
- No incluye estado del optimizador, lo que dificulta reanudar el entrenamiento exactamente.
- Tamano de 18,8 GB: no es practico en entornos sin GPU dedicada sin cuantizacion manual.

## Enlaces
- [Hugging Face: yyuanuw/PEAR9B-LIBERO-objrel-Fall-epoch2](https://huggingface.co/yyuanuw/PEAR9B-LIBERO-objrel-Fall-epoch2)
- No se encontraron enlaces adicionales (papers, blogs, repos, demos) en la informacion proporcionada.
