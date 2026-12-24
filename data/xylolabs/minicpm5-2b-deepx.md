# Xylolabs/MiniCPM5-2B-DEEPX

## Resumen

MiniCPM5-2B-DEEPX es una compilación cuantizada a 6 bits del modelo openbmb/MiniCPM5-2B (revisión `42433e90dad9`), empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y distribuida por Xylolabs a través de su runtime abierto `dx-open-runtime`. No es un modelo nuevo: reproduce el comportamiento del modelo base de 2.000 millones de parámetros sobre hardware de borde, manteniendo la licencia Apache 2.0 original.

El artefacto se organiza como un pack de inferencia híbrida: la NPU ejecuta las proyecciones, la LM head, la FFN fusionada en 41 de las 42 capas y el prefill INT8 de 16 tokens, mientras que el host se encarga de los embeddings, las normalizaciones, el RoPE, la atención y el muestreo. El repositorio ocupa 5,3 GB e incluye 168 grafos de prompt y 143 de decodificación, con un consumo de memoria en NPU de 3,41 GiB.

Su relevancia es práctica: permite ejecutar un LLM de 2B en una NPU de bajo consumo (DX-M1 en formato M.2 PCIe 3.0 x4) con 18 tok/s de decodificación y una pérdida de calidad mínima frente a BF16 (KL de 0,0146 en WikiText-2 y 93,6% de top-1). Es un caso de referencia para despliegues de IA en el borde con cuantización agresiva y partición host-acelerador explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B) compilado a grafos DXNN; proyecciones, LM head y FFN en NPU, atención y RoPE en host |
| Parametros totales | 2B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 posiciones en la tabla RoPE; los ejemplos de thinking usan `--ctx 3072` |
| Tipos de cuantizacion | Pesos en 6 bits (W6/DXNN) y prefill INT8 (`prefill_s16/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de openbmb/MiniCPM5-2B) |
| Formato de pesos | Grafos DXNN (`graphs/`, `prefill_s16/`), pack con `tokenizer.json`, tablas BF16/FP32 auxiliares (`pack/down_wt.bf16`, `pack/balanced_prefill.f32`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 2B parámetros. Esta distribución no vuelve a entrenar nada: convierte los pesos a 6 bits y los compila a grafos DXNN ejecutables en la DX-M1. La partición de cómputo está documentada por el autor: la NPU asume proyecciones, LM head, FFN fusionada en 41 de 42 capas y el prefill INT8 de 16 tokens; el host ejecuta embeddings, normas, RoPE, atención y muestreo. La capa 7 es la excepción: ejecuta dos proyecciones INT8 con columnas en host a partir de `pack/down_wt.bf16`, lo que requiere `dx-open-runtime` v0.1.2 o posterior.

El runtime de referencia es `dx-open-runtime` v0.5.0 (Rust, compilado con `--release --locked`) sobre Linux con el driver `dxm1-open`. El pack incluye `pack/tokenizer.json` para codificar prompts y una tabla `pack/balanced_prefill.f32` para el prefill. No se documentan en la información disponible detalles sobre los datos de entrenamiento del modelo base, la composición del dataset ni la existencia de fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy verificada (128 tokens sobre prompts de WikiText-2).
- Razonamiento en modo "thinking": el autor reporta 6 de 7 aciertos en ítems con thinking activado, igual que el modelo en BF16, usando `--ctx 3072`.
- Capacidad de respuesta a preguntas verificada: 25 de 33 aciertos, idéntico al modelo en BF16.
- Prefill INT8 de 16 tokens con LLM head y FFN en NPU.
- Ejecución en NPU de borde DX-M1 con 18,0 tok/s de decodificación y TTFT de 894 ms.
- Soporte de contexto extenso hasta 8.192 posiciones según la tabla RoPE empaquetada.
- Idiomas, tool calling, agentes y capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en la NPU DX-M1 (3,41 GiB de memoria NPU) y decodifica a 18 tok/s, suficiente para un asistente conversacional en un equipo sin GPU dedicada.
- Clasificación y resumen de documentos cortos en el borde: el prefill INT8 de 16 tokens y el TTFT de 894 ms permiten procesar prompts de hasta ~128 tokens con baja latencia y sin salir del dispositivo.
- Enrutamiento de consultas en pipelines de IA locales: el modelo puede actuar como filtro semántico o clasificador previo a un modelo mayor, ejecutándose en la NPU mientras la CPU del host atiende la lógica de negocio.
- Preguntas y respuestas con modo thinking en entornos con requisitos de privacidad: los 6/7 aciertos en thinking y los 25/33 en answer check, iguales a BF16, indican que la cuantización a 6 bits no degrada tareas de razonamiento de corto alcance.
- Evaluación de calidad de cuantización W6: el pack publica métricas de KL (0,0146 en WikiText-2 y 0,0098 en chat) y top-1 (93,6% y 96,8%), lo que lo convierte en una referencia para comparar esquemas de cuantización en NPUs.
- Prototipado de decodificación especulativa o partición host-NPU: la arquitectura separa explícitamente atención en host y proyecciones en NPU, y sirve como base para medir cuellos de botella de latencia en sistemas heterogéneos.
- Despliegue en Linux con `dx-open-runtime`: el comando documentado (`dx_open_llm --pack ... --graphs ... --prefill ... --ids prompt.ids --ctx 1024 --max-new 128 --threads 6`) permite reproducir la inferencia en un M.2 PCIe 3.0 x4 sobre Ryzen 5 9600X.

## Benchmarks y rendimiento

Medidas del autor en DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, ≤ 70 °C, prompt de 128 tokens de WikiText-2 + 128 tokens greedy (media de 2 ejecuciones, firmware 2.8.1, `dx-open-runtime` v0.5.0). KL post-prompt y respuestas: firmware 2.7.6, `dx-open-runtime` commit `84364fd`.

| Metrica | Valor |
|---|---:|
| Decode | 18,0 tok/s (55,65 ms/tok) |
| TTFT | 894 ms |
| Memoria NPU | 3,41 GiB (143 grafos de decode, 168 de prompt; ficheros: 3,45 GiB) |
| WikiText-2 KL / top-1 | 0,0146 / 93,6% |
| Chat KL / top-1 | 0,0098 / 96,8% |
| Answer check | 25/33 (BF16: 25/33); thinking on 6/7 (BF16: 6/7) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las comparaciones detalladas y la partición host están en el fichero `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM en NPU: 3,41 GiB de memoria NPU ocupada, con 3,45 GiB de ficheros en disco (168 grafos de prompt + 143 de decode).
- Acelerador recomendado: DEEPX DX-M1 en formato M.2 PCIe 3.0 x4, con firmware 2.8.1 (o 2.7.6 para las métricas de KL) y driver `dxm1-open`.
- CPU host: Ryzen 5 9600X en las mediciones publicadas; el comando de referencia usa `--threads 6`.
- GPU consumer: no aplica; el pack está compilado para DX-M1 y no se documenta ejecución en GPU.
- Sistemas operativos: Linux con `dxm1-open` y `dx-open-runtime` v0.5.0; también se requiere `tokenizers<1` para codificar prompts.
- Temperatura: las medidas se tomaron a ≤ 70 °C.
- Latencia y throughput: 55,65 ms por token en decode (18,0 tok/s) y 894 ms de TTFT con prompt de 128 tokens.
- Opciones de despliegue: `dx_open_llm` (binario Rust de `dx-open-runtime`) con `--pack`, `--graphs`, `--prefill`, `--ctx`, `--max-new`, `--threads`, `--fast` y `--spin-us`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-DEEPX (este) | 2B (W6/DXNN) | 8.192 posiciones (RoPE) | 18,0 tok/s en DX-M1; KL 0,0146 en WikiText-2 | Apache 2.0 | Hugging Face, runtime abierto |
| openbmb/MiniCPM5-2B (BF16) | 2B | No disponible | Referencia del propio autor: mismo answer check (25/33) y thinking (6/7) | Apache 2.0 | Hugging Face |
| Alternativas en NPU de borde (mismo formato DXNN) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos comparables empaquetados para DX-M1 ni de sus cifras de rendimiento. La única comparación publicada es contra el modelo base MiniCPM5-2B en BF16, que coincide en las métricas de calidad (answer check 25/33 y thinking 6/7) pero no se documenta en throughput en esta información.

## Limitaciones y advertencias

- Sesgos: no disponible. Al tratarse de una cuantización del modelo base, hereda los sesgos de openbmb/MiniCPM5-2B.
- Alucinación: el modelo base es de 2B parámetros y no se documentan evaluaciones de alucinación; el uso en producción debe contemplar verificación de salidas.
- Idioma: no se listan idiomas soportados en la información disponible, por lo que no se puede confirmar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 heredada de openbmb/MiniCPM5-2B, con NOTICE adicional; es un proyecto comunitario independiente y no está afiliado ni patrocinado por DEEPX Co., Ltd.
- Dependencias de runtime: requiere Linux con `dxm1-open`, `dx-open-runtime` v0.5.0 (v0.1.2 o posterior por la capa 7), firmware 2.8.1 y `tokenizers<1`; la inferencia no es portable fuera de DX-M1.
- Contexto limitado: la tabla RoPE cubre 8.192 posiciones y los ejemplos de thinking se ejecutan con `--ctx 3072`, por debajo del máximo.
- Versiones fijas: las métricas de KL y respuestas corresponden a firmware 2.7.6 y runtime `84364fd`, mientras que decode y TTFT usan firmware 2.8.1 y v0.5.0; mezclar versiones puede alterar resultados.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 14 de diciembre de 2026; la madurez del empaquetado es baja.
- Veinte grafos de capa: la FFN fusionada cubre 41 de 42 capas, de modo que existe una capa con tratamiento distinto que puede afectar al rendimiento si se modifica el pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-DEEPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver `dxm1-open`: https://github.com/XylolabsInc/dx-open-driver
- Benchmark detallado: `BENCHMARKS.md` (en el repositorio del modelo)
- Logotipos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Licencia: `LICENSE` y `NOTICE` (en el repositorio del modelo)
