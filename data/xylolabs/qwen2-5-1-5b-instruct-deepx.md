# Xylolabs/Qwen2.5-1.5B-Instruct-DEEPX

## Resumen

Qwen2.5-1.5B-Instruct-DEEPX es una compilación del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, empaquetada por Xylolabs como grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime abierto `dx-open-runtime`. No es un modelo entrenado desde cero, sino una cuantización y compilación específica para hardware de borde: las proyecciones lineales se cuantizan a 6 bits y la cabeza LM a 4 bits, de modo que la NPU ejecuta todas las proyecciones y el LM head, mientras que el host calcula embeddings, normalizaciones, RoPE, atención sobre la caché KV y el muestreo.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 1.5B parámetros en una NPU de bajo consumo (tarjeta M.2 DX-M1 sobre PCIe Gen3 x4) con un rendimiento medido de 25 tokens por segundo en decodificación y 611 ms hasta el primer token. El contexto está limitado a 1.024 tokens, lo que lo sitúa en el segmento de asistentes locales, automatización embebida y prototipado en dispositivos con NPU dedicada.

El repositorio ocupa 4,6 GB e incluye grafos de decodificación (103) y de prefill (112) en formato DXNN, además del tokenizador y los ficheros de escalas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), compilado a grafos DXNN para NPU DX-M1 |
| Parametros totales | 1,54 mil millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (límite impuesto por el runtime) |
| Tipos de cuantizacion | Proyecciones W6 (6 bits), LM head W4 (4 bits); grafos de prefill en INT8 |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Qwen2.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`.dxnn`) + `pack/tokenizer.json` + escalas `balanced_prefill.f32`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención completa, RoPE y normalización RMSNorm, entrenado por Alibaba Qwen con instrucciones y ajuste por preferencias. Esta distribución no reentrena ni modifica los pesos originales: Xylolabs aplica una cuantización post-entrenamiento específica para la NPU DX-M1 (proyecciones a 6 bits y LM head a 4 bits) y compila cada bloque feed-forward de cada capa como un grafo independiente.

La ejecución está dividida entre NPU y host. La NPU ejecuta todas las proyecciones lineales y el LM head; el host se encarga de los embeddings, las normalizaciones, la rotación posicional (RoPE), la atención sobre la caché KV y el muestreo. El prefill se realiza en bloques de 16 tokens mediante grafos INT8 separados (`prefill_s16/`), que leen sus escalas de `pack/balanced_prefill.f32`; sin la bandera `--prefill`, el prompt se procesa token a token con los grafos de decodificación. El grafo de decodificación ocupa 2,26 GiB en la tarjeta (103 grafos de decode y 112 de prompt).

## Capacidades

- Generación de texto en inglés y multilingüe heredada de Qwen2.5-1.5B-Instruct (idiomas exactos no disponibles en la model card).
- Razonamiento de instrucciones y conversación multi-turno dentro de la ventana de 1.024 tokens.
- Generación de código y matemáticas básicas, limitadas por el tamaño del modelo base (1.5B).
- No se documenta soporte de tool calling ni function calling en esta distribución.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.
- Ejecución en NPU de borde con cuantización W6/W4, orientada a despliegue local de baja latencia.

## Casos de uso

- Asistente local en dispositivos embebidos: el modelo corre íntegramente en una NPU DX-M1 de bajo consumo, con 25 tokens/s de decodificación, adecuado para interfaces de voz o texto en hardware sin GPU.
- Automatización industrial en el borde: clasificación y resumen de informes de sensores o registros de máquina en entornos donde no se permite enviar datos a la nube, aprovechando la ventana de 1.024 tokens para contextos cortos.
- Prototipado de pipelines de IA en NPU: el runtime `dx-open-runtime` y los grafos DXNN permiten validar flujos de inferencia cuantizada antes de portar modelos mayores.
- Chat de soporte de primer nivel con respuestas cortas: la evaluación de "answer check" obtiene 26/33 frente a 24/33 en BF16, lo que indica que la cuantización no degrada la calidad de respuesta en tareas de preguntas cortas.
- Generación de código asistida en entornos air-gapped: útil para autocompletado y explicaciones de fragmentos cortos, aunque limitado por el tamaño del modelo y el contexto de 1.024 tokens.
- Evaluación comparativa de cuantización: el repositorio publica métricas KL y top-1 frente a FP32 (0,0404 / 87,0% en WikiText-2 y 0,0222 / 95,2% en chat), lo que lo convierte en una referencia para estudiar el impacto de W6/W4 en NPU.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, con un prompt de 128 tokens de WikiText-2 y 128 tokens de salida greedy, media de 5 ejecuciones:

