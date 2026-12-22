# oneiron-dev/Qwen3-8B-SoloSpec-LoRA

## Resumen

Qwen3-8B-SoloSpec-LoRA es un adaptador LoRA (PEFT) de 468 MiB desarrollado por oneiron-dev que se acopla a Qwen/Qwen3-8B para acelerar la decodificacion autoregresiva mediante decodificacion especulativa con el metodo SoloSpec de NVIDIA. La idea central es que un unico modelo base actua a la vez como drafter y como verificador: el adaptador se activa en las filas de borrador y se desactiva en las filas de verificacion dentro de la misma pasada, de modo que no hace falta cargar un segundo modelo en la GPU. El resultado declarado por el autor es una mejora de 1,56x en extremo a extremo (de 195,24 a 304,04 tok/s) sobre una RTX 4090 en modo greedy.

Es relevante porque propone una via de aceleracion de inferencia con huella de memoria muy contenida: el conjunto Qwen3-8B mas el adaptador alcanzo un pico de 16.304 MiB de VRAM en la prueba del autor. No obstante, el alcance es deliberadamente estrecho: solo se ha medido un usuario (batch 1), decodificacion greedy, respuestas de hasta 64 tokens nuevos, sin modo thinking y unicamente en RTX 4090. El repositorio incluye un runner CUDA temporal propio porque llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para este layout de Qwen3 en la fecha de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B para decodificacion especulativa SoloSpec; el modelo base es un transformer denso |
| Parametros totales | No disponible (el adaptador ocupa 468,0 MiB en disco; los parametros del modelo base no se detallan en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor advierte que no se han probado contextos largos) |
| Tipos de cuantizacion | El runner del autor usa CUDA W4A16; no se listan otras cuantizaciones del adaptador |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se apoya en SoloSpec, un metodo de decodificacion especulativa de NVIDIA Labs en el que un mismo modelo cumple dos roles en una sola pasada de 16 filas: las filas de borrador generan candidatos con el LoRA activado y las filas de verificacion comprueban los candidatos previos con el LoRA desactivado. Esto elimina la necesidad de mantener un modelo drafter separado en memoria, que es el coste habitual de la decodificacion especulativa clasica. El adaptador se ha entrenado especificamente para el checkpoint `Qwen/Qwen3-8B` en la revision `b968826d9c46dd6066d109eabc6255188de91218` y, segun el autor, no funciona con otros modelos.

No se han publicado en la informacion disponible detalles sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, la composicion de los datos ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones adicionales aparte del propio esquema SoloSpec. Una restriccion tecnica importante es que el adaptador nunca debe fusionarse (merge) en los pesos base, ya que las filas de verificacion deben ejecutarse con el adaptador desactivado para preservar la correccion de la decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Qwen3-8B.
- Aceleracion de la decodificacion mediante especulacion de tokens con un unico modelo (SoloSpec), con una media declarada de 1,8276 tokens aceptados por ronda.
- Preservacion de la salida: el autor reporta 0 diferencias en los 581 prompts de prueba frente a la ejecucion sin adaptador, aunque la comparacion es del runner consigo mismo.
- Razonamiento, codigo y matematicas: el panel de evaluacion incluye 541 prompts de IFEval, 20 de HumanEval y 20 de GSM8K, lo que indica que el adaptador se ha probado sobre esas tareas, aunque no se reportan metricas de calidad por tarea.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor indica explicitamente que no se ha probado el modo thinking.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: no se declaran vision, audio ni modo thinking; el modo thinking queda fuera del alcance de las pruebas.

## Casos de uso

- Inferencia interactiva de baja latencia en una unica RTX 4090: el adaptador reduce el tiempo de generacion de respuestas cortas (hasta 64 tokens) en un 55,7 % en extremo a extremo, lo que resulta adecuado para asistentes de chat locales con un solo usuario y respuestas breves.
- Prototipado de investigacion en decodificacion especulativa: permite reproducir el esquema SoloSpec de NVIDIA sobre Qwen3-8B sin necesidad de entrenar un drafter independiente, gracias al runner CUDA incluido en el repositorio.
- Servicio de generacion de codigo en local para un desarrollador individual: los 20 prompts de HumanEval del panel de evaluacion muestran que el adaptador se ha probado en tareas de codigo, y la aceleracion reduce el tiempo de espera en autocompletado o generacion de funciones cortas.
- Evaluacion de tecnicas de compresion de memoria en inferencia: el pico de 16.304 MiB de VRAM con modelo base y adaptador juntos sirve como referencia para estudiar el coste real de la especulacion de un solo modelo frente a arquitecturas drafter-verifier separadas.
- Generacion de respuestas a instrucciones breves (IFEval): los 541 prompts de IFEval del panel indican un uso orientado a tareas de seguimiento de instrucciones con salidas cortas, donde la ganancia de throughput se traduce directamente en menor latencia percibida.
- Banco de pruebas para comparar estrategias de aceleracion: el autor compara este adaptador con Qwen3-8B-DFlash2-GGUF (2,10x en una prueba anterior), por lo que el modelo sirve como referencia en estudios comparativos de decodificacion especulativa en GPUs de consumo.
- Integracion futura en servidores de inferencia: cuando llama.cpp, vLLM, SGLang o mlx-lm incorporen SoloSpec para este layout de Qwen3, el adaptador podria desplegarse en pipelines existentes sin cambiar el modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre un panel retenido de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificacion especulativa con un solo usuario, greedy, hasta 64 tokens nuevos, en una NVIDIA RTX 4090 con CUDA:

