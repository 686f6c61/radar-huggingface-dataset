# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix es una version cuantizada del modelo base Qwen3-8B-Base de Alibaba Qwen, publicada por Xylolabs y adaptada especificamente para la ejecucion en aceleradores Tenstorrent de arquitectura Tensix (chips Blackhole y Wormhole). El modelo conserva la arquitectura Transformer causal densa del original (8.2B parametros totales, 6.95B sin embeddings, 36 capas, GQA con 32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens, pero sus pesos se almacenan en formato de tiles Tensix con cuantizacion de bloque en punto flotante (`bfloat4_b` y `bfloat8_b`) en lugar de safetensors BF16 convencionales.

La relevancia de esta variante es de infraestructura: permite desplegar un modelo de 8B en hardware Tenstorrent con un consumo energetico medido de 83,9 W por chip en el formato de 4 bits, con una fidelidad frente a BF16 muy alta (KL media de 0,04163 para `bfp4-packed` y 0,00161 para `bfp8-packed` sobre 8.184 posiciones de texto en ingles y coreano). No es un modelo nuevo ni afinado: es un artefacto de cuantizacion y empaquetado orientado a `tt-metal`, `ttnn` y `tt-forge`, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32 cabezas Q / 8 KV |
| Parametros totales | 8.2B (6.95B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` (atencion y MLP) y `bfloat8_b` (atencion y MLP), ambos en tiles Tensix; resto de tensores en BF16 |
| Idiomas soportados | no disponibles en la ficha; el modelo base Qwen3 se entrena sobre 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`), no safetensors estandar |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-8B-Base, es un Transformer causal denso con 36 capas, atencion con query-key layernorm y GQA (32 cabezas de consulta, 8 de clave/valor). Segun la documentacion del modelo base, Qwen3 se preentrena sobre 36 billones de tokens en 119 idiomas en tres etapas: la primera centrada en modelado de lenguaje general y conocimiento, la segunda en razonamiento (STEM, codigo, logica) y la tercera en comprension de contexto largo, extendiendo las secuencias de entrenamiento hasta 32k tokens. El ajuste de hiperparametros se guio por estudios de scaling law.

Sobre esa base, Xylolabs aplica una cuantizacion de bloque en punto flotante (block-floating-point) especifica para la unidad Tensix, con dos variantes: `bfloat4_b` para atencion y MLP (6,404 GB empaquetados) y `bfloat8_b` para las mismas capas (9,877 GB empaquetados), manteniendo el resto de tensores en BF16. El proceso se documenta en el repositorio `tensix-bfp-gptq` y se valida con metricas de divergencia KL frente a BF16, ademas de comprobar que la decodificacion greedy coincide con Transformers en 32 de 32 tokens. No se menciona RLHF, DPO ni ningun ajuste posterior al preentrenamiento del modelo base.

## Capacidades

- Generacion de texto autoregresiva en modo causal, con ventana de contexto de 32.768 tokens.
- Modelo base sin instrucciones: no incorpora un modo chat o de razonamiento explicito; su uso esperado es como punto de partida para ajuste o para tareas de continuacion de texto.
- Capacidad multilingue heredada de Qwen3 (119 idiomas segun el modelo base), aunque la validacion de cuantizacion solo cubre posiciones en ingles y coreano.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en esta variante.
- No se documentan capacidades de vision, audio ni modo de pensamiento.
- Ejecucion optimizada para decodificacion trazada (traced decode) en chips Tenstorrent Blackhole `p300c`.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en TT-QuietBox 2 o aceleradores Blackhole/Wormhole usando `tensix-runner`, aprovechando el bajo consumo (83,9 W por chip en `bfp4-packed`) para entornos con restricciones energeticas.
- Continuacion de texto y generacion de documentos largos: la ventana de 32.768 tokens permite procesar articulos, informes o contratos completos en una sola pasada, util para resumen o reescritura.
- Base para fine-tuning especifico de dominio: al ser un modelo base con licencia Apache 2.0 y pesos recuperables a BF16 mediante `tensix_bfp.packed unpack`, puede adaptarse a tareas verticales antes de recuantizar.
- Evaluacion comparativa de cuantizacion: el par `bfp4-packed`/`bfp8-packed` con KL documentada sirve para medir el impacto de la precision de bloque en tareas downstream.
- Prototipado de pipelines de generacion en entornos de investigacion: util para experimentar con modelos de 8B en placas Tenstorrent sin depender de GPU NVIDIA.
- Generacion de codigo y texto tecnico como modelo base: aunque no esta afinado para instrucciones, puede usarse en tareas de completado de codigo o documentacion tras un ajuste ligero.
- Servicio de inferencia de baja latencia por token en un solo chip: con 81 tok/s sostenidos en `bfp4-packed` a 1 chip, es adecuado para cargas interactivas moderadas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |

Fidelidad frente a BF16: KL media de 0,04163 (`bfp4-packed`) y 0,00161 (`bfp8-packed`) sobre 8.184 posiciones de texto en ingles y coreano. Las capas 0, 18 y 35 alcanzan PCC >= 0,999956 y >= 0,999991 respectivamente, y la decodificacion greedy coincide con Transformers en 32/32 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo se ejecuta en memoria de chip Tensix, no en GPU.
- Tamano en disco: 6,404 GB (`bfp4-packed`) y 9,877 GB (`bfp8-packed`), frente a los 13,8 GB del repositorio completo.
- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (probado en TT-QuietBox 2 con 1, 2 y 4 chips). No se documenta compatibilidad con Wormhole en la ficha.
- No cabe en GPU consumer ni en GPU NVIDIA: los pesos estan en formato de tiles Tensix y requieren el runtime `tt-metal`/`ttnn`.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- Latencia y throughput: 81,09 tok/s sostenidos con 1 chip en `bfp4-packed` (1,034 J/tok); 117,57 tok/s con 2 chips (1,207 J/tok). El escalado a 4 chips no mejora el decode sostenido (116,89 tok/s) y empeora la eficiencia energetica (1,937 J/tok).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base (original) | 8.2B | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen3-8B-Base-Tenstorrent-Tensix `bfp4-packed` | 8.2B | 32.768 | Tiles Tensix `bfloat4_b` | Apache 2.0 | Hugging Face |
| Qwen3-8B-Base-Tenstorrent-Tensix `bfp8-packed` | 8.2B | 32.768 | Tiles Tensix `bfloat8_b` | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar el rendimiento de tareas frente a otras variantes cuantizadas (GPTQ, AWQ, GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste instruccional: no responde de forma fiable a instrucciones ni mantiene formato de chat; requiere fine-tuning o uso como completador.
- La validacion de cuantizacion solo cubre 8.184 posiciones en ingles y coreano; el comportamiento en otros idiomas puede degradarse mas.
- Riesgo de alucinacion inherente a un modelo base de 8B sin alineacion.
- Dependencia total del ecosistema Tenstorrent: no es ejecutable en GPU NVIDIA, AMD ni CPU sin desempaquetar a BF16, lo que elimina la ventaja de tamano.
- El escalado a 4 chips no mejora el throughput de decode y reduce la eficiencia energetica.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de marcas y la dependencia de runtime especifico deben revisarse antes de produccion.
- El repositorio tiene 95 descargas y 0 likes en el momento de la consulta, lo que indica validacion limitada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (arXiv): https://arxiv.org/abs/2505.09388
