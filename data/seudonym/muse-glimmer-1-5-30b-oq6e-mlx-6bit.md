# seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit es una cuantizacion de precision mixta en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario seudonym a partir del checkpoint base de meta-models. El modelo original resuelve tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) combinando un encoder de vision con un decodificador de lenguaje de 30.000 millones de parametros, y esta version cuantizada lo adapta a Apple Silicon manteniendo el tower de vision en BF16 completo.

La cuantizacion `oQ6e` aplica una precision media de 6,70 bits por peso (bpw) al LLM, con `group_size=64` y escalas en bfloat16, calibrada con una matriz de importancia residente en BF16 y una asignacion de sensibilidad sobre 52 capas en oMLX 0.8.7. El resultado declarado es casi sin perdida frente a BF16: divergencia KL de 0,0135, 97,24 % de acuerdo top-1 y un incremento de perplejidad de solo +0,56 % sobre 7.496 predicciones retenidas.

Es relevante ahora porque permite ejecutar localmente en hardware Apple un modelo de 30B multimodal con vision, tool calling y decodificacion especulativa DFlash-2, con velocidades declaradas de 75,4 tok/s de decodificacion media en un M5 Max de 128 GB. Ocupa 27,2 GB en el repositorio y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision + decodificador de lenguaje), formato MLX; detalles internos no disponibles |
| Parametros totales | 30B (nominal segun el nombre del modelo y su base); encoder de vision ~1,8B ViT-G/14 Perception Encoder |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se evaluan ventanas de 20,5K a 64K en las pruebas del autor) |
| Tipos de cuantizacion | oQ6e: 6,70 bpw en el LLM, `group_size=64`, escalas bfloat16; lm_head y las 32 proyecciones mas sensibles en 8 bits; vision tower completa en BF16 |
| Idiomas soportados | no disponibles (el calibrador usa una matriz de importancia `oqe_code_multilingual` de 8 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), repo de 27,2 GB |

## Arquitectura y entrenamiento

La model card describe la cuantizacion, no el entrenamiento del modelo base. Se trata de una cuantizacion de precision mixta realizada con oMLX 0.8.7 sobre Muse-Glimmer-1.5-30B: calibracion con matriz de importancia `oqe_code_multilingual` de 128 x 512 aplicada a 416 de 416 capas lineales (0 desalineadas), y una asignacion de sensibilidad sobre 52 capas que promueve `lm_head` y las 32 proyecciones de mayor sensibilidad a 8 bits con `group_size=64`. El tower de vision —encoder Perception Encoder ViT-G/14 de aproximadamente 1,8B de parametros, con `vision_tower`, `vision_adapter` y `vision_projection`— se conserva integro en bfloat16, con 3,84 GB sin cuantizar.

