# zereraz/glimmerdiff-30b

## Resumen

glimmerdiff-30b es un ajuste fino del modelo base Muse-Glimmer-30B (revision 1297fd7) desarrollado por el usuario zereraz para la competicion White Circle Halo, en la pista ft-meta. El modelo resuelve un problema muy concreto: dada una descripcion de bug en Python, generar un parche en formato unified diff que se aplique correctamente bajo reglas tipo `git apply` y haga pasar los tests ocultos. No es un modelo de proposito general, sino un especialista en reparacion de bugs mediante diffs.

El ajuste se realizo con GRPO offline (variante Halo) sobre un adaptador LoRA de rango 32 que posteriormente se fusiono en los pesos del modelo base. El entrenamiento uso 216 prompts con varianza de recompensa, 8 muestras on-policy por prompt y ninguna solucion oracle, lo que lo convierte en un caso interesante de RL sin supervision directa sobre la salida correcta. El modelo tiene 29.776.626.688 parametros totales y se distribuye en safetensors con licencia Apache 2.0 declarada en el repo (aunque la model card de la competicion menciona `llama4` como licencia del modelo base, lo que supone una discrepancia a tener en cuenta).

La relevancia practica es limitada pero clara: demuestra que un ciclo corto de GRPO offline (30 minutos en una B200) puede mejorar la tasa de diffs aplicables de un modelo de 30B en tareas de reparacion de codigo, aunque la mejora se concentra en las familias de tareas vistas durante el entrenamiento y no generaliza a familias nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-30B; detalles de atencion no disponibles) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se confirma si el base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun repo); la model card de competicion cita `llama4` para el base |
| Formato de pesos | safetensors (LoRA ya fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B y aplica un ajuste fino con LoRA de rango 32 fusionado en los pesos finales, por lo que la inferencia no requiere cargar adaptadores por separado. El algoritmo de entrenamiento es GRPO offline con perdida DAPO, coeficiente KL de 0.04, learning rate 3e-5, 2 epocas y semilla 42. El conjunto de entrenamiento consta de 216 prompts (semillas 1000-1299 con varianza de recompensa) y 8 muestras on-policy por prompt generadas por el propio modelo base, sin diffs oracle. La recompensa se calcula aplicando el diff generado bajo reglas tipo `git apply`, ejecutando tests ocultos y penalizando cambios que excedan el doble del tamano minimo.

La innovacion principal no esta en la arquitectura sino en el bucle de RL: se entrena directamente sobre la senal de "el diff aplica y pasa tests", lo que empuja al modelo a corregir un fallo sistematico del base (cabeceras de hunk cuyos recuentos de lineas no coinciden con el cuerpo). El entrenamiento completo se ejecuto en una sola B200 en Modal durante aproximadamente 30 minutos. El codigo, el generador de tareas y el evaluador estan en `competition/ft_diff/` de la rama `ft/muse-glimmer-30b-diff` del repositorio de la competicion.

## Capacidades

- Generacion de parches en formato unified diff a partir de descripciones de bugs en Python.
- Reparacion de codigo con verificacion implicita de aplicabilidad (cabeceras de hunk coherentes con el cuerpo).
- Razonamiento de tipo "effort low" en modo greedy para la evaluacion (segun la model card).
- Razonamiento y matematicas generales conservados del base: GSM8K 0.93 y MMLU 0.89 en 100 items.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explicitamente; el flujo es de un solo paso (bug report a diff).
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modos de thinking, vision ni audio.

## Casos de uso

- Reparacion automatizada de bugs en repositorios Python: dado un issue con traza de error y descripcion, el modelo genera un diff que se puede aplicar directamente con `git apply` y validar con la suite de tests del proyecto. Es adecuado porque fue entrenado exactamente con esa senal de recompensa.
- Triaje de issues en CI: integrar el modelo en un pipeline que, ante un fallo de tests, proponga un parche candidato para revision humana, reduciendo el tiempo de primer borrador. La ventaja es que el diff ya viene en formato aplicable.
- Generacion de parches para revision en pull requests: el modelo produce cambios acotados (penaliza diffs que exceden el doble del minimo), lo que facilita la revision por parte de mantenedores.
- Benchmarking interno de modelos de codigo: usar el evaluador de la competicion (aplicabilidad, tests ocultos, ratio de tamano) como metrica objetiva para comparar modelos en tareas de reparacion.
- Investigacion en RL sin oracle: el setup de GRPO offline con recompensa basada en ejecucion sirve como referencia reproducible para experimentos de RLHF/RLVR en codigo.
- Filtrado de parches en herramientas de codigo asistido: descartar o priorizar sugerencias cuyo diff no aplica, usando el modelo como generador y un verificador `git apply` como filtro.

## Benchmarks y rendimiento

Resultados publicados en la model card (greedy, reasoning effort low, 40 tareas por semilla):

| Metrica | Base | glimmerdiff-30b |
|---|---|---|
| Eval seeds 2000-2002 (120 tareas) | 0.383 | 0.500 |
| Semilla nueva 9999 (40 tareas) | 0.250 | 0.575 |
| Familias vistas en entrenamiento (3 semillas) | 0.377 | 0.594 |
| Tres familias nunca vistas (3 semillas) | 0.392 | 0.373 |
| GSM8K (100 items) | 0.91 | 0.93 |
| MMLU (100 items) | 0.90 | 0.89 |

Con las cabeceras de hunk ignoradas (metrica laxa), el base resuelve 0.767 y este modelo 0.792. En familias no vistas, la metrica laxa cae de 0.843 a 0.726, lo que indica que la mejora no generaliza fuera de las familias de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 29.776 millones de parametros, en FP16 se requieren aproximadamente 60 GB de VRAM, en BF16 lo mismo, y en cuantizaciones de 8 bits o 4 bits no se documentan pesos publicados.
- GPU recomendadas: A100 80 GB, H100 80 GB o B200 para FP16/BF16. El entrenamiento se realizo en una B200.
- Cabe en GPU consumer: no en FP16; en cuantizaciones de 4 bits podria caber en GPUs de 24 GB si se generan pesos GGUF, pero no se publican en el repo.
- Opciones de despliegue: no se documentan; al ser safetensors fusionados, es compatible con vLLM, TGI o llama.cpp previa conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glimmerdiff-30b | 29.8B | no disponible | 0.500 (joint pass, seeds 2000-2002) | apache-2.0 (repo) / llama4 (base) | Hugging Face |
| Muse-Glimmer-30B (base) | 30B aprox. | no disponible | 0.383 (joint pass) | llama4 | Hugging Face |
| Alternativas especializadas en reparacion de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos especializados en generacion de diffs en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora se concentra en las familias de tareas vistas durante el entrenamiento; en tres familias no vistas el rendimiento estricto empeora (0.392 a 0.373) y el laxo tambien (0.843 a 0.726).
- Evaluacion con solo 40 tareas por semilla y una unica ejecucion de entrenamiento con una sola semilla, lo que implica alta varianza entre semillas.
- El modelo no usa White Circle, segun la propia model card.
- Discrepancia de licencia: el repo declara apache-2.0 mientras la model card de la competicion cita `llama4` para el base; conviene verificar antes de uso comercial.
- Riesgo de alucinacion en la descripcion del bug o en el diff propuesto: el modelo puede generar parches que aplican pero no corrigen semanticamente el problema.
- Sin informacion sobre sesgos, idiomas soportados ni contexto maximo, lo que limita la evaluacion para produccion.
- El modelo esta especializado en Python; no hay evidencia de transferencia a otros lenguajes.
- Repo con 0 descargas y 0 likes: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zereraz/glimmerdiff-30b
- Writeup de la competicion: https://zereraz-halo-competition-writeups.static.hf.space/ft-meta.html
- Repositorio de la competicion (rama `ft/muse-glimmer-30b-diff`, directorio `competition/ft_diff/`): no se proporciona URL directa en la informacion disponible.
