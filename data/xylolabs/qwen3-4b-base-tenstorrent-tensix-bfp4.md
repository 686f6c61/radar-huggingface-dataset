# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen
Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos del modelo base Qwen3-4B-Base (4.000 millones de parámetros, 36 capas, atención GQA con 32 cabezas de consulta y 8 de clave-valor) realizada por Xylolabs para ejecutarse sobre la arquitectura Tensix de Tenstorrent (aceleradores Blackhole y Wormhole) mediante el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`.

El paquete ofrece los pesos cuantizados en dos formatos de bloque de coma flotante (block-floating-point): `bfloat4_b` (carpeta `bfp4-packed/`, 3,607 GB empaquetados, KL medio de 0,04765 frente a BF16) y `bfloat8_b` (carpeta `bfp8-packed/`, 5,424 GB, KL medio de 0,00126). Ambos se almacenan como teselas de Tensix y se cargan directamente con tensix-runner, o bien se desempaquetan a BF16 con `tensix_bfp.packed unpack`.

Su relevancia es específica: permite ejecutar un modelo de 4B con contexto de 32.768 tokens sobre hardware Tenstorrent con consumo moderado (77,1 W y 0,616 J/token en una sola Blackhole p300c para la variante BFP4 en generación de 128 tokens) y con correspondencia codiciosa 32/32 frente a Transformers en configuraciones de 1, 2 y 4 chips. No es una cuantización portable a GPU NVIDIA/AMD de forma directa: el formato de teselas está acoplado al ecosistema Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 cabezas KV), 36 capas, qk layernorm; pesos almacenados como teselas Tensix cuantizadas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` (atención y MLP; resto de tensores en BF16) y `bfloat8_b` (atención y MLP; resto en BF16); empaquetados en teselas Tensix |
| Idiomas soportados | No disponible (la model card cita evaluación KL sobre posiciones de inglés y coreano; el modelo base Qwen3 se entrenó en 119 idiomas segun el material proporcionado) |
| Licencia | Apache 2.0 (heredada del modelo base; cambios documentados en `NOTICE`) |
| Formato de pesos | safetensors empaquetados como teselas Tensix (`bfp4-packed/`, `bfp8-packed/`), con opción de desempaquetado a BF16 |

## Arquitectura y entrenamiento
La arquitectura subyacente es Qwen3-4B-Base, un transformer causal denso de 4,0B parámetros totales (3,6B sin embeddings) con 36 capas y atención de consultas agrupadas (GQA) con 32 cabezas de consulta y 8 de clave-valor. El modelo base se preentrenó sobre 36 billones de tokens en 119 idiomas mediante un proceso en tres etapas: etapa 1 de modelado general del lenguaje, etapa 2 centrada en razonamiento STEM, código y razonamiento lógico, y etapa 3 de extensión de contexto hasta 32k tokens. Se aplicó qk layernorm y un ajuste de hiperparámetros guiado por estudios de ley de escala, con el learning rate scheduler y el tamaño de lote calibrados por separado para modelos densos y MoE.

Sobre ese modelo, Xylolabs aplica una cuantización de tipo block-floating-point con el proyecto `tensix-bfp-gptq` (aparentemente GPTQ sobre formatos bfp), cuantizando atención y MLP a `bfloat4_b` o `bfloat8_b` mientras el resto de tensores permanece en BF16. Cada formato se distribuye en su propia carpeta con pesos empaquetados como teselas Tensix. La fidelidad medida frente a BF16 es un KL medio de 0,04765 para BFP4 y 0,00126 para BFP8, calculado sobre 8.184 posiciones de texto plano en inglés y coreano. La decodificación codiciosa coincide con Transformers en 32 de 32 tokens en configuraciones de 1, 2 y 4 chips, con un PCC mínimo por capa de 0,999965.