El modelo es compatible con DFlash-2, un esquema de decodificacion especulativa con un drafter emparejado de 1,87 GB (`dflash_block_size: 16`, modo `adaptive`). El autor declara 4/4 de paridad exacta con la generacion greedy y una aceleracion greedy de 2,69x al emparejarlo con el drafter `Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni uso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con LiveCodeBench v6 de 72,57 % pass@1 y MATH-500 de 98,6 %.
- Generacion de codigo: HumanEval+ de 97,56 % pass@1 y 92,07 % en la variante mas estricta HumanEval+.
- Vision: entendimiento de imagen-texto a texto (pipeline `image-text-to-text`), con encoder ViT-G/14 orientado a capturas de pantalla, graficos y OCR.
- Tool calling y function calling, con soporte para turnos de agente y contexto de 20,5K en modo caliente (`:code`, muestreado).
- Modo de razonamiento configurable mediante `reasoning_effort` (`low`, `high`), con `low` recomendado como valor por defecto rapido.
- Multilingue: la calibracion cubre 8 idiomas, aunque la lista oficial de idiomas soportados no esta publicada.
- Decodificacion especulativa DFlash-2 opcional para acelerar la generacion greedy.
- Ejecucion local en Apple Silicon (etiquetas `apple-silicon`, `apple-m5`).

## Casos de uso

- Asistencia de programacion local en macOS: con HumanEval+ de 97,56 % y LiveCodeBench de 72,57 %, el modelo puede resolver problemas de codigo con bucles agenticos, y con DFlash-2 alcanza 75,4 tok/s de decodificacion media pocos segundos tras el prefill.
- Agentes con tool calling sobre contexto de 20,5K: los 71,8-73,5 tok/s con TTFT de 0,43 s en modo caliente encajan con flujos de agente que repiten llamadas a herramientas.
- Analisis de capturas de pantalla y documentacion escaneada: el tower de vision en BF16 completo evita la perdida de OCR y de lectura de graficos que introduce la cuantizacion en el encoder.
- Generacion de codigo en pipelines de CI/CD en estaciones macOS: el formato MLX y la licencia Apache 2.0 permiten integrarlo en herramientas internas sin dependencias de servidores GPU remotos.
- Razonamiento matematico y STEM: MATH-500 de 98,6 % y AIME 2026 de 86,67 % lo hacen util para resolucion de problemas paso a paso, con `reasoning_effort: "low"` como ajuste equilibrado.
- Prototipado de aplicaciones multimodales con `mlx-vlm`: el checkpoint se carga con la libreria MLX sin conversiones adicionales y se puede emparejar con el drafter DFlash-2 para reducir latencia.
- Evaluacion comparativa local: junto al dashboard StudioBench, sirve para reproducir pruebas de precision y rendimiento en Apple Silicon antes de elegir entre la variante de 6 bits y la de 4 bits.

## Benchmarks y rendimiento

Resultados oficiales declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| LiveCodeBench v6 (175 problemas, split release_v6) | Pass@1 | 72,57 % |
| HumanEval+ (EvalPlus v0.1.10, test) | Pass@1 | 97,56 % |
| HumanEval+ (EvalPlus v0.1.10, test) | HumanEval+ Pass@1 | 92,07 % |
| MATH-500 (test) | Pass@1 | 98,6 % |
| AIME 2026 (MathArena, train) | Pass@1 | 86,67 % |

Metricas internas declaradas en la model card:

| Metrica | Valor |
|---|---|
| Divergencia KL full-vocab (202K) frente a BF16 sobre 7.496 tokens | 0,0135 |
| Acuerdo top-1 con BF16 | 97,24 % |
| Recall top-5 con BF16 | 99,94 % |
| Delta de perplejidad frente a BF16 | +0,56 % |
| Suite STEM de 95 items | 79/95 (83,2 %) |
| Suite de 5 pilares de 122 items con `reasoning_effort: "low"` | 108/122 (88,5 %) |
| Prefill en frio de 20,6K tokens | 998 tok/s (20,6 s) |
| Decodificacion greedy corta/media | 75,4 tok/s |
| Turnos agenticos con KV caliente de 20,5K | 71,8-73,5 tok/s (0,43 s TTFT) |
| Aceleracion greedy con DFlash-2 | 2,69x |

## Requisitos de hardware

- Los pesos ocupan 27,17 GB (unos 29,1 GB junto con el drafter DFlash-2 de 1,87 GB); el repositorio completo son 27,2 GB.
- El autor prueba el modelo en un Apple M5 Max con 128 GB de memoria unificada y oMLX 0.8.7. No se publican requisitos minimos de memoria total.
- El formato es MLX, orientado a Apple Silicon (`apple-silicon`, `apple-m5`); no hay pesos GGUF ni safetensors estandar para GPUs NVIDIA o AMD.
- Opciones de despliegue: `mlx`, `mlx-vlm` y oMLX 0.8.7; vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato.
- Ajustes de rendimiento recomendados: `reasoning_effort: "low"` y decodificacion especulativa con DFlash-2 (`dflash_block_size: 16`, modo `adaptive`).
- Rendimiento declarado en M5 Max: 998 tok/s de prefill de 20,6K y 75,4 tok/s de decodificacion; en series largas de razonamiento sostenido baja a 40-54 tok/s.

## Comparativa con modelos similares

| Modelo | Peso en disco (+ drafter) | Precision del encoder de vision | KL frente a BF16 | Suite de 122 items (`low`) | Prefill 20,6K | Licencia |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit (este) | 27,17 GB (~29,1 GB) | BF16 completo (3,84 GB) | 0,0135 | 108/122 (88,5 %) | 998 tok/s | Apache 2.0 |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 17,40 GB (~18,1 GB) | PTQ 4/8 bits (`gs=32`) | 0,1454 | 97/122 (79,5 %) | 1.027 tok/s | Apache 2.0 |
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | no disponible (drafter 1,87 GB) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

Diferencia entre las dos variantes comparadas: McNemar 13-2 con p = 0,0074 a favor de la de 6 bits en la suite de 122 items; en la suite STEM de 95 items ambas empatan con 79/95 (p = 1,000).

## Limitaciones y advertencias

- Todos los benchmarks y metricas de rendimiento estan declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluacion independiente publicada.
- Los resultados de velocidad dependen de Apple M5 Max de 128 GB y oMLX 0.8.7; no hay datos de rendimiento en otras configuraciones de Apple Silicon.
- No es ejecutable en GPUs NVIDIA o AMD con los stacks habituales: solo MLX en Apple Silicon.
- La cuantizacion de 6,70 bpw introduce una divergencia no nula frente a BF16 (KL 0,0135, delta de perplejidad +0,56 %); en tareas de codigo largo o razonamiento extenso el delta puede acumularse.
- El modo `reasoning_effort: "high"` rindio peor que `low` en la suite de 122 items (103 frente a 108) por alcanzar el limite de pensamiento, y es 2,8 veces mas lento.
- No se publica la lista de idiomas soportados ni la longitud maxima de contexto.
- No se encontraron informacion sobre sesgos conocidos ni datos de entrenamiento del modelo base.
- Licencia Apache 2.0 permitida para uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base si existen requisitos adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5 30B MLX + DFlash-2: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Dashboard de benchmarks en Apple Silicon: https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Drafter DFlash-2 emparejado: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Variante de 4 bits: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Paper del Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper referenciado `arxiv:2609.19969` (etiqueta del repositorio): https://arxiv.org/abs/2609.19969
