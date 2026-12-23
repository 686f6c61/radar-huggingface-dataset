# paulccg/Loyal-6GB-TQ1_0-GGUF

## Resumen

Loyal-6GB-TQ1_0-GGUF es una conversion independiente a formato GGUF de Loyal 6GB, un modelo de lenguaje de 27B parametros desarrollado por Loyal AI y derivado de Qwen3.8-27B. La conversion, realizada por el usuario paulccg, aplica un plegado de signos sobre las columnas de pesos para que el modelo ternario (TQ1_0) pueda ejecutarse en versiones estandar de llama.cpp sin necesidad de parches personalizados.

El modelo mantiene el empaquetado ternario TQ1_0 original, la plantilla de chat y el modo de razonamiento por defecto. Con 26.895.998.464 parametros y un tamano de repositorio de 6,2 GB, esta pensado para inferencia en CPU con un consumo de memoria moderado (unos 6,30 GiB de pico en una prueba de 2K de contexto con cache F16), lo que lo hace relevante para entornos sin GPU o con recursos muy limitados.

La relevancia actual radica en que demuestra que un modelo de 27B puede ejecutarse en hardware de consumo o servidores modestos gracias a la cuantizacion ternaria, manteniendo una divergencia minima respecto al modelo original (KL media de 0,0005363 nats por posicion en las pruebas publicadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B), pesos ternarios TQ1_0 |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (planes de memoria publicados de 2K a 256K) |
| Tipos de cuantizacion | TQ1_0 (ternaria, empaquetado GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es LoyalAI/loyal-6gb, un modelo de 27B parametros basado en Qwen3.8-27B con pesos ternarios. La conversion a GGUF no implica entrenamiento ni cuantizacion adicional: se aplica un plegado de signos sobre las columnas de pesos que replica el parche de Loyal (que invierte signos en activaciones seleccionadas tras una transformada de Hadamard) para que llama.cpp estandar pueda usar su modo de signo identidad existente. El conversor intercambia directamente digitos ternarios en TQ1_0.

La verificacion publicada indica que los 24.326.963.200 valores transformados coinciden con el original multiplicado por el signo previsto, y que los 95.027.200 escalas de bloque y las 451 tensores no tocados son identicos byte a byte. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con llama.cpp.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante parametros de plantilla de chat.
- Soporte de tool calling segun las notas de muestreo del modelo original.
- Ejecucion en CPU sin GPU (build estandar de llama.cpp para Linux x86-64).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Inferencia en CPU para prototipado: el modelo puede ejecutarse en un servidor sin GPU con unos 6,30 GiB de memoria pico a 2K de contexto, adecuado para entornos de desarrollo y pruebas locales.
- Asistentes conversacionales en hardware modesto: con 27B parametros en formato ternario, permite desplegar un chatbot de calidad razonable en equipos de consumo o servidores de gama baja.
- Generacion de codigo asistida en entornos aislados: el soporte de tool calling y el modo de razonamiento permiten integrarlo en flujos de autocompletado o generacion de codigo donde no hay acceso a GPU.
- Procesamiento de documentos con contexto medio: los planes de memoria publicados hasta 256K sugieren viabilidad para tareas de resumen o extraccion sobre textos largos, aunque no hay resultados medidos en contextos largos.
- Educacion e investigacion: util para estudiar el comportamiento de modelos ternarios y comparar su rendimiento frente a cuantizaciones tradicionales (Q4, Q8) en el mismo hardware.
- Despliegue en contenedores con restricciones de memoria: el tamano de 6,2 GB y el bajo consumo permiten ejecutarlo en instancias cloud pequenas o entornos edge con CPU.
- Evaluacion de tecnicas de cuantizacion: la documentacion incluye scripts de conversion y verificacion que sirven como referencia para replicar el proceso en otros modelos ternarios.

## Benchmarks y rendimiento

Los unicos datos publicados son de comparacion entre el modelo original y la conversion, sobre ocho pasajes de WikiText-2 con cache F16:

| Pesos | llama.cpp | Top choices cambiados vs original | Correctas | Perplejidad |
|---|---|---:|---:|---:|
| Original | Loyal patch | 0 | 1.028 | 10,59639 |
| Convertido | Same patch | 27 | 1.030 | 10,59678 |
| Convertido | Stock b13638 | 27 | 1.030 | 10,59678 |

De 2.048 elecciones top, 2.021 coincidieron con el original. La divergencia KL media hacia delante fue de 0,0005363 nats por posicion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo CPU documentado; el archivo ocupa 5,74 GiB en disco y el proceso alcanzo 6,30 GiB de memoria pico a 2K con cache F16.
- GPU recomendadas: no disponibles; el autor indica que no hay resultados en GPU, movil, contexto largo ni MTP para este archivo.
- Cabe en GPU de consumo: no hay datos publicados al respecto.
- Opciones de despliegue: llama.cpp (build b13638 o posterior), con comando `llama-cli -hf paulccg/Loyal-6GB-TQ1_0-GGUF:TQ1_0` y parametros `--no-repack --fit off -ngl 0 -fa on -c 2048 -t 4 -tb 4 -b 512 -ub 128`.
- Latencia y throughput: no disponibles; solo se documenta que una prueba corta de un turno con thinking desactivado devolvio la respuesta esperada en CPU Linux x86-64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Loyal-6GB-TQ1_0-GGUF | 26,9B | no disponible | GGUF TQ1_0 | Apache 2.0 | Conversion para llama.cpp estandar |
| LoyalAI/loyal-6gb (original) | 26,9B | no disponible | no disponible | Apache 2.0 | Requiere parche Loyal en llama.cpp |
| mogra-ai/loyal-6gb-iphone | no disponible | no disponible | TQ2_0 | no disponible | Conversion para iPhone, enfoque similar |
| Qwen3.8-27B | 27B | no disponible | no disponible | Apache 2.0 | Modelo base del que deriva Loyal |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la tabla de perplejidad incluida en la seccion de benchmarks.

## Limitaciones y advertencias

- La verificacion de equivalencia se limita a pasajes cortos en ingles de WikiText-2; no hay evidencia de que conversaciones generadas, tool calls o ejecuciones en GPU coincidan con el original.
- El redondeo en tiempo de ejecucion puede afectar las predicciones aunque los pesos esten verificados.
- No hay resultados publicados en GPU, movil, contexto largo ni MTP.
- Los planes de memoria de 2K a 256K son estimaciones de asignacion, no mediciones reales.
- El modelo esta marcado con `inference: false` en la model card, aunque se documenta un comando de ejecucion en CPU.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; las pruebas publicadas solo cubren ingles.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE de atribucion y los cambios respecto al modelo base.
- Los scripts de conversion son MIT, con licencia distinta a la de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/paulccg/Loyal-6GB-TQ1_0-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Modelo base (revision usada): https://huggingface.co/LoyalAI/loyal-6gb/tree/5a1e0aadca6e25468146e0ef18e1f191102de693
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Conversion de Mogra AI: https://huggingface.co/mogra-ai/loyal-6gb-iphone
- Descarga directa GGUF: https://huggingface.co/paulccg/Loyal-6GB-TQ1_0-GGUF/resolve/v1.0/Loyal-6GB-TQ1_0.gguf?download=true
- Conversor en navegador: https://paul-cch.github.io/which-gguf/loyal-6gb/#convert
- Guia de memoria: https://paul-cch.github.io/which-gguf/loyal-6gb/#run
- Conversor offline: https://paul-cch.github.io/which-gguf/loyal-6gb/loyal-converter.zip
- Repositorio de herramientas: https://github.com/paul-cch/which-gguf/tree/main/tools/loyal
- Resultados medidos: https://github.com/paul-cch/which-gguf/tree/main/tools/loyal#measured-results
- Protocolo de comparacion: https://github.com/paul-cch/which-gguf/tree/f2c4f194f40ac966d1958daf3164d571e97fbb93/tools/loyal
- Demo Which GGUF: https://huggingface.co/spaces/paulccg/which-gguf
- llama.cpp release b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Notas de muestreo de Loyal: https://huggingface.co/LoyalAI/loyal-6gb#recommended-sampling-settings
