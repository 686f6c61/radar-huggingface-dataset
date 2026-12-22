# nivhypyr/Contour-C1-95B-A7B-GGUF

## Resumen

Contour C1-95B-A7B es una recuantizacion GGUF de precision mixta, no oficial, del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI (revision `9cd610c3`). Lo desarrolla Nived Rajendran (@nivhypyr) como proyecto de investigacion independiente, no afiliado ni respaldado por Mistral AI ni NVIDIA. El objetivo es reducir el peso en disco de un modelo de casi 100.000 millones de parametros almacenados (98.492.739.295) hasta 37,5 GB, manteniendo un comportamiento muy cercano al original, para que pueda ejecutarse completamente en memoria en un Mac con Apple Silicon de 64 GB sin streaming desde SSD ni swap.

La clave tecnica es una requantizacion guiada por sensibilidad e informada por activaciones: los expertos enrutados (routed experts) se comprimen de forma agresiva a unos 2,7 bits por peso, mientras que las componentes medidas como mas sensibles (atencion, atencion lineal, expertos compartidos, FFN densos, routers, embeddings y cabeza de salida) conservan la precision del origen. El resultado global es de 3,05 bits por peso. El modelo es de tipo reasoning: piensa antes de responder y expone el esfuerzo de razonamiento mediante la plantilla de chat.

Es relevante ahora porque demuestra que un MoE de esta escala puede caber en hardware de consumo de gama alta (Apple Silicon de 64 GB) con rendimiento util (66,3 tokens/s en un Apple M5 Max segun el autor), y porque incluye la capa de prediccion multi-token (MTP) en el mismo fichero, habilitando decodificacion especulativa sin descargas adicionales. Se trata de una Research Preview v0.1 con evaluacion preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atencion y atencion lineal, expertos enrutados y compartidos, FFN densos, capa MTP) |
| Parametros totales | 98.492.739.295 (98,49B almacenados) |
| Parametros activos | 6,76B |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en llama-server y ds4) |
| Tipos de cuantizacion | Q2_K (expertos enrutados), MXFP4 (down-projections de expertos en capas concretas), Q8_0 / F32 (resto); 3,05 bits/peso global, 2,74 bits/peso en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (dos variantes: llama.cpp y ds4) |
| Tamano de fichero | 37,5 GB (37.516.114.496 bytes en llama.cpp; 37.502.508.224 bytes en ds4) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 9cd610c3) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral AI, pretrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition, con 98,49B de parametros almacenados y 6,76B activos. La arquitectura combina atencion estandar y atencion lineal, expertos enrutados y compartidos, FFN densos, routers, embeddings y una cabeza de salida, ademas de una capa de prediccion multi-token (MTP) que permite decodificacion especulativa. Contour no reentrena el modelo: parte de los pesos del modelo base y aplica una requantizacion de precision mixta.

La innovacion de Contour C1 es la asignacion no uniforme de precision guiada por sensibilidad: se miden las activaciones del propio modelo y se comprimen con fuerza los pesos de los expertos enrutados (proyecciones up y down) de 28 capas MoE y de la capa MTP a Q2_K, mientras que las down-projections de expertos de las capas 10, 12, 13 y 14 (numeracion ds4: 12, 14, 15 y 16) se mantienen en MXFP4, el formato nativo de expertos del modelo, sin cambios respecto al origen. Todo lo que queda fuera de los expertos enrutados conserva la cuantizacion original (Q8_0 / F32). El codigo de construccion y el texto exacto de calibracion no estan publicados, por lo que los ficheros no son reproducibles bit a bit, aunque el layout de tensores es abierto.

Los dos ficheros publicados (llama.cpp y ds4) contienen los mismos pesos cuantizados con layouts de tensor distintos: los bloques de pesos cuantizados son identicos byte a byte y solo difieren nombres, numeracion de capas y algunos parametros float32 pequenos. Medido sobre 1.024 posiciones held-out, la divergencia KL de siguiente token entre ambos es de 0,0075 (wiki) y 0,0026 (codigo), con coincidencia de top-1 del 98,7% y 99,7%.

## Capacidades

