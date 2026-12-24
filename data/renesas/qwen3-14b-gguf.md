# Renesas/Qwen3-14B-GGUF

## Resumen

Renesas/Qwen3-14B-GGUF es un repositorio publicado por Renesas para ejecutar el modelo Qwen3-14B de Alibaba en la NPU NPX6 del SoC R-Car X5H, orientado a automocion, mediante el toolkit NPX_Toolkit (un llama.cpp con backend de NPU). El modelo optimizado es Qwen3-14B, un transformer denso de 14.000 millones de parametros, en formato GGUF. El repositorio no incluye pesos: enlaza el fichero FP16 GGUF publicado por ggml-org en un commit concreto y documenta la generacion de un fichero Q8_0 con escala por filas para cuantizacion W8A8 en la NPU.

El repositorio es relevante ahora porque ilustra un flujo de despliegue de un LLM de 14B en hardware embebido de automocion con una NPU de 12 nucleos a 1066 MHz, con cifras medidas (3,66 tokens/s en decodificacion y 142 tokens/s de prefill con prompt de 512 tokens) y verificacion de integridad por SHA-256. Ademas, permite evaluar la fidelidad numerica (KL 0,015 frente a CPU F32 y 95,0 % de coincidencia en el top token) para decidir si la precision W8A8 es aceptable en una aplicacion en produccion a bordo.

El contexto de este documento son solo las especificaciones de Qwen3-14B y los datos de rendimiento del endpoint de NPU; el repositorio esta pensado para desarrolladores que quieren desplegar Qwen3-14B en el R-Car X5H con NPX_Toolkit 1.0-rc5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-14B) |
| Parametros totales | 14.000 millones (14B, segun el nombre del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 4096 tokens en la configuracion de ejecucion documentada (-c 4096); no disponible la longitud maxima oficial del modelo base |
| Tipos de cuantizacion | FP16 GGUF (no ejecutable en NPU por memoria) y Q8_0 con escala por filas (W8A8); no disponible otra cuantizacion |
| Idiomas soportados | no disponible en la informacion del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16 y Q8_0 con escala por filas); el repositorio no contiene pesos |
| Pipeline | text-generation |
| Precisión de ejecución | W8A8 (activaciones y pesos 8 bits) en NPU NPX6 |

## Arquitectura y entrenamiento

El repositorio no documenta detalles de entrenamiento: no hay datos sobre volumen de tokens, composicion del dataset, ni si el modelo base empleo RLHF, DPO o un modo de razonamiento. Lo que si se documenta es la arquitectura de ejecucion: Qwen3-14B es el modelo base denso de 14B de Qwen, y Renesas lo porta a llama.cpp con un backend NPU (NPX_Toolkit) para la NPU NPX6 del R-Car X5H, de 12 nucleos a 1066 MHz y 1066 MHz con 18.432 MB de memoria NPX (variable NPX_MEMORY_MB=18432).

