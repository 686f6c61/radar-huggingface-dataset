# nnopt-dev/LFM3-1.7B-DFlash2-QAIRT

## Resumen

LFM3-1.7B-DFlash2-QAIRT es un paquete de despliegue publicado por nnopt-dev que compila LFM3-1.7B de Liquid AI junto con su drafter especulativo DFlash2 a binarios de contexto QNN de Qualcomm (QAIRT 2.50.0.260828), para ejecutar inferencia en la NPU Hexagon HTP v81 del Snapdragon 8 Elite Gen 5 (SM8850). El repositorio no contiene pesos en formato estándar (safetensors o GGUF), sino grafos compilados para Android 16, con un runner propio en C++ que evita llama.cpp, LiteRT y ONNX Runtime.

El objetivo es acelerar la decodificación en el propio dispositivo mediante decodificación especulativa: el drafter DFlash2 propone 15 tokens por ciclo que LFM3-1.7B verifica en una sola pasada, manteniendo la salida idéntica token a token a la decodificación normal. En la variante `sm8850-npu-int8-int4` se alcanzan unos 150 tokens/s típicos (147 en comparación directa en el mismo teléfono, 112 sostenidos durante 10 minutos) y hasta ~240 tokens/s en textos que el drafter predice bien, frente a unos 22 tokens/s sin drafter.

Su relevancia es doble: demuestra que la decodificación especulativa se puede portar a NPU concretas sin degradar el resultado, y ofrece una referencia verificada (con informe `report.html`) para integrar modelos de 1,7 B en dispositivos Android, cuando la mayoría del ecosistema open source se distribuye en GGUF para GPU o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid AI LFM3-1.7B (modelo base) más drafter especulativo DFlash2; compilado a 24 capas en grafos QNN para NPU Hexagon HTP v81. Arquitectura interna del modelo base no disponible en la información proporcionada |
| Parametros totales | 1,7 mil millones (modelo principal; parámetros del drafter DFlash2 no disponibles) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Hasta 1.024 tokens (prompt y respuesta juntos) en este despliegue; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | `sm8850-npu-int8-int4`: solo pesos, int8 bloque-64 en capas generales, int4 bloque-64 en pesos FFN w1/w3, int4 bloque-64 en lm_head, int8 bloque-64 en el drafter, activaciones y caché KV en fp16. `sm8850-npu-fp16`: fp16 completo |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (identificador `other` en la model card, con enlace a LICENSE en el repositorio); port QAIRT obra de nnopt |
| Formato de pesos | Binarios de contexto QNN (grafos compilados); 9 binarios / 2,49 GB en int8-int4 y 8 binarios / 4,89 GB en fp16. Repo total: 6,9 GB |

## Arquitectura y entrenamiento

El repositorio parte de dos modelos de Liquid AI: LFM3-1.7B (generador principal) y LFM3-1.7B-DFlash2 (drafter). El trabajo de nnopt (jobs NN-8B1055 para el port fp16 y NN-3DAE35 para la optimización) es un port a Qualcomm QAIRT 2.50.0.260828 con backend QNN HTP que ejecuta en NPU la embebida, las 24 capas, la normalización final, el lm_head, top-k y argmax, el drafter y su selector de candidatos; la CPU solo tokeniza, ejecuta el bucle de decodificación, copia filas de caché entre buffers de grafos y escribe archivos. El fallback a CPU está desactivado.

La decodificación es voraz (greedy) y usa decodificación especulativa con el drafter DFlash2: 15 tokens propuestos por ciclo, verificados en una sola pasada del modelo principal (`--no-draft` desactiva el drafter). Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. Tampoco se detalla la arquitectura interna del transformer de LFM3 más allá de los 24 capas indicados. El port int8-int4 obtiene un 86,8 % de acuerdo en el siguiente token con la referencia del modelo (umbral exigido de al menos el 80,0 %) y un 98,8 % en fp16 (umbral del 98,0 %).

## Capacidades

