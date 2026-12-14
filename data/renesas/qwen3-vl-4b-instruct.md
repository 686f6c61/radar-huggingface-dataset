# Renesas/Qwen3-VL-4B-Instruct

## Resumen

Renesas/Qwen3-VL-4B-Instruct es un paquete de despliegue para hardware embebido que empaqueta el modelo vision-language Qwen3-VL-4B-Instruct (desarrollado por el equipo Qwen de Alibaba Cloud, licencia Apache-2.0) y lo ejecuta de forma integra en la NPU Synopsys ARC NPX6-48K de una placa Renesas R-Car X5H. No se trata de un modelo nuevo entrenado por Renesas, sino de una adaptacion de inferencia: pesos cuantizados, programas NPU compilados, planes de ejecucion y un runner aarch64 precompilado que permite reproducir una consulta completa imagen-texto sobre el acelerador.

El problema que resuelve es la ejecucion on-device de un VLM de 4.000 millones de parametros sin GPU ni aceleracion en la nube, con un consumo de potencia de NPU controlado y cero encendidos adicionales de NPU por consulta. La forma publicada es la variante F1, que combina prefill por capas residentes en NPU, decodificacion con pesos W4 y cache K/V en int8, y verificacion bit-exacta contra una referencia golden.

Es relevante para ingenieros de sistemas embebidos y de automocion que evaluan si un VLM de esta escala cabe en un SoC de clase R-Car con presupuesto de latencia de alrededor de un segundo por consulta. La informacion disponible se limita a una consulta fija (imagen de coche de 640x512, un prompt y una respuesta de 11 tokens), por lo que las cifras deben interpretarse como una prueba de concepto de despliegue, no como un benchmark general del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL), con torre de vision y decodificador de lenguaje; despliegue sobre NPU Synopsys ARC NPX6-48K |
| Parametros totales | 4.000 millones (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vision: W8 pesos, activaciones int16; prefill: W4 pesos, activaciones int16; decode: W4 pesos, cache K/V int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Blobs propietarios de pesos para NPU, programas NPU compilados y planes; no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct, un transformer vision-language de la familia Qwen3-VL. Renesas no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la model card; esos datos corresponden a la model card original de Qwen, no incluida en la informacion proporcionada.

La innovacion tecnica de este repositorio esta en el pipeline de despliegue. La torre de vision se ejecuta en 6 segmentos residentes con cuantizacion W8A16 (123 ms de ejecucion en NPU, unos 104,6 millones de ciclos a 850 MHz). El prefill se organiza en 36 segmentos residentes W4A16, uno por capa, con cesiones de control entre capas gestionadas como copias CSM en la propia NPU (357,7 ms con cesiones, de los cuales 336,6 ms son ejecucion NPU). La decodificacion usa pesos W4 y cache K/V en int8 con atencion vectorial (flag `--kvqvb`), a 22,7 tokens/s. El runner aarch64 (version 0.1.0) se distribuye precompilado y la verificacion es bit-exacta contra la referencia golden: 42/42 registros de segmento y 131/131 registros de decode.

## Capacidades

- Generacion de texto e imagen-a-texto: el pipeline declarado es `image-text-to-text`, con respuesta a partir de una imagen y un prompt.
- Razonamiento visual: hereda las capacidades del modelo base Qwen3-VL-4B-Instruct (descripcion de imagen, respuesta a preguntas visuales), aunque la model card solo valida una consulta concreta.
- Ejecucion on-device en NPU: inferencia completa en un cluster NPU sin GPU ni CPU de altas prestaciones.
- Reproducibilidad bit-exacta: el paquete incluye comprobacion contra golden con hashes por segmento, de cache K/V y del ultimo estado oculto.
- Replay con un solo comando: `board_query.sh` verifica el manifiesto, ejecuta 4 consultas (1 de validacion con 130 pasos de decode y 3 de produccion) y compara con `golden/`.
- Soporte de tool calling, agentes, modo thinking, audio o vision avanzada: no disponible en la informacion proporcionada.

## Casos de uso

- Validacion de plataforma para automocion: usar la consulta fija de imagen de coche (640x512) como prueba de aceptacion de que un VLM de 4B cabe y funciona en la NPU de un R-Car X5H, con 939,9 ms por consulta y 499,7 ms hasta el primer token.
- Benchmark de referencia en laboratorio: comparar la forma F1 (939,9 ms) con la forma anterior pfcc (965,1 ms) para medir el efecto de las optimizaciones de prefill y atencion vectorial sobre el mismo hardware.
- Integracion en pipelines de percepcion embebida: emplear el paquete como base para prototipos de asistencia visual en cabina o inspeccion, siempre que se generen nuevos planes para las imagenes y prompts objetivos.
- Verificacion de cuantizacion: usar los blobs W8A16 (vision), W4A16 (prefill) y W4/int8 (decode) como referencia para estudiar el impacto de la precision en la salida bit-exacta frente a la golden.
- Reproduccion de resultados en CI de hardware: el script `board_query.sh` devuelve `RESULT: PASS` o `RESULT: FAIL` con codigo de salida, lo que permite integrarlo en un banco de pruebas automatizado de placas.
- Estudio de despliegue NPU: reutilizar la estructura del repositorio (runner, planes, scripts de build con MetaWare MX y SDK Poky 5.0 aarch64) como plantilla para portar otros modelos de la misma familia al mismo SoC.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Consulta completa (ssh hasta respuesta) | 939,9 ms (rango 937,8-942,0 ms), ~1,06 consultas/s |
| Time to first token | 499,7 ms |
| Vision (6 segmentos residentes, W8A16) | 123 ms NPU (~104,6 M ciclos a 850 MHz) |
| Prefill (36 segmentos W4A16) | 357,7 ms con cesiones; 336,6 ms NPU (~286 M ciclos a 850 MHz) |
| Vision + prefill | 489,5 ms |
| Decode (10 pasos tras el primer token) | 440,2 ms; 22,7 tokens/s (44 ms por paso con cola de consulta) |
| Consulta completa en tokens/s | 11,7 tokens/s |
| Forma anterior pfcc (control) | 965,1 ms; primer token 524,3 ms |
| Precision | 42/42 registros de segmento, 131/131 registros de decode, K/V y ultimo estado oculto bit-exactos |
| Encendidos de NPU por consulta | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Placa Renesas R-Car X5H con NPU NPX6-48K (cluster `NPUS = /dev/npuc1`), rootfs xOS v4.38 (Linux 6.12.80).
- Acceso root por ssh sin contrasena y ventanas cmem `/dev/cmem_other0..5` en las direcciones del device-tree de laboratorio.
- 6 GB libres en `/tmp` de la placa y aproximadamente 12 GB libres en el PC anfitrion.
- Un cluster NPU libre durante la ejecucion; la placa queda dedicada unos 6 minutos.
- En el PC: bash, ssh, rsync y python3 con numpy; opcionalmente MetaWare MX (`aitool_mwmx`) y SDK Yocto Poky 5.0 aarch64 para recompilar con `build_host.sh`.
- VRAM de GPU: no aplica; el modelo no se ejecuta en GPU en este paquete.
- Opciones de despliegue: runner aarch64 precompilado en `bin/` y script `board_query.sh`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 939,9 ms por consulta, 22,7 tokens/s en decode y 11,7 tokens/s en consulta completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen3-VL-4B-Instruct (este) | 4B | no disponible | 939,9 ms/consulta, 22,7 tokens/s en NPU R-Car X5H | Apache-2.0 | Hugging Face, paquete de despliegue |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Renesas/SmolVLA-450M | 450M | no disponible | no disponible | no disponible | Hugging Face, misma familia de placa |
| Renesas/RoboBrain2.5-4B-X5H-NPX6 | 4B | no disponible | no disponible | no disponible | anunciado, enlace pendiente de publicacion |

## Limitaciones y advertencias

- Consulta fija: imagen de 640x512, un unico prompt y una respuesta de 11 tokens; cualquier otro tamano de imagen o prompt requiere nuevos planes.
- Ventanas cmem fijas de la placa de laboratorio, un solo cluster NPU y batch 1.
- Los binarios del runner se compilaron con el driver host MetaWare MX v4.32 y el SDK Poky 5.0 aarch64; otra version de MWMX o SDK exige recompilar con `build_host.sh` (hashes distintos, mismas salidas segun la comprobacion golden).
- El loader se compila sin las tablas numericas Llama twin-v2 (`-DLL_NO_V2_TABLES`); este modelo no las usa.
- Las metricas excluyen la tokenizacion y la decodificacion de imagen en el PC.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base en la model card proporcionada.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero el paquete depende de hardware Renesas y de herramientas propietarias (MetaWare MX) para recompilar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa publicada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Renesas/Qwen3-VL-4B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paquete hermano en la misma placa: https://huggingface.co/Renesas/SmolVLA-450M
- Renesas Electronics: https://www.renesas.com/en
- Renesas Electronics (Wikipedia): https://en.wikipedia.org/wiki/Renesas_Electronics
