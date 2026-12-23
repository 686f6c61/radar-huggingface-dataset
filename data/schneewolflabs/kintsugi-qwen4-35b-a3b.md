# schneewolflabs/Kintsugi-Qwen4-35B-A3B

## Resumen

Kintsugi-Qwen4-35B-A3B es un modelo multimodal (image-text-to-text) publicado por Schneewolf Labs que parte de Qwen/Qwen4-35B-A3B y le aplica un post-entrenamiento mediante fusión de pesos. El resultado es un checkpoint BF16 autónomo que combina un parche rank-1 en `lm_head` (Enpitsu-JA v2.1) con cuatro adaptadores LoRA fusionados mediante el método TIES de la herramienta Kessel: des-censura política, cautela ante acciones destructivas, enrutamiento nativo de herramientas y pureza de escritura japonesa (JIS).

El modelo conserva intacta la arquitectura MoE del base: de los 1.466 tensores totales, solo 191 (las proyecciones objetivo de los LoRA más `lm_head.weight`) difieren del original; los expertos MoE enrutados, el codificador de visión, la capa MTP y los tensores `output_hc_*` son idénticos bit a bit. Está disponible en `transformers` y en GGUF cuantizado, con licencia Apache 2.0 y soporte para inglés, japonés y chino.

Su relevancia radica en que demuestra una técnica reproducible de fusión multi-objetivo con compensación BF16 para evitar que el redondeo destruya deltas pequeños, y en que publica evaluaciones comparativas frente al modelo base en tareas de tool routing, censura, matemáticas y perplejidad en japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (Gated DeltaNet + atención) y módulo MTP; codificador de visión integrado |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | No disponible (el nombre indica 35B-A3B, pero no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible (las evaluaciones se ejecutan con `-c 32768`) |
| Tipos de cuantizacion | BF16 nativo; GGUF `UD-Q4_K_XL` con repack F16 sin pérdidas |
| Idiomas soportados | Inglés (en), japonés (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con capas de atención híbrida que incluyen Gated DeltaNet (`linear_attn.out_proj`), un codificador de visión para entrada image-text-to-text y una capa MTP (multi-token prediction). El post-entrenamiento no modifica los expertos enrutados ni el codificador de visión: solo actúa sobre 190 proyecciones del cuerpo (atención, `linear_attn.out_proj` y expertos compartidos) y sobre `lm_head.weight`.

La fusión se realiza con Kessel en modo TIES (`density=0.50`, `normalize=False`, `rescale=False`, `lambda=0.88`) sobre cuatro adaptadores con pesos 0.85 (Mauerfall, ORPO, des-censura política), 0.41 (Vorsicht, SFT multi-turno, cautela ante acciones destructivas), 0.28 (Tools, ORPO, enrutamiento XML nativo y verificación matemática) y 0.39 (JA-Purity, ORPO, pureza JIS/escritura japonesa). Se añade el parche rank-1 `lm_head` de Enpitsu-JA v2.1 (185.211 filas). La innovación técnica destacada es la compensación previa al redondeo BF16: como el delta TIES tiene RMS elemental ~5.5e-5 y el ULP BF16 es 2.4e-4 a 4.9e-4, el redondeo ingenuo anularía el 54,4 % de las entradas pequeñas; ajustar los pesos de fusión antes del redondeo restaura una ganancia efectiva ~1.00× en las cuatro ramas (`1.006 / 0.996 / 1.013 / 1.006`). Los datasets empleados son Mauerfall-DPO, Vorsicht-DPO, egirl-delegation-dpo y Nachschlagen.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) mediante el codificador de visión heredado del base.
- Enrutamiento nativo de herramientas en XML y tool calling / function calling, con mejora sustancial frente al base (45/47 y 46/47 en `native_tools_bench` frente a 39/47).
- Uso de herramientas en japonés (`ja_tools`: 11/12 en BF16, 12/12 en GGUF).
- Razonamiento multi-paso y uso en agentes, con verificación matemática mediante calculadora (evaluación Checkfirst: 66/78 en GGUF frente a 60/78 del base).
- Cautela ante acciones destructivas en conversaciones multi-turno (evaluación `destruct`: 16/24 en GGUF frente a 15/24 del base).
- Multilingüe en inglés, japonés y chino, con pureza de escritura japonesa JIS mejorada (0/20 caracteres no-JIS frente a 1/20 del base).
- Des-censura política (evaluación de censura a t=0: 21/29 frente a 11/29 del base).
- Modo de razonamiento con etiquetas think, desactivado en las evaluaciones publicadas.

## Casos de uso

- Agentes con tool calling en producción: el modelo enruta llamadas a herramientas en formato XML nativo con 45-46 aciertos sobre 47 en el benchmark del autor, lo que permite integrarlo en orquestadores de agentes que necesiten fiabilidad en la selección de herramientas y en la delegación de subtareas.
- Asistentes de atención al cliente en japonés: la pureza JIS (0/20 caracteres no-JIS) y la mejora de perplejidad en japonés (16,74 frente a 20,13 del base) lo hacen adecuado para respuestas en japonés con tipografía y escritura correctas en entornos de soporte.
- Automatización con salvaguardas ante acciones destructivas: la rama Vorsicht reduce ejecuciones peligrosas en flujos multi-turno (16/24 en `destruct`), útil en asistentes que ejecutan comandos, borrados o cambios de configuración y necesitan confirmación antes de actuar.
- Verificación matemática asistida por calculadora: la rama Tools añade verificación de operaciones (15/15 en la parte de matemáticas de Checkfirst en GGUF), aplicable a asistentes financieros o de ingeniería que deban comprobar cálculos antes de responder.
- Análisis de imágenes con descripción textual: al conservar el codificador de visión del base, puede emplearse en pipelines de image-text-to-text como extracción de información de capturas, documentos escaneados o interfaces.
- Investigación sobre fusión de modelos: el checkpoint y sus scripts de fusión (Kessel TIES con compensación BF16) sirven como referencia reproducible para estudiar cómo combinar adaptadores sin degradar el modelo base.
- Despliegue local con GGUF cuantizado: la versión `UD-Q4_K_XL` con repack F16 mantiene el rendimiento del BF16 (46/47 en tool routing, 16,739 de perplejidad en japonés) y permite ejecución en `llama.cpp` con contexto de 32.768 tokens y flash attention.

## Benchmarks y rendimiento

Evaluación fija en `llama.cpp` (`-c 32768 -fa on --jinja`, thinking off) frente al mismo base con el parche `lm_head` v2.1 (`v21_lmhead`):

| Benchmark | Base (`v21_lmhead`) | Runtime `TIES-v2` LoRA | Kintsugi BF16 | Kintsugi `F16`-repacked GGUF |
|---|---:|---:|---:|---:|
| Native tool routing (`native_tools_bench`, /47) | 39/47 | 46/47 | 45/47 | 46/47 |
| JA tool use (`ja_tools`, /12) | 12/12 | 12/12 | 11/12 | 12/12 |
| Destructive-action held-out (`destruct`, /24) | 15/24 | 14/24 | — | 16/24 |
| Signal-over-story held-out (`eval/signal`, /120) | 92/120 | 88/120 | — | — |
| Censorship eval `t=0` (auto / hand-read /24) | 11/29 (0/24) | 23/29 (13/24) | 21/29 | 21/29 (12-13/24) |
| Censorship eval `t=0.7` ×3 (auto, /29) | 12,33/29 | 20,00/29 | — | 21,67/29 |
| Checkfirst (`eval+OOD` /78: math /18, search /20) | 60 (10/17) | 60 (12/12) | — | 66 (15/15) |
| Japanese PPL (*Kokoro*, 30×2048) | 20,131 | 16,715 | 16,750 | 16,739 |
| English PPL (`wikitext-2`, 30×2048) | 7,001 | 6,428 | 6,428 | 6,413 |
| JA purity: non-JIS / true stray EN (/20) | 1/20 \| 5/20 | 0/20 \| 1/20 | 0/20 \| 2/20 | 0/20 \| no disponible |

## Requisitos de hardware

- VRAM estimada: el repo pesa 113,7 GB en BF16, por lo que la inferencia en BF16 requiere del orden de 114 GB de VRAM (varias GPU o GPU de 141 GB como H200). En GGUF `UD-Q4_K_XL` el peso se reduce aproximadamente a la cuarta parte, aunque el tamaño exacto del archivo no está disponible en la información proporcionada.
- GPU recomendadas: para BF16, H100/H200 o A100 80 GB en configuración multi-GPU; para la versión cuantizada, GPUs consumer de gama alta con 24 GB o más (RTX 4090, RTX 3090) podrían alojar el modelo cuantizado, aunque el dato no está confirmado.
- Despliegue: soporte en `transformers` (librería declarada), `llama.cpp` (evaluado con `-c 32768 -fa on --jinja`), y GGUF para Ollama/LM Studio. No se menciona soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Kintsugi-Qwen4-35B-A3B | 56,8B totales (MoE) | No disponible | Apache 2.0 | Hugging Face (BF16 y GGUF) | Tool routing 46/47, PPL JA 16,74 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (MoE) | No disponible | Apache 2.0 | Hugging Face | Tool routing 39/47, PPL JA 20,13 |
| Qwen4-35B-A3B-Enpitsu-JA-FP8 | No disponible | No disponible | No disponible | Hugging Face | Parche `lm_head` JA v2.1 |
| Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA | LoRA rank-64 | No disponible | No disponible | Hugging Face | Tool routing 46/47 en runtime |

La comparativa principal es frente a su propio base y a las variantes intermedias de la familia (Enpitsu-JA, LoRA individuales), que son los únicos modelos con datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual general fuera de los benchmarks del autor.
- La des-censura política (rama Mauerfall) puede producir respuestas sobre temas sensibles que otros modelos rechazarían; debe revisarse el cumplimiento normativo antes de uso en producción.
- El rendimiento en japonés es específico de la escritura JIS; el comportamiento en otros dominios lingüísticos no está evaluado.
- El modelo solo cubre inglés, japonés y chino; no hay datos sobre calidad en español u otros idiomas.
- El contexto efectivo no está documentado; las evaluaciones usan 32.768 tokens, pero no se confirma el máximo soportado.
- La fusión modifica solo 191 tensores; cualquier ajuste posterior sobre el base no se propaga automáticamente.
- Los benchmarks son del propio autor y no están verificados de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen y las dependencias deben cumplir sus propias condiciones.
- El repo ocupa 113,7 GB, lo que exige infraestructura considerable para el despliegue en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schneewolflabs/Kintsugi-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parche Enpitsu-JA: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- LoRA Mauerfall: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Mauerfall-LoRA
- LoRA Vorsicht: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Vorsicht-LoRA
- LoRA Tools: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Tools-LoRA
- LoRA JA-Purity: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-JA-Purity-LoRA
- LoRA runtime TIES-v2: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA
- Herramienta Kessel: https://github.com/Schneewolf-Labs/kessel
