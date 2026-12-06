# ZhiqiAi/helloworld

## Resumen

Aural-Omni WAGA QA 350k es un paquete de entrenamiento (no un modelo con pesos publicados) distribuido en el repositorio de Hugging Face `ZhiqiAi/helloworld`, cuyo objetivo es reproducir el ajuste fino del modelo multimodal Qwen2.5-Omni-7B sobre tareas de audición espacial en formato FOA (First-Order Ambisonics, ambisonica de primer orden). El paquete incluye codigo de entrenamiento, 350.000 pares pregunta-respuesta (QA) sinteticos, 233.299 mezclas de audio de cuatro canales, 8.711 respuestas de impulso de sala (RIR) y un codificador espacial FOA ya entrenado. El autor del repositorio es `ZhiqiAi`.

El problema que aborda es la localizacion y transcripcion selectiva de hablantes en escenas de audio espacial: dado un audio ambisonico de cuatro canales a 16 kHz, el modelo debe responder preguntas como la transcripcion y direccion de todos los hablantes, la transcripcion de un hablante registrado, la transcripcion asociada a una direccion concreta o la direccion de un hablante a partir de una palabra clave. Las direcciones se discretizan en ocho sectores en el sistema de referencia del robot, con orden de canales FOA `W,Y,Z,X`.

El paquete es relevante porque documenta de forma completa un pipeline de ajuste fino sobre Qwen2.5-Omni-7B mediante LoRA (rank 16, alpha 32) en las proyecciones de atencion del Thinker, con congelacion del codificador de audio W de Qwen y del codificador espacial FOA, y una proyeccion entrenable que alinea las caracteristicas espaciales con los tokens de audio. No se publican pesos finales del modelo ajustado, solo el codificador espacial entrenado y el codigo para reproducir el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-Omni-7B (transformer multimodal con Thinker) + codificador espacial FOA convolucional + proyeccion espacial entrenable |
| Parametros totales | 7B (modelo base Qwen2.5-Omni-7B); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en BF16) |
| Idiomas soportados | no disponible (el dataset de entrenamiento usa LibriSpeech, que es ingles) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (codificador FOA y proyeccion espacial); el adaptador LoRA se genera durante el entrenamiento; no se distribuyen safetensors ni GGUF del modelo ajustado |

## Arquitectura y entrenamiento

El sistema parte de Qwen2.5-Omni-7B y le anade una rama espacial: un codificador FOA convolucional (`foa_expert_encoder.pt`, procedente de un checkpoint de 50.000 pasos) que procesa la mezcla ambisonica de cuatro canales a 16 kHz. Las caracteristicas espaciales se alinean temporalmente y se inyectan mediante una proyeccion entrenable en los tokens de audio del codificador W de Qwen. La voz de registro se procesa con el codificador de audio W nativo de Qwen. El ajuste se aplica solo al Thinker mediante LoRA de rango 16 y alpha 32 sobre las proyecciones `q/k/v/o`; el codificador W y el codificador FOA permanecen congelados.

Los datos se generan a partir de LibriSpeech convolucionado con RIR del paquete para producir FOA, y voces de registro renderizadas desde otra sala como canales W de 3 segundos. El corpus de entrenamiento contiene 350.000 QA sobre 233.299 mezclas, repartidas en cuatro tareas: transcripcion y direccion de todos los hablantes (140.000), voz registrada a transcripcion y direccion (70.000), direccion a transcripcion (70.000) y palabra clave a direccion (70.000). El conjunto de desarrollo usa 96 mezclas de MR01 y MR13 con 269 QA, sin solapamiento de salas, mezclas, voces fuente ni voces de registro con entrenamiento. El test oficial del paper es independiente y consta de 22.780 QA (7.860, 5.240, 4.441 y 5.239 por tarea). El entrenamiento usa BF16, AdamW, learning rate pico `1e-4`, warmup del 3%, decaimiento coseno y dos epocas, con 10.938 actualizaciones del optimizador en configuracion de cuatro GPU, microbatch 2 y acumulacion de gradiente 8 (batch efectivo 64). La perdida se calcula solo sobre la respuesta del asistente, promediando primero por QA.

## Capacidades

