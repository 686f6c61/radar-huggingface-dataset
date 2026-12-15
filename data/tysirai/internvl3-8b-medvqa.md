# tysirai/InternVL3-8B-MedVQA

## Resumen

`tysirai/InternVL3-8B-MedVQA` es un paquete de inferencia alojado (tipo *hosted*) publicado por TysirAI que expone el modelo multimodal abierto `OpenGVLab/InternVL3-8B-hf` para la tarea de respuesta visual a preguntas en el dominio medico (medical VQA). No contiene pesos propios: el repositorio es un envoltorio ligero (0,0 GB) que carga los pesos originales desde el repositorio de OpenGVLab en un commit fijado (`259a3b64a14623c0ec91a045cb43f7c5af5fa6af`) y define una interfaz concreta de entrada (`images`, `questions`) y salida (`text:answers`, `text:clean`).

El modelo subyacente, InternVL3-8B, es un VLM de 8.000 millones de parametros desarrollado por OpenGVLab (Shanghai AI Laboratory) y descrito en el articulo arXiv:2504.10479 (2025). Su relevancia radica en que permite evaluar de forma reproducible un flujo de VQA medica en modo *zero-shot* con decodificacion greedy, sin necesidad de reentrenar ni de copiar los pesos.

La ficha debe leerse con cautela: el autor declara explicitamente que es un modelo de investigacion, no un dispositivo medico, y que los datos de entrenamiento no se han divulgado, por lo que no se puede descartar contaminacion con conjuntos como VQA-RAD o SLAKE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (vision-language model) basado en InternVL3; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 8B (segun el identificador InternVL3-8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos de referencia se cargan en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Codigo: Apache-2.0; pesos: other (Qwen license); datos de entrenamiento: no divulgados |
| Formato de pesos | safetensors (cargados externamente desde OpenGVLab/InternVL3-8B-hf) |

## Arquitectura y entrenamiento

El modelo es un envoltorio de inferencia sobre `OpenGVLab/InternVL3-8B-hf`, un modelo de vision-lenguaje de la familia InternVL3 descrita por Zhu et al. en arXiv:2504.10479 (2025). La model card no detalla la arquitectura interna (codificador visual, proyector y LLM base), el numero de tokens de entrenamiento ni la composicion del dataset; unicamente indica que los pesos se cargan desde el repositorio original en el commit `259a3b64a14623c0ec91a045cb43f7c5af5fa6af` y que los datos de entrenamiento no se han divulgado.

El flujo de inferencia definido por el autor usa el prompt `medvqa_short_v1`: a cada imagen se le formula su pregunta seguida de la instruccion "Answer with one word or a short phrase."; se aplica decodificacion greedy con un maximo de 32 tokens nuevos y pesos en bfloat16, y la respuesta se extrae como la primera linea no vacia mediante el parser `medvqa.AnswerParser@1`. No se documenta ningun proceso de ajuste fino, RLHF o DPO especifico para el dominio medico: se trata de uso zero-shot del modelo base.

## Capacidades

- Respuesta visual a preguntas (VQA) en el dominio medico, en modo zero-shot.
- Generacion de respuestas cortas (una palabra o frase breve) gracias al prompt y al limite de 32 tokens nuevos.
- Procesamiento conjunto de imagen y texto como entradas (`images` de tipo image, `questions` de tipo text).
- Salida estructurada con dos campos: `text:answers` (respuestas) y `text:clean` (tensor booleano por elemento que indica si la respuesta es valida).
- Capacidades generales heredadas de InternVL3-8B (razonamiento multimodal, descripcion de imagenes, OCR, etc.) no verificadas en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Evaluacion reproducible de VQA medica: el paquete permite lanzar un benchmark zero-shot sobre imagenes medicas con un prompt fijo y decodificacion determinista (greedy), lo que facilita comparar resultados entre ejecuciones y dispositivos.
- Prototipado de asistentes de triaje visual: se puede alimentar el modelo con radiografias o fotografias clinicas y preguntas cerradas para obtener respuestas cortas que sirvan como primera capa de filtrado en un sistema de investigacion.
- Generacion de conjuntos de datos sinteticos etiquetados: usando imagenes sinteticas (como las empleadas en el conjunto de fidelidad del autor) se pueden producir pares pregunta-respuesta para entrenar o validar otros modelos.
- Investigacion sobre contaminacion de benchmarks: al no conocerse los datos de entrenamiento, el modelo sirve como caso de estudio para medir el impacto de posibles fugas en VQA-RAD o SLAKE.
- Integracion en pipelines de evaluacion continua: la interfaz `tysirai.load("hf://...")` y las salidas estructuradas permiten incorporar el modelo a un CI que compruebe regresiones de calidad en tareas de VQA.
- Educacion y demostraciones: el envoltorio ligero (0,0 GB) facilita mostrar en talleres como se evalua un VLM medico sin descargar ni gestionar manualmente los pesos.
- Analisis de sensibilidad a dispositivo y libreria: el autor advierte que las respuestas pueden variar entre dispositivos (las de fidelidad se generaron en AMD Instinct MI300X), por lo que el modelo es util para estudiar la reproducibilidad de VLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica reportada es la fidelidad del envoltorio: para la salida `text:answers` sobre el conjunto `fidelity`, los valores de tolerancia son `atol = 0` y `rtol = 0`, es decir, coincidencia exacta con las respuestas de referencia generadas en AMD Instinct MI300X sobre imagenes sinteticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 8B en bfloat16, cabria esperar del orden de 16-20 GB de VRAM, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. El autor menciona AMD Instinct MI300X como dispositivo usado para generar las respuestas de fidelidad.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: el paquete se carga mediante la libreria `tysirai` con `tysirai.load("hf://tysirai/InternVL3-8B-MedVQA@v1")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/InternVL3-8B-MedVQA | 8B | no disponible | VQA medica (zero-shot) | Codigo Apache-2.0; pesos Qwen license | Hugging Face (envoltorio hosted) |
| OpenGVLab/InternVL3-8B-hf | 8B | no disponible | VLM general | other (Qwen license) | Hugging Face (pesos originales) |
| Alternativas de VQA medica de 8B | no disponible | no disponible | VQA medica | no disponible | no disponible |

El unico comparable directo identificable en la informacion es el propio modelo base `OpenGVLab/InternVL3-8B-hf`, del que este repositorio es un envoltorio con prompt y parser fijos. No se dispone de datos de otros modelos de VQA medica para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion, no un dispositivo medico: el autor indica explicitamente que no debe usarse para diagnostico.
- Datos de entrenamiento no divulgados: no se puede saber si el modelo base contiene las imagenes o preguntas de VQA-RAD o SLAKE, lo que invalida cualquier evaluacion zero-shot limpia sobre esos conjuntos.
- Riesgo de alucinacion: al ser un VLM generativo sin verificación factual, puede producir respuestas plausibles pero incorrectas en contextos clinicos.
- Sensibilidad a dispositivo y version de libreria: las respuestas de fidelidad se generaron en AMD Instinct MI300X sobre imagenes sinteticas y el autor advierte que un VLM puede responder de forma distinta en otro dispositivo o version.
- Restricciones de licencia: el codigo es Apache-2.0, pero los pesos estan sujetos a la Qwen license ("other"), cuyos terminos deben revisarse antes de cualquier uso comercial.
- Contexto e idiomas no documentados: se desconoce la longitud de contexto soportada y los idiomas cubiertos.
- Prompt y parser fijos: el flujo `medvqa_short_v1` limita las respuestas a una palabra o frase breve y 32 tokens nuevos, lo que restringe la utilidad para preguntas abiertas o explicativas.
- Repositorio sin descargas ni likes en el momento de la consulta y tamano de 0,0 GB: el envoltorio depende por completo de la disponibilidad del repositorio externo de OpenGVLab en el commit fijado.

## Enlaces

- Repositorio del envoltorio: https://huggingface.co/tysirai/InternVL3-8B-MedVQA
- Pesos originales: https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Commit de los pesos: https://huggingface.co/OpenGVLab/InternVL3-8B-hf/tree/259a3b64a14623c0ec91a045cb43f7c5af5fa6af
- Paper: Zhu et al., InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models, arXiv:2504.10479 (2025): https://arxiv.org/abs/2504.10479