- Generacion de texto y razonamiento: es un modelo de razonamiento que piensa antes de responder; el esfuerzo se controla con `reasoning_effort` en la plantilla (por defecto `"high"`).
- Razonamiento multi-paso y problemas complejos: el autor recomienda reservar 8k o mas tokens nuevos para problemas dificiles (sus pruebas usaron tipicamente entre 0,8k y 3,5k tokens).
- Generacion de codigo: hay evaluacion especifica sobre codigo (divergencia KL medida en dominio code).
- Decodificacion especulativa mediante la capa MTP incluida en el mismo fichero (`--spec-type draft-mtp --spec-draft-n-max 1`).
- Plantilla de chat oficial embebida en el GGUF, aplicada por defecto en llama-server.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon de 64 GB: el modelo cabe residente en memoria (37,5 GB) sin streaming desde SSD ni crecimiento de swap, lo que permite ejecutar un MoE de 98B en un portatil o sobremesa Mac de gama alta con 66,3 tokens/s en un M5 Max segun el autor.
- Razonamiento asistido en local con presupuesto de contexto de 32k: adecuado para tareas de analisis y resolucion de problemas donde se quiere privacidad de datos y no depender de una API, ajustando `reasoning_effort` segun la dificultad.
- Generacion y revision de codigo en estaciones de trabajo: el modelo tiene evaluacion en dominio de codigo y la decodificacion especulativa via MTP acelera la generacion de secuencias largas de codigo.
- Servidor de inferencia self-hosted con llama.cpp: `llama-server` expone una API HTTP (puerto 8080) con plantilla de chat embebida, util para desplegar el modelo detras de aplicaciones internas.
- Experimentacion en compresion de modelos: como referencia reproducible para investigadores que estudian cuantizacion guiada por sensibilidad en MoE, con paper tecnico y layout de tensores documentado.
- Evaluacion comparativa de motores (llama.cpp frente a ds4): los dos ficheros permiten comparar el rendimiento de ambos motores con pesos equivalentes (misma prediccion top-1 en mas del 98,7% de posiciones).
- Prototipado de decodificacion especulativa: la capa MTP integrada en el mismo fichero facilita probar draft-mtp sin gestionar un segundo modelo.

## Benchmarks y rendimiento

El autor indica que la evaluacion es preliminar: proviene de una sola maquina y de conjuntos pequenos o ejecuciones unicas de benchmarks completos. No se proporcionan resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Velocidad de generacion (Apple M5 Max) | 66,3 tokens/s |
| KL de siguiente token llama.cpp vs ds4 (wiki) | 0,0075 |
| KL de siguiente token llama.cpp vs ds4 (code) | 0,0026 |
| Coincidencia top-1 llama.cpp vs ds4 (wiki / code) | 98,7% / 99,7% |
| Tokens nuevos tipicos en respuestas (pruebas del autor) | 0,8k - 3,5k |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 37,5 GB de pesos; con contexto de 32k y overhead de ejecucion, se necesita un equipo con 64 GB de memoria unificada para mantenerlo residente sin swap.
- GPU recomendadas: Apple Silicon de 64 GB (probado en Apple M5 Max). Para GPU dedicadas no hay datos publicados en la informacion disponible.
- Cabe en consumer GPU: si, en configuraciones Apple Silicon de 64 GB; no hay datos para GPUs NVIDIA/AMD de consumo.
- Opciones de despliegue: llama.cpp (recomendado; requiere PR #35028 o posterior, probado en commit `3ea58b1`) mediante `llama-server`; ds4 (DwarfStar) mediante `ds4-server --metal` (probado en commit `0454c45`). vLLM, Ollama y TGI: no disponible.
- Latencia y throughput: 66,3 tokens/s en Apple M5 Max (una sola maquina, medicion del autor).
- Parametros de ejecucion de ejemplo: `-c 32768 -ngl 999 --port 8080`; muestreo recomendado por Mistral `--temp 1.0 --top-p 1.0 --min-p 0.005`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Contour C1-95B-A7B (GGUF) | 98,49B | 6,76B | 32.768 (config. ejemplo) | mistral-5-ecosystem-open-weight-license | GGUF en HF, 37,5 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 98,49B | 6,76B (segun Contour) | no disponible | no disponible en esta ficha | HF oficial de Mistral AI |
| Otras alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de otros modelos comparables. Contour es una version cuantizada del base: misma arquitectura y mismos parametros, con menor huella (37,5 GB) a cambio de una perdida de precision acotada por la medicion KL frente al motor alternativo.

## Limitaciones y advertencias

- Research Preview v0.1: resultados preliminares de una sola maquina y de conjuntos pequenos o ejecuciones unicas; no debe asumirse su validez general.
- Proyecto no oficial: no esta afiliado ni respaldado por Mistral AI ni NVIDIA; no es una release oficial del modelo base.
- No reproducible bit a bit: el codigo de construccion y el texto de calibracion no estan publicados.
- La cuantizacion agresiva de expertos a ~2,7 bits/peso puede degradar tareas sensibles a precision; no hay benchmarks estandar publicados que cuantifiquen esa perdida.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue.
- Licencia: mistral-5-ecosystem-open-weight-license (license: other); hay que revisar el LICENSE.md para restricciones de uso comercial.
- Requiere versiones muy recientes de los motores: llama.cpp con PR #35028 o posterior y ds4 en commit `0454c45` o posterior; versiones antiguas no soportan NemoChonk.
- Presupuesto de tokens: al ser modelo de razonamiento, puede consumir entre 0,8k y 3,5k tokens nuevos por respuesta en pruebas del autor; para problemas dificiles conviene permitir 8k o mas.
- Verificar integridad con SHA256SUMS antes de usar los ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nivhypyr/Contour-C1-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper tecnico: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.pdf
- Fuente LaTeX del paper: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.tex
- Motor ds4 (DwarfStar): https://github.com/devteapot/ds4
- Perfil del autor: https://huggingface.co/nivhypyr
