# sfazzio/word-worms

## Resumen

`sfazzio/word-worms` es un repositorio de artefactos ONNX que contiene dos modelos de lenguaje pequeños utilizados por Word Worms, un "tanque de vida artificial" que corre en el navegador y cuyos organismos son cadenas de palabras. No se trata de un modelo entrenado desde cero, sino de exportaciones cuantizadas de `EleutherAI/pythia-31m` (modelo por defecto) y `HuggingFaceTB/SmolLM2-135M` (variante `?model=large`), realizadas específicamente para consumir la inferencia desde `onnxruntime-web`.

Su relevancia es acotada pero interesante para desarrolladores que estudian despliegue de LLM en cliente: ambos modelos han sido recortados a la operación mínima que necesita la aplicación (devolver probabilidades de siguiente palabra sobre el vocabulario solicitado), con los pesos grandes redondeados a media precisión y troceados en bloques de 4 MB que deben reensamblarse en orden numérico para formar el `.onnx` final. El resultado permite ejecutar generación de texto o simulación basada en probabilidades en el navegador sin backend, a cambio de renunciar a usos generales.

Los modelos no se han entrenado más allá de sus versiones originales y mantienen la licencia Apache 2.0 de sus respectivas fuentes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Pythia-31M y SmolLM2-135M) |
| Parametros totales | 31 M (Pythia-31M) / 135 M (SmolLM2-135M) |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no disponible en la información del repositorio |
| Tipos de cuantizacion | Pesos grandes redondeados a media precisión (FP16) antes de exportar a ONNX; no se documenta cuantización de menor precisión (INT8/INT4) |
| Idiomas soportados | no disponible en la model card (heredan los del modelo base; no se especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX troceado en ficheros `*.onnx.*` de 4 MB, reensamblable en orden numérico; librería `onnx` / consumo vía `onnxruntime-web` |
| Tamano del repositorio | 0,3 GB |
| Modelos incluidos | `eleutherai--pythia-31m.onnx.*` (61 MB) y `huggingfacetb--smollm2-135m-compact.onnx.*` (269 MB) |
| Relación con el modelo base | `base_model_relation: quantized` |

## Arquitectura y entrenamiento

Ambos artefactos derivan de transformers decoder-only estándar: `EleutherAI/pythia-31m` (serie Pythia de EleutherAI, orientada a investigación sobre alineamiento y escalado) y `HuggingFaceTB/SmolLM2-135M` (modelo compacto de Hugging Face para despliegue en dispositivo). La model card indica explícitamente que "ninguno fue entrenado adicionalmente" en este repositorio: no hay fine-tuning, RLHF ni DPO sobre el material publicado aquí.

La innovación del repositorio es de empaquetado, no de arquitectura. Cada modelo se convirtió a ONNX con los pesos grandes redondeados a media precisión, se limitó la salida a las probabilidades que la aplicación solicita (probabilidades de siguiente palabra restringidas al conjunto que pide el tanque) y se troceó en bloques de 4 MB. El script `web_model.py` del repositorio de GitHub es el que produce los ficheros y documenta las entradas y salidas exactas del grafo, lo que conviene revisar antes de intentar reutilizarlos fuera de la aplicación original.

## Capacidades

- Generación de texto básica en modo `onnxruntime-web` (inferencia en navegador), limitada a la cabecera de salida que expone el grafo exportado.
- Cálculo de probabilidades de siguiente palabra sobre un conjunto de candidatos, que es la operación que consume el tanque de vida artificial.
- Uso como pieza de simulación: los "gusanos" son cadenas de palabras y el modelo puntúa qué palabra puede venir a continuación.
- Dos niveles de calidad/tamaño: ruta por defecto con Pythia-31M (61 MB) y ruta `?model=large` con SmolLM2-135M (269 MB).
- No hay soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada (dependerán de los modelos base).
- Ejecución sin servidor: pensado para descarga en cliente y ejecución en el navegador del usuario.

## Casos de uso

- Simulación de vida artificial en el navegador: integrar los `.onnx` en una página con `onnxruntime-web` y usar las probabilidades de siguiente palabra como regla de transición para poblaciones de cadenas de palabras. Es el caso para el que se publicaron.
- Demos educativas de IA generativa en cliente: mostrar cómo un transformer de 31 M o 135 M puede puntuar continuaciones de texto sin enviar datos a un servidor, útil en talleres y cursos.
- Prototipos de juegos o juguetes basados en texto: usar las probabilidades como motor estocástico de evolución de criaturas o agentes textuales con coste de inferencia cero en backend.
- Pruebas de despliegue ONNX en navegador: validar pipelines de fragmentación en trozos de 4 MB, reensamblado y carga diferida en aplicaciones web que necesitan modelos pequeños.
- Benchmarking de latencia en cliente: comparar Pythia-31M frente a SmolLM2-135M en distintos dispositivos para decidir el tamaño adecuado en una aplicación web concreta.
- Base para experimentos de "artificial life" o autómatas celulares textuales en investigación divulgativa: sustituir reglas manuales por distribuciones de probabilidad del modelo para estudiar dinámicas emergentes.

No se recomienda su uso en tareas de generación de texto generalista, atención al cliente, código en producción ni agentes: el grafo está recortado a las salidas que pide la aplicación original y no se documentan interfaces estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas; tampoco se documentan latencias o throughput medidos. Cualquier referencia al rendimiento debería obtenerse midiendo los modelos base (`EleutherAI/pythia-31m` y `HuggingFaceTB/SmolLM2-135M`) o ejecutando los ONNX en el dispositivo objetivo.

## Requisitos de hardware

- VRAM estimada: al ser modelos de 31 M y 135 M parámetros en FP16, el peso ronda 61 MB y 269 MB respectivamente; el consumo real en ejecución (buffers de atención, KV cache y runtime ONNX) no se documenta.
- GPU recomendadas: no aplica como requisito; están pensados para ejecutarse en CPU del navegador mediante `onnxruntime-web` (WASM) o con aceleración WebGPU/WebGL si el runtime lo habilita. No hay guía de GPU dedicada.
- ¿Cabe en GPU de consumo? Sí, sobradamente, incluso en GPUs integradas, si se decidiera ejecutar en escritorio con `onnxruntime`.
- Opciones de despliegue: `onnxruntime-web` en navegador (caso principal), `onnxruntime` en servidor/escritorio. No hay conversiones publicadas a GGUF, ni configuración de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: repo de 0,3 GB; los ficheros ONNX se descargan fragmentados en bloques de 4 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfazzio/word-worms (Pythia-31M export) | 31 M | no disponible | ONNX troceado 4 MB | Apache 2.0 | Hugging Face, repo de 0,3 GB |
| sfazzio/word-worms (SmolLM2-135M export) | 135 M | no disponible | ONNX troceado 4 MB | Apache 2.0 | Hugging Face, repo de 0,3 GB |
| EleutherAI/pythia-31m | 31 M | 2 048 tokens (según documentación del modelo base; no consta aquí) | safetensors / transformers | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M | 135 M | 2 048 tokens (según documentación del modelo base; no consta aquí) | safetensors / transformers | Apache 2.0 | Hugging Face |

En términos de utilidad práctica, los ONNX de este repositorio solo son comparables a los modelos base si se adapta el código de Word Worms, ya que el grafo está recortado a la operación de la aplicación. Para uso generalista en navegador, convendría exportar directamente Pythia-31M o SmolLM2-135M a ONNX con una cabecera estándar de logits.

## Limitaciones y advertencias

- No son exportaciones de propósito general: la model card señala que solo devuelven las probabilidades que pide el tanque y que están troceados en piezas de 4 MB, lo que impide usarlos como modelo de chat o generación libre sin modificar el grafo.
- Los modelos no se entrenaron más allá de sus versiones originales; no hubo fine-tuning, RLHF ni ajuste alguno, por lo que heredan sesgos y riesgos de alucinación de Pythia-31M y SmolLM2-135M.
- Al ser modelos de 31 M y 135 M parámetros, la calidad del texto es muy limitada; son adecuados para simulación probabilística, no para respuestas factuales.
- Longitud de contexto: no documentada en el repositorio. Si se reutilizan fuera de Word Worms, hay que verificar la ventana de los modelos base.
- Idiomas: no disponibles en la ficha; dependerá de los modelos base, sin garantía multilingüe.
- Licencia Apache 2.0 en los modelos; el código de la aplicación en GitHub tiene su propia licencia que conviene revisar.
- Casos de uso: si se van a usar los ficheros fuera de Word Worms, hay que leer `web_model.py` y `MODELS.txt` para conocer los cambios exactos y el contrato de entrada/salida.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; considerar como material de referencia más que como artefacto listo para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sfazzio/word-worms
- Modelo base: https://huggingface.co/EleutherAI/pythia-31m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Aplicación Word Worms: https://stevenfazzio.com/word-worms/
- Código fuente: https://github.com/stevenfazzio/word-worms
- Script de exportación: https://github.com/stevenfazzio/word-worms/blob/main/web_model.py