- Generación de texto a partir de texto, modalidad única text-to-text.
- Decodificación especulativa integrada en la NPU con DFlash2 (15 tokens por ciclo), con salida idéntica token a token a la decodificación sin drafter.
- Ejecución completamente en NPU (Hexagon HTP v81) sin fallback a CPU, lo que reduce consumo y latencia en Android.
- Dos perfiles de precisión: int8/int4 (aproximadamente 150 tokens/s típicos con drafter, 22 sin drafter, 385 ms hasta el primer token, 0,89 s de carga, 513 MB de pico) y fp16 (81,1 tokens/s con drafter, unos 12 sin drafter, 692 ms hasta primer token, 2,76 s de carga, 731 MB de pico).
- Control de decodificación mediante el runner C++ propio de nnopt (`build.sh`, `deploy.sh`, flag `--no-draft`).
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking. El modelo base se describe en los tags como `text-generation`.

## Casos de uso

- Asistentes conversacionales embebidos en Android: el perfil int8-int4 permite generar aproximadamente 150 tokens/s en un Galaxy S26+ con 513 MB de memoria pico y 385 ms hasta primer token, suficiente para respuestas breves con latencia percibida baja, dentro del límite de 1.024 tokens de contexto conjunto.
- Autocompletado y resúmenes de campo cortos en aplicaciones móviles: con 0,89 s de carga y hasta ~240 tokens/s en texto predecible por el drafter, el modelo es adecuado para tareas como resumir un título, redactar una línea de búsqueda o normalizar entradas de formulario.
- Prototipos de IA en el dispositivo para evaluación de hardware: el repositorio incluye un runner y scripts reproducibles (`fetch.sh`, `build.sh`, `deploy.sh`), útil para comparar int8-int4 frente a fp16 en el mismo dispositivo con las métricas ya medidas (acuerdo del 86,8 % y del 98,8 %).
- Clasificación y etiquetado ligero de texto en local: respuestas cortas con decodificación voraz y verificación token a token, adecuadas para tareas donde la consistencia de salida importa y el input cabe en 1.024 tokens.
- Funciones de privacidad por diseño: al ejecutarse íntegramente en NPU con runtime QAIRT y sin servicios en la nube, el modelo puede procesar texto sensible de usuario (notas, mensajes) sin salir del dispositivo.
- Investigación sobre decodificación especulativa en NPU: los resultados publicados (147 frente a 84,1 tokens/s en comparación directa frente a fp16, 112 sostenidos durante 10 minutos) sirven como referencia base para estudiar el impacto del drafter en HTP v81.
- Integración en pipelines de CI/CD para dispositivos Android: el proceso de compilación y despliegue (`bash fetch.sh && INPUTS_DIR=$PWD/inputs bash build.sh && bash deploy.sh /data/local/tmp/lfm3`) permite automatizar la validación del modelo en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son los medidos por nnopt en un Samsung Galaxy S26+ (Android 16, Snapdragon 8 Elite Gen 5):

| Metrica | int8-int4 | fp16 |
|---|---|---|
| Decodificacion con drafter | ~150 tokens/s tipicos (147 en comparacion directa, 112 sostenidos 10 min), hasta ~240 en texto bien predicho | 81,1 tokens/s |
| Decodificacion sin drafter | ~22 tokens/s | ~12 tokens/s |
| Acuerdo con el siguiente token respecto al original | 86,8 % (umbral >= 80,0 %) | 98,8 % (umbral >= 98,0 %) |
| Solapamiento top-10 | 82,1 % | No disponible |
| Tiempo hasta el primer token | 385 ms | 692 ms |
| Tiempo de carga | 0,89 s | 2,76 s |
| Memoria pico | 513 MB | 731 MB |

En una pregunta libre ("What is C. elegans?"), el rendimiento baja a 47,9 tokens/s con drafter y 22,5 sin él. En todos los casos evaluados, la salida con drafter es idéntica a la decodificación sin drafter, incluidos 5 prompts adicionales de 128 tokens.

## Requisitos de hardware

