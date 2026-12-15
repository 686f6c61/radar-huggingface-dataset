# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8 es una cuantizacion en bloque de punto flotante (block floating point, BFP) de Qwen/Qwen2.5-14B, empaquetada en tiles nativos de Tensix para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo no es un entrenamiento nuevo: es una conversion de pesos del transformer denso de 14 000 millones de parametros de Qwen2.5 a formatos bfloat8_b y bfloat4_b, con el resto de tensores en bf16, lista para el runtime tensix-runner.

La relevancia de esta ficha es acotada: no compite con cuantizaciones GGUF o AWQ orientadas a GPU, sino que cubre el nicho de despliegue de Qwen2.5-14B sobre hardware Tenstorrent. El autor publica dos variantes empaquetadas: BFP8 (atencion y MLP en bfloat8_b, resto bf16, 17,161 GB, KL medio 0,00178 frente a BF16) y BFP4 (gate y up del MLP en bfloat4_b, atencion y down del MLP en bfloat8_b, resto bf16, 13,764 GB, KL medio 0,08835). El modelo base es un transformer autoregresivo con 14B de parametros, ventana de contexto de 131 072 tokens segun la documentacion de Qwen2.5, y licencia Apache 2.0.

Al ser una version preentrenada sin ajuste de instrucciones, el uso esperado es continuacion de texto o como base para fine-tuning posterior, no como asistente conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B), pesos empaquetados en tiles Tensix con cuantizacion block floating point |
| Parametros totales | 14B (heredados del modelo base Qwen/Qwen2.5-14B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131 072 tokens (según Qwen2.5-14B; no verificado en esta model card) |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4) en block floating point, resto bf16 |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card); el modelo base Qwen2.5 soporta multiples idiomas, pero esta ficha solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (carpetas `bfp8-packed/` y `bfp4-packed/`); desempaquetables a rejilla BF16 safetensors para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B, un transformer denso de 14 000 millones de parametros desarrollado por el equipo Qwen (Alibaba). No se ha realizado ningun entrenamiento adicional en esta publicacion: se trata de una cuantizacion post-entrenamiento (PTQ) en formato block floating point, con dos configuraciones de precision mixta. En la variante BFP8, las capas de atencion y MLP usan bfloat8_b mientras el resto de tensores permanece en bf16. En la variante BFP4, las proyecciones gate y up del MLP usan bfloat4_b, la atencion y la proyeccion down del MLP usan bfloat8_b, y el resto queda en bf16.

Los pesos se almacenan empaquetados en tiles nativos de Tensix (formato propietario de Tenstorrent), lo que permite cargarlos directamente en Wormhole y Blackhole mediante tensix-runner (commit `e4361257` o posterior). La conversion se realiza con la herramienta tensix-bfp-gptq, que tambien permite desempaquetar a una rejilla BF16 safetensors compatible con Transformers. La fidelidad numerica se reporta como KL medio frente a BF16 sobre 8 184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,00178 para BFP8 y 0,08835 para BFP4.

## Capacidades

- Generacion de texto autoregresiva (modelo preentrenado, sin ajuste de instrucciones).
- Continuacion de texto y completado de prompts largos.
- Capacidad multilingue heredada del modelo base Qwen2.5-14B, aunque la model card solo declara ingles.
- Razonamiento, codigo y matematicas heredados del modelo base (no verificados en esta ficha).
- No incluye tool calling ni function calling de forma nativa en esta version preentrenada.
- No incluye modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue de Qwen2.5-14B en placas Blackhole (por ejemplo TT-QuietBox 2) usando tensix-runner, con 2 693 tok/s de prefill pp512 y 18,0 tok/s de decode tg128 en una sola chip a batch 1.
- Investigacion de cuantizacion block floating point: comparar la fidelidad numerica de BFP8 (KL 0,00178) y BFP4 (KL 0,08835) frente a BF16 sobre el mismo modelo base.
- Evaluacion de hardware alternativo a GPU: medir latencia, throughput y consumo (62,9 W en decode con BFP8 en Blackhole) para justificar o descartar NPUs en un pipeline de produccion.
- Base para fine-tuning posterior: desempaquetar la rejilla BF16 con tensix-bfp-gptq y continuar el entrenamiento o aplicar SFT/DPO en GPU, aprovechando la licencia Apache 2.0.
- Generacion de texto en entornos con restricciones de memoria: la variante BFP4 ocupa 13,764 GB frente a los 17,161 GB de BFP8, lo que permite ajustar el modelo en configuraciones de NPU con menos memoria disponible.
- Benchmarking de runtimes: usar el modelo como carga de trabajo de referencia para validar versiones de TT-NN, KMD y firmware (la model card cita TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0).
- Validacion de equivalencia numerica: comparar 32 tokens greedy generados en dispositivo con la salida de Transformers sobre los mismos pesos, y verificar PCC >= 0,99995 en las capas 0, 24 y 47.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), una chip de una placa p300c, batch 1, decode trazado sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner `5fd3503` sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0):

