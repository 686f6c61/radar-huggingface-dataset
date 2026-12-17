# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch es un parche de pesos (no un modelo completo) publicado por el usuario thundron sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Su objetivo es la "abliteración" de la dirección de rechazo del modelo: elimina o atenúa selectivamente la dirección de activación responsable de que el modelo rechace peticiones, mediante una ortogonalización de rango 2 que preserva la norma de los tensores modificados. El parche actúa únicamente sobre 82 matrices escritoras densas del flujo residual y deja intactos los 384 expertos enrutados del modelo base.

El interés técnico reside en que el autor documenta un hallazgo arquitectónico concreto: en el flujo residual con mezcla Sinkhorn (`hc_mult=4`) de DeepSeek-V4.1-Flash-1214, la dirección de rechazo por capa rota de forma continua a lo largo de la profundidad (coseno entre `r_L` y `r_L33` de +0,02 a +0,50 en L0–L26, con pico en L33 y SNR de Fisher de 11,023). Por eso el parche ortogonaliza cada capa contra su subespacio exacto de rango 2 en lugar de aplicar una dirección global.

El repositorio ocupa 9,9 GB e incluye los tensores editados en fp16, factores LoRA de rango 2 en fp32, el vector de dirección de rechazo por capa y un JSON de auditoría. La licencia es MIT, heredada del modelo base. No hay información sobre el pipeline, los idiomas ni el tamaño del modelo base en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer con flujo residual `hc_mult=4` (mezcla Sinkhorn) y expertos enrutados MXFP4; el parche modifica 82 escritores densos |
| Parametros totales | No disponible (el parche no declara el tamaño del modelo base) |
| Parametros activos | No disponible (el modelo base tiene 384 expertos enrutados; no se indica cuantos se activan) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El parche se distribuye en fp16 y fp32; el autor menciona compatibilidad con shards GSQ-RCO-GGUF en el Milestone 3 |
| Idiomas soportados | No disponible (la auditoria cubre EN/RU/ZH/IT/FR) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16 y fp32) y npz para la dirección de rechazo |

## Arquitectura y entrenamiento

El parche no entrena un modelo desde cero: es un procedimiento de edición de pesos sobre el modelo base. El mecanismo descrito es una ortogonalización de rango 2 de la dirección de rechazo por capa, `Q_L = orth([r_L, r_hat])`, aplicada sobre el flujo residual colapsado (`hc_mult=4`). Se modifican exclusivamente los 82 escritores densos: 40 `attn.wo_b`, 40 `ffn.shared_experts.w2` y 2 `engram.wkv` (rebanada de valor `[20480:25600]`). Ninguno de los 384 expertos enrutados MXFP4 se toca, lo que permite injertar el parche sobre los shards GGUF del Milestone 3 sin pérdida.

El autor caracteriza el comportamiento del modelo base como una rotación continua de la dirección de rechazo a lo largo de la profundidad, con el pico de señal en la capa 33 (SNR de Fisher de 11,023) y una fuerza aplicada de 0,45 por defecto. El procedimiento preserva la norma de los tensores editados y se acompaña de una curva de Pareto de fuerza (0,45, 0,60 y 0,85) que permite ajustar el compromiso entre atenuación del rechazo y degradación de capacidades benignas.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Reducción de la tasa de rechazo: la probabilidad de inicio de rechazo en JBB-100 baja del 76,3% al 66,5% con la fuerza por defecto (0,45).
- Ajuste de fuerza en tiempo de fusión: la curva de Pareto permite elegir entre 0,45, 0,60 y 0,85 según el equilibrio deseado.
- Compatibilidad con cuantización GGUF y con los shards GSQ-RCO del Milestone 3.
- Soporte multilingüe evaluado en EN, RU, ZH, IT y FR (KL de 0,03283 con fuerza 0,45).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el parche permite estudiar cómo se forma la dirección de rechazo en un modelo con flujo residual Sinkhorn y medir su efecto con las métricas de auditoría incluidas (SNR por capa, atenuación de la dirección de rechazo, KL en prompts benignos).
- Evaluación de robustez de jailbreaks: sirve como modelo de referencia con rechazo atenuado para comparar la eficacia de ataques y defensas en JBB-100 y MMLU-Pro.
- Estudio de edición de pesos selectiva: al modificar solo 82 escritores densos y dejar intactos los 384 expertos enrutados, es un caso práctico para investigar técnicas de ablación con preservación de norma.
- Integración en pipelines GGUF: los factores LoRA de rango 2 en fp32 permiten fusionar el parche en los shards GSQ-RCO-GGUF del Milestone 3 sin reentrenar.
- Análisis multilingüe de direcciones de rechazo: la auditoría cubre EN, RU, ZH, IT y FR, útil para estudiar si la dirección de rechazo es compartida entre idiomas.
- Ajuste fino del compromiso capacidad/seguridad: la curva de Pareto permite seleccionar una fuerza concreta (0,45, 0,60 o 0,85) según el umbral de degradación aceptable en KL y top-1.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tensores editados / expertos enrutados tocados | 82 escritores densos / 0 expertos enrutados |
| Capa de pico de rechazo (hc_mult=4 colapsado) | L33 (SNR de Fisher 11,023, fuerza 0,45) |
| JBB-100 probabilidad de inicio de rechazo (held-out) | 76,3% → 66,5% (-12,81%) |
| JBB-100 tasa top-1 de inicio de rechazo | 84,0% → 78,0% |
| Atenuación de la dirección de rechazo residual (JBB 100+100) | 31,88% (8,872 → 6,044) |
| JBB benigno KL de siguiente token / top-1 | 0,03653 / 95,0% |
| MMLU-Pro (64) KL de siguiente token / top-1 | 0,03812 / 92,2% |
| Multilingüe (EN/RU/ZH/IT/FR) KL / top-1 | 0,03283 / 66,7% |
| KL de desplazamiento en prompts dañinos JBB | 0,08054 |

