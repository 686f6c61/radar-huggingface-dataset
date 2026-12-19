# Steline/llm-assignment1

## Resumen

Steline/llm-assignment1 es un repositorio de Hugging Face que contiene un entregable de curso: dos modelos PyTorch personalizados (una variante "baseline" y otra "variant") entrenados como parte de un trabajo academico. El autor, Steline, indica explicitamente que se trata de una "course model submission" y que la implementacion se realizo con asistencia de un agente de codigo de IA a partir de las instrucciones del profesorado y un esqueleto de modelo y entrenamiento proporcionado.

El paquete incluye codigo fuente Python separado para cada variante, scripts de generacion y evaluacion (`tools.py`), pruebas del alumnado en `tests/` y un `environment.txt` con las dependencias de entrenamiento. El tamano del repositorio es de 0,2 GB, lo que sugiere pesos de un modelo pequeno (del orden de decenas o centenas de millones de parametros), aunque no se publican detalles de arquitectura, numero de parametros ni longitud de contexto.

Su relevancia es limitada fuera del ambito academico: no es un modelo de proposito general ni una release de un laboratorio, sino un artefacto de evaluacion docente. Se documenta aqui por completitud, pero no se recomienda su uso en produccion ni como referencia tecnica sin revisar previamente el codigo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo PyTorch personalizado, sin detalle de capas ni atencion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se mencionan pesos PyTorch `.pt`; no se documenta cuantizacion) |
| Idiomas soportados | ingles (tag `language: en`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), con codigo fuente Python asociado |

## Arquitectura y entrenamiento

La model card indica que se trata de "custom PyTorch models", con dos variantes ("baseline" y "variant") que conservan codigo fuente Python separado. No se especifica si la arquitectura es un transformer, un modelo recurrente u otra variante, ni se detallan el numero de capas, dimensiones, mecanismo de atencion o tokenizador empleado. El unico dato tecnico concreto es que requiere el entorno completo del curso, incluyendo PyTorch y las dependencias del tokenizador, registradas en `environment.txt`.

Respecto al entrenamiento, la model card menciona un "ablation experiment" y un "deliberate bug" seleccionados por el autor, lo que indica que el trabajo consistio en implementar variantes controladas para comparar comportamientos. No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO. El autor reconoce el uso de un agente de codigo de IA para implementar, ejecutar pruebas y redactar el informe, partiendo de las instrucciones del profesorado, el esqueleto de modelo y entrenamiento, y la guia de configuracion GSC1.

## Capacidades

- Generacion de texto autoregresiva mediante el comando `tools.py generate`, con prompt y numero de tokens configurables.
- Evaluacion sobre texto externo mediante `tools.py evaluate` (`--text EVAL_TEXT`).
- Ejecucion en CPU (`--device cpu`) y, presumiblemente, en GPU si el entorno lo permite.
- Dos variantes comparables (baseline y variant) para experimentacion controlada.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Reproduccion de practicas de curso: el paquete esta disenado para ejecutar generacion y evaluacion sobre los pesos `baseline/best.pt` y `variant/best.pt` dentro del entorno docente, lo que permite al alumnado verificar su implementacion.
- Comparacion de ablaciones: las dos variantes permiten medir el efecto de un cambio concreto (el "ablation experiment" citado) sobre la misma tarea de generacion.
- Analisis de bugs deliberados: el autor menciona un error introducido a proposito, util como ejercicio de depuracion en docencia.
- Pruebas unitarias de modelos: la carpeta `tests/` contiene pruebas del alumnado que pueden reutilizarse como ejemplo de verificacion de comportamiento de un modelo pequeno.
- Estudio de reproducibilidad academica: el `manifest.json` y el commit SHA de Hub permiten rastrear la version exacta evaluada.
- Referencia para construir un pipeline minimo de entrenamiento e inferencia en PyTorch con scripts `tools.py` propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con un repositorio de 0,2 GB y pesos `.pt`, el modelo cabe previsiblemente en CPU y en cualquier GPU consumer, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. La model card muestra ejemplos con `--device cpu`, lo que indica que la inferencia es viable sin GPU.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del repositorio, aunque no se confirma.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. El unico metodo soportado es ejecutar los scripts `tools.py` del propio paquete con el entorno del curso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada, ya que se trata de un entregable academico sin parametros, contexto ni resultados publicados.

## Limitaciones y advertencias

- Es un artefacto de curso, no un modelo de proposito general; su calidad y utilidad fuera del contexto docente no estan evaluadas.
- La model card advierte explicitamente: "Only run source you trust", porque la inferencia requiere ejecutar codigo Python incluido en el repositorio.
- Licencia no disponible: no hay autorizacion explicita para uso comercial ni para redistribucion.
- No se publican parametros, contexto, dataset ni resultados, por lo que no es posible evaluar sesgos, riesgo de alucinacion ni calidad linguistica.
- Idioma limitado al ingles segun el tag `language: en`.
- El autor declara uso de un agente de codigo de IA en la implementacion y el informe, lo que conviene tener en cuenta al auditar el codigo.
- Requiere el entorno completo del curso (PyTorch, tokenizador y dependencias de `environment.txt`); no hay pesos en formatos estandar como GGUF o safetensors.
- Preservar `manifest.json` y el commit SHA del Hub es requisito del entregable, lo que sugiere que modificarlos invalida la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Steline/llm-assignment1