| Metrica | BFP8 packed |
|---|---:|
| Prefill pp512 (tok/s) | 2 693 |
| Primer token con prompt de 512 tokens (ms) | 190,1 |
| Decode tg128 (tok/s) | 18,0 |
| Decode a profundidad 4096 (tok/s) | 16,7 |
| Consumo en decode (W) | 62,9 |

Fidelidad numerica frente a BF16 (KL medio sobre 8 184 posiciones de ingles y coreano):

| Variante | Tamano (GB) | KL medio a BF16 |
|---|---:|---:|
| BFP4 packed | 13,764 | 0,08835 |
| BFP8 packed | 17,161 | 0,00178 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo se ejecuta en NPU Tenstorrent, no en GPU. El tamano en disco es de 17,161 GB (BFP8) y 13,764 GB (BFP4).
- Hardware compatible: NPUs Tenstorrent Wormhole y Blackhole; los datos de rendimiento publicados corresponden a una chip Blackhole de una placa p300c (TT-QuietBox 2).
- No cabe en GPU de consumo: los pesos estan empaquetados en tiles Tensix y no son cargables directamente en CUDA; para GPU habria que desempaquetar a rejilla BF16 safetensors (aproximadamente 28 GB en bf16) y usar Transformers o vLLM.
- Opciones de despliegue: tensix-runner (commit `e4361257` o posterior) sobre TT-NN; para GPU, desempaquetado con tensix-bfp-gptq y carga via Transformers.
- Latencia y throughput: prefill pp512 de 2 693 tok/s, primer token en 190,1 ms con prompt de 512 tokens, decode de 18,0 tok/s a batch 1 y 16,7 tok/s a profundidad 4096, con 62,9 W de consumo en decode (BFP8, Blackhole).
- Version de software requerida para reproducir los numeros: TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8 (este) | 14B | 131 072 (heredado) | Tiles Tensix BFP8/BFP4 | Apache 2.0 | Hugging Face, 118 descargas |
| Qwen/Qwen2.5-14B (base) | 14B | 131 072 | Safetensors BF16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Cuantizaciones GGUF/AWQ/GPTQ de Qwen2.5-14B | 14B | 131 072 | GGUF, AWQ, GPTQ | Apache 2.0 | Multiples repos en Hugging Face |

La diferencia clave frente a las alternativas es el backend: este modelo solo es directamente ejecutable en NPU Tenstorrent, mientras que el modelo base y sus cuantizaciones GGUF/AWQ/GPTQ estan orientados a GPU y CPU. No se dispone de datos de benchmarks comparativos con esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo preentrenado sin ajuste de instrucciones: no responde a instrucciones ni mantiene formato conversacional; requiere prompts de continuacion o fine-tuning.
- Idioma declarado: solo ingles en la model card, aunque el modelo base Qwen2.5-14B es multilingue; el soporte multilingue no esta verificado en esta cuantizacion.
- Dependencia de hardware propietario: los pesos estan empaquetados en tiles Tensix y requieren tensix-runner y NPUs Tenstorrent; no son directamente utilizables en GPU sin desempaquetado previo.
- Perdida de fidelidad en BFP4: el KL medio de 0,08835 frente a BF16 es aproximadamente 50 veces mayor que el de BFP8 (0,00178), lo que puede degradar tareas sensibles a la precision numerica.
- Riesgo de alucinacion heredado del modelo base Qwen2.5-14B, no mitigado por la cuantizacion.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K) publicados para esta version cuantizada.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de uso del hardware Tenstorrent y del runtime tensix-runner deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Commit de tensix-runner usado en los benchmarks: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md (ruta relativa citada en la model card)