## Capacidades
- Generación de texto en modo decoder causal con ventana de 32.768 tokens.
- Capacidad de razonamiento y conocimiento general heredada del preentrenamiento en tres etapas del base (STEM, código y razonamiento lógico), aunque al ser un modelo *Base* no incluye ajuste de instrucciones ni modo thinking.
- Capacidades multilingües derivadas del corpus base (119 idiomas según el material del upstream); no obstante, la validación publicada de la cuantización solo cubre inglés y coreano.
- Inferencia en hardware Tenstorrent: ejecución con tensix-runner (`v0.2.0` o superior) sobre Blackhole y, por la nomenclatura `tt-metal`/`ttnn`, también sobre Wormhole según las etiquetas del autor.
- Soporte de paralelismo tensorial entre chips (TP2 y TP4 con `FABRIC_1D_RING`), con decodificación trazada y batch 1 documentados.
- Compatibilidad con la librería `transformers` tras desempaquetar las teselas a BF16 mediante `python -m tensix_bfp.packed unpack`.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio; al ser un modelo Base, no hay alineación conversacional.

## Casos de uso
- Inferencia de borde en aceleradores Tenstorrent Blackhole: desplegar un modelo de 4B con contexto de 32k en una TT-QuietBox 2 con consumo de 77,1 W en BFP4 y 113,83 tokens/s de generación (tg128), adecuado cuando la restricción es térmica o energética, con 0,616 J/token.
- Sustitución de GPU en entornos con presupuesto de latencia definido: la variante BFP4 a 2 chips alcanza 154,94 tokens/s (tg128) y 170,69 tokens/s en estado estacionario, lo que permite atender cargas interactivas de chat con prompts largos (d4096 a 129,04 tokens/s).
- Clasificación y generación de texto en pipelines internos para idiomas distintos del inglés: el KL de 0,04765 en BFP4 y 0,00126 en BFP8 sobre posiciones en inglés y coreano respalda usos de resumen, etiquetado o generación asistida sin necesidad de recalibrar.
- Experimentación en modelos de razonamiento a pequeña escala: al derivar de la etapa 2 de Qwen3 (STEM y código), sirve para prototipar agentes de razonamiento o pruebas de cadena de pensamiento sobre hardware no NVIDIA, aceptando que el modelo no está instruido.
- Benchmarking y validación de cuantización block-floating-point: el repositorio publica `BENCHMARKS.md` con comparaciones directas frente a BF16, por lo que resulta útil como referencia para evaluar el impacto de bfloat4_b y bfloat8_b en redes de 4B.
- Investigación sobre paralelismo tensorial en mallas Tenstorrent: los datos de TP2 y TP4 con `FABRIC_1D_RING` permiten medir escalamiento (por ejemplo, el throughput en BFP4 pasa de 113,83 a 154,94 y cae a 146,73 tokens/s al ir de 1 a 2 y 4 chips) en experimentos de replicación y particionado.
- Evaluación de coste energético por token en centros de datos: las métricas en julios por token (0,616 en 1 chip BFP4, hasta 1,568 en 4 chips BFP8) permiten construir modelos de coste operativo y comparar con alternativas en GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible para esta cuantización. El autor sí publica métricas de fidelidad y de sistema:

| Metrica | bfp4-packed | bfp8-packed |
|---|---:|---:|
| Tamano empaquetado (GB) | 3,607 | 5,424 |
| KL medio frente a BF16 | 0,04765 | 0,00126 |
| PP512, 1 chip (tok/s) | 5.298,56 | 4.116,11 |
| TG128, 1 chip (tok/s) | 113,83 | 84,53 |
| PP512, 2 chips (tok/s) | 8.107,77 | 6.530,79 |
| TG128, 2 chips (tok/s) | 154,94 | 121,69 |
| PP512, 4 chips (tok/s) | 7.824,92 | 7.692,98 |
| TG128, 4 chips (tok/s) | 146,73 | 131,67 |
| Consumo, 1 chip (W) | 77,1 | 80,9 |
| Energia por token, 1 chip (J/tok) | 0,616 | 0,913 |