| Metrica | Valor |
|---|---|
| Throughput extremo a extremo (tok/s) | 304,04 |
| Aceleracion extremo a extremo frente a decodificacion simple | 1,5573x |
| Throughput de decodificacion (tok/s) | 334,92 |
| Aceleracion de decodificacion frente a decodificacion simple | 1,6251x |
| Media de tokens aceptados por ronda | 1,8276 |
| Throughput de referencia sin adaptador (tok/s) | 195,24 |
| Pico de VRAM (modelo base + adaptador) | 16.304 MiB |
| Diferencias de salida frente a la ejecucion sin adaptador | 0 de 581 |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K como metricas de precision) ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: 16.304 MiB de pico medidos con Qwen3-8B y el adaptador LoRA de 468,0 MiB en una RTX 4090; el runner del autor emplea cuantizacion CUDA W4A16.
- GPU recomendadas: NVIDIA RTX 4090 (SM 89) es la unica GPU probada por el autor; no se han realizado pruebas en A100, H100 ni otras tarjetas.
- GPU de consumo: si cabe en una RTX 4090 (24 GB), pero no hay datos sobre si cabe en GPUs de menor VRAM como RTX 4080 o RTX 3090.
- Opciones de despliegue: el repositorio incluye un runner CUDA temporal propio (`infer.py`) con compilacion NVRTC offline; llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para este Qwen3 en la fecha de publicacion. El autor recomienda Qwen3-8B-DFlash2-GGUF si se usa llama.cpp y hay espacio para un drafter separado.
- Requisitos de entorno: Linux, Python 3.12, CUDA 12.8 con NVRTC (`libnvrtc.so.12`).
- Latencia y throughput: 304,04 tok/s extremo a extremo y 334,92 tok/s en decodificacion en el escenario medido (batch 1, greedy, respuestas de hasta 64 tokens).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-SoloSpec-LoRA | Adaptador LoRA de 468,0 MiB sobre Qwen3-8B | No disponible | 1,56x extremo a extremo (304,04 tok/s) en RTX 4090 | Apache 2.0 | Hugging Face (oneiron-dev) |
| Qwen3-8B-DFlash2-GGUF | Drafter GGUF separado para Qwen3-8B | No disponible | 2,10x segun el autor, en una prueba anterior no cara a cara | No disponible en la informacion | Hugging Face (oneiron-dev) |
| Qwen/Qwen3-8B (sin adaptador) | Modelo base denso de 8B | No disponible | 195,24 tok/s de referencia en el mismo panel | Apache 2.0 | Hugging Face (Qwen) |

El autor indica que no encontro ningun otro adaptador SoloSpec publico para Qwen/Qwen3-8B en Hugging Face en la fecha de publicacion.

## Limitaciones y advertencias

- Alcance de las pruebas muy restringido: solo un usuario (batch 1), decodificacion greedy, respuestas de hasta 64 tokens nuevos, sin modo thinking y sin contextos largos.
- No se ha probado el muestreo (sampling) ni el despliegue multi-usuario; el autor recomienda no usar el adaptador en esos escenarios.
- Solo se ha medido en una RTX 4090; no hay datos de rendimiento en otras GPU.
- La afirmacion de "0 diferencias en 581 prompts" compara el runner del autor consigo mismo, no con otro programa, y no garantiza el comportamiento en prompts no probados.
- El adaptador esta atado a la revision concreta `b968826d9c46dd6066d109eabc6255188de91218` de Qwen/Qwen3-8B y no funciona con otros modelos.
- Nunca debe fusionarse en los pesos base, ya que las filas de verificacion requieren el adaptador desactivado.
- No hay soporte en llama.cpp, vLLM, SGLang ni mlx-lm en la fecha de publicacion; el runner CUDA incluido es temporal y especifico para RTX 4090.
- Idioma limitado al ingles; no se han documentado capacidades multilingues del adaptador.
- Riesgo de alucinacion y sesgos: no se reportan analisis especificos del adaptador; dependen del modelo base Qwen3-8B.
- Licencia Apache 2.0: permite uso comercial, pero el metodo SoloSpec es de NVIDIA y el runner incluido es un componente temporal del repositorio.
- El repositorio tiene un numero muy bajo de descargas (4) y ningun like en el momento de la consulta, lo que indica una validacion comunitaria practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-8B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Alternativa con drafter GGUF: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-GGUF
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-8B-SoloSpec-LoRA/resolve/main/oneiron-release.json
