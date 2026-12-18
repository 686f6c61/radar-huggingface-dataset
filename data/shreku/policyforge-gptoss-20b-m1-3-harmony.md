# shreku/policyforge-gptoss-20b-m1-3-harmony

## Resumen

`shreku/policyforge-gptoss-20b-m1-3-harmony` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `unsloth/gpt-oss-20b-BF16` (20.000 millones de parámetros, licencia Apache-2.0). Lo desarrolla el usuario `shreku` como submission para la competición White Circle Halo Competition 2026, en la categoría de post-entrenamiento `ft-gpt-oss`, utilizando el framework Halo 1.3.0.

El adaptador resuelve un problema muy concreto: la compilación determinista de políticas escritas a funciones Python restringidas (`decide(case)`) verificables en un sandbox AST, además de recuperar la capacidad de tool calling en el formato Harmony del modelo base. Según la model card, el entrenamiento con SMPO (r=16, alpha=32) sobre un dataset de 801 filas en formato Harmony-native Variant D eleva la precisión en `dev-hard` de 24,43% a 39,43% (+15,00 pp, p=0,0125) y recupera el tool calling del 32,50% (M1-1) y 53,75% (M1-2) hasta el 86,25%–87,50%.

Es relevante porque documenta hallazgos técnicos reproducibles sobre el modelo GPT-OSS-20B: la no determinismo de la inferencia en MXFP4 (17,71 pp de varianza entre ejecuciones) frente a BF16 (0,00 pp), la necesidad de `attn_implementation: eager` y `reset_sinks=false` en Blackwell `sm_120`, y la importancia de preservar la etiqueta de canal `analysis` del formato Harmony.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (GPT-OSS-20B) con adaptador PEFT LoRA sobre `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | 20.000 millones (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | No disponible (no se indica si el base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor recomienda BF16 para evitar no determinismo de MXFP4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT adapter, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/gpt-oss-20b-BF16` (revisión fijada `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`) mediante PEFT LoRA con rango 16, `lora_alpha=32` y `lora_dropout=0.0`, aplicado a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`. El método de entrenamiento es SMPO dentro del framework White Circle Halo 1.3.0, con `reset_sinks=false` y atención eager en GPU Blackwell `sm_120`. Se entrenaron dos semillas (`s303` y `s101`) sobre un dataset de 801 filas en formato Harmony-native Variant D, con un 16% de llamadas a herramientas positivas con formato exacto de canal commentary en el token 0.

El autor documenta tres hallazgos técnicos relevantes: (1) la inferencia cuantizada en MXFP4 presenta una varianza de 17,71 pp entre ejecuciones en evaluación greedy, mientras que BF16 logra 0,00 pp de deriva; (2) en Blackwell `sm_120` es necesario usar `attn_implementation: eager` y `reset_sinks=false` para preservar los attention sinks aprendibles del modelo GPT-OSS; (3) eliminar la etiqueta de canal `analysis` del formato Harmony en el pipeline de recolección de datos hace colapsar el tool calling de 0,979 a 0,125 en la métrica de llamadas. El adaptador fijado en la revisión pre-cutoff tiene SHA-256 `941169ab26f0300c66e6ab78f27ee2c568c6a2f1a65ec9fb0ee76aa03bc4a916`.

## Capacidades

- Generación de texto en inglés con foco en compilación de políticas a código Python restringido y determinista.
- Tool calling en formato Harmony, con emisión de la etiqueta de canal `commentary` en el token 0 (47–48 de 48 llamadas correctas en `Tool-Use-80`).
- Razonamiento multi-paso para compilar enmiendas de política a funciones `decide(case)` verificables en sandbox AST.
- Verificación de ejecución: las funciones generadas se ejecutan en el sandbox determinista C1 del autor (`B1`).
- Retención de capacidades generales del modelo base (métrica `B6` macro: 81,03% frente a 78,00% del base).
- Capacidad multilingüe limitada al inglés (etiqueta `en`).
- No se declaran capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Compilación de políticas de negocio a código ejecutable: el adaptador convierte una política escrita en lenguaje natural y un esquema tipado de casos en una función Python `decide(case)` determinista, verificable en sandbox, lo que permite versionar y auditar cambios de política como si fueran código.
- CI/CD de políticas (Policy CI/CD): al compilar cada versión de política una sola vez sin ver registros de evaluación, el modelo encaja en pipelines donde cada cambio de política se valida automáticamente contra un conjunto de casos antes de desplegarse.
- Automatización de flujos con tool calling: gracias a la recuperación del formato Harmony en el token 0, puede integrarse en agentes que emiten llamadas a herramientas estructuradas en el canal `commentary`, con 86,25%–87,50% de precisión en `Tool-Use-80`.
- Evaluación de cumplimiento normativo: dado que el modelo genera funciones verificables y deterministas, es adecuado para escenarios donde se exige reproducibilidad exacta de la decisión (por ejemplo, reglas de elegibilidad o scoring de casos).
- Investigación en post-entrenamiento de modelos Harmony: el adaptador y su dataset de 801 filas sirven como referencia reproducible para estudiar cómo el ajuste fino afecta al tool calling y a los attention sinks en modelos GPT-OSS.
- Prototipado de asistentes de dominio restringido: para tareas de generación de texto en inglés con salida estructurada y verificación posterior, el modelo ofrece un equilibrio entre capacidad del base de 20B y bajo coste de adaptador (0,4 GB de repo).
- Benchmarking de cuantización: el hallazgo sobre la varianza de MXFP4 frente a BF16 permite usar este adaptador como caso de prueba para validar pipelines de inferencia deterministas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor | Notas |
|---|---|---|---|---|
| Complex Policy Amendment Compilation | PolicyForge dev-hard (J312 M1-3 s303) | accuracy | 39,43 | +15,00 pp significativo (p=0,0125) frente a Base 24,43%; s101=41,25% |
| Execution-Verified Policy Amendment Compilation | PolicyForge dev 3-seed mean | accuracy | 94,25 | 100% ejecutable; frente a Base 91,38% |
| Tool-Use Harmony Channel Rescue | PolicyForge Tool-Use-80 | accuracy | 86,25 | Recuperado desde M1-1 32,50% y M1-2 53,75%; s101=87,50%, 47–48/48 llamadas commentary |
| General Capability Retention (B6) | B6 Macro (J312) | accuracy | 81,03 | +3,03 pp frente a Base 78,00% |

La model card menciona además `periodic-probe-48` con valor 0,8160, reportado en J312, sin más detalle.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 20B parámetros, por lo que en BF16 se requiere del orden de 40 GB de VRAM, y en cuantizaciones de 4 bits del orden de 12–16 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: el autor reporta entrenamiento e inferencia en RTX PRO 6000 WS (Blackwell `sm_120`); no se detallan otras GPU.
- Cabe en GPU de consumo: no se confirma en la información; con cuantización de 4 bits podría caber en GPUs de 24 GB, pero el autor advierte que MXFP4 introduce no determinismo de 17,71 pp, por lo que recomienda BF16.
- Opciones de despliegue: la imagen de evaluación del autor es `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`, lo que indica soporte vía vLLM 0.32.0; el adaptador es PEFT y puede cargarse con la librería `peft` sobre el base `unsloth/gpt-oss-20b-BF16`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shreku/policyforge-gptoss-20b-m1-3-harmony` | 20B (base) + LoRA r=16 | No disponible | dev-hard 39,43%; Tool-Use-80 86,25%; B6 81,03% | Apache-2.0 | Hugging Face (PEFT adapter, 0,4 GB) |
| `unsloth/gpt-oss-20b-BF16` (base) | 20B | No disponible | dev-hard 24,43%; Tool-Use-80 90,00%; B6 78,00% | Apache-2.0 | Hugging Face |
| `M1-1` (variante anterior del autor) | 20B (base) + LoRA | No disponible | Tool-Use-80 32,50% | Apache-2.0 (presumible) | No disponible |
| `M1-2` (variante anterior del autor) | 20B (base) + LoRA | No disponible | Tool-Use-80 53,75% | Apache-2.0 (presumible) | No disponible |

