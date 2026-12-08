# wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Infernix es un artefacto de inferencia empaquetado por wallawalla47 a partir del modelo Qwen4-35B-A3B de Qwen, en la cuantizacion NVFP4 publicada por RadixArk. Se trata de un modelo de lenguaje multimodal de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, que procesa tanto texto como imagenes (pipeline image-text-to-text). El artefacto esta disenado especificamente para ejecutarse en una unica GPU RTX 5090 de 32 GB con todos los expertos enrutados residentes en VRAM, gracias al motor C++/CUDA denominado Infernix.

El paquete incluye en un solo fichero el modelo de texto, el drafter MTP (multi-token prediction), el drafter DFlash2 de RadixArk, la torre de vision, una cabeza de propuesta para decodificacion especulativa y copias de 2 bits de las cabezas. La tabla n-gram de embeddings por capa (PLE) se distribuye como volumen separado de 34,5 GB en BF16 empaquetado a 12 bits. La conversion se declara bit-exacta: todos los pesos del modelo principal y de la torre de vision son los de RadixArk sin modificar, y solo los drafters se recuantizan.

La relevancia actual del artefacto radica en que demuestra la viabilidad de servir un MoE multimodal de 35B en hardware de consumo Blackwell mediante cuantizacion NVFP4 combinada con decodificacion especulativa, alcanzando velocidades de decodificacion de entre 405 y 918 tokens por segundo segun el drafter empleado. Es un trabajo de aficionado, segun reconoce el propio autor, y requiere compilar el motor desde el codigo fuente de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-35B-A3B), con MTP y DFlash2 para decodificacion especulativa |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (proyecciones densas en 8 bits `q8_g32_fp16`, expertos enrutados en 4 bits `q4_g64_fp16`, cabezas en 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (artefacto propietario del motor Infernix); tabla n-gram en `.ngram` |
| Tamano del artefacto | 25.975.725.312 bytes (aprox. 24,2 GiB) |
| Tabla n-gram PLE | 34.493.411.328 bytes (BF16 empaquetada a 12 bits) |
| Motor requerido | Infernix (C++/CUDA), build desde GitHub `main` en commit `d592f0fab` o posterior |
| Hardware objetivo | 1x RTX 5090 (32 GB, Blackwell) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, complementada con una torre de vision para entrada image-text-to-text. Una innovacion destacable es el uso de embeddings por capa (PLE) que leen de una tabla n-gram de 160.003.584 filas, lo que constituye un mecanismo poco habitual de memoria asociativa a nivel de capa. El modelo incorpora ademas modulos de decodificacion especulativa: MTP (multi-token prediction) publicado por Qwen y un drafter DFlash2 de RadixArk, junto con una cabeza de propuesta para `--lm-head-draft`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del artefacto se centra en el proceso de conversion y empaquetado, no en el entrenamiento del modelo original. La conversion a NVFP4 realizada por RadixArk cuantiza las proyecciones densas a 8 bits con grupo de 32 y escala FP16, los expertos enrutados a 4 bits con grupo de 64 y escala FP16, y almacena copias de 2 bits de las cabezas. El autor afirma que la conversion es bit-exacta respecto a los pesos de RadixArk, con la unica excepcion de los drafters recuantizados, que no alteran la salida de una peticion individual.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal image-text-to-text mediante torre de vision integrada.
- Razonamiento y resolucion de problemas (la model card menciona pruebas con problemas verbales, codigo Python y ecuaciones cuadraticas).
- Generacion de codigo (validado en las pruebas de decodificacion con prompts de codigo Python).
- Decodificacion especulativa con dos drafters alternativos: MTP (`--spec mtp`) y DFlash2 con cabeza de propuesta (`--spec auto`).
- Soporte de cabezas MTP para prediccion multi-token, con aceptacion de 3,19 a 4,73 tokens por ronda.
- Modulo opcional de refusal-cut (sidecar `ablation/refusal-cut-v1-qwen4-35b-a3b`), que permite ajustar el comportamiento de rechazo.
- Adaptador de bucle (loop adapter) de Jason Titus bajo licencia MIT, que permite configurar el modelo como "Looped Qwen4-35B-A3B".
- Soporte de KV cache en INT8 y BF16.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en una unica RTX 5090: el artefacto permite ejecutar un modelo de gran tamano con todos los expertos en VRAM en hardware de consumo, util para investigadores que necesitan probar modelos grandes sin acceso a clusters.
- Prototipado de asistentes multimodales: la torre de vision integrada permite construir demos de pregunta-respuesta sobre imagenes en local, con latencia de decodificacion de 405 a 918 tok/s segun el drafter.
- Generacion de codigo en entornos de desarrollo locales: las pruebas del autor incluyen prompts de codigo Python, y la velocidad de decodificacion especulativa (hasta 918 tok/s con DFlash2) hace viable la autocompletacion interactiva.
- Investigacion en decodificacion especulativa: el artefacto incluye dos drafters (MTP y DFlash2) y una cabeza de propuesta, lo que permite comparar estrategias de aceptacion de tokens y medir su impacto en throughput sobre el mismo modelo base.
- Experimentacion con embeddings n-gram por capa (PLE): la tabla n-gram de 160 millones de filas se distribuye como volumen separado, lo que facilita estudiar el efecto de esta memoria asociativa en la calidad (perplejidad 4,7193 con BF16 P12 y 4,7195 con FP8).
- Ajuste de comportamiento de rechazo: el sidecar refusal-cut permite a investigadores estudiar y modificar las politicas de rechazo del modelo sin reentrenar.
- Despliegue de bajo consumo energetico en workstations: al caber en una sola GPU consumer, el artefacto es adecuado para estaciones de trabajo individuales con NVMe para el volumen n-gram.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son mediciones de velocidad de decodificacion realizadas por el autor el 2026-12-08 (release windows-2026.12.07, una peticion, greedy, 512 tokens, KV en INT8, RTX 5090, tres prompts cortos ejecutados dos veces cada uno):

| Configuracion | Tokens aceptados por ronda | Velocidad de decodificacion |
|---|---|---|
| `--spec mtp --draft-tokens auto` | 3,19 - 4,73 | 405 - 481 tok/s |
| `--spec auto` (DFlash2 + cabeza de propuesta) | no disponible | 764 - 918 tok/s |
| Sin especificacion (plano, referencia Dense8) | no aplica | 213 tok/s (este artefacto) / 272 tok/s (Dense8) |

Datos de calidad: perplejidad de 4,7193 con tabla BF16 P12 y 4,7195 con tabla FP8 (BF16 KV, medicion del 2026-12-04). El artefacto alternativo Dense8 reporta perplejidad 4,7177 y decodificacion plana un 28 % mas rapida.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el artefacto ocupa aproximadamente 24,2 GiB, y debe residir integramente en VRAM junto con la KV cache; el objetivo declarado es una RTX 5090 de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB, Blackwell) es el hardware de referencia y el unico validado segun la model card. Otras GPU Blackwell con suficiente VRAM podrian funcionar, pero no se documentan.
- GPU consumer: si, cabe en una RTX 5090. No se indica compatibilidad con GPU de generaciones anteriores (Ada, Ampere) ni con menos de 32 GB.
- Almacenamiento: se requiere un volumen NVMe para la tabla n-gram (34,5 GB en BF16 P12 o 20,5 GB en FP8), leida en bloques aleatorios de 4 KiB.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), compilado desde GitHub `main` en commit `d592f0fab` o posterior. No hay release de Windows que lo ejecute; el adaptador de bucle requiere `7faa18ab7` o posterior.
- Latencia y throughput: 405-481 tok/s con MTP y 764-918 tok/s con DFlash2 en las condiciones de prueba descritas; 213 tok/s en decodificacion plana.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad (RTX 5090) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Infernix (este) | 35B totales / 3B activos | no disponible | 213 tok/s plano; 405-918 tok/s especulativo | Apache 2.0 | `.infernix` |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | 272 tok/s plano; 977-979 tok/s especulativo | Apache 2.0 | `.infernix` |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 (presumible) | safetensors NVFP4 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | BF16 |