Condiciones declaradas: Blackhole p300c, 180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`; correspondencia codiciosa 32/32 frente a Transformers en 1, 2 y 4 chips, con PCC mínimo por capa de 0,999965.

## Requisitos de hardware
- VRAM/hardware objetivo: el modelo está pensado para dispositivos Tenstorrent Tensix (Blackhole p300c; por etiquetas también Wormhole). No se declara un requisito de VRAM en GPU convencional.
- Tamaño empaquetado en disco: 3,607 GB para `bfp4-packed/` y 5,424 GB para `bfp8-packed/`; el repositorio completo ocupa 7,5 GB.
- GPU recomendadas: no disponibles para ejecución nativa de estas teselas. Para usarlo en GPU habría que desempaquetar los pesos a BF16 (con `tensix_bfp.packed unpack`) y perder las ventajas de compresión del formato.
- Consumo y escalabilidad: 1 chip a 77,1 W (BFP4) y 80,9 W (BFP8); 2 chips a 128,9 W y 135,6 W; 4 chips a 204,1 W y 225,5 W.
- Latencia y throughput: 113,83 tokens/s de generación (TG128) en 1 chip con BFP4, hasta 154,94 tokens/s con 2 chips; prefill de 5.298,56 tok/s (PP512) en 1 chip.
- Opciones de despliegue: `tensix-runner` (`v0.2.0` o superior) y `tensix-bfp-gptq` para desempaquetado; no se documenta integración con vLLM, llama.cpp ni Ollama, y la ejecución en TGI no está indicada.
- Requiere `ttnn` 0.83.0 y la pila `tt-metal`/`tt-forge` para el camino nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Motor/hardware | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (BFP4/BFP8 Tensix) | 4,0B | 32.768 | Tenstorrent Blackhole/Wormhole | Apache 2.0 | Teselas Tensix bfp4_b / bfp8_b |
| Qwen/Qwen3-4B-Base | 4,0B | 32.768 | GPU CPUs, transformers | Apache 2.0 | safetensors BF16 |
| Cuantizaciones GGUF de Qwen3-4B | 4,0B | 32.768 | llama.cpp, Ollama | Apache 2.0 (según base) | GGUF Q4/Q8 |
| Cuantizaciones GPTQ/AWQ de Qwen3-4B | 4,0B | 32.768 | vLLM, TGI | Apache 2.0 (según base) | safetensors cuantizado |

Los datos de rendimiento de las filas comparativas no están disponibles en la información proporcionada. Las únicas cifras verificables son las de esta cuantización en Tenstorrent.

## Limitaciones y advertencias
- Es un modelo *Base*: no está ajustado a instrucciones ni conversacional, por lo que no soporta de forma fiable formato de chat, tool calling ni razonamiento guiado.
- Exclusividad de hardware: los pesos están en teselas Tensix y no son consumibles por transformers, vLLM o llama.cpp sin un paso previo de desempaquetado a BF16, que anula la cuantización.
- La cuantización BFP4 implica pérdida de calidad medible (KL medio 0,04765 frente a 0,00126 en BFP8); para tareas sensibles a la precisión se recomienda BFP8.
- La evaluación de KL solo cubre 8.184 posiciones de inglés y coreano, y la coincidencia 32/32 de decodificación codiciosa es una prueba muy limitada; no hay datos de benchmarks generales publicados.
- No se documentan sesgos; al derivar de Qwen3-4B-Base, hereda los sesgos del corpus base en 119 idiomas, sin evaluación específica disponible.
- Riesgo de alucinación típico de un modelo de 4B sin alineación; en producción debe combinarse con verificación externa o prompting estructurado.
- El escalado a 4 chips no mejora el throughput en generación (146,73 frente a 154,94 tokens/s en 2 chips en BFP4) y empeora la energía por token (1,270 frente a 0,616 J/token), por lo que TP4 no es eficiente en estas cargas.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de `LICENSE` y `NOTICE`.
- Requiere versiones concretas (`ttnn 0.83.0`, `tensix-runner >= 0.2.0`) y las mediciones se hicieron con snapshots del código de diciembre de 2026; cambios posteriores en las herramientas pueden alterar el rendimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- README upstream del base: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper citado en las etiquetas: https://arxiv.org/abs/2505.09388
