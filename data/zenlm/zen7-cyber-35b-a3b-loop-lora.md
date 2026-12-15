# zenlm/zen7-cyber-35b-a3b-loop-lora

## Resumen

Zen7-Cyber-35B-A3B (también referido como `zen7-cyber`) es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen4-35B-A3B, orientado a ciberseguridad defensiva, auditoría de código (AppSec) y veredictos de política para el sistema `hanzo-mcp`. Lo desarrollan Hanzo AI junto con Zoo Labs Foundation (501(c)(3)) y se publica bajo licencia Apache-2.0 en el repositorio `zenlm/zen7-cyber-35b-a3b-loop-lora`.

El adaptador no modifica los pesos completos del modelo base: añade 5,014 millones de parámetros entrenables (aproximadamente el 0,009 % del total) sobre las proyecciones de atención y el experto compartido del MLP, dejando congelados los expertos MoE dispersos y el módulo Gated DeltaNet. Se combina con un adaptador de profundidad recurrente ("Looped-Qwen4", `L12..27`, `T=3`, 72 capas virtuales) que incrementa la profundidad efectiva del modelo sin aumentar los parámetros físicos.

Su relevancia radica en que demuestra un flujo completo de ajuste fino eficiente en Apple Silicon con MLX: entrenamiento de 180 iteraciones, reducción de la pérdida de validación de 3,364 a 0,816 nats y ejecución en un M1 Max con 24,7 GB de RAM unificada a 16-17 tokens/s. Es un caso práctico de especialización vertical de un MoE grande mediante LoRA de bajo rango y profundidad recurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen4-35B-A3B (`qwen4_moe`: 40 capas físicas, 256 expertos MoE enrutados, atención híbrida Gated DeltaNet lineal + atención completa, PLE) con profundidad recurrente Looped-Qwen4 `L12..27` (`T=3`, 72 capas virtuales) |
| Parametros totales | 5.014M parámetros entrenables en el adaptador (0,009 % del modelo base); tamaño del adaptador 20.076.542 bytes |
| Parametros activos | No disponible (el modelo base es MoE; la model card menciona 7,5B parámetros efectivos en formato ternario 1,58-bit AbsMean) |
| Longitud de contexto | No disponible (durante el entrenamiento se usó `max_seq_length=384`) |
| Tipos de cuantizacion | No disponible en la ficha; el quickstart usa pesos de 3 bits (`Qwen4-35B-A3B-3bit-text`) y se menciona formato ternario 1,58-bit AbsMean |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (metadatos del adaptador de bucle `loop_adapter_mlx.json` bajo MIT) |
| Formato de pesos | `adapters.safetensors` (MLX LoRA), `adapter_config.json`, `loop_adapter_mlx.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 40 capas físicas y 256 expertos enrutados que combina atención lineal Gated DeltaNet con atención completa y capas PLE (probablemente "parallel low-rank experts" o similar; la model card no lo desarrolla). El LoRA tiene rango 16, escala 16,0 y 24 capas objetivo, y afecta a `self_attn.{q,k,v,o}_proj` y a `mlp.shared_expert.{gate,up,down}_proj`; los expertos MoE dispersos y el módulo GDN permanecen congelados. Sobre esta base se superpone el adaptador Looped-Qwen4 (`core_start=12`, `core_end=28`, `num_passes=3`, `mixer_layers=[15,19,23,27]`, Open-Channel v4 con `delta_rms_match=true`), que reutiliza el bloque central tres veces para obtener 72 capas virtuales.

El entrenamiento se realizó en un Apple M1 Max con MLX durante 180 iteraciones sobre un conjunto de datos de ciberseguridad defensiva, AppSec, CWE y políticas de `hanzo-mcp`. Se usó AdamW con decaimiento coseno de 1e-4 a 1e-5, warmup de 15 iteraciones, `max_seq_length=384`, semilla 44, `grad_checkpoint=true` y `mask_prompt=true`. La pérdida de validación evolucionó de forma monótona: 3,364 en la iteración 1, 2,011 en la 45, 1,277 en la 90, 1,220 en la 135 y 0,816 en la 180. El rendimiento medido fue de 16,2-17,3 tokens/s con un pico de 24,69-24,72 GB de RAM unificada.

## Capacidades

- Generación de texto especializada en ciberseguridad defensiva, auditoría de código y análisis de vulnerabilidades (CWE).
- Identificación de vulnerabilidades en código (por ejemplo, CWE-200 de exposición de información y CWE-208 de exposición mediante temporización/caché en un handler HTTP de Go).
- Emisión de veredictos de política (`allow`, `ask`, `deny`) para el sistema `hanzo-mcp`, con justificación breve.
- Razonamiento de varios pasos limitado: el ejemplo de auditoría enumera dos vulnerabilidades y propone una corrección concreta.
- Capacidad multilingüe: no disponible (los idiomas no están declarados).
- Soporte de tool calling / function calling: no disponible explícitamente; el caso de uso de `hanzo-mcp` sugiere integración con herramientas, pero la model card no lo documenta como capacidad formal.
- Modo de razonamiento extendido mediante profundidad recurrente (`T=3`, 72 capas virtuales), que aumenta la capacidad de cómputo por token sin añadir parámetros.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Auditoría de código en revisión de pull requests: el adaptador señala CWEs concretas en fragmentos de código (Go, y presumiblemente otros lenguajes) y propone correcciones; encaja en pipelines de CI/CD como paso de análisis estático asistido antes del merge.
- Guardia de políticas para agentes con MCP: el modelo clasifica comandos y URLs en `allow`, `ask` o `deny`, lo que permite construir un intermediario de seguridad para agentes que ejecutan herramientas externas (por ejemplo, bloquear `curl ... | sh`).
- Formación y concienciación en AppSec: generar explicaciones breves de vulnerabilidades y su remediación para desarrolladores junior, con la ventaja de que el modelo está afinado en taxonomía CWE.
- Triaje de hallazgos de SAST/DAST: dado un aviso de escáner, el modelo puede contextualizar el riesgo y sugerir mitigaciones, reduciendo falsos positivos antes de escalar a un analista humano.
- Revisión de configuraciones y cabeceras HTTP: detectar fugas de cabeceras `Authorization` en logs, redirecciones o mensajes de error, un patrón frecuente en servicios web.
- Asistente local en estación de trabajo Apple Silicon: al ejecutarse con MLX y pesos de 3 bits en un M1 Max con 24,7 GB de RAM, permite auditorías sin enviar código propietario a la nube.
- Generación de reglas y políticas para `hanzo-mcp`: el modelo puede redactar o clasificar reglas de permisos a partir de descripciones en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos empíricos son los del entrenamiento y la inferencia en Apple M1 Max:

| Metrica | Valor |
|---|---|
| Perdida de validacion (iter 1 -> 180) | 3,364 -> 0,816 nats |
| Throughput de generacion | 16,2-17,3 tok/s |
| Throughput de prompt | 54,0-113,6 tok/s (segun longitud) |
| Memoria pico (RAM unificada) | 24,69-24,72 GB |
| Iteraciones de entrenamiento | 180 |
| Secuencia maxima de entrenamiento | 384 tokens |

## Requisitos de hardware

- VRAM/RAM estimada: 24,7 GB de RAM unificada en el caso medido (M1 Max, MLX, pesos de 3 bits, bucle `T=3`). No hay datos para otras configuraciones.
- GPU recomendadas: Apple Silicon (M1 Max verificado). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con al menos 32 GB de memoria unificada; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX (`mlx_lm.lora`, script `zen7_qwen4_loop_ternary.py` del autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,2-17,3 tokens/s en generación y 54-113,6 tokens/s en prefill, medidos en M1 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-Cyber-35B-A3B (LoRA) | 5,014M entrenables sobre Qwen4-35B-A3B | No disponible | AppSec y ciberseguridad defensiva | Apache-2.0 | Hugging Face (`zenlm/zen7-cyber-35b-a3b-loop-lora`) |
| Qwen4-35B-A3B (base) | 35B totales, MoE | No disponible | Propósito general | Apache-2.0 | Hugging Face (`Qwen/Qwen4-35B-A3B`) |
| Looped-Qwen4-35B-A3B | Adaptador de bucle sobre Qwen4 | No disponible | Profundidad recurrente | MIT | Hugging Face (`sliderforthewin/Looped-Qwen4-35B-A3B`) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Zen7-Cyber frente a otros modelos de ciberseguridad (por ejemplo, modelos específicos de AppSec de otros proveedores), por lo que la comparativa se limita a los componentes de la propia familia.

## Limitaciones y advertencias

- El adaptador solo ha sido entrenado durante 180 iteraciones con `max_seq_length=384`; el comportamiento en contextos largos no está validado.
- El conjunto de entrenamiento es específico (ciberseguridad defensiva, CWE, políticas `hanzo-mcp`); fuera de ese dominio el modelo puede degradarse respecto al base.
- Riesgo de alucinación en identificadores CWE y en detalles de vulnerabilidades: en el ejemplo de la model card se cita CWE-208 como "exposición mediante temporización/caché" en un contexto de redirecciones SSRF, lo que sugiere que las etiquetas pueden no ser exactas.
- Los idiomas soportados no están declarados; no hay garantía de calidad multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador de bucle subyacente es MIT y el modelo base Qwen4-35B-A3B tiene su propia licencia Apache-2.0; conviene revisar las tres.
- El despliegue documentado depende de MLX y Apple Silicon; no hay soporte verificado para CUDA, vLLM ni llama.cpp.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de revisión por terceros.
- El adaptador requiere descargar por separado los pesos base (`mlx-community/Qwen4-35B-A3B-3bit-text`) y el adaptador de bucle (`sliderforthewin/Looped-Qwen4-35B-A3B`), lo que añade complejidad operativa.
- No se documenta soporte formal de tool calling ni de agentes multi-paso más allá del ejemplo de veredicto de política.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador de bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Pesos base cuantizados a 3 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text
