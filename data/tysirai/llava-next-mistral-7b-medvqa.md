# tysirai/LLaVA-NeXT-Mistral-7B-MedVQA

## Resumen

LLaVA-NeXT-Mistral-7B-MedVQA es un modelo multimodal de vision-lenguaje (VLM) publicado por TysirAI en formato "hosted" que aplica el modelo base LLaVA-NeXT (variante Mistral-7B, desarrollado por el grupo LLaVA de Microsoft Research y la comunidad llava-hf) a la tarea de respuesta visual a preguntas en el ambito medico (medical VQA). No se trata de un modelo entrenado desde cero, sino de un envoltorio de inferencia que carga los pesos originales de `llava-hf/llava-v1.6-mistral-7b-hf` y aplica un prompt especifico (`medvqa_short_v1`) para generar respuestas cortas a preguntas sobre imagenes medicas.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de empaquetado reproducible de un VLM para una tarea vertical (VQA medica) con un contrato de entrada/salida fijo (imagen + pregunta -> respuesta textual y flag de limpieza). El modelo hereda la arquitectura y el conocimiento de LLaVA-NeXT Mistral 7B, con aproximadamente 7.000 millones de parametros, contexto de 32.000 tokens en el modelo base y licencia Apache-2.0.

Conviene subrayar que se trata de un modelo de investigacion, no de un dispositivo medico, y que su uso en diagnostico esta explicitamente desaconsejado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLaVA-NeXT): vision encoder + proyector + LLM Mistral-7B |
| Parametros totales | ~7.000 millones (heredados de llava-v1.6-mistral-7b-hf) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (modelo base LLaVA-NeXT Mistral-7B) |
| Tipos de cuantizacion | no disponible en la ficha; el modelo base soporta bfloat16 y cuantizaciones GGUF/AWQ de la comunidad |
| Idiomas soportados | no disponible (el modelo base esta orientado principalmente a ingles) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (referencia externa, no copiados en el repo) |

## Arquitectura y entrenamiento

El modelo es un envoltorio de inferencia sobre `llava-hf/llava-v1.6-mistral-7b-hf` (commit `2424fdd47412fccc66d91719126b420e9fbd7065`). LLaVA-NeXT combina un encoder visual (CLIP/SigLIP en el modelo base) con un proyector que mapea las representaciones visuales al espacio del LLM, en este caso Mistral-7B. La inferencia se realiza con pesos en bfloat16, decodificacion greedy y un maximo de 32 tokens nuevos.

El entrenamiento especifico de esta variante no esta documentado: la model card indica que los datos de entrenamiento son "undisclosed". No se sabe si el modelo fue ajustado con datos de VQA-RAD o SLAKE, ni si se aplico RLHF o DPO. El prompt utilizado (`medvqa_short_v1`) pide al modelo responder con una palabra o frase corta tras cada pregunta, y el parser (`medvqa.AnswerParser@1`) extrae la primera linea no vacia como respuesta. La fidelidad declarada se midio en AMD Instinct MI300X sobre imagenes sinteticas, con tolerancia exacta (atol=0, rtol=0) para la salida `text:answers`.

## Capacidades

- Respuesta visual a preguntas (VQA) en dominio medico: recibe una imagen y una pregunta textual y devuelve una respuesta corta.
- Generacion de texto y razonamiento multimodal heredados de LLaVA-NeXT Mistral-7B.
- Salida estructurada con dos campos: `text:answers` (respuesta textual) y `text:clean` (tensor booleano de limpieza/validez de la respuesta).
- Decodificacion determinista (greedy) con limite de 32 tokens nuevos, adecuada para respuestas concisas.
- Capacidades multilingues: no disponibles de forma explicita; el modelo base esta orientado al ingles.
- Soporte de tool calling y agentes: no disponible en esta variante.

## Casos de uso