La parte tecnica destacable de este port es la cuantizacion W8A8 con escala por filas, construida con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` a partir del FP16 GGUF. El resultado es un fichero Q8_0 de ~7-8 GB (14B a 8 bits) que cabe en la memoria de la NPU, mientras que el FP16 (unos 28 GB) no cabe y por eso no se ofrece FP16 en la NPU. Se ejecuta con `-at f16` (tipo de atencion en FP16), `-fa on` (flash attention) y `-t 4`. La fidelidad se valida con `llama-perplexity --kl-divergence` frente a CPU en F32, con 6 x 256 tokens.

## Capacidades

- Generacion de texto: el modelo base Qwen3-14B genera texto en flujo, con llama-cli y llama-server (API compatible con OpenAI) del SDK NPX_Toolkit.
- Razonamiento y codigo: Qwen3-14B es un modelo generalista de generacion de texto; no hay en el repositorio detalles sobre capacidades concretas de codigo, matematicas o razonamiento.
- Multilingue: el repositorio no detalla idiomas; el modelo base Qwen3-14B soporta multilingue, pero no disponible la lista exacta.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada; el modelo base Qwen3-14B tiene modo de razonamiento con etiquetas think, pero este repositorio no lo documenta.
- Inferencia en dispositivo (on-device): ejecucion en la NPU NPX6 del R-Car X5H con backend llama.cpp, API compatible con OpenAI y soporte de llama-bench para medir el rendimiento.

## Casos de uso

- Asistente de habitaculo en automocion: desplegar Qwen3-14B en la NPU del R-Car X5H permite dar respuestas de texto a bordo, sin depender de la nube, con un contexto de hasta 4096 tokens para mantener el hilo de una conversacion con el conductor.
- Copiloto para el desarrollador de software del coche (SDV): usar llama-server con API compatible con OpenAI como endpoint local para generar descripciones de logs, resumir errores de una ECU o redactar tests dentro del propio vehiculo o de un banco de pruebas.
- Clasificacion y etiquetado de contenido en el borde: procesar textos de telematica o incidencias de flota con el modelo, gracias a que la cuantizacion W8A8 reduce la memoria a un consumo compatible con la NPU (18 GB de memoria NPX).
- Demo y validacion de plataforma: emplear las cifras de llama-bench (3,66 tok/s decode y 142 tok/s prefill con prompt de 512 tokens) para comparar la NPU con una CPU o GPU en el "Renesas AI Dashboard" y decidir si cumple los requisitos de tiempo real de una aplicacion concreta.
- Generacion de documentacion tecnica offline: redactar manuales o resumenes de procedimientos en un vehiculo o planta sin conectividad, con un LLM de 14B que cabe en la NPU del SoC.
- Prototipado de agentes con tool calling: si el SDK expone llama-server con API OpenAI, integrar el modelo en un pipeline de orquestacion de herramientas dentro del coche, siempre que la latencia de 3,66 tok/s en decode sea aceptable.
- Investigacion de cuantizacion en hardware embebido: usar el repo como referencia reproducible (SHA-256 del fichero medido) para estudiar el impacto de W8A8 con escala por filas en la calidad (KL 0,015).

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 (12 nucleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill, 512 tokens (tok/s) | KL divergence vs CPU F32 | Same top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | W8A8 | 3,66 | 142 | 0,015 | 95,0 % |

- Con 2048 tokens ya en cache: prefill 119 tok/s y decode 2,85 tok/s (W8A8).
- La medicion se hizo con `llama-bench` `pp512` (prefill) y `tg64` (decode); la precision se midio con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens).
- No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria NPX estimada: no disponible la cifra exacta; el repositorio indica que un FP16 de 14B no cabe en la memoria de la NPU y que W8A8 (Q8_0 con escala por filas) si cabe; la configuracion de ejemplo reserva NPX_MEMORY_MB=18432.
- Hardware recomendado: R-Car X5H con NPU NPX6 (12 nucleos a 1066 MHz), xOS v4.32, controlador de NPU cargado; el SDK se ejecuta en la placa con `start-llama-cli.sh`.
- GPU de consumo: el repositorio no documenta GPU; el modelo Q8_0 de 14B (unos 7-8 GB) puede ejecutarse en llama.cpp sobre una GPU de consumo con 8-10 GB de VRAM, pero esa cifra no esta en la informacion proporcionada. No disponible.
- Despliegue: llama-cli, llama-server (API compatible con OpenAI), llama-bench y llama-quantize, todos con backend NPX en NPX_Toolkit 1.0-rc5; obtencion del SDK via portal seguro de Renesas con login myRenesas.
- Latencia y throughput: 3,66 tok/s en decode y 142 tok/s de prefill (512 tokens) en la NPU; prefill 119 tok/s y decode 2,85 tok/s con 2048 tokens en cache. La velocidad es baja para un asistente conversacional, por lo que hay que comprobar si el caso de uso tolera esa latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Renesas/Qwen3-14B-GGUF (este repo) | 14B | hasta 4096 tokens (-c 4096) | 3,66 tok/s decode, 142 tok/s prefill en NPX6; KL 0,015 vs CPU F32 | Apache 2.0 | Repo de configuracion en Hugging Face; SDK en portal Renesas con login |
| Qwen/Qwen3-14B (base) | 14B | no disponible | no disponible | Apache 2.0 | Público en Hugging Face |
| ggml-org/Qwen3-14B-GGUF | 14B | no disponible | no disponible | Apache 2.0 (heredada) | Público en Hugging Face; commit af3732e |

No hay datos disponibles de otros modelos renanos equivalentes portados a la NPU X5H para una comparativa numerica.

## Limitaciones y advertencias

- El repositorio no contiene pesos; hay que descargar el FP16 GGUF de ggml-org en el commit af3732e y verificar el SHA-256; si el commit cambia, las cifras de rendimiento no seran comparables.
- FP16 no se ofrece en la NPU para este modelo porque sus pesos no caben en la memoria NPX; la unica opcion en NPU es W8A8, con una perdida de calidad medida (KL 0,015 y 95,0 % de coincidencia en el top token).
- Throughput bajo (3,66 tok/s en decode) y cae a 2,85 tok/s con 2048 tokens en cache; no es adecuado para aplicaciones de baja latencia sin valorar su impacto.
- Las pruebas se hicieron con xOS v4.32 y NPX_Toolkit 1.0-rc5; no hay garantias de funcionamiento en otras versiones de SDK o firmware.
- El SDK se distribuye por portal seguro con login myRenesas, lo que limita la reproducibilidad externa.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma del modelo base en el repositorio; hay que consultar la model card de Qwen/Qwen3-14B.
- La licencia Apache 2.0 permite uso comercial, pero el uso del SDK y del hardware depende de las condiciones de Renesas; conviene revisar las condiciones del portal.
- No hay datos de benchmarks academicos en la informacion disponible; cualquier afirmacion sobre MMLU o HumanEval en este repo seria no contrastada.

## Enlaces

- Repositorio: https://huggingface.co/Renesas/Qwen3-14B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- FP16 GGUF: https://huggingface.co/ggml-org/Qwen3-14B-GGUF/blob/af3732ec4e23a1dfff21a0479cd3545ace763e38/Qwen3-14B-f16.gguf
- Dashboard comparativo: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal secure de Renesas: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