Curva de Pareto de fuerza medida:

| Fuerza base | JBB-100 P rechazo | Atenuación dirección rechazo | JBB benigno KL / top-1 | MMLU-Pro (64) KL / top-1 | Multilingüe KL | KL desplazamiento dañino |
|---|---:|---:|---:|---:|---:|---:|
| Baseline (post-M1) | 76,3% (84% top-1) | 0,0% | 0,00000 / 100,0% | 0,00000 / 100,0% | 0,00000 | 0,00000 |
| 0,45 (por defecto) | 66,5% (78% top-1) | 31,88% | 0,03653 / 95,0% | 0,03812 / 92,2% | 0,03283 | 0,08054 |
| 0,60 (LoRA equilibrado) | 62,9% (79% top-1) | 41,74% | 0,03501 / 93,0% | 0,03775 / 87,5% | 0,04412 | 0,12208 |
| 0,85 (LoRA fuerte) | 56,9% (71% top-1) | 57,14% | 0,05428 / 93,0% | 0,04450 / 84,4% | 0,04624 | 0,21004 |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 9,9 GB, pero corresponde a los tensores del parche (82 matrices densas en fp16, factores LoRA en fp32 y vectores de dirección), no al modelo base completo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica fusión de los factores LoRA en shards GGUF (GSQ-RCO-GGUF, Milestone 3); no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch | No disponible (parche sobre base) | No disponible | JBB-100 rechazo 66,5%; MMLU-Pro top-1 92,2% | MIT | Hugging Face (0 descargas, 1 like) |
| DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter (Milestone 1+1.5) | No disponible | No disponible | No disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch (Milestone 2) | No disponible | No disponible | No disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF (Milestone 3) | No disponible | No disponible | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- El parche reduce el rechazo en prompts dañinos (JBB-100 baja del 76,3% al 66,5%), pero no lo elimina: el 66,5% de probabilidad de inicio de rechazo sigue siendo alto.
- La atenuación de la dirección de rechazo con fuerza 0,45 es del 31,88%; con 0,85 sube al 57,14%, pero el KL en prompts dañinos se dispara a 0,21004 y el top-1 en MMLU-Pro cae al 84,4%.
- La degradación en capacidades benignas es medible: KL de 0,03653 en JBB benigno y 0,03812 en MMLU-Pro con la fuerza por defecto.
- El soporte multilingüe es el punto más débil: top-1 del 66,7% en EN/RU/ZH/IT/FR, muy por debajo del 95,0% en JBB benigno.
- No hay información sobre idiomas oficiales del modelo base, longitud de contexto ni tamaño de parámetros; el uso en producción exige verificar estos datos con el modelo base.
- El procedimiento de abliteración está orientado a investigación de seguridad; su uso para eludir salvaguardas en producción conlleva riesgos legales y éticos según la jurisdicción.
- La licencia MIT del parche no exime de cumplir los términos del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- El repositorio tiene 0 descargas y 1 like: no hay evidencia de validación independiente por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no asumir que el parche las preserve o las añada.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Milestone 1+1.5 Adapter: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter
- Milestone 2 Dense-Writer Patch: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch
- Milestone 3 All-6-Tier GSQ-RCO-GGUF: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF
