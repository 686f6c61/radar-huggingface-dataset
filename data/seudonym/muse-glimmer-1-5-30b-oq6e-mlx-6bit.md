# seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit es una cuantización de precisión mixta en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario seudonym a partir del checkpoint base de Meta (meta-models/Muse-Glimmer-1.5-30B). El paquete cuantiza el bloque de lenguaje a 6,70 bits por peso (esquema `oQ6e`, `group_size=64` con escalas en `bfloat16`) mientras mantiene la torre de visión completa en `bfloat16` sin cuantizar, lo que lo hace adecuado para inferencia local en Apple Silicon con el framework MLX y la librería mlx-vlm.

El modelo resuelve el problema de ejecutar un modelo de 30B con capacidades de visión, tool calling y razonamiento en hardware de consumo de Apple sin degradar de forma apreciable la calidad respecto al BF16 original: el autor reporta una divergencia KL de 0,0135 sobre vocabulario completo (202K tokens) y un 97,24 % de coincidencia top-1. Su relevancia actual radica en que combina cuantización casi sin pérdida con decodificación especulativa (DFlash-2) para alcanzar velocidades de decodificación de decenas de tokens por segundo en un portátil o estación de trabajo con Apple M5 Max.

La ficha describe el checkpoint cuantizado, no el modelo base: los datos de arquitectura y entrenamiento del modelo original no están detallados en la información disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + torre de visión ViT-G/14 Perception Encoder); detalles del LLM no disponibles |
| Parametros totales | 30B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas de recuperación a 32K y 64K) |
| Tipos de cuantizacion | MLX `oQ6e` de precisión mixta: 6,70 bpw en el LLM, `group_size=64`, escalas `bfloat16`; `lm_head` y 32 proyecciones de alta sensibilidad promovidas a 8 bits; torre de visión completa en `bfloat16` |
| Idiomas soportados | no disponible (la model card menciona evaluación multilingüe en 8 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento (PTQ) del modelo base Muse-Glimmer-1.5-30B de Meta, realizada con la herramienta oMLX 0.8.7. El proceso emplea una matriz de importancia `oqe_code_multilingual` de 128 × 512 aplicada a las 416 capas lineales (416/416 aplicadas, 0 discrepancias) y una asignación de sensibilidad por capa en BF16 sobre 52 capas que promueve `lm_head` y 32 proyecciones de mayor sensibilidad a 8 bits con `group_size=64`. La torre de visión, un Perception Encoder ViT-G/14 de aproximadamente 1,8B de parámetros y 3,84 GB, se mantiene íntegramente en `bfloat16` (`vision_tower`, `vision_adapter`, `vision_projection`), de modo que no hay pérdida de cuantización en la parte visual.

No se dispone de información sobre la arquitectura interna del LLM base (tipo de atención, número de capas, si es denso o MoE), ni sobre los datos de entrenamiento, número de tokens, composición del dataset o si hubo RLHF/DPO. La model card menciona etiquetas de decodificación especulativa (`dflash`, `dflash2`) y un perfil de esfuerzo de razonamiento (`reasoning_effort`) con valores `low` y `high`, así como etiquetas think en el modelo base, pero no se detalla su implementación.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con control de esfuerzo de razonamiento (`reasoning_effort: "low"` o `"high"`).
- Generación de código: evaluado en LiveCodeBench v6 y HumanEval/HumanEval+.
- Razonamiento matemático: evaluado en MATH-500 y AIME 2026.
- Comprensión de imagen y texto (pipeline `image-text-to-text`): capturas de pantalla, gráficos y OCR, con torre de visión en BF16 sin cuantizar.
- Soporte de tool calling y flujos agénticos de múltiples pasos (la model card cita pruebas ATEM v2 de 20 casos y turnos agénticos con caché KV caliente).
- Capacidades multilingües: la evaluación de cuantización incluye predicciones en 8 idiomas.
- Recuperación de contexto largo: pruebas de recall a 32K y 64K.
- Decodificación especulativa mediante un drafter DFlash-2 emparejado (repo separado de 1,87 GB).

## Casos de uso

- Asistente de código local en Apple Silicon: el modelo puede generar y completar código en un flujo de trabajo de desarrollo integrado en el IDE, con una tasa de acierto de 92,07 % en HumanEval+ y 72,57 % en LiveCodeBench v6, ejecutándose íntegramente en un equipo con Apple M5 Max y 128 GB de memoria unificada.
- Atención al cliente multimodal: al aceptar entrada de imagen y texto, puede procesar capturas de pantalla de errores o facturas junto con la consulta del usuario, manteniendo conversaciones multi-turno con caché KV caliente (0,43 s de TTFT en turnos agénticos de 20,5K tokens).
- Análisis de documentos y OCR: la torre de visión en BF16 preserva la calidad en capturas, gráficos y texto escaneado, lo que lo hace apto para extracción de datos de documentos sin pérdida de cuantización visual.
- Agentes con tool calling: el soporte de llamadas a funciones y razonamiento multi-paso permite construir agentes que consulten APIs o bases de datos; la model card reporta 108/122 (88,5 %) en una suite de 5 pilares con `reasoning_effort: "low"`.
- Resolución de problemas matemáticos y STEM: con 98,6 % en MATH-500 y 86,67 % en AIME 2026, es adecuado para tutores o asistentes de análisis cuantitativo en entornos educativos o de investigación.
- Prototipado rápido de aplicaciones de IA en macOS: al estar en formato MLX y caber en memoria unificada de un equipo de gama alta, permite iterar localmente sin depender de APIs en la nube ni de GPUs dedicadas.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia casi sin pérdida (KLD 0,0135) para medir el impacto de cuantizaciones más agresivas como QAD-INT4 en pipelines de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| LiveCodeBench v6 (175 problemas) | Pass@1 | 72,57 % |
| HumanEval (EvalPlus v0.1.10) | Pass@1 | 97,56 % |
| HumanEval+ (EvalPlus v0.1.10) | Pass@1 | 92,07 % |
| MATH-500 | Pass@1 | 98,6 % |
| AIME 2026 (MathArena) | Pass@1 | 86,67 % |

Métricas adicionales de calidad de cuantización y rendimiento reportadas en la model card:

| Metrica | Valor |
|---|---|
| Divergencia KL vs. BF16 (vocabulario completo, 7.496 tokens) | 0,0135 |
| Coincidencia top-1 vs. BF16 | 97,24 % |
| Recall top-5 vs. BF16 | 99,94 % |
| Delta de perplejidad vs. BF16 | +0,56 % |
| Suite STEM de 95 ítems | 79/95 (83,2 %) |
| Suite de 5 pilares de 122 ítems (`low` effort) | 108/122 (88,5 %) |
| Prefill en frío de 20,6K tokens (Apple M5 Max) | 998 tok/s (20,6 s) |
| Decodificación greedy media con DFlash-2 | 75,4 tok/s |
| Turnos agénticos con KV caliente de 20,5K tokens | 71,8–73,5 tok/s (0,43 s TTFT) |
| Aceleración greedy con drafter DFlash-2 | 2,69× |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 27,2 GB en disco; la model card indica 27,17 GB de pesos (unos 29,1 GB combinados con el drafter DFlash-2 de 1,87 GB). La memoria en ejecución será algo superior a esa cifra por la caché KV y los buffers de inferencia.
- GPU recomendadas: el checkpoint está orientado a Apple Silicon (etiquetas `apple-silicon`, `apple-m5`); las mediciones se hicieron en un Apple M5 Max con 128 GB de memoria unificada. No hay datos de rendimiento para GPUs NVIDIA o AMD.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB de VRAM en su formato MLX actual; requiere un equipo Apple con al menos 32 GB de memoria unificada (estimación orientativa, no confirmada en la información disponible).
- Opciones de despliegue: framework MLX y librería mlx-vlm (oMLX 0.8.7 para la cuantización y ejecución); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 998 tok/s de prefill en frío (20,6K tokens), 75,4 tok/s de decodificación greedy media con DFlash-2, 0,43 s de TTFT en caché KV caliente de 20,5K tokens; decodificación muestreada de 58,0 tok/s en código y 36,6–37,8 tok/s en prosa.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Vision | Licencia | Notas |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit (este) | 30B | MLX `oQ6e` 6,70 bpw | 27,17 GB | BF16 completa | Apache 2.0 | KLD 0,0135; 108/122 en suite de 5 pilares |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 30B | MLX 4 bits | 17,40 GB | PTQ 4/8 bits | Apache 2.0 | KLD 0,1454; 97/122 en suite de 5 pilares; más rápido (90,4 tok/s agéntico) |
| Muse-Glimmer-1.5-30B (base, Meta) | 30B | BF16 | no disponible | BF16 | Apache 2.0 | Referencia de calidad; mayor tamaño y requisitos de memoria |

No se dispone de información sobre otros modelos comparables de otros autores o familias en la documentación proporcionada.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben interpretarse con cautela.
- El recuento de parámetros de 30B proviene del nombre del modelo base y no está verificado; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- No se dispone de información sobre sesgos del modelo base, riesgo de alucinación ni limitaciones idiomáticas específicas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Meta por si imponen restricciones adicionales.
- El checkpoint está diseñado exclusivamente para el ecosistema MLX en Apple Silicon; no hay garantía de funcionamiento en otros backends.
- La longitud de contexto no está especificada; las pruebas de recall a 32K y 64K sugieren soporte de contextos largos, pero no se confirma el máximo.
- El rendimiento depende del drafter DFlash-2 emparejado; sin él, la velocidad de decodificación será menor.
- El modelo base emplea etiquetas think y un parámetro `reasoning_effort`; un uso incorrecto de estos controles puede degradar la calidad o la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5 30B MLX + DFlash-2: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Drafter DFlash-2: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Hermano 4 bits: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Paper Perception Encoder (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
