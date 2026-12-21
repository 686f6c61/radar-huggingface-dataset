# PBloom/rattle-lora-qwen3.5-9b

## Resumen

Rattle-LoRA v2 es un adaptador LoRA de tipo PEFT (no un modelo completo) entrenado sobre el backbone de texto de `Qwen/Qwen3.5-9B`. Lo desarrolla el usuario PBloom y su objetivo es enseñar al modelo base a escribir código en Rattle (`.rt`), un lenguaje con contratos formales (`requires`/`ensures`/`#[total]`), y anotaciones AnTT (`.antt`) con invariantes de bucle y demostraciones, sin necesidad de incluir documentación de Rattle en el prompt.

El adaptador ocupa 165,17 MB en BF16, con rango `r=32` y `alpha=64`, y se aplica sobre las 248 proyecciones lineales del backbone de texto (86.556.672 parámetros entrenables, un 0,9115 % de los 9,50B del modelo base). El entrenamiento combina SFT en modo dual (con y sin razonamiento), un pulido de reparación con errores reales de compilador y cinco rondas de GRPO en línea con el compilador en el bucle.

Su relevancia radica en que demuestra una mejora sustancial frente al modelo base en una tarea de dominio muy específico (verificación formal) manteniendo casi intactas las capacidades generales: la auditoría de olvido muestra una caída de solo 2 puntos porcentuales en una suite de 50 problemas de Python e instrucciones, y el adaptador se puede desactivar con `disable_adapter()` para recuperar el comportamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer de texto (`Qwen/Qwen3.5-9B`) |
| Parametros totales | 86.556.672 entrenables (0,9115 % de 9,50B del base); adaptador de 165,17 MB en BF16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible (adaptador publicado en BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `mitnc-1.0` (MIT + No Claude), etiquetada como `other` |
| Formato de pesos | Safetensors (PEFT, 496 tensores BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de texto puro con `r=32`, `lora_alpha=64` y `bias="none"`, aplicado sobre las 248 proyecciones lineales del backbone de texto del modelo base: `q/k/v/o_proj`, `in_proj_a/b/qkv/z`, `out_proj` y `gate/up/down_proj`. No modifica ningún peso de visión, proyector, MTP, embeddings ni `lm_head`.

El entrenamiento se estructuró en tres fases. La etapa 1 fue un SFT en modo dual durante 2 épocas (322 pasos, batch efectivo de 16, `lr=1.5e-4` con decaimiento coseno) sobre 2.569 ejemplos sin fugas: 1.561 procedentes de `anthropics/rattle` y 336 tareas `sft_algo` de 12 familias, con dos ejemplos en modo razonamiento (con plan de razonamiento dorado) por cada uno en modo rápido. Las etapas 1.5 y 1.75 añadieron un pulido de reparación con errores reales de compilador: 282 pares de reparación perturbados y compilados en vivo, cubriendo 7 clases de fallo (`drop_measure`, `wrong_level_args`, `wrong_loop_field`, `wrong_now_field`, `missing_prelude_import`, `weak_default_tactic`, `missing_mut_rt`), con 1 época de pulido a `lr=5e-5` y pérdida únicamente sobre la corrección del asistente en el turno 2. La etapa 2 consistió en 5 rondas de GRPO en línea con el compilador en el bucle: 3.072 rollouts calificados en vivo con `rattle` y `rattle theorem --trial` (`G=8`) sobre 224 tareas `grpo_unseen` estrictamente no vistas, con recompensa conformada con refuerzo de pruebas (`+0.20` compilación, `+0.40` E/S, `+0.40` verificación AnTT; `0.0` estricto en trampas), recorte asimétrico DAPO (`eps_low=0.20`, `eps_high=0.28`), adaptador de referencia SFT congelado (`kl_beta=0.025`, `step_kl_abort=0.15`), `dropout=0.0` y `lr=6e-6` con calentamiento de 3 pasos y decaimiento coseno. Los rollouts no vistos del currículo más difícil pasaron de 42,5 % E/S y 7,0 % verificado en la ronda 4 a 61,6 % E/S y 16,6 % verificado en la ronda 5.

## Capacidades

- Generación de código en Rattle (`.rt`) con contratos formales `requires`/`ensures`/`#[total]` sin documentación en el prompt.
- Generación de anotaciones AnTT (`.antt`) con invariantes de bucle y demostraciones verificables con `rattle theorem`.
- Modo dual de razonamiento: modo rápido (`enable_thinking=False`) y modo razonamiento (`enable_thinking=True`, etiquetas think).
- Reparación agéntica en 3 turnos (`Repair@3`) usando la salida real del compilador como diagnóstico.
- Capacidades generales heredadas del base: codificación en Python y Rust, seguimiento de instrucciones.
- No soporta visión ni audio: el adaptador solo actúa sobre el backbone de texto.
- Idiomas: únicamente inglés.

## Casos de uso

- Generación de código Rattle con contratos formales en pipelines de desarrollo: el modelo produce funciones `.rt` completas con precondiciones y postcondiciones, útil para equipos que adoptan verificación formal.
- Reparación automática de errores de compilación: con `Repair@3` (62,0 % E/S, 12,0 % verificado), se puede integrar en un bucle agéntico que recompila y reintenta con el stderr real.
- Generación de invariantes de bucle y demostraciones AnTT: el modelo escribe anotaciones `.antt` que se validan con `rattle theorem --trial`, útil para tareas de verificación de algoritmos con bucles.
- Evaluación de modelos en verificación formal: el adaptador sirve como referencia reproducible en el conjunto Rattle-100 (35 fáciles, 40 medios, 25 difíciles) para medir Compile@1, Pass@1 E/S y Verified@1.
- Asistencia en modo rápido para autocompletado de bajo coste: con `enable_thinking=False` obtiene 54,0 % Pass@1 E/S con 0,18 s de latencia media, adecuado para sugerencias interactivas.
- Investigación en RL con compilador en el bucle: el pipeline DAPO-GRPO y las recompensas conformadas documentadas sirven de plantilla para entrenar adaptadores en dominios con verificador automático.
- Mantenimiento de capacidades generales: al desactivar el adaptador (`disable_adapter()`) se recupera exactamente el comportamiento del base, lo que permite alternar entre tareas de dominio y uso general sin degradación.

## Benchmarks y rendimiento

Evaluación en Rattle-100 (100 % disjunta de los datos de entrenamiento) con el compilador `rattle` real, pruebas ocultas de E/S x86-64 y verificación AnTT completa:

| Modelo / régimen | Tokens de prompt | Latencia media | Trampas | Compile@1 | Pass@1 E/S | Verified@1 | Compile@4 | Pass@4 E/S | Verified@4 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base `Qwen/Qwen3.5-9B` (Python 3, sin razonamiento) | 174 | 0,05 s | — | 100,0 % | 92,0 % | — | 100,0 % | 96,0 % | — |
| Base `Qwen/Qwen3.5-9B` (Rust, sin/con razonamiento) | 191 | 0,10 s | — | 87,0 % / 89,0 % | 71,0 % / 74,0 % | — | 96,0 % | 88,0 % | — |
| Base zero-shot (Rattle) | 429 | 0,35 s | 43,0 % | 8,0 % | 8,0 % | 0,0 % | 15,0 % | 12,0 % | 0,0 % |
| Base + documentación completa de Rattle (sin/con razonamiento) | 15.540 | 0,41 s | 42,0 % | 19,0 % / 26,0 % | 16,0 % / 21,0 % | 2,0 % / 0,0 % | 36,0 % | 30,0 % | 1,0 % |
| Rattle-LoRA v1 (`r=16`, SFT + GRPO) | 429 | 0,21 s | 0,0 % | 88,0 % | 50,0 % | 6,0 % | 94,0 % | 65,0 % | 6,0 % |
| Rattle-LoRA v2 (`r=32`, rápido) | 429 | 0,18 s | 1,0 % | 86,0 % | 54,0 % | 8,0 % | 95,0 % | 65,0 % | 11,0 % |
| Rattle-LoRA v2 (`r=32`, razonamiento) | 427 | 0,29 s | 0,0 % | 83,0 % | 52,0 % | 9,0 % | 99,0 % | 80,0 % | 17,0 % |
| Rattle-LoRA v2 agéntico `Repair@3` (`T=0.0`) | 427 + diag. | 3 turnos | 0,0 % | 91,0 % | 62,0 % | 12,0 % | — | — | — |

Auditoría de capacidades generales (50 problemas: 25 de código Python y 25 de seguimiento de instrucciones tipo IFEval):

| Modelo | Python (25) | IFEval (25) | Total (50) | Delta |
| :--- | :---: | :---: | :---: | :---: |
| Base `Qwen/Qwen3.5-9B` | 25/25 (100,0 %) | 23/25 (92,0 %) | 96,0 % | — |
| + Rattle-LoRA v2 (con adaptador) | 24/25 (96,0 %) | 23/25 (92,0 %) | 94,0 % | -2,0 % |
| + Rattle-LoRA v2 (sin adaptador) | 25/25 (100,0 %) | 23/25 (92,0 %) | 96,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 165,17 MB en BF16, pero la inferencia requiere cargar el modelo base `Qwen/Qwen3.5-9B` completo. En BF16 el base necesita aproximadamente 19 GB de VRAM más la caché KV; en cuantización de 8 bits, unos 10 GB; en 4 bits, unos 6 GB. No hay estimaciones oficiales en la información disponible.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 con margen ajustado o cuantización de 8 bits; RTX 3090 (24 GB) en las mismas condiciones.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con cuantización de 8 bits o 4 bits, o en BF16 si se limita la longitud de contexto.
- Opciones de despliegue: el modelo card documenta `peft` + `transformers` (`AutoModelForImageTextToText`, `PeftModel.from_pretrained`, `trust_remote_code=True`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el adaptador tendría que fusionarse con el base para usarlos, y no hay datos de compatibilidad en la información disponible.
- Latencia y throughput: latencia media de 0,18 s por turno en modo rápido y 0,29 s en modo razonamiento, según la evaluación del autor (hardware no especificado). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Rattle-100 | Licencia | Disponibilidad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Rattle-LoRA v2 (`r=32`) | 86,6 M entrenables sobre Qwen3.5-9B | No disponible | 54,0 % Pass@1 / 80,0 % Pass@4 (razonamiento) | `mitnc-1.0` | Hugging Face |
| Rattle-LoRA v1 (`r=16`) | Adaptador menor sobre Qwen3.5-9B | No disponible | 50,0 % Pass@1 / 65,0 % Pass@4 | No disponible | Hugging Face / GitHub |
| Base `Qwen/Qwen3.5-9B` con documentación completa | 9,50B | No disponible | 21,0 % Pass@1 / 30,0 % Pass@4 | Licencia del base (no disponible) | Hugging Face |
| Base `Qwen/Qwen3.5-9B` zero-shot | 9,50B | No disponible | 8,0 % Pass@1 / 12,0 % Pass@4 | Licencia del base (no disponible) | Hugging Face |

No se conocen otros adaptadores públicos para Rattle en la información disponible.

## Limitaciones y advertencias

- La verificación AnTT de demostraciones en un solo turno sobre algoritmos medios y difíciles con múltiples bucles sigue siendo limitada: Verified@4 alcanza solo el 17,0 % en modo razonamiento y Verified@1 el 9,0 %.
- El adaptador está entrenado únicamente en inglés; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinación en contratos formales: el modelo puede generar contratos que compilan pero no reflejan la intención real, aunque la auditoría anti-trampas bloquea `#![dialect(Rust)]`, `unsafe`, `axiom`, `sorry`, `admit`, huecos `?` y manipulación de contratos.
- Licencia `mitnc-1.0` (MIT + No Claude): restringe el uso con Claude, lo que puede afectar a despliegues comerciales que integren modelos de Anthropic; conviene revisar el archivo `LICENSE` antes de producción.
- El adaptador solo modifica el backbone de texto; no mejora ni altera capacidades de visión, audio o embeddings.
- El modelo base debe cargarse con `trust_remote_code=True`, lo que implica ejecutar código del repositorio del base.
- La evaluación se realizó con un compilador `rattle` autoalojado y pruebas de E/S x86-64; los resultados pueden variar con otras versiones del compilador.
- No hay datos de cuantización del adaptador ni de fusión con el base para motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/PBloom/rattle-lora-qwen3.5-9b
- Repositorio con código y benchmarks (Rattle-100, Python-100, Rust-100): https://github.com/JMHenri/rattle-lora
- Repositorio de Rattle: https://github.com/anthropics/rattle
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
