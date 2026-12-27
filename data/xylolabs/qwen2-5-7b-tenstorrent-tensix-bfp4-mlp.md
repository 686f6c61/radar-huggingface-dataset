# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP es una cuantización de los pesos de Qwen/Qwen2.5-7B realizada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: mantiene la arquitectura y los parámetros del Qwen2.5-7B original, pero empaqueta los pesos como tiles Tensix en formatos de bloque de punto flotante (BFP), con una carpeta por precisión.

La variante de este repositorio aplica `bfloat4_b` a las capas MLP, `bfloat8_b` a la atención y mantiene el resto en `bf16`, todo mediante cuantización GPTQ orientada a hardware Tensix con las librerías tt-metal, ttnn y tt-forge. El repositorio ocupa 13,2 GB e incluye tanto los pesos empaquetados (`bfp4-packed/`, 6,269 GB) como el formato BFP8 (`bfp8-packed/`, 9,121 GB).

Su interés radica en que permite servir un modelo de 7B en NPUs de Tenstorrent con un degradado de calidad medido (KL medio de 0,05152 frente a BF16 en BFP4 y 0,00133 en BFP8) y con rendimiento y consumo energético publicados por el autor, lo que facilita evaluar alternativas al despliegue en GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B), pesos empaquetados como tiles Tensix |
| Parámetros totales | No disponible en la model card (modelo base: Qwen2.5-7B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BFP4 (MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16`); BFP8 (atención y MLP `bfloat8_b`, resto `bf16`); GPTQ para la cuantización |
| Idiomas soportados | Inglés (`en`) según la model card; el KL se evalúa también en Wikipedia en coreano |
| Licencia | Apache 2.0 (con modificaciones anotadas en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); exportable a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only con 7B parámetros. Xylolabs no reentrena el modelo: cuantiza los pesos con GPTQ y los reempaqueta en tiles Tensix en formatos de bloque de punto flotante (`bfloat4_b` y `bfloat8_b`), que son los formatos nativos del hardware Tensix. En la variante BFP4, solo las capas MLP usan 4 bits; la atención se mantiene en `bfloat8_b` y las capas sensibles (embeddings, norm, etc.) permanecen en `bf16`, una asignación de precisión mixta pensada para limitar la degradación.

El autor reporta el error respecto a BF16 como divergencia KL media sobre 8.184 posiciones de test de WikiText-2 y de Wikipedia en coreano: 0,05152 en BFP4 y 0,00133 en BFP8. No se detallan en la información disponible el conjunto de calibración, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, más allá de lo que hereda el modelo base.

## Capacidades

- Generación de texto en inglés con la calidad del Qwen2.5-7B original ajustada por la cuantización.
- Razonamiento y conocimiento general, heredados del modelo base (no se detallan capacidades específicas en la card).
- Ejecución nativa en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal, ttnn y tt-forge.
- Ejecución multi-chip con paralelismo de tensor (TP2 y TP4) en Blackhole, con `FABRIC_1D_RING`.
- Decodificación greedy verificada como equivalente a transformers: coincidencia de 32/32 en 1 chip y TP4, y 31+1/32 en TP2, con PCC mínimo por capa ≥ 0,999806.
- No se documentan capacidades de tool calling, modo thinking, visión, audio ni agentes en la información proporcionada.

## Casos de uso

- **Inferencia en NPU Tenstorrent**: desplegar el modelo en Wormhole o Blackhole para experimentación o producción en entornos con NPUs Tenstorrent en lugar de GPU; el repositorio incluye kernels y el runner `tensix-runner`.
- **Evaluación de cuantización en hardware no convencional**: comparar BFP4 y BFP8 en términos de KL frente a BF16 y de throughput real (pp512 y tg128) sobre TT-QuietBox 2, para decidir el equilibrio precisión/rendimiento.
- **Puestos de trabajo con restricción energética**: los datos del autor muestran 70,3 W y 1,206 J/tok en BFP4 con un chip Blackhole, lo que sirve para perfilar despliegues con presupuesto térmico o energético ajustado.
- **Investigación en formatos de bloque de punto flotante**: usar estos pesos como referencia para estudiar la interacción entre GPTQ y formatos BFP nativos de Tensix sobre capas MLP concretas.
- **Prototipado de inferencia multichip**: validar escalado con TP2/TP4 (hasta 100,76 tok/s sostenidos en BFP4 con 4 chips) para planificar configuraciones de servidor.
- **Generación de texto en inglés como componente de pipelines locales**: servir el modelo para tareas de resumen, redacción o respuesta a preguntas en inglés en entornos con hardware Tenstorrent, usando la API de `transformers` o el runner del proyecto.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, límite de placa 180 W, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Precisión | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP4 | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| BFP4 | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| BFP4 | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| BFP8 | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| BFP8 | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| BFP8 | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

Calidad respecto a BF16 (KL media sobre 8.184 posiciones):

| Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 | 6,269 | 0,05152 |
| BFP8 | 9,121 | 0,00133 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **Hardware objetivo**: NPUs Tenstorrent Tensix de las generaciones Wormhole y Blackhole; los datos de rendimiento se midieron en Blackhole p300c dentro de TT-QuietBox 2.
- **VRAM**: no aplica en el sentido de GPU; el tamaño empaquetado es de 6,269 GB (BFP4) y 9,121 GB (BFP8), y el repositorio completo ocupa 13,2 GB. No se indica el espacio de memoria requerido en el dispositivo Tensix.
- **GPU consumer**: no es el objetivo del repositorio; no se proporcionan requisitos ni mediciones para GPU.
- **Despliegue**: `tensix-runner` (runner del proyecto), tt-metal, ttnn y tt-forge; los pesos pueden desempaquetarse a BF16 con `tensix-bfp-gptq` para usarse con `transformers`.
- **Escalado**: se reportan configuraciones de 1, 2 y 4 chips (TP2/TP4) con `FABRIC_1D_RING`, con un rango de 57,82 a 100,76 tok/s sostenidos en BFP4.
- **Latencia y throughput**: ver la tabla de benchmarks; el perfil más eficiente en energía es 1 chip BFP4 (1,206 J/tok).

## Comparativa con modelos similares

| Modelo | Formato/plataforma | Tamaño empaquetado | Calidad (KL a BF16) | Licencia | Notas |
|---|---|---|---:|---|---|
| Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP (este) | Tensix BFP4 | 6,269 GB | 0,05152 | Apache 2.0 | MLP en 4 bits, atención en 8 bits |
| Qwen2.5-7B-Tenstorrent-Tensix (BFP8) | Tensix BFP8 | 9,121 GB | 0,00133 | Apache 2.0 | Atención y MLP en 8 bits |
| Qwen/Qwen2.5-7B (base) | BF16 | no disponible en la info | referencia | Apache 2.0 | Modelo original sin cuantizar |

No se dispone de comparativas con otras cuantizaciones (GPTQ, AWQ, GGUF) en la información proporcionada.

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma soportado; el rendimiento en otros idiomas, aunque evaluado en coreano para el KL, no está garantizado.
- La cuantización BFP4 introduce una divergencia medible respecto a BF16 (KL de 0,05152); para tareas sensibles a precisión puede ser preferible BFP8 (KL de 0,00133).
- El modelo está empaquetado para hardware Tensix; no es directamente utilizable en GPU sin desempaquetar a BF16 o reconvertir el formato.
- No se proporcionan datos sobre sesgos, tasas de alucinación ni evaluaciones de seguridad; estos riesgos se heredan del modelo base Qwen2.5-7B.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse conforme a `NOTICE` y a las obligaciones de atribución de la licencia.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El número de descargas es bajo (26) y el proyecto no tiene likes; el ecosistema es incipiente y el soporte puede ser limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Runner `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante relacionada: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
