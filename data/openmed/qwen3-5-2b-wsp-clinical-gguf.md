# OpenMed/Qwen3.5-2B-WSP-Clinical-GGUF

## Resumen

OpenMed Qwen3.5-2B WSP Clinical GGUF es la version cuantizada en formato GGUF del modelo OpenMed/Qwen3.5-2B-WSP-Clinical, un ajuste de pesos (weight-space programming) sobre Qwen/Qwen3.5-2B del equipo Qwen. El edit modifica unicamente las proyecciones de salida de dos cabezas de atencion de la ultima capa (capa 23, cabezas 4 y 5) para corregir un comportamiento anomalo: el modelo original tiende a conservar corchetes o el literal de plantilla al finalizar respuestas con formato `Answer: <letter>`. No hay reentrenamiento: todos los demas pesos son los de Qwen3.5-2B.

El modelo base tiene 1.942.653.248 parametros (aproximadamente 2B) y se publica en dos ficheros: el modelo Q8_0 (2,08 GB) y un proyector multimodal F16 (668 MB) necesario para entrada de imagenes. La ventana de contexto practica empleada en las evaluaciones es de 34.816 tokens (flag `-c 34816` en llama-server). Su relevancia ahora radica en que elimina una friccion concreta de evaluacion en preguntas medicas de opcion multiple y se distribuye bajo licencia Apache-2.0 en GGUF, lo que permite ejecucion local con llama.cpp y sus derivados.

Se trata, en cualquier caso, de un modelo de investigacion sobre edicion de modelos y evaluacion, con aviso explicito del autor de que no es un dispositivo medico ni debe usarse en entorno clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con edicion de pesos en capa 23, cabezas 4 y 5 |
| Parametros totales | 1.942.653.248 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 34.816 tokens en la configuracion de referencia (`-c 34816`) |
| Tipos de cuantizacion | Q8_0 (modelo); F16 (proyector de imagen mmproj); se descarto Q4_K_M por perdida superior a la tolerada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Arquitectura transformer propia de la familia Qwen3.5-2B, de aproximadamente 2B parametros. La intervencion de weight-space programming aplica edicion directa sobre las proyecciones de salida de dos cabezas de atencion de la ultima capa (capa 23, cabezas 4 y 5), sin proceso de entrenamiento ni ajuste fino adicional. El resto de pesos procede integro de Qwen/Qwen3.5-2B.

La conversion a GGUF se realizo con llama.cpp en el commit `115deee8ecfb`, usando `convert_hf_to_gguf.py` sobre el checkpoint publico del modelo fuente. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

Segun la model card, el edit corrige la forma de escribir la respuesta, no lo que el modelo sabe: leidas en cualquier formato, las dos versiones aciertan aproximadamente lo mismo. En 3.362 preguntas medicas con modelos a plena precision y modo de razonamiento activado, las respuestas con corchetes pasan de 740 a 4, y las que copian el literal de plantilla pasan de 90 a 3.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de pensamiento activado mediante `enable_thinking: true` en la plantilla de chat (por defecto esta desactivado; las etiquetas think del formato de chat aplican).
- Razonamiento y respuesta a preguntas clinicas de opcion multiple en ingles, con formato de salida controlado (`Answer: <letter>`).
- Entrada de imagenes (pipeline image-text-to-text) mediante el fichero auxiliar `mmproj-qwen3.5-2b-wsp-clinical-f16.gguf`.
- Cumplimiento de formatos de salida estrictos: elimina corchetes y placeholders residuales en la linea final de respuesta.
- Conversacion multidia (tag `conversational`).
- Compatibilidad con endpoints compatibles con la API de OpenAI a traves de llama-server (`endpoints_compatible`).
- Soporte de tool calling y capacidades de agente: no disponibles en la informacion proporcionada.
- Multilingue: no; solo ingles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluacion y benchmarking de modelos medicos locales: el modelo permite ejecutar preguntas de opcion multiple con salida en formato limpio (`Answer: <letter>`), lo que reduce el parseo de respuestas y facilita el calculo de exactitud en pipelines de investigacion sobre QA clinico.
- Investigacion sobre edicion de modelos por weight-space programming: sirve como caso reproducible de intervencion de solo dos cabezas de atencion en la ultima capa, util para estudiar hasta que punto un edit localizado corrige un comportamiento de formato sin degradar conocimiento.
- Inferencia local en hardware modesto: al ser un modelo de ~2B en Q8_0 de 2,08 GB, permite experimentar con llama.cpp en equipos sin GPU dedicada y comparar la version editada con Qwen3.5-2B a traves de la API compatible con OpenAI.
- Analisis de preguntas clinicas con imagen: los 355 casos de preguntas sobre imagenes medicas evaluados con el proyector F16 muestran 352 respuestas coincidentes con el modelo a plena precision (99,2%), lo que habilita experimentos controlados de vision en tareas de soporte a la revision por parte de personal cualificado.
- Construccion de prototipos de asistencia documental en ingles sanitario: el modelo admite conversacion multi-turno y contexto de 34.816 tokens, adecuado para prototipar extraccion y reescritura sobre documentos extensos en entornos de investigacion.
- Validacion de pipelines GGUF y del proyector multimodal: util para desarrolladores que verifiquen conversiones con `convert_hf_to_gguf.py` y comprueben la fidelidad de cuantizaciones Q8_0 frente al checkpoint de origen.