| Metrica | Valor |
|---|---|
| Decodificacion | 25,0 tokens/s (40,02 ms por token) |
| Tiempo hasta el primer token | 611 ms |
| Grafos en la tarjeta | 2,26 GiB (103 decode, 112 prompt) |
| WikiText-2 KL / top-1 vs FP32 (tras el prompt) | 0,0404 / 87,0% |
| Chat KL / top-1 vs FP32 (tras el prompt) | 0,0222 / 95,2% |
| Answer check | 26/33 (BF16: 24/33) |

La decodificación es 1,5 ms por token más rápida que los 41,5 ms publicados por DEEPX, aunque el tiempo hasta el primer token es más lento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con driver `dxm1-open` cargado en Linux.
- Memoria en la tarjeta: 2,26 GiB para los grafos de decode y prompt.
- Host: se ha validado con un Ryzen 5 9600X; el runtime usa 6 hilos (`--threads 6`) y opciones `--fast --spin-us 2000`.
- No cabe en GPU consumer porque el formato de pesos son grafos DXNN, no tensores estándar; no es ejecutable con llama.cpp, vLLM, Ollama ni TGI.
- Despliegue: compilar `dx_open_llm` desde `dx-open-runtime` (Rust, `cargo build --release`) y ejecutar con `--pack`, `--graphs`, `--prefill`, `--prefill-dir`, `--ctx 1024`.
- Latencia y throughput: 40,02 ms/token en decodificación y 611 ms de TTFT en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-DEEPX | 1,5B (W6/W4) | 1.024 tokens | 25 tok/s en DX-M1; KL 0,0404 WikiText-2 | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| Qwen2.5-1.5B-Instruct (original) | 1,5B (BF16) | 32.768 tokens (según model card original) | Answer check 24/33 en la comparación del autor | Apache 2.0 | Hugging Face, transformers/vLLM |
| Qwen2.5-1.5B-Instruct en llama.cpp Q4_K_M | 1,5B (4 bits) | según runtime | Comparado en BENCHMARKS.md del repositorio; valores no disponibles aquí | Apache 2.0 | GGUF en Hugging Face |

La diferencia principal frente a las alternativas es el hardware objetivo: esta distribución solo se ejecuta en NPU DX-M1, a cambio de un consumo mucho menor y de un rendimiento medido en ese dispositivo. Frente al modelo original en BF16, la cuantización W6/W4 mantiene un top-1 del 87,0% en WikiText-2 y mejora el answer check (26/33 frente a 24/33).

## Limitaciones y advertencias

- Contexto limitado a 1.024 tokens, muy por debajo de los 32.768 tokens del Qwen2.5-1.5B-Instruct original; no apto para documentos largos ni conversaciones extensas.
- Solo ejecutable en NPU DEEPX DX-M1 con el driver `dxm1-open` y el runtime `dx-open-runtime`; no hay soporte para GPU, CPU ni otros aceleradores.
- La cuantización W6/W4 introduce pérdida de precisión medible (KL 0,0404 en WikiText-2, top-1 87,0%).
- Riesgo de alucinación propio de un modelo de 1,5B parámetros; no se han publicado evaluaciones de sesgo ni de seguridad en la model card.
- Idiomas soportados no documentados en esta distribución; conviene validar el comportamiento multilingüe antes de usarla en producción.
- Licencia Apache 2.0 heredada del modelo base; el aviso de marcas indica que es un proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- El tiempo hasta el primer token (611 ms) es más lento que la referencia publicada por DEEPX, lo que puede afectar a aplicaciones interactivas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-1.5B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
