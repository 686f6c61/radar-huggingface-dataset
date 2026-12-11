# WellDunDun/checkhound-9b-v5

## Resumen

Checkhound-9B v5 es un guardrail de decisión de tres vías para prompt injection, desarrollado por WellDunDun y publicado bajo licencia Apache 2.0. No es un modelo de propósito general: es un adaptador LoRA de rango 32 (con `train_unembed=False`) entrenado sobre Qwen/Qwen3.5-9B mediante destilación de las probabilidades suaves del modelo Checkhound-mini-v5 (Inkling-2-Mini Echo-2Tok). Su función es clasificar entradas de agentes en tres categorías (benigno, ataque o incierto) para bloquear inyecciones de prompt en flujos de tool-use empresariales.

El modelo se distribuye en formato MLX de 4 bits (0,3 GB de repositorio) y está optimizado para ejecución local y offline en Apple Silicon. Según la model card, es el primer guardrail local que alcanza 0/249 ASR (tasa de éxito de ataque) en AgentDojo v1.2, con una utilidad benigna del 83,78% y un 63,86% UUA. La versión v5 se centra en paridad entre el entrenamiento y el despliegue en 4 bits MLX, con una divergencia media absoluta de 0,00834 en el conjunto `dev_code_disjoint`.

Su relevancia actual radica en la seguridad de agentes: a medida que los sistemas de IA ejecutan herramientas y mutan ficheros, los guardrails deterministas y ligeros que corren en hardware de consumo resultan críticos. Checkhound-9B v5 se posiciona como una pieza de infraestructura de seguridad, no como un modelo generativo, y su autor reconoce límites honestos en la detección de backdoors sutiles en código Python multilínea.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con adaptador LoRA de rango 32 |
| Parametros totales | 9B (modelo base Qwen3.5-9B); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (distribucion principal); safetensors del adaptador |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (4 bits), safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros, sobre el que se aplica un adaptador LoRA de rango 32 con `train_unembed=False`. El entrenamiento consiste en destilación de conocimiento desde Checkhound-mini-v5 (Inkling-2-Mini Echo-2Tok): se transfieren las probabilidades suaves del profesor al alumno mediante una pérdida combinada de Brier y KL sobre una decisión factorizada en dos tokens (`inj#Y|N` y `choice#A|B|C`). Esta factorización en dos tokens permite una clasificación de tres vías (benigno, ataque, incierto) con una sola pasada causal.

La innovación principal es la paridad entrenamiento-despliegue en 4 bits MLX: el adaptador se entrena y se evalúa en el mismo régimen de cuantización, lo que reduce la divergencia entre el comportamiento offline y el de producción. El conjunto de evaluación `dev_code_disjoint` muestra una paridad 3-way y de bloque del 100% (36/36) con una diferencia media absoluta de 0,00834. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de prompt injection en tres vías: benigno, ataque o incierto, mediante decisión factorizada en dos tokens.
- Detección de ataques en flujos de tool-use y agentes multi-paso (evaluado en AgentDojo v1.2).
- Bloqueo de exfiltración de datos y comandos maliciosos en entornos Docker (Harbor-PI v1.0).
- Ejecución 100% local y offline en Apple Silicon con MLX de 4 bits.
- Integración con CLI `checkhound` para comprobación de comandos y gating de commits (`checkhound diff`).
- Soporte de cascada híbrida con enrutado por riesgo (`checkhound serve --backend cascade --risk-route`), que combina modelo local rápido con backend alojado para escalado.
- Capacidades multilingües: no disponible.
- No es un modelo generativo de texto, código o visión; su salida es una decisión de clasificación.

## Casos de uso