## Benchmarks y rendimiento

| Comprobacion | Limite fijado | Resultado Q8_0 |
|---|---|---|
| El edit sigue presente en el fichero | al menos 95% | 100,0% |
| Misma respuesta si/no que el modelo completo, 355 preguntas de imagenes medicas | al menos 90% | 352 (99,2%) |
| Aciertos en 640 preguntas de examen | como maximo 4,0 puntos por debajo del modelo completo | 438 frente a 455 del completo: -2,7 puntos (IC 95% -6,3 a +0,8) |
| Corchetes o placeholder en la respuesta | como maximo 2% | 6 de 640 (0,9%) |

Distribucion de la linea final de respuesta sobre las mismas 3.362 preguntas medicas (plena precision, razonamiento activado, una muestra por pregunta):

| Forma de terminar | Qwen3.5-2B | Tras el edit |
|---|---:|---:|
| Conserva corchetes (`Answer: <C>` o `Answer: <b>B</b>`) | 740 | 4 |
| Copia el placeholder (`Answer: <letter>`) | 90 | 3 |
| Letra limpia | 2.457 | 3.293 |
| Sin linea de respuesta (mayoria cortadas por limite de longitud) | 75 | 62 |

Notas de la evaluacion: 21 de las 640 respuestas se cortaron en el limite de 32.768 tokens; la longitud media de respuesta fue de 8.522 tokens, razonamiento incluido. No se han publicado resultados MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para el fichero Q8_0 del modelo; sumar aproximadamente 0,7 GB si se cargan imagenes con el proyector F16. Con contexto de 34.816 tokens hay que anadir la memoria de la cache KV correspondiente.
- GPU recomendadas: no disponibles de forma especifica en la informacion; el tamano del fichero lo hace viable incluso en GPU consumer con 8 GB o mas, aunque la model card no confirma modelos concretos (A100, H100, RTX 4090).
- GPU consumer: cabe en tarjetas consumer con al menos 4-8 GB de VRAM usando el Q8_0, sin confirmacion oficial; tambien es ejecutable solo en CPU.
- Opciones de despliegue: llama.cpp y aplicaciones derivadas; el ejemplo oficial usa `llama-server -hf OpenMed/Qwen3.5-2B-WSP-Clinical-GGUF:Q8_0 --jinja -c 34816`. vLLM, Ollama y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles; como referencia de coste, la generacion media en las pruebas del autor fue de 8.522 tokens por respuesta con razonamiento activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/Qwen3.5-2B-WSP-Clinical-GGUF (Q8_0) | 1.942.653.248 | 34.816 tokens | 438/640 en examen medico; 0,9% de respuestas con corchetes | Apache-2.0 | GGUF en Hugging Face |
| OpenMed/Qwen3.5-2B-WSP-Clinical (modelo fuente, plena precision) | no disponible (deriva de Qwen3.5-2B) | no disponible | 455/640 en el mismo examen medico | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | ~2B (familia) | no disponible | Base del edit; conserva corchetes en 740/3.362 preguntas | Apache-2.0 | Hugging Face |

La comparativa con otros modelos de la misma categoria (otros GGUF medicos de 2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Investigacion unicamente: no es un dispositivo medico y no debe usarse para uso clinico, diagnostico ni tratamiento. Toda respuesta debe ser revisada por personal cualificado.
- Un modelo de 2B responde mal a muchas preguntas medicas y puede equivocarse con seguridad; el edit corrige el formato, no el conocimiento.
- Con prompts que no incluyen el placeholder `<letter>`, el edit tiene menos trabajo que hacer y su efecto resulta menor.
- En imagenes solo se ha comprobado que el fichero responde igual que el modelo completo, no que las respuestas sean correctas.
- Perdida de precision esperable al cuantizar: -2,7 puntos en el examen de 640 preguntas, con intervalo de confianza que admite una perdida de hasta aproximadamente 6 puntos; el Q4_K_M se descarto por superar el umbral de perdida aceptado.
- Riesgo de respuestas cortadas por limite de longitud: 21 de 640 en el examen y 62 de 3.362 sin linea de respuesta en la evaluacion de formato.
- Solo ingles; no hay soporte multilingue documentado.
- Licencia Apache-2.0 sin restricciones comerciales declaradas, pero la model card restringe explicitamente el uso clinico.
- Version descargada 9 veces y sin likes: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/OpenMed/Qwen3.5-2B-WSP-Clinical-GGUF
- Modelo fuente (plena precision): https://huggingface.co/OpenMed/Qwen3.5-2B-WSP-Clinical
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Organizacion OpenMed: https://huggingface.co/OpenMed
- OpenMed Python SDK en GitHub: https://github.com/maziyarpanahi/openmed
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenMed en X: https://x.com/OpenMed_AI
