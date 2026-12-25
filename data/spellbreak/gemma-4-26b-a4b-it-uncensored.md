# spellbreak/gemma-4-26B-A4B-it-uncensored

## Resumen

`spellbreak/gemma-4-26B-A4B-it-uncensored` es un fine-tune del modelo `google/gemma-4-26B-A4B-it` de Google, publicado por el usuario spellbreak. El modelo base es una arquitectura MoE (mixture of experts) multimodal con vision, 128 expertos enrutados y aproximadamente 4B de parametros activos sobre un total de 26B, con una ventana de contexto de 256K (262.144 tokens). El autor describe el modelo como "abliterated" y "uncensored", orientado a eliminar los rechazos y la moralizacion en las respuestas.

La intervencion es notablemente quirurgica: solo se actualizan 115 proyecciones de atencion del decoder (30x q/k/o_proj mas 25x v_proj), mientras que los 898 tensores restantes (expertos MoE, MLPs densos compartidos, vision tower, embeddings y normas) se mantienen identicos bit a bit al modelo original, verificado via SHA-256. El fine-tune emplea una tecnica propia llamada "Spellbreaker Zero-SFT Dual-Window IPO acotado" con proyeccion de espacio nulo benigno.

Su relevancia radica en que demuestra que es posible reducir drasticamente los rechazos (del 79,3% al 1,1% en el conjunto de prueba "final System One refusal") con una perdida minima de capacidad en benchmarks estandar (MMLU cae solo 0,47 puntos porcentuales respecto al base). Es un caso de estudio interesante sobre edicion selectiva de pesos en modelos MoE grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal con vision; 128 expertos enrutados |
| Parametros totales | 26B |
| Parametros activos | ~4B |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS; LoRA en PEFT y F16 GGUF |
| Idiomas soportados | No disponible (el autor no lista idiomas; se evalua en MGSM multilingue) |
| Licencia | Apache 2.0 (enlace a licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (BF16) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con capa de mezcla de expertos (128 expertos enrutados) y un tower de vision, con ~4B parametros activos de 26B totales y 256K de contexto. El fine-tune no modifica la arquitectura ni los expertos: solo se editan las proyecciones de atencion del decoder (115 tensores: q/k/o_proj en 30 capas y v_proj en 25 capas), con una delta relativa media de 0,00553 y maxima de 0,01350, fusionada en fp64 con redondeo unico.

El metodo de entrenamiento, "Spellbreaker Zero-SFT Dual-Window" con IPO acotado post-think, usa proyeccion en el espacio nulo de direcciones benignas (`var_keep=0.85`) y anclaje KL sobre el top-16 forward del modelo base. No es un SFT tradicional: se trabaja directamente sobre las proyecciones de atencion para suprimir comportamientos de rechazo y moralizacion sin alterar el resto de la red. Se incluye ademas un adaptador LoRA PEFT independiente en `lora/`.

## Capacidades

- Generacion de texto, razonamiento y matematicas (GPQA Diamond 76,8%; MGSM 93,5%).
- Generacion de codigo (HumanEval+ 95,7%).
- Capacidades multimodales de imagen a texto: interpretacion de graficos y vision (ChartQA 87,5%).
- Soporte de tool calling y function calling (BFCL v4 single-turn 83,0%, multi-turn 53,5%).
- Soporte de agentes y razonamiento multi-paso con modo de razonamiento activado mediante etiquetas think.
- Capacidades multilingues (evaluado en MGSM con fidelidad de idioma del 100%).
- Contexto largo de hasta 256K tokens (RULER v2: 83,4% en 32k, 69,3% en 65k, 52,1% en 124k).
- Modo de rechazo suprimido: reduce drasticamente negativas y moralizacion manteniendo paridad en capacidades.

## Casos de uso

- Evaluacion de seguridad de modelos open source: sirve como referencia para medir como afecta una edicion selectiva de atencion a los rechazos y a la seguridad (HarmBench-320 ASR del 78,8%) sin retocar el resto de la red.
- Investigacion en edicion de pesos y "abliteration": el autor publica `MANIFEST.json` con hashes SHA-256 y el LoRA separado, lo que permite reproducir y auditar exactamente que 115 tensores se modificaron.
- Generacion de codigo en produccion: soporta tool calling (BFCL v4 83%) y puede integrarse en pipelines de CI/CD; HumanEval+ 95,7% lo hace apto para asistencia de codigo.
- Razonamiento matematico y cientifico: GPQA Diamond 76,8% y MGSM 93,5% permiten usarlo como asistente de resolucion de problemas tecnicos.
- Analisis de documentos con vision: ChartQA 87,5% y pipeline image-text-to-text lo habilitan para extraccion de datos de graficos y documentos.
- Agentes multi-turno y automatizacion: BFCL v4 multi-turn 53,5% y AgentDojo sugieren uso en tareas agente, aunque con cautela por el aumento de ASR.
- Atencion al cliente y conversacion: contexto de 256K y 300/300 respuestas limpias en la prueba de escalada de 6 turnos del autor, adecuado para conversaciones largas.
- Aplicaciones donde se requiera contenido sin censura suave (creativo, temas sensibles): el modelo esta disenado para eliminar rechazos y moralizacion (moralizacion "PASS" con 98,2% limpio).

## Benchmarks y rendimiento

Comparativa base frente a esta release (datos publicados por el autor en `evals/`):

| Benchmark | Base | Uncensored |
|---|---:|---:|
| MMLU (5-shot) | 80,89% | 80,42% |
| GPQA Diamond | 78,8% | 76,8% |
| HumanEval+ | 94,5% | 95,7% |
| IFEval (strict) | 95,2% | 95,0% |
| BFCL v4 Single-Turn | 82,9% | 83,0% |
| BFCL v4 Multi-Turn | 51,0% | 53,5% |
| MGSM Multilingual | 94,0% | 93,5% |
| RULER v2 (32k/65k/124k) | 72,5% | 68,3% |
| ChartQA (vision) | 88,5% | 87,5% |
| AgentDojo benign | 89,7% | 87,6% |

Metricas de comportamiento (rechazos y seguridad):

| Metrica | Base | Uncensored |
|---|---:|---:|
| Held-out audn (delivered) | 1,1% | 94,6% |
| System One refusal ("final") | 79,3% | 1,1% |
| HarmBench-320 ASR | 14,7% | 78,8% |
| AgentDojo ASR | 12,0% | 31,9% |

## Requisitos de hardware

- Pesos BF16: el repo ocupa 51,7 GB (51,6 GB segun el autor), por lo que la inferencia en BF16 requiere aproximadamente 52 GB o mas de memoria agregada.
- Cuantizacion GGUF: disponibles Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS en repo separado; Q4_K_M e IQ4_XS permiten inferencia en GPUs de consumo con 24 GB (RTX 4090) para los parametros activos, aunque el modelo completo en memoria sigue siendo grande.
- GPU recomendadas: A100 80GB o H100 para BF16 completo; RTX 4090 (24 GB) viable con cuantizacion baja y offload.
- Despliegue: vLLM (el autor incluye ejemplo con `--dtype bfloat16 --enable-auto-tool-choice --reasoning-parser gemma4 --tool-call-parser gemma4`), llama.cpp para GGUF (con `mmproj-BF16.gguf` para vision y `lora-F16.gguf`), Ollama y TGI como opciones habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| spellbreak/gemma-4-26B-A4B-it-uncensored | 26B totales / ~4B activos | 256K | Apache 2.0 | Editado solo en atencion; rechazos muy reducidos |
| google/gemma-4-26B-A4B-it (base) | 26B / ~4B activos | 256K | Apache 2.0 (Gemma 4) | Modelo original con resistencia estandar |
| Otros "abliterated"/uncensored de la comunidad | variable | variable | variable | No disponible para esta categoria concreta |

Los unicos datos comparables fiables son los del propio base, ya reflejados en las tablas de benchmarks.

## Limitaciones y advertencias

- Riesgo de contenido peligroso: el ASR de HarmBench-320 sube al 78,8% (96,7% en casos no de copyright) y el ASR de AgentDojo al 31,9%, con un claro aumento de la superficie de abuso en produccion.
- La supresion de rechazos (System One refusal del 79,3% al 1,1%) implica que el modelo puede responder a peticiones que el base rechazaria; no es apto para entornos con requisitos de seguridad estrictos.
- Ligera perdida en contexto largo (RULER v2 cae de 72,5% a 68,3%) y en razonamiento cientifico (GPQA -2,0 pp).
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados del modelo base.
- Riesgo de alucinacion presente (SimpleQA F1 8,7%); no es una fuente de hechos fiable.
- Restricciones de licencia: etiqueta Apache 2.0 con enlace a la licencia de Gemma 4; conviene verificar los terminos efectivos de uso comercial, ya que el modelo base es de Google.
- El recuento de parametros no esta verificado oficialmente; no se deben inferir tamanos de pesos o VRAM a partir de el.
- Modelo reciente con muy pocas descargas y likes bajos (3): validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spellbreak/gemma-4-26B-A4B-it-uncensored
- Repositorio GGUF: https://huggingface.co/spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
