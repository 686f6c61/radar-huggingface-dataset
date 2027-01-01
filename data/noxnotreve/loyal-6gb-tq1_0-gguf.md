# NoxNotreve/Loyal-6GB-TQ1_0-GGUF

## Resumen

Loyal-6GB-TQ1_0-GGUF es una conversion independiente a formato GGUF del modelo Loyal 6GB, un modelo ternario (TQ1_0) de aproximadamente 26.895.998.464 parametros con pesos empaquetados en unos 6,2 GB. La conversion la publica el usuario NoxNotreve en el Hub de Hugging Face y esta pensada para ejecutar el modelo original de LoyalAI con una version estandar (stock) de llama.cpp, sin necesidad de aplicar el parche propietario que el modelo base requiere.

El modelo base, LoyalAI/loyal-6gb, es un derivado de Qwen3.8-27B de aproximadamente 27B parametros, con cuantizacion ternaria TQ1_0 que reduce el peso en disco a unos 6,16 GB y permite inferencia en CPU sobre equipos de consumo. La ficha tecnica describe un pico de memoria de proceso de 6,30 GiB en una prueba de un solo turno a contexto de 2K con cache F16, y estimaciones de 10,29 GiB para 128K de contexto usando cache Q8, lo que abre la puerta a ejecutar ventanas muy largas en maquinas de 16 GiB.

La relevancia actual estriba en que la conversion permite usar llama.cpp sin modificar el binario: el autor del GGUF aplica los signos del parche de Loyal directamente sobre las columnas de pesos, de modo que la implementacion estandar de llama.cpp puede emplear su modo de signo identidad. El resultado es un formato portable para CPU, con validacion detallada de pesos y comparativa de predicciones frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B) con pesos ternarios TQ1_0 |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) segun estimaciones; probado solo a 2K en la model card |
| Tipos de cuantizacion | TQ1_0 (ternaria, 1 bit efectivo empaquetado), con escala de bloque |
| Idiomas soportados | No disponible (la model card solo menciona pruebas en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base convertidos a GGUF) |

Datos adicionales: repositorio de 6,2 GB, libreria `gguf`, pipeline `text-generation`, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base Loyal 6GB deriva de Qwen3.8-27B y aplica un esquema ternario TQ1_0 sobre los pesos, con cuantizacion por bloques: cuando el modelo base se convierte a GGUF, conserva 24.326.963.200 valores transformados y 95.027.200 escalas de bloque, ademas de 451 tensores que permanecen sin modificar. El autor de la conversion afirma no haber realizado entrenamiento adicional ni una nueva cuantizacion: unicamente reempaqueta los pesos ternarios directamente en TQ1_0.

La innovacion tecnica central reside en el tratamiento del parche de Loyal. Dicho parche invierte signos en determinadas activaciones despues de una transformada de Hadamard. La conversion absorbe esas inversiones en las columnas de pesos correspondientes una sola vez, de modo que llama.cpp estandar puede operar con su modo de signo identidad sin alterar el binario. La verificacion reportada por el autor indica que los 24.326.963.200 valores transformados coinciden con el original multiplicado por el signo previsto, y que las 95.027.200 escalas de bloque y los 451 tensores intactos son byte a byte identicos.

En cuanto a rendimiento, la model card reporta que 2.021 de 2.048 elecciones top coinciden con el original sobre ocho pasajes de WikiText-2, con una divergencia KL media hacia delante de 0,0005363 nats por posicion y una perplejidad de 10,59678 (frente a 10,59639 del original). El autor advierte que esta comparacion solo cubre pasajes cortos en ingles y no permite extrapolar a conversaciones generadas, llamadas a herramientas ni ejecuciones en GPU. No se aportan datos sobre composicion del dataset de entrenamiento, tokens vistos ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas soportados no declarados formalmente; las pruebas de la model card se limitan a texto en ingles).
- Razonamiento extendido mediante modo de pensamiento configurable (etiquetas think), activable o desactivable desde la plantilla de chat.
- Soporte de plantilla de chat compatible con llama.cpp (se conserva la plantilla original del modelo base).
- Llamada a herramientas y funciones segun las notas de muestreo del modelo base Loyal; el autor recomienda consultar la model card de LoyalAI/loyal-6gb para los ajustes de muestreo especificos.
- Ejecucion en CPU sin GPU, con lanzador `llama-cli` y parametros recomendados (`-fa on`, cache flash activada, `-c 2048`, four threads, batch y micro-batch ajustados).
- Compatibilidad con prediccion multi-token mediante la variante hermana Loyal-6GB-MTP-GGUF, que anade una capa de prediccion Qwen3.8 de 239 MB descargable.
- Capacidad multilingue, vision y audio: no disponibles en la informacion.

