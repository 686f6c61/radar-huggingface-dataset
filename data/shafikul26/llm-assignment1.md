# shafikul26/llm-assignment1

## Resumen

`shafikul26/llm-assignment1` es un repositorio de Hugging Face publicado por el usuario shafikul26 que contiene la entrega de un trabajo de curso sobre modelos de lenguaje. Segun la model card, se trata de dos modelos PyTorch personalizados (un "baseline" y una "variant") guardados como checkpoints `best.pt` junto con su codigo fuente Python, dependencias de tokenizer y un fichero `environment.txt` que registra los paquetes usados durante el entrenamiento.

No es un modelo listo para produccion ni un lanzamiento de un laboratorio: es un artefacto academico con instrucciones de ejecucion mediante scripts propios (`tools.py generate` y `tools.py evaluate`). El repositorio ocupa 0,2 GB, no registra descargas ni likes y no declara licencia, idiomas ni pipeline en los metadatos de la Hub.

La relevancia practica es muy limitada fuera del contexto del curso: no hay model card tecnica con arquitectura, numero de parametros, contexto ni datos de entrenamiento, y la evaluacion requiere un texto de evaluacion suministrado por separado. Cualquier uso serio requeriria inspeccionar el codigo fuente incluido en el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos PyTorch personalizados, "baseline" y "variant") |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints `best.pt` en punto flotante, presumiblemente) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoints PyTorch); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Solo indica que se trata de modelos PyTorch personalizados ("custom PyTorch models") con dos variantes: una baseline y una variant, cada una con su propio codigo fuente guardado por separado en `baseline/source/` y `variant/source/`. No se especifica si son transformers, si usan atencion estandar, ni si incorporan alguna innovacion como decodificacion especulativa o atencion lineal.

Tampoco hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico dato de trazabilidad es que `environment.txt` registra los paquetes usados en el entrenamiento y que `manifest.json` debe conservarse junto con el SHA del commit de la Hub. La evaluacion se realiza pasando un texto externo (`--text EVAL_TEXT`) al script `tools.py evaluate`, lo que sugiere una tarea de modelado de lenguaje o evaluacion de perplejidad, pero no se detalla.

## Capacidades

- Generacion de texto mediante el comando `python <variante>/source/tools.py generate <checkpoint>.pt --device cpu --prompt A --tokens 2`, con control del numero de tokens generados.
- Evaluacion sobre texto externo mediante el comando `evaluate` de los mismos scripts.
- Ejecucion en CPU (`--device cpu`) segun los ejemplos de la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue.
- No se documenta vision, audio ni modo de razonamiento explicito (etiquetas think).
- Se incluyen tests del estudiante en `tests/`, lo que sugiere cierta cobertura de pruebas sobre el comportamiento del modelo.

## Casos de uso

- Reproduccion de un ejercicio academico: ejecutar los scripts `generate` y `evaluate` sobre los checkpoints `baseline/best.pt` y `variant/best.pt` para comparar el comportamiento de ambas variantes dentro del entorno del curso.
- Estudio del codigo de entrenamiento: inspeccionar `baseline/source/` y `variant/source/` para entender como se implemento el modelo en PyTorch, ya que el codigo es el principal artefacto documentado.
- Verificacion de entorno: usar `environment.txt` para reconstruir las dependencias exactas (PyTorch, tokenizer) y comprobar la reproducibilidad de los resultados.
- Pruebas unitarias: ejecutar los tests de `tests/` para validar que el checkpoint y el codigo se cargan correctamente antes de cualquier experimento.
- Docencia y formacion: emplear el paquete como ejemplo practico de entrega de un trabajo de modelado de lenguaje, con separacion entre baseline y variante.
- Auditoria de seguridad basica: dado que la model card advierte "only run source you trust", el repositorio sirve como caso de estudio de por que conviene revisar codigo de terceros antes de ejecutarlo con PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio (0,2 GB) sugiere que los checkpoints son pequenos, pero no se puede confirmar sin inspeccionar los ficheros `.pt`.
- GPU recomendadas: no disponible; los ejemplos de la model card usan `--device cpu`, por lo que la inferencia en CPU esta contemplada.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en RTX 4090 o inferiores si el modelo es pequeno, pero es una suposicion no verificada.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el unico camino soportado son los scripts `tools.py` incluidos en el paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria, ya que se trata de una entrega de curso sin especificaciones publicas de tamano, contexto o rendimiento.

## Limitaciones y advertencias

- Ausencia total de especificaciones: sin parametros, contexto, idiomas ni licencia declarados, es imposible evaluar el modelo frente a alternativas.
- Licencia no disponible: no se puede asumir permiso para uso comercial; hay que contactar con el autor o inspeccionar el repositorio.
- Riesgo de ejecucion de codigo: la propia model card advierte "only run source you trust"; ejecutar `tools.py` implica correr codigo Python de un tercero con acceso al sistema.
- Dependencia de un entorno concreto: requiere el entorno del curso, PyTorch y las dependencias del tokenizer registradas en `environment.txt`; fuera de ese entorno puede no funcionar.
- Evaluacion incompleta: el texto de evaluacion se suministra por separado y no se incluye, por lo que no se pueden reproducir metricas sin material adicional.
- Sin datos de sesgos ni alucinacion: no hay informacion sobre el dataset de entrenamiento, por lo que no se pueden caracterizar sesgos ni tasas de alucinacion.
- Trazabilidad fragil: la model card exige preservar `manifest.json` y el SHA del commit de la Hub, lo que indica que la integridad del paquete depende de esos artefactos.
- Fechas anomalas: los metadatos indican creacion y actualizacion en diciembre de 2026, lo que conviene verificar antes de citar el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shafikul26/llm-assignment1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