El artefacto Dense8 del mismo autor es la alternativa directa: almacena las proyecciones densas en 8 bits (2,0 GB menos) y ofrece un 28 % mas de velocidad plana con calidad practicamente identica. El checkpoint original de RadixArk y el modelo BF16 de Qwen son las fuentes, pero no estan empaquetados para Infernix. No se dispone de datos de benchmarks estandar para comparar calidad frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Trabajo de aficionado: el autor declara explicitamente que el artefacto, la receta de conversion, el motor y la mayor parte de la model card fueron generados con IA y que es probable que no este completo ni sea totalmente preciso.
- Requiere compilar el motor desde el codigo fuente de GitHub; no hay release de Windows disponible y las builds antiguas rechazan el artefacto al arrancar.
- Dependencia de un motor propietario (Infernix) con formato de pesos propio: no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La tabla n-gram debe residir en un volumen NVMe separado y se lee en bloques aleatorios de 4 KiB; un almacenamiento lento degradara el rendimiento.
- La cuantizacion NVFP4 y las copias de 2 bits de las cabezas pueden introducir perdidas de calidad no cuantificadas en benchmarks estandar; solo se reporta perplejidad.
- Los drafters se recuantizan y no son bit-exactos, aunque el autor afirma que no alteran la salida de una peticion individual.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no evaluado en la informacion disponible.
- El sidecar refusal-cut modifica el comportamiento de rechazo; su uso en produccion requiere evaluacion propia de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el artefacto depende de un motor sin release estable.
- El artefacto se actualizo el 2026-12-07 con nuevas cabezas MTP; descargas anteriores deben repetirse para obtener el drafter actualizado (`artifact_id` `a02b496189da4e44b921954583789f6b`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Artefacto alternativo Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