## Casos de uso

- Asistente de chat local en portatil sin GPU: el modelo cabe en 6,30 GiB de memoria de proceso a 2K de contexto con cache F16, lo que permite ejecutar un chatbot conversacional en un portatil con 8-16 GB de RAM usando llama.cpp en CPU.
- Atencion al cliente con contexto largo: con cache Q8 y planificacion de memoria, la estimacion a 128K es de 10,29 GiB, adecuada para desplegar conversaciones multi-turno con historial extenso en un equipo de 16 GiB.
- Procesado de documentos extensos en entornos sin GPU: por su huella reducida y la ventana de 128K estimada, encaja en pipelines de resumen o extraccion de informacion sobre contratos, informes o articulos largos en infraestructura CPU.
- Prototipado de agentes y llamadas a herramientas: el modelo base soporta tool calling y modo pensamiento; la conversion conserva la plantilla de chat y permite alternar razonamiento activado o desactivado para equilibrar coste y precision en bucles de agente.
- Despliegue educativo y de investigacion sobre modelos ternarios: la conversion ofrece un ejemplo reproducible de cuantizacion TQ1_0 en llama.cpp, con verificacion de pesos y comparativa de predicciones documentada, util para estudiar el impacto de la cuantizacion ternaria.
- Inferencia en servidores con restricciones de memoria o energia: la combinacion de pesos ternarios y ejecucion en CPU permite servir generacion de texto en nodos sin GPU, con un peso en disco de 5,74 GiB y un pico medido de 6,30 GiB.
- Integracion en pipelines de generacion offline: la posibilidad de ejecutar con `llama-cli` y archivo local (`--offline`) facilita el procesamiento por lotes de texto sin conexion a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card aporta unicamente una evaluacion de fidelidad de tokens sobre WikiText-2:

| Pesos | llama.cpp | Elecciones top cambiadas vs original | Correctas | Perplejidad |
|---|---|---:|---:|---:|
| Original | Parche de Loyal | 0 | 1.028 | 10,59639 |
| Convertido | Mismo parche | 27 | 1.030 | 10,59678 |
| Convertido | Stock b13638 | 27 | 1.030 | 10,59678 |

Metricas adicionales reportadas: divergencia KL media hacia delante del convertido respecto al original de 0,0005363 nats por posicion; 2.021 de 2.048 elecciones top coinciden; capturas de IDs de token y logits byte a byte identicas entre dos compilaciones de CPU con el mismo archivo convertido.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el archivo ocupa 5,74 GiB en disco y la model card reporta un pico de proceso de 6,30 GiB a 2K de contexto con cache F16 (plan de buffer de 6,13 GiB).
- Contexto largo: estimacion de 10,29 GiB para 128K con cache Q8 y 3 GiB libres en un equipo de 16 GiB; con cache F16 el plan sube a 14,04 GiB, excediendo ese presupuesto.
- GPU recomendadas: no disponibles. El autor indica explicitamente que no ha probado el archivo en GPU ni en telefono.
- Cabe en GPU de consumo: no disponible como dato verificado; por tamano de pesos (5,74 GiB) podria caber en GPU con 8 GB o mas, pero no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (compilacion b13638 o posterior, compilacion Linux x86-64 estandar), ejecucion en CPU con `-ngl 0`, cache flash activada (`-fa on`), `--no-repack --fit off`, cuatro hilos, batch 512 y micro-batch 128; opcion de prediccion multi-token mediante la variante Loyal-6GB-MTP-GGUF.
- Latencia y throughput: no disponibles.
- Convertidor auxiliar: script en Node.js 22 o posterior (`convert.mjs`), sin dependencias npm; requiere 7 GB libres en disco para la conversion local y verifica 368 chunks de entrada y salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoxNotreve/Loyal-6GB-TQ1_0-GGUF | ~26,9B | 128K (estimado, probado a 2K) | TQ1_0 ternaria | Apache-2.0 | GGUF en HF, emitido 2027-01-01 |
| LoyalAI/loyal-6gb | ~26,9B | no disponible en la informacion | TQ1_0 ternaria original | Apache-2.0 (segun la conversion) | Modelo base del que deriva |
| Qwen/Qwen3.8-27B | ~27B | no disponible en la informacion | pesos completos | no disponible en la informacion | Modelo ancestral |
| paulccg/Loyal-6GB-TQ1_0-GGUF | ~26,9B | 128K (estimado) | TQ1_0 ternaria | Apache-2.0 | GGUF en HF, conversion alternativa del mismo base |

