# ydsook/soc_g21

## Resumen

`ydsook/soc_g21` es una variante podada y recuantizada de Gemma 3 270M IT QAT, publicada por el usuario ydsook como parte de un proyecto academico de inferencia embebida (Group 21). El modelo parte del checkpoint oficial `google/gemma-3-270m-it-qat` y aplica dos modificaciones concretas: reduce el vocabulario del tokenizador de 262.144 a 166.897 entradas (conservando tokens especiales y byte fallback) y recuantiza los embeddings de entrada y salida atados de Q8_0 a Q4_0. El resultado se distribuye como un unico fichero GGUF de aproximadamente 1,2 GB.

La relevancia del modelo es fundamentalmente practica y de nicho: demuestra como recortar el coste de un modelo pequeno para ejecutarlo en hardware muy limitado, en este caso una FPGA Ultra96 con un unico nucleo ARM Cortex-A53 a 300 MHz. No es un modelo de proposito general ni compite con los Gemma 3 estandar en calidad; es una pieza de ingenieria orientada a sistemas empotrados con restricciones severas de memoria y computo.

Al tratarse de un derivado de Gemma 3 270M, hereda la arquitectura transformer decoder-only de la familia Gemma 3 y su licencia Gemma Terms of Use. La informacion publicada por el autor es escasa en cuanto a evaluacion: solo se reporta una puntuacion de 25,6 sobre 50 items de benchmark publico, sin detallar que benchmark ni la metrica exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3 270M) |
| Parametros totales | 207.140.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (embeddings atados recuantizados desde Q8_0); distribucion en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 207,1 millones de parametros, derivado directamente de `google/gemma-3-270m-it-qat`, la version de Gemma 3 270M con quantisation-aware training y ajuste instruccional. No se ha realizado entrenamiento adicional: las unicas transformaciones documentadas son la poda del vocabulario del tokenizador (de 262.144 a 166.897 entradas, manteniendo tokens especiales y byte fallback) y la recuantizacion de los embeddings de entrada y salida atados de Q8_0 a Q4_0. El fichero fuente es el GGUF de `ggml-org/gemma-3-270m-it-qat-GGUF` en una revision fijada (commit `7dba9faa`).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO mas alla de las que ya incorpora el checkpoint base de Google. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; la innovacion del proyecto reside en la reduccion de huella para inferencia embebida en FPGA.

## Capacidades

- Generacion de texto conversacional, heredada del ajuste instruccional de Gemma 3 270M IT.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano del modelo.
- Soporte multilingue: no confirmado en esta variante; el vocabulario podado puede degradar idiomas distintos del ingles respecto al modelo original.
- Tool calling y function calling: no documentado en esta variante.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, vision o audio: no disponibles; Gemma 3 270M es un modelo solo de texto.
- Inferencia en hardware empotrado: disenado para ejecutarse en FPGA Ultra96 con un nucleo A53 a 300 MHz.

## Casos de uso

- Inferencia en dispositivos empotrados con memoria muy limitada: el GGUF de 1,2 GB y la recuantizacion Q4_0 permiten cargar el modelo en plataformas con pocos cientos de MB de RAM disponible, como la Ultra96 empleada por el autor.
- Demostracion academica de poda de vocabulario: sirve como referencia reproducible para estudiar el impacto de reducir el vocabulario de 262.144 a 166.897 entradas en la calidad de generacion.
- Prototipado de asistentes conversacionales offline: al ser un modelo instruccional pequeno, puede gestionar dialogos simples sin conexion en dispositivos de borde.
- Pruebas de pipelines GGUF: util para validar herramientas de cuantizacion y carga de GGUF en entornos de investigacion con restricciones de hardware.
- Experimentos de aceleracion en FPGA: el autor reporta una ejecucion completa de 50 items en 1.416,49 segundos, lo que lo convierte en un banco de pruebas para co-diseno hardware-software.
- Educacion en compresion de modelos: caso practico para explicar recuantizacion de embeddings atados y su efecto en el tamano final del artefacto.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| 50 items de benchmark publico (no especificado) | 25,6 puntos, 0 errores por item | Ultra96, 1 nucleo A53 a 300 MHz, reloj FPGA a 150 MHz, 1.416,49 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la puntuacion agregada del autor sobre 50 items sin identificar el benchmark ni la escala exacta.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 1,2 GB; con cuantizacion Q4_0 la carga en memoria es del orden de 1 GB o algo menos, dependiendo del runtime.
- GPU recomendadas: no disponible; el modelo esta pensado para CPU y FPGA, no para GPU de datacenter.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM, aunque el rendimiento no esta documentado en ese escenario.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, entre otros); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: en la Ultra96 el autor reporta 1.416,49 s para 50 items, es decir, aproximadamente 28 s por item en ese hardware; no hay datos para CPU o GPU convencionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ydsook/soc_g21 | 207,1 M | no disponible | Gemma Terms of Use | GGUF Q4_0 | Vocabulario podado a 166.897 entradas |
| google/gemma-3-270m-it-qat | ~270 M | no disponible | Gemma Terms of Use | safetensors/GGUF | Modelo base oficial con QAT |
| Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens | Apache 2.0 | safetensors/GGUF | Alternativa pequena con licencia permisiva |
| SmolLM2-360M-Instruct | ~360 M | 8.192 tokens | Apache 2.0 | safetensors/GGUF | Modelo pequeno orientado a dispositivos de borde |

La comparacion de rendimiento con estas alternativas no esta disponible, ya que el autor no publica resultados en benchmarks estandar.

## Limitaciones y advertencias

- La poda del vocabulario puede degradar la calidad en idiomas distintos del ingles y en textos con caracteres poco frecuentes, aunque se conserva byte fallback.
- La recuantizacion de embeddings de Q8_0 a Q4_0 introduce perdida de precision adicional respecto al checkpoint QAT original.
- Riesgo elevado de alucinacion por el tamano reducido del modelo (207 M de parametros).
- No hay informacion sobre sesgos; al derivar de Gemma 3, hereda los sesgos del modelo base de Google.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la seccion 3.2 sobre usos prohibidos; es obligatorio revisarla antes de cualquier despliegue comercial.
- El modelo no esta pensado para produccion general: su evaluacion se limita a 50 items en hardware empotrado.
- No se documentan la longitud de contexto ni los idiomas soportados en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ydsook/soc_g21
- Modelo base: https://huggingface.co/google/gemma-3-270m-it-qat
- GGUF fuente: https://huggingface.co/ggml-org/gemma-3-270m-it-qat-GGUF/tree/7dba9faa7cdb58c7dc44b238c7dbb00e391fbf65
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