- Transcripcion y localizacion simultanea de todos los hablantes presentes en una mezcla ambisonica FOA de cuatro canales.
- Transcripcion y localizacion de un hablante objetivo a partir de una voz de registro de 3 segundos.
- Transcripcion selectiva de la fuente situada en una direccion indicada (de ocho sectores posibles).
- Localizacion de un hablante a partir de una palabra clave de 4 a 8 palabras que solo pronuncia el objetivo.
- Manejo de condiciones NLOS (sin linea de vision) en aproximadamente el 30% de las preguntas objetivo de cada mezcla.
- Entrada de audio espacial multicanal (FOA, orden `W,Y,Z,X`) a 16 kHz.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni otros idiomas distintos del material de entrenamiento.

## Casos de uso

- Robots de servicio con microfono ambisonico: el modelo puede recibir la mezcla FOA del robot y devolver que se ha dicho y desde que sector, lo que permite orientar la cabeza o el cuerpo hacia el hablante.
- Transcripcion de reuniones con separacion de hablantes: usando la tarea de transcripcion y direccion de todos los hablantes, se obtiene una transcripcion atribuida a cada fuente sin necesidad de diarizacion separada.
- Asistentes de voz con foco en un usuario registrado: la tarea de voz registrada a transcripcion permite ignorar otras voces de la sala y transcribir solo al usuario enrolado previamente.
- Busqueda de hablantes por palabra clave: en entornos de vigilancia o analisis forense de audio, la tarea de palabra clave a direccion localiza al hablante que pronuncia un termino concreto.
- Investigacion en audicion espacial y evaluacion de modelos multimodales: el paquete permite reproducir el ajuste y comparar variantes de codificador espacial, proyeccion o LoRA sobre el mismo corpus de 350.000 QA.
- Prototipos de captura de audio en salas con reverberacion: las 8.711 RIR incluidas permiten simular condiciones realistas y medir robustez frente a NLOS y reverberacion antes de desplegar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un test independiente de 22.780 QA para evaluar WER, precision de conteo de personas y precision de direccion, pero no incluye los valores numericos obtenidos.

## Requisitos de hardware

- Entrenamiento validado en dos RTX A6000 con microbatch 2 por GPU; pico de VRAM de 17,72 GiB en el rank 0 durante el modo de prueba (smoke test), valor que crece con la longitud del audio y de las respuestas.
- Configuracion de referencia para entrenamiento completo: cuatro GPU con microbatch 2 y acumulacion de gradiente 8; el paquete no indica un minimo absoluto de VRAM para el entrenamiento completo.
- El modelo base es de 7B parametros en BF16, por lo que la inferencia requiere en torno a 16 GB solo para pesos, mas el codificador FOA, la proyeccion y el coste de audio; no se proporcionan cifras medidas de inferencia.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI para este paquete; el codigo esta orientado a PyTorch 2.11.0 con CUDA 13.0 y Transformers 4.52.0.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada espacial | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| Aural-Omni WAGA QA 350k (este paquete) | 7B base + LoRA | no disponible | FOA 4 canales, 16 kHz | no disponible | Solo codificador FOA y codigo; no el modelo ajustado |
| Qwen2.5-Omni-7B (base) | 7B | no disponible en esta ficha | No (audio mono) | no disponible en esta ficha | Si, en Hugging Face |
| Alternativas de audicion espacial | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de audicion espacial en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no publica los pesos del modelo ajustado: solo incluye codigo, datos y el codificador espacial entrenado, por lo que no es posible usar el modelo directamente sin ejecutar el entrenamiento.
- La licencia no esta indicada, lo que impide determinar si el uso comercial esta permitido; ademas, el modelo base Qwen2.5-Omni-7B tiene su propia licencia que debe verificarse por separado.
- El entrenamiento usa LibriSpeech, un corpus en ingles, por lo que el comportamiento en castellano u otros idiomas no esta documentado.
- Las direcciones se limitan a ocho sectores en el sistema de referencia del robot y el orden de canales FOA debe ser `W,Y,Z,X`; un orden distinto invalida las respuestas.
- El 30% de las preguntas objetivo son NLOS, pero no se documenta el rendimiento en condiciones acusticas fuera del corpus sintetico (ruido real, ecos no modelados, mas de cuatro fuentes).
- No se han publicado resultados de benchmarks ni de WER, por lo que no hay evidencia cuantitativa de calidad del ajuste final.
- El paquete depende de versiones concretas (Python 3.12, PyTorch 2.11.0, CUDA 13.0, Transformers 4.52.0) y de rutas externas a LibriSpeech y a los pesos de Qwen2.5-Omni-7B.
- Riesgo de alucinacion y sesgos del modelo base no evaluado en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZhiqiAi/helloworld
- Guia de instalacion de wheels de PyTorch citada en la model card: https://pytorch.org/get-started/previous-versions/