- Hardware objetivo único: smartphone Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon HTP v81, bajo Android 16.
- Memoria pico: 513 MB en int8-int4 y 731 MB en fp16; almacenamiento: 2,49 GB (9 binarios) y 4,89 GB (8 binarios) respectivamente.
- No se indica compatibilidad con otras GPU, NPU ni con GPU de consumo como RTX 4090. El repositorio hermano para GPU es LFM3-1.7B-DFlash2-OpenCL (nnopt-dev).
- Opciones de despliegue: exclusivamente el runtime QAIRT 2.50.0.260828 con backend QNN HTP y el runner C++ propio de nnopt; no se soportan vLLM, llama.cpp, Ollama, TGI, LiteRT ni ONNX Runtime.
- Latencia y throughput: 385 ms hasta primer token y ~150 tokens/s típicos en int8-int4; 692 ms y 81,1 tokens/s en fp16 (medidos en el dispositivo de referencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Throughput | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-DFlash2-QAIRT int8-int4 (este) | 1,7 B | 1.024 tokens | int8/int4 + fp16 activaciones | ~150 tokens/s con drafter | lfm1.0 | HF (nnopt-dev), NPU SM8850 |
| LFM3-1.7B-DFlash2-QAIRT fp16 | 1,7 B | 1.024 tokens | fp16 | 81,1 tokens/s con drafter | lfm1.0 | HF (nnopt-dev), NPU SM8850 |
| LFM3-1.7B-DFlash2-OpenCL | No disponible | No disponible | No disponible | No disponible | No disponible | HF (nnopt-dev), GPU |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | No disponible en la información | No disponible | No disponible | No disponible en la información | HF (LiquidAI) |

No hay datos suficientes para comparar rendimiento con modelos de otros proveedores; la comparativa se limita a las variantes del mismo modelo publicadas por nnopt y a los modelos base de Liquid AI.

## Limitaciones y advertencias

- El despliegue está restringido al Snapdragon 8 Elite Gen 5 (SM8850) con Hexagon v81 y runtime QAIRT 2.50.0.260828; no funciona en otros SoC ni con backends de uso común (llama.cpp, LiteRT, ONNX Runtime, vLLM).
- Contexto máximo de 1.024 tokens suma de prompt y respuesta, muy inferior al de modelos generalistas; inadmisible para documentos o conversaciones largas.
- Decodificación voraz únicamente: sin sampling ni control de temperatura, lo que limita la variedad de las respuestas.
- El perfil int8-int4 reduce el acuerdo de siguiente token al 86,8 % (frente a 98,8 % en fp16); aunque la salida con drafter coincide con la decodificación sin drafter, la calidad absoluta respecto al modelo original es menor en el perfil cuantizado.
- El rendimiento del drafter depende del tipo de texto: 150 tokens/s típicos frente a 47,9 tokens/s en respuestas de forma libre como la pregunta de ejemplo, y hasta ~240 tokens/s en texto predecible. El throughput sostenido cae a 112 tokens/s en ejecución de 10 minutos.
- No hay información sobre sesgos, alucinaciones o cobertura de idiomas del modelo base en la información proporcionada.
- Licencia lfm1.0 (identificador `other`): deben revisarse las condiciones de uso comercial y redistribución en el archivo LICENSE antes de emplearlo en producción. El port QAIRT es obra de nnopt; los modelos originales pertenecen a Liquid AI.
- El fallback a CPU está desactivado: cualquier operación que no se ejecute en la NPU no tiene respaldo.
- El repositorio no incluye pesos en safetensors ni GGUF, lo que impide reutilizarlo fuera del runtime QNN.
- El número de descargas (76) y de likes (0) sugiere un proyecto muy reciente (creado el 23 de diciembre de 2026) y escasamente validado por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-QAIRT
- Variante para GPU (OpenCL): https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-OpenCL
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Drafter DFlash2: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Sitio del autor: https://nnopt.dev
- Carpeta int8-int4: https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-QAIRT/tree/main/sm8850-npu-int8-int4
- Carpeta fp16: https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-QAIRT/tree/main/sm8850-npu-fp16
