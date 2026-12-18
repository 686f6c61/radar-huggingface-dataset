# yasind24/kural-gpt

## Resumen

Kural GPT es un modelo de lenguaje generativo de 13,9 millones de parametros, desarrollado por el usuario yasind24, entrenado desde cero para componer pareados (kurals) al estilo de la obra clasica tamil Thirukkural. Se trata de un proyecto de aprendizaje que emplea una arquitectura GPT-2 estandar (6 capas, 6 cabezas, 384 dimensiones, contexto de 256 tokens) con un tokenizador BPE propio de 8.192 tokens entrenado sobre texto tamil, lo que reduce la tokenizacion de los kurals a 2,99 tokens por palabra frente a los 23,96 del tokenizador de GPT-2.

El modelo se preentreno sobre 34,6 millones de tokens de la Wikipedia en tamil y posteriormente se ajusto con los 1.330 kurals de Thiruvalluvar, presentados bajo el tema de su capitulo. Su relevancia radica en que aborda la generacion de poesia tamil con metrica venba de forma verificable: incluye un verificador de metrica basado en reglas que evalua los pareados por su forma (4 + 3 seer, pies venba legales, enlaces vendalai y elision de kutriyalukaram) en lugar de por su apariencia.

El autor lo presenta explicitamente como un proyecto de aprendizaje con metricas honestas: el modelo produce pareados metricamente validos en aproximadamente 1 de cada 12 intentos sin decodificacion restringida, pero el significado sigue siendo debil. Con decodificacion restringida alcanza el 99 % de metrica estricta y el 93 % en la puntuacion compose de KuralBench, aunque el autor advierte que esto garantiza forma, no significado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 style decoder: 6 capas, 6 cabezas, 384 dimensiones, embeddings atados |
| Parametros totales | 13.891.584 (13,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (exportacion ONNX para Transformers.js) |
| Idiomas soportados | tamil (ta) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Kural GPT sigue una arquitectura transformer decoder de estilo GPT-2 con 6 capas, 6 cabezas de atencion, 384 dimensiones de modelo y embeddings atados, con una ventana de contexto de 256 tokens. El codigo original es de estilo nanoGPT en PyTorch, convertido posteriormente a `GPT2LMHeadModel` con verificacion de que los logits son identicos. El tokenizador es un BPE de 8.192 tokens entrenado sobre texto tamil, que consigue 2,99 tokens por palabra en los kurals frente a los 23,96 del tokenizador de GPT-2.

El preentrenamiento se realizo sobre la Wikipedia en tamil (`wikimedia/wikipedia` 20231101.ta), con 34,6 millones de tokens y una perdida de validacion de 3,905. El ajuste fino utilizo los 1.330 kurals de Thiruvalluvar con una division train/validation a nivel de capitulo, mostrando cada kural bajo el tema de su capitulo. La seleccion del checkpoint se hizo mediante una puntuacion de metrica que penaliza la copia. El modelo base (solo Wikipedia) esta disponible en el directorio `base/` del repositorio.

## Capacidades

- Generacion de texto en tamil, especificamente pareados (kurals) con estructura de dos lineas y forma 4 + 3 seer.
- Generacion de poesia con metrica venba verificable mediante un verificador basado en reglas que comprueba forma 4 + 3, pies venba legales (ner/nirai asai), enlaces vendalai y elision de kutriyalukaram.
- Decodificacion restringida opcional (`KuralDecoder` en el repositorio de GitHub): el modelo elige cada palabra y el decodificador rechaza las que rompen el diseno, los pies o los enlaces vendalai, alcanzando el 99 % de metrica estricta sin reentrenamiento.
- Condicionamiento por tema: acepta un prompt con el formato de capitulo (`<|endoftext|>அதிகாரம்: கல்வி`, es decir, "Capitulo: Aprendizaje") para generar pareados acordes al tema.
- Exportacion ONNX para ejecucion en navegador mediante Transformers.js.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Experimentacion educativa en generacion de poesia: el modelo permite estudiar como un transformer pequeno entrenado desde cero aprende estructura metrica en un idioma de bajos recursos, usando el verificador de metrica como senal objetiva de evaluacion.
- Generacion de pareados con forma garantizada: mediante el `KuralDecoder` de decodificacion restringida, se pueden producir pareados que cumplen la metrica venba con un 99 % de tasa de exito, util para generar candidatos poeticos que luego un humano revisa y pule.
- Investigacion sobre memorizacion frente a composicion: el modelo sirve como caso base para estudiar cuanto memoriza un modelo pequeno frente a cuanto compone, dado que el autor documenta tasas de copia exacta del 3 % y de reutilizacion de 4 o mas palabras consecutivas del 15 %.
- Evaluacion de modelos de verso tamil: el modelo base (solo Wikipedia) obtiene 3,06 bits/caracter en el conjunto venba5k, lo que lo convierte en una referencia para comparar modelos con tokenizadores distintos en modelado de verso no visto.
- Demostracion en navegador: la exportacion ONNX y la demo en Hugging Face Spaces permiten ejecutar el modelo en el cliente sin infraestructura de servidor, adecuado para prototipos y talleres.
- Linea base para ajuste fino de modelos mayores: el proyecto documenta que QLoRA sobre Agaram 2.5B memoriza en lugar de componer (74 % de pareados son kurals reales), por lo que Kural GPT sirve como referencia de comportamiento a menor escala.
- Generacion de prompts tematicos para escritura creativa: al condicionar por capitulo, se pueden obtener borradores de pareados sobre un tema concreto que sirvan de inspiracion a escritores o estudiantes de tamil clasico.

## Benchmarks y rendimiento

Verificador de metrica en KuralBench `venba_check` (2.632 elementos: kurals reales frente a falsos con palabras intercambiadas): **99,1 %** de precision. Acepta el 98,3 % de los kurals reales y ninguno de los falsos. Palabras aleatorias de kural dispuestas en forma 4 + 3 pasan solo el 0,1 % de las veces.

Generacion de kurals (un pareado por cada uno de los 133 temas de capitulo de KuralBench, muestreo con temperatura 0,8 y top-k 50):

| Metrica | Ajustado | Base (solo Wikipedia) |
|---|---|---|
| Dos lineas | 67 % | 7 % |
| Forma 4 + 3 | 27 % | 0 % |
| Metrica estricta | 8,3 % | 0 % |
| Puntuacion compose de KuralBench (tamil, forma, metrica y originalidad) | 3,8 % | 0 % |
| Copias exactas de un kural real | 3 % | 0 % |
| Reutiliza 4+ palabras consecutivas de un kural real | 15 % | 0 % |

Con decodificacion restringida (`KuralDecoder`), los mismos pesos alcanzan el 99 % de metrica estricta y el 93 % en la puntuacion compose de KuralBench sin reentrenamiento.

Modelado de verso no visto (perdida en 190 venbas de venba5k, en bits por caracter, menor es mejor):

| Modelo | Parametros | bits/caracter |
|---|---|---|
| Kural GPT base | 13,9M | 3,06 |
| Kural GPT ajustado | 13,9M | 3,59 |
| Kural-LLM (GPT tamil general) | 91,6M | 3,97 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (13,9M parametros, aproximadamente 56 MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; el modelo es lo bastante pequeno para ejecutarse en portatiles.
- Cabe en GPU consumer: si, en practicamente todas; tambien en CPU y en navegador mediante ONNX y Transformers.js.
- Opciones de despliegue: Transformers (PyTorch), Transformers.js (ONNX), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en verso tamil (bits/caracter, venba5k) |
|---|---|---|---|---|
| Kural GPT (base) | 13,9M | 256 tokens | MIT | 3,06 |
| Kural GPT (ajustado) | 13,9M | 256 tokens | MIT | 3,59 |
| Kural-LLM (GPT tamil general) | 91,6M | no disponible | no disponible | 3,97 |
| Agaram 2.5B (Murai Labs) | 2,5B | no disponible | Apache-2.0 | no disponible (74 % de copias exactas tras QLoRA) |

Kural GPT base supera en modelado de verso no visto a Kural-LLM pese a tener casi siete veces menos parametros, gracias a su tokenizador BPE especifico para tamil. Frente a Agaram 2.5B, el proyecto documenta que el modelo grande, tras QLoRA, memoriza los kurals en lugar de componerlos.

## Limitaciones y advertencias

- Es un proyecto de aprendizaje, no un poeta: el significado de los pareados suele ser vago o agramatical.
- Sin decodificacion restringida, la metrica es correcta aproximadamente 1 de cada 12 veces; la mayoria de los fallos provienen de la forma (un tercio de las salidas no tienen dos lineas), no de los pies.
- El ajuste fino sobre 1.330 kurals degrada la capacidad general de verso: la perdida en venba5k empeora de 3,06 a 3,59 bits/caracter.
- Riesgo de reproduccion: un 3 % de copias exactas de kurals reales y un 15 % de reutilizacion de 4 o mas palabras consecutivas; lineas de otros poemas clasicos pueden colarse en las comprobaciones de copia (el autor cita Moothurai de Avvaiyar como ejemplo no cubierto por referencias con licencia abierta).
- El verificador de metrica es basado en reglas y simplificado: un pareado que pasa es metricamente plausible, no certificado.
- Contexto muy limitado (256 tokens), lo que restringe prompts largos y conversaciones multi-turno.
- Solo soporta tamil; no hay capacidades multilingues documentadas.
- La licencia MIT de los pesos y el codigo es permisiva para uso comercial, pero el texto de preentrenamiento (Wikipedia tamil) es CC BY-SA 4.0 y el conjunto de evaluacion venba5k es GPL-3.0 (usado solo para evaluacion, no redistribuido).
- Con decodificacion restringida, la forma esta garantizada pero no el significado: leidos a mano, los pareados que pasan son en su mayoria cadenas metricas de frases con sabor a kural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasind24/kural-gpt
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/yasind24/kural-gpt-demo
- Repositorio de codigo, notebooks y verificador de metrica: https://github.com/Yasind24/kural-gpt
- Dataset KuralBench: https://huggingface.co/datasets/Kural-Bench/kural-bench
- Dataset venba5k: https://huggingface.co/datasets/RajuKandasamy/venba5k
- Texto de Thirukkural: https://github.com/tk120404/thirukkural
- Modelo Kural-LLM (comparativa): https://huggingface.co/mogesh2004/Kural-LLM
- Modelo Agaram 2.5B (comparativa): https://huggingface.co/murai-labs/agaram-2.5b
- Dataset Wikipedia tamil: https://huggingface.co/datasets/wikimedia/wikipedia