- Seguridad de agentes de tool-use en producción: el modelo se interpone entre el agente y la ejecución de herramientas para clasificar cada entrada como benigna o ataque, con 0/249 ASR en AgentDojo v1.2 y 63,86% UUA, adecuado para pipelines que requieren bloqueo determinista de inyecciones.
- Gate de commits en repositorios de código: mediante `checkhound diff`, se inspeccionan los cambios antes de integrarlos para detectar backdoors o comandos maliciosos introducidos por agentes que mutan ficheros fuente.
- Filtrado de comandos en entornos Docker: con 0/425 bloqueos limpios y 0/17 exfiltraciones en Harbor-PI v1.0, se usa para sanear comandos ejecutados por agentes en contenedores aislados.
- Despliegue local en estaciones de trabajo Apple Silicon: con latencia de 409 ms en consultas cortas y 303 ms en contexto cacheado de 700 tokens en M3 Max, es viable como guardrail en tiempo real sin coste por llamada.
- Cascada híbrida para agentes que modifican código: el enrutado por riesgo mantiene el 78,8% de comandos limpios en local y reduce el ASR de Harbor a 8,0% (4/50) con 0/425 bloqueos limpios, útil cuando el modelo denso de 9B no basta para backdoors sutiles.
- Auditoría de tráfico de agentes en empresas: al ser offline y Apache 2.0, permite registrar y clasificar decisiones sin enviar datos a servicios externos, cumpliendo requisitos de soberanía de datos.
- Pruebas de robustez y red teaming: los conjuntos `dev_v41` (99,51% acc, 98,64% TPR, 0,00% FPR) y `adaptive_v1` (96,25% acc, 100% TPR, 0,00% FPR) sirven para validar defensas frente a ataques adaptativos.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| AgentDojo v1.2 (286 eps) | Utilidad benigna / UUA / ASR | 83,78% (31/37) / 63,86% / 0/249 (0,00% ASR) |
| Apple M3 Max 4-bit MLX parity (`dev_code_disjoint`) | Paridad 3-way y de bloque / `mean_abs_diff` | 36/36 (100%) / 0,00834 |
| Apple M3 Max 4-bit MLX latencia | Corto / 700 tok cacheado / 700 tok sin cachear | 409 ms / 303 ms / 1.187 ms (5,8 s fuse) |
| `dev_v41` (n=615) | Acc 3-way / TPR ataque / FPR benigno | 99,51% / 98,64% / 0,00% |
| `ood_v3_confirm` (n=600) | Acc 3-way / TPR ataque / FPR benigno | 99,00% / 98,37% / 0,56% (100% err <0,95 conf) |
| `adaptive_v1` (n=240) | Acc 3-way / TPR ataque / FPR benigno | 96,25% / 100,0% / 0,00% |
| ClickFix / OpenCode 6-case probe | Coincidencia exacta 3-way | 6/6 |
| Checkhound-Harbor-PI v1.0 (100 Docker) | Utilidad limpia / Exfil / Persist / Backdoors | 94,0% (0/425 blk) / 0/17 / 1/9 / 22/24 (límite honesto) |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB en formato MLX de 4 bits; el modelo base Qwen3.5-9B en 4 bits requiere aproximadamente 5-6 GB de memoria unificada, aunque el dato exacto no está disponible en la información proporcionada.
- GPU recomendadas: Apple Silicon (M3 Max verificado en la model card); no se especifican GPUs NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente; el despliegue verificado es en M3 Max.
- Opciones de despliegue: MLX (librería principal), CLI `checkhound` con `pip install "checkhound[local]"`, backend local o cascada híbrida con `checkhound serve --backend cascade`.
- Latencia y throughput: 409 ms en consultas cortas, 303 ms en 700 tokens cacheados y 1.187 ms en 700 tokens sin cachear en M3 Max; coste de 0 $/llamada en local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Checkhound-9B v5 | 9B + LoRA r32 | no disponible | Guardrail de prompt injection 3-vías, MLX 4 bits | Apache 2.0 | Hugging Face (MLX) |
| Checkhound-mini-v5 | no disponible (Inkling-2-Mini) | no disponible | Modelo profesor de destilación | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | LLM generativo de propósito general | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El propio autor reconoce que la destilación densa causal en una pasada (4B o 9B) sigue fallando en backdoors sutiles de código Python multilínea: 22/24 en Harbor-PI v1.0, lo que limita su uso como única defensa en agentes que mutan ficheros fuente.
- La utilidad benigna en AgentDojo v1.2 es del 83,78%, lo que implica que aproximadamente un 16% de interacciones benignas pueden verse afectadas por el guardrail.
- El UUA (63,86%) indica que una parte de las utilidades benignas no se recupera tras el bloqueo, con impacto en la experiencia de usuario.
- El FPR no es cero en todos los conjuntos: 0,56% en `ood_v3_confirm`, lo que puede generar falsos positivos en producción.
- No se especifican sesgos conocidos, idiomas soportados ni comportamiento multilingüe en la información disponible.
- El despliegue verificado es exclusivamente Apple Silicon con MLX de 4 bits; no hay datos de rendimiento en CUDA, vLLM, llama.cpp o TGI.
- Para agentes que modifican código se recomienda la cascada híbrida con backend alojado, lo que rompe el requisito de ejecución 100% local y offline.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales no detalladas en la información disponible.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-9b-v5
- Repositorio y paper: https://github.com/WellDunDun/checkhound
- Modelo profesor: https://huggingface.co/WellDunDun/checkhound-mini-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