- Clasificacion y respuesta a preguntas sobre imagenes radiologicas en entornos de investigacion: el modelo recibe la imagen y una pregunta cerrada ("que estructura se observa", "hay derrame") y devuelve una respuesta corta en una sola linea, lo que facilita el parseo automatico en pipelines de evaluacion.
- Benchmarking de VLM en dominios medicos: al fijar prompt, decodificacion greedy y limite de tokens, permite comparar de forma reproducible el rendimiento de LLaVA-NeXT Mistral-7B frente a otros VLM sobre conjuntos como VQA-RAD o SLAKE.
- Prototipado de asistentes de triaje documental: integrado en una interfaz que adjunta una imagen y formula preguntas estandarizadas, el modelo genera respuestas breves que un sistema posterior puede validar o descartar mediante el flag `text:clean`.
- Generacion de anotaciones preliminares para curation de datasets: el modelo puede pre-etiquetar pares imagen-pregunta-respuesta que luego revisa un especialista, acelerando la construccion de corpus medicos.
- Educacion y formacion: como herramienta de apoyo en entornos docentes para ilustrar como un VLM responde a preguntas visuales medicas, siempre con supervision humana y sin valor diagnostico.
- Investigacion sobre fidelidad de inferencia: el contrato de salida con tolerancias exactas permite verificar reproducibilidad entre dispositivos (por ejemplo, MI300X frente a GPU NVIDIA) y detectar derivas por version de libreria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una prueba de fidelidad (fidelity set) con tolerancias atol=0 y rtol=0 para la salida `text:answers`, medida en AMD Instinct MI300X sobre imagenes sinteticas, sin metricas de precision, recall o exactitud sobre VQA-RAD, SLAKE u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB en bfloat16 para un modelo de 7.000 millones de parametros; alrededor de 8-10 GB con cuantizacion de 8 bits y 5-6 GB con cuantizacion de 4 bits (estimaciones basadas en el tamano del modelo base, no en datos del autor).
- GPU recomendadas: AMD Instinct MI300X (utilizada por el autor para la prueba de fidelidad), NVIDIA A100, H100, L40S o RTX 4090 para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: el modelo se carga mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/LLaVA-NeXT-Mistral-7B-MedVQA@v1")`); el modelo base subyacente es compatible con vLLM, TGI, llama.cpp y Ollama a traves de sus formatos GGUF/AWQ publicados por la comunidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaVA-NeXT-Mistral-7B-MedVQA (este) | ~7.000 M | 32.000 tokens | VQA medica (envoltorio) | Apache-2.0 | Hugging Face (hosted) |
| llava-hf/llava-v1.6-mistral-7b-hf | ~7.000 M | 32.000 tokens | VLM generalista | Apache-2.0 | Hugging Face |
| LLaVA-NeXT (variante Vicuna/7B) | ~7.000 M | 32.000 tokens | VLM generalista | Apache-2.0 / Llama | Hugging Face |
| Otros VLM medicos de 7B (p. ej. variantes de LLaVA ajustadas en datos clinicos) | ~7.000 M | variable | VQA medica | variable | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion, no un dispositivo medico: el autor indica explicitamente que no debe usarse para diagnostico.
- Datos de entrenamiento no revelados: no se sabe si el modelo ha visto imagenes o preguntas de VQA-RAD o SLAKE, lo que impide descartar contaminacion en evaluaciones.
- Riesgo de alucinacion: como todo VLM, puede generar respuestas plausibles pero incorrectas, especialmente en imagenes fuera de distribucion.
- Sensibilidad al dispositivo y a la version de libreria: la fidelidad se verifico en AMD Instinct MI300X sobre imagenes sinteticas; el comportamiento puede variar en otra GPU o version de la libreria.
- Limitacion de longitud de respuesta: el prompt fuerza respuestas de una palabra o frase corta (maximo 32 tokens nuevos), lo que restringe explicaciones y matices.
- Idiomas: no se documenta soporte multilingue; el modelo base esta orientado al ingles.
- Licencia: Apache-2.0 para codigo y pesos, pero los datos de entrenamiento quedan sin declarar, lo que puede afectar a auditorias de uso comercial en entornos regulados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB porque los pesos se cargan externamente; no se trata de un paquete autocontenido.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-MedVQA
- Pesos originales: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Blog de LLaVA-NeXT: https://llava-vl.github.io/blog/2024-01-30-llava-next/
- Commit de pesos referenciado: `2424fdd47412fccc66d91719126b420e9fbd7065`