No se dispone de comparativas con otros modelos de la misma categoría (por ejemplo, otros adaptadores de policy compilation o tool calling) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en inglés, el sesgo lingüístico se limita a ese idioma.
- Riesgo de alucinación: no se reporta una evaluación específica de alucinación; las métricas se centran en compilación de políticas y tool calling.
- Limitación de idioma: el modelo está etiquetado únicamente como `en`; no se garantiza rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 en el adaptador y en el base, lo que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveat de cuantización: el autor advierte que MXFP4 introduce 17,71 pp de varianza entre ejecuciones en evaluación greedy; para producción determinista debe usarse BF16.
- Caveat de hardware: en Blackwell `sm_120` es obligatorio `attn_implementation: eager` y `reset_sinks=false` para preservar los attention sinks; ignorarlo degrada el rendimiento.
- Caveat de formato: eliminar la etiqueta de canal `analysis` del formato Harmony durante el pipeline de datos colapsa el tool calling (de 0,979 a 0,125 en la métrica de llamadas); cualquier reentrenamiento debe preservar esa etiqueta.
- Verificación: los resultados de benchmarks están declarados por el autor con `verified: false`; no hay validación independiente.
- Uso previsto: el adaptador está especializado en compilación de políticas y tool calling; su rendimiento en tareas generales fuera de ese dominio no está caracterizado más allá de la métrica B6.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreku/policyforge-gptoss-20b-m1-3-harmony
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-gptoss-m1-3-harmony-data
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Rama de submission: https://github.com/shrreku/halo/tree/sub/ft-gpt-oss
- Writeup e Interactive Lab: https://policyforges.lovable.app
- Space unificado: https://huggingface.co/spaces/shreku/policyforge
- Post en X: https://x.com/shreyashh_s/status/2132383173707489483
