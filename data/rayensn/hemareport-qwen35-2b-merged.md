# rayensn/hemareport-qwen35-2b-merged

## Resumen

HemaReport Qwen3.5-2B es un fine-tune del modelo vision-language Qwen3.5-2B (2.274 millones de parametros) desarrollado por el usuario rayensn. El modelo clasifica una imagen de una unica celula de frotis de sangre periferica en una de las ocho clases de BloodMNIST (basofilo, eosinofilo, eritroblasto, granulocito inmaduro, linfocito, monocito, neutrofilo y plaqueta) y genera ademas un informe morfologico breve en ingles o frances con un formato fijo: una linea `LABEL:`, tres observaciones (`FINDINGS:` en ingles, `OBSERVATIONS :` en frances) y una `CONCLUSION:`.

El modelo resuelve una tarea de vision-lenguaje de estilo medico: no solo clasifica la imagen, sino que produce texto justificativo en el idioma solicitado. Se entreno con QLoRA (base en 4 bits) sobre 1.200 imagenes de entrenamiento de BloodMNIST (150 por clase, 224x224), cada una acompanada de un informe en ingles y otro en frances generados por un modelo profesor (Gemma 4 via la API de Gemini) que veia la imagen y la etiqueta verdadera. Los pesos publicados son los pesos fusionados en 16 bits.

Es relevante como referencia de fine-tune pequeno y reproducible de un VLM para tareas medicas de estilo docente, con benchmark publicado (0.943 de exactitud en ingles, 0.938 en frances sobre 400 imagenes de test) y licencia Apache 2.0. El autor declara explicitamente que es solo para investigacion y educacion, no un dispositivo medico y no apto para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3.5, pipeline image-text-to-text) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; pesos publicados en 16 bits (float32 recomendado en el ejemplo de uso); no se listan GGUF ni otras cuantizaciones |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un VLM con torre de vision y modelo de lenguaje, y se ajusta con QLoRA usando Unsloth y TRL: rango LoRA 16, alpha 16, batch size 2, acumulacion de gradiente 4, 2 epocas, learning rate 2e-4 y semilla 42. La torre de vision tambien se ajusto. Posteriormente el adaptador se fusiono en un modelo de 16 bits, que es el que se publica. El ejemplo de la model card carga el modelo con `AutoModelForMultimodalLM` y `AutoProcessor` de transformers >= 5 y recomienda `dtype=torch.float32`.

Los datos de entrenamiento son 1.200 imagenes de BloodMNIST (150 por clase, 224x224), cada una con un informe en ingles y otro en frances. Los informes los genero un modelo profesor (Gemma 4 via la API de Gemini) que veia la imagen y la etiqueta verdadera; el autor advierte que representan un estilo aprendido y no una lectura independiente de la imagen. La evaluacion se hizo sobre 400 imagenes de test de BloodMNIST (50 por clase) con decodificacion greedy y 200 tokens nuevos.

## Capacidades

- Clasificacion de imagenes de celulas sanguineas en 8 clases de BloodMNIST.
- Generacion de informes morfologicos breves con estructura fija: `LABEL:`, tres observaciones y `CONCLUSION:`.
- Generacion de texto en ingles y frances segun el prompt empleado.
- Procesamiento de imagenes de entrada de 224x224 en formato RGB.
- Generacion determinista con decodificacion greedy en el ejemplo de uso.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Docencia de hematologia: el modelo puede generar informes de ejemplo a partir de imagenes de celulas para ilustrar la morfologia de cada clase en un entorno controlado.
- Benchmarking de VLMs pequenos: sirve como referencia reproducible (dataset, prompts y semilla publicados) para comparar fine-tunes de 2B en tareas de vision-lenguaje medicas.
- Investigacion en generacion de informes: permite estudiar como un modelo profesor transfiere estilo descriptivo a un modelo alumno pequeno mediante QLoRA.
- Prototipado de pipelines multimodal: integrable con transformers >= 5 para experimentar con clasificacion de imagenes y salida textual estructurada.
- Evaluacion bilingue: util para medir consistencia de un mismo modelo entre ingles y frances en una tarea de descripcion de imagenes.
- Demostraciones y espacios de Hugging Face: los pesos fusionados son los que ejecuta el Space de demostracion del autor, por lo que sirven para replicar esa demo.

## Benchmarks y rendimiento

Evaluacion sobre 400 imagenes de test de BloodMNIST (50 por clase), decodificacion greedy, 200 tokens nuevos, una sola ejecucion y una sola semilla. Intervalo de confianza del 95% aproximado de +-2,3 puntos.

| Idioma | Exactitud |
|---|---|
| Ingles | 0.943 |
| Frances | 0.938 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2.274 millones de parametros, los pesos en 16 bits ocupan aproximadamente 4,5 GB y en float32 unos 9 GB, a lo que hay que sumar la memoria de activaciones y de la torre de vision.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU consumer con 8-12 GB de VRAM deberia poder alojar los pesos en 16 bits.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con suficiente VRAM para 16 bits (p. ej. RTX 3060 12 GB, RTX 4070, RTX 4090); no confirmado por el autor.
- Opciones de despliegue: transformers >= 5 (`AutoModelForMultimodalLM`, `AutoProcessor`); no se documentan vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el modelo base Qwen3.5-2B comparte arquitectura y licencia Apache 2.0, pero no se dispone de datos de rendimiento comparables en esta tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| hemareport-qwen35-2b-merged | 2.274 M | no disponible | Clasificacion + informe de celulas sanguineas | apache-2.0 |
| Qwen3.5-2B (base) | no disponible | no disponible | VLM generalista | apache-2.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con un unico dataset, un unico protocolo de tincion e imagenes de 224x224; en comprobaciones informales, imagenes de otras fuentes con tincion distinta se clasificaron mal.
- El modelo siempre emite una clase y un informe con tono seguro; no puede responder "no lo se". Una prediccion erronea genera un informe que describe la clase equivocada.
- La mayoria de los errores se concentran en monocitos, linfocitos, granulocitos inmaduros y basofilos.
- Sin validacion clinica de ningun tipo; el autor lo declara solo para investigacion y educacion, no es un dispositivo medico y no debe usarse para diagnostico, triaje ni decisiones sobre pacientes.
- Los informes de entrenamiento los genero un modelo profesor (Gemma 4 via la API de Gemini) que veia la etiqueta verdadera; reproducen un estilo aprendido, no una lectura independiente de la imagen, y estan sujetos a los terminos de ese servicio.
- Evaluacion limitada: una sola ejecucion, una sola semilla y 400 imagenes, con un intervalo de confianza de +-2,3 puntos.
- Idiomas limitados a ingles y frances; no se documenta soporte de castellano.
- Pesos publicados solo en 16 bits; no hay versiones cuantizadas listadas, lo que puede limitar el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rayensn/hemareport-qwen35-2b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de informes: https://huggingface.co/datasets/rayensn/hemareport-reports
- Codigo, benchmark, analisis de errores y limites: https://github.com/RayenSansa03/hemareport
- BloodMNIST / MedMNIST v2 (J. Yang et al., Scientific Data, 2023): no disponible como enlace en la informacion proporcionada
- Datos originales (A. Acevedo et al., Data in Brief, 2020): no disponible como enlace en la informacion proporcionada
