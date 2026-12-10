# rubixhacker/caveling-2-mini-loom-dflash

## Resumen

caveling-2-mini-loom-dflash es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `caveman-so/caveling-2-mini-GGUF`, concretamente la variante `Caveling-2-Mini-NVFP4-attnQ8.gguf`. Lo publica el usuario rubixhacker y está orientado a dos aceleradores AMD concretos: el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de empaquetado e inferencia optimizado para el runtime Loom sobre ROCm.

El interés del paquete reside en el motor de ejecución y en las optimizaciones que incorpora: decodificación especulativa propia (denominada DFlash, con profundidad 7), gestión de memoria con pool de tamaño fijo y espera activa de finalizaciones de GPU. Según la model card, sobre Strix Halo alcanza 68,6 tok/s de decodificación en prompt corto y 2309 tok/s de prefill con documento de 1k, con márgenes de entre el 182 % y el 2506 % frente a llama.cpp ROCm en las métricas medidas.

El modelo subyacente es multimodal (pipeline image-text-to-text), con una ventana de contexto nativa declarada de 1 048 576 tokens. El paquete sirve hasta 1 048 576 tokens por petición en Strix Halo y hasta 524 288 en la R9700, donde el preset dimensiona el pool de memoria de forma más conservadora. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el paquete es un artefacto de despliegue Loom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1 048 576 tokens nativos; 1 048 576 por peticion en Strix Halo; 524 288 por peticion en R9700 |
| Tipos de cuantizacion | GGUF NVFP4 con atención Q8 (`Caveling-2-Mini-NVFP4-attnQ8.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |
| Modelo base | caveman-so/caveling-2-mini-GGUF |
| Runtime | hrx-loom 0.3.0 (extra `hf`), sobre ROCm |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Tamano del repo | 0,1 GB |
| Decodificacion especulativa | DFlash, profundidad 7, aceptacion del 78 % en un stream y del 57 % en 4 streams |

## Arquitectura y entrenamiento

No hay informacion en la documentacion disponible sobre la arquitectura interna del modelo base (tipo de transformer, uso de MoE, numero de capas o composicion del dataset de entrenamiento). El paquete declara el pipeline image-text-to-text y la etiqueta `vision`, lo que confirma capacidad multimodal de entrada de imagen y texto, pero no detalla el codificador visual ni el esquema de fusion.

Lo que si esta documentado es la capa de inferencia que anade el paquete. Loom ejecuta el GGUF sin modificarlo e incorpora decodificacion especulativa DFlash con profundidad 7, una compuerta (`spec`) que decide dinamicamente si draftear segun la carga, y un pool de memoria de tamano fijo (`--pool_backing=fixed`) que se reserva por adelantado en lugar de crecer de forma elastica. La espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en vuelo, y es la configuracion usada en todas las mediciones de rendimiento de la tarjeta. El paquete se genero con el flujo de trabajo loom-skills y se distribuye a traves de Lemonade o de `loom-fetch`/`loom-serve`.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada multimodal imagen-texto, segun el pipeline declarado image-text-to-text y la etiqueta `vision`.
- Modo de razonamiento opcional: la plantilla de chat acepta `enable_thinking`, desactivado por defecto en el ejemplo de la tarjeta.
- Contexto muy largo: hasta 1 048 576 tokens por peticion en Strix Halo y 524 288 en R9700.
- Decodificacion especulativa integrada en el runtime, con aceptacion medida del 78 % (un stream) y 57 % (cuatro streams).
- Servicio multi-stream: el benchmark documenta 4 peticiones paralelas con 127,8 tok/s agregados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local sobre hardware AMD de escritorio: el paquete esta pensado para ejecutarse en un Framework Desktop con Strix Halo o en una estacion con R9700, sirviendo una API compatible con OpenAI en `127.0.0.1:8080` sin dependencia de la nube.
- Procesamiento de documentos largos: con hasta 1 048 576 tokens de contexto por peticion en Strix Halo, permite ingerir manuales, expedientes o bases de codigo completas en una sola llamada; el prefill medido de 2554 tok/s con 32k de documento hace viable este flujo.
- Analisis de imagenes con texto asociado: al ser un modelo image-text-to-text, encaja en tareas de descripcion de capturas, extraccion de informacion de documentos escaneados o revision de figuras tecnicas, siempre que se valide la calidad real del modelo base.
- Despliegue en estaciones de trabajo con GPU profesional de 32 GB: el preset `chat-r9700` esta dimensionado para la Radeon AI PRO R9700, lo que permite montar un nodo de inferencia dedicado en una sola tarjeta.
- Prototipado e investigacion de tecnicas de decodificacion especulativa: el paquete expone la compuerta `spec`, la profundidad de drafting y las metricas de aceptacion, lo que lo convierte en una base reproducible para experimentar con DFlash sobre ROCm.
- Servicio concurrente de baja latencia en local: con 4 streams agregando 127,8 tok/s en Strix Halo, es adecuado para un equipo pequeno que comparta un unico nodo para tareas de generacion y resumen.
- Evaluacion comparativa de runtimes: la tarjeta incluye una metodologia detallada frente a llama.cpp ROCm b1384 con los mismos prompts y maquina, util para reproducir la comparativa en otro hardware AMD.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del propio autor sobre un Framework Desktop con AMD Ryzen AI Max+ 395 (Radeon 8060S), Bazzite 45, perfil de energia por defecto, comparando Loom 0.3.0 con llama.cpp ROCm b1384 sobre el mismo GGUF y la misma sesion. La mediana es de 2 sesiones. No son benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K): no se han publicado resultados de benchmarks de calidad en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 68,6 | +182 % | 40 % |
| Decode tok/s, contexto 2k | 59,6 | +231 % | 37 % |
| Decode tok/s, contexto 32k | 55,7 | +295 % | 38 % |
| Prefill tok/s, documento 1k | 2309,1 | +1084 % | 24 % |
| Prefill tok/s, documento 2k | 2614,0 | +1490 % | 28 % |
| Prefill tok/s, documento 8k | 2780,9 | +1315 % | 31 % |
| Prefill tok/s, documento 16k | 2698,7 | +2027 % | 31 % |
| Prefill tok/s, documento 32k | 2554,0 | +2506 % | 32 % |
| 4 streams, decode agregado | 127,8 | +180 % | 7 % |
| Tokens drafteados aceptados | 78 % (1 stream) / 57 % (4 streams) | n/a | n/a |

Caveats de la metodologia declarados por el autor: en las filas de un stream Loom usa DFlash profundidad 7 mientras llama.cpp ROCm no draftea, de modo que no es la misma eleccion en ambos motores; en 4 streams llama.cpp solo se midio sin drafting; Loom se cronometra desde el cliente y llama.cpp desde su servidor; y no hubo barrido de ajustes en ningun motor. Los argumentos de llama.cpp fueron `-ngl 99 -cram 0 -c 38000 -kvu -np 4`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo pesa 0,1 GB, pero el pool de memoria del preset se reserva por adelantado y su tamano no se detalla; en la R9700 (32 GB) el preset limita el servicio a 524 288 tokens por peticion.
- GPU soportadas oficialmente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se mencionan otras GPU AMD ni NVIDIA.
- GPU de consumo: el paquete esta orientado a APU de gama alta y GPU profesional AMD, no a tarjetas graficas de consumo convencionales; no hay datos de funcionamiento en Radeon RX o en GPUs NVIDIA.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve`; tambien via Lemonade con `lemonade pull rubixhacker/caveling-2-mini-loom-dflash`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este paquete.
- Throughput medido en Strix Halo: 68,6 tok/s de decode en prompt corto, 55,7 tok/s con 32k de contexto, 127,8 tok/s agregados con 4 streams y entre 2309 y 2780 tok/s de prefill segun tamano de documento.
- Latencia: no se publican cifras de tiempo hasta el primer token.

## Comparativa con modelos similares

La informacion disponible solo permite comparar el motor de inferencia, no el modelo frente a otros modelos de la misma categoria. Los datos de parametros, contexto y calidad de caveling-2-mini no se detallan en la tarjeta.

| Criterio | caveling-2-mini-loom-dflash | llama.cpp ROCm b1384 (mismo GGUF) | Modelos alternativos |
|---|---|---|---|
| Formato | Paquete Loom + GGUF | GGUF | no disponible |
| Hardware | Strix Halo, R9700 | Strix Halo (medido) | no disponible |
| Decodificacion especulativa | DFlash profundidad 7, compuerta `spec` | No usada en la comparativa | no disponible |
| Decode prompt corto | 68,6 tok/s | Base de comparacion (margen +182 %) | no disponible |
| Prefill 32k | 2554 tok/s | Base de comparacion (margen +2506 %) | no disponible |
| Contexto por peticion | 1 048 576 (Strix Halo) / 524 288 (R9700) | Configurado a 38 000 (`-c 38000`) | no disponible |
| Licencia | MIT | Segun llama.cpp | no disponible |

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es un paquete de despliegue sobre `caveman-so/caveling-2-mini-GGUF`. Cualquier limitacion de calidad, sesgo o alucinacion del modelo base se hereda sin cambios.
- No hay informacion sobre sesgos, datos de entrenamiento, idiomas soportados ni evaluaciones de seguridad del modelo base.
- El soporte de hardware esta acotado a dos dispositivos AMD concretos (gfx1151 y gfx1201); no se documenta funcionamiento en otras GPU, en CPU ni en NVIDIA.
- El paquete depende de hrx-loom 0.3.0 y del ecosistema Loom, un runtime joven; la API y el formato pueden cambiar entre versiones.
- La comparativa de rendimiento no es simetrica: Loom usa decodificacion especulativa en las filas de un stream y llama.cpp no, y el cronometraje se hace desde extremos distintos (cliente frente a servidor). Los margenes deben leerse con esa cautela.
- La configuracion de espera activa (`completion_spin_ns=4294967295`) consume CPU de forma intensiva mientras hay trabajo en GPU; en equipos compartidos puede degradar otras cargas.
- El pool de memoria de tamano fijo se reserva por adelantado, lo que puede impedir ejecutar otras cargas en la misma GPU.
- La licencia MIT del paquete no exime de verificar la licencia y las condiciones del checkpoint base `caveman-so/caveling-2-mini-GGUF` para uso comercial.
- El numero de descargas (80) y la ausencia de likes indican una adopcion muy temprana; no hay validacion independiente de las cifras publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rubixhacker/caveling-2-mini-loom-dflash
- Modelo base en Hugging Face: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Repositorio del sistema Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Datos brutos de rendimiento: `info.json` dentro del repositorio del modelo