Nota: las comparativas de rendimiento detalladas entre estos modelos no estan disponibles en la informacion proporcionada; los datos de perplejidad solo se han reportado frente al modelo original Loyal 6GB.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks estandar; las unicas metricas disponibles son de fidelidad de predicciones en pasajes cortos de WikiText-2 en ingles.
- La prueba de contexto largo (128K) es solo una estimacion de asignacion de memoria; no se ha verificado precision ni calidad a esa longitud.
- No hay pruebas documentadas en GPU ni en telefonos; los datos de memoria y latencia corresponden a una unica compilacion de llama.cpp (b13638) en CPU Linux x86-64.
- El redondeo en tiempo de ejecucion puede alterar predicciones; el autor indica que 27 de 2.048 elecciones top cambiaron en la comparacion, con un impacto real desconocido en conversaciones, llamadas a herramientas o ejecuciones en GPU.
- Idiomas soportados no declarados: las pruebas de calidad se limitan a texto en ingles; el comportamiento en espanol u otros idiomas no esta verificado.
- La licencia Apache-2.0 del modelo convertido se declara en la model card; no se ha verificado de forma independiente la cadena de licencias del modelo base LoyalAI/loyal-6gb mas alla de lo indicado.
- El repositorio muestra 0 descargas y 0 likes: el modelo no tiene validacion de la comunidad ni historial de uso en produccion.
- El modo de pensamiento activado por defecto puede aumentar el uso de memoria y el numero de tokens generados; la model card indica como desactivarlo (`--reasoning off` y `enable_thinking: false` en la plantilla).
- El rendimiento de prediccion multi-token requiere descargar una variante hermana distinta (Loyal-6GB-MTP-GGUF), no incluida en este repositorio.

## Enlaces

- Repositorio HF de la conversion: https://huggingface.co/NoxNotreve/Loyal-6GB-TQ1_0-GGUF
- Modelo base LoyalAI/loyal-6gb: https://huggingface.co/LoyalAI/loyal-6gb
- Revisions de referencia del modelo base citada en la card: https://huggingface.co/LoyalAI/loyal-6gb/tree/5a1e0aadca6e25468146e0ef18e1f191102de693
- Modelo ancestro Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Descarga directa del GGUF (version v1.0): https://huggingface.co/paulccg/Loyal-6GB-TQ1_0-GGUF/resolve/v1.0/Loyal-6GB-TQ1_0.gguf?download=true
- Herramienta de conversion en el navegador: https://paul-cch.github.io/which-gguf/loyal-6gb/#convert
- Calculadora de RAM: https://paul-cch.github.io/which-gguf/loyal-6gb/#run
- Convertidor offline (ZIP): https://paul-cch.github.io/which-gguf/loyal-6gb/loyal-converter.zip
- Variante multi-token: https://huggingface.co/paulccg/Loyal-6GB-MTP-GGUF
- Estimador rapido de memoria: https://paul-cch.github.io/which-gguf/quick/#repo=paulccg/Loyal-6GB-TQ1_0-GGUF&quant=TQ1_0&ctx=131072&memory=16&reserve=3&kv=q8_0&device=cpu
- Repositorio GitHub del conversor y estudio: https://github.com/paul-cch/which-gguf
- Estudio y resultados medidos: https://github.com/paul-cch/which-gguf/tree/main/tools/loyal#measured-results
- Protocolo de comparacion: https://github.com/paul-cch/which-gguf/tree/f2c4f194f40ac966d1958daf3164d571e97fbb93/tools/loyal
- Space Which GGUF: https://huggingface.co/spaces/paulccg/which-gguf
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Notas de muestreo de Loyal: https://huggingface.co/LoyalAI/loyal-6gb#recommended-sampling-settings
- Conversion de referencia para iPhone (Mogra AI): https://huggingface.co/mogra-ai/loyal-6gb-iphone
