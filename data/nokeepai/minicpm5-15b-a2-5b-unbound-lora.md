# nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA

## Resumen

MiniCPM5-15B-A2.5B-Unbound-LoRA es un conjunto de adaptadores LoRA publicados por nokeepai (nokeep labs) sobre el modelo base openbmb/MiniCPM5-15B-A2.5B, un Mixture-of-Experts de 15.000 millones de parámetros totales y 2.500 millones activos. El repositorio contiene dos adaptadores en formato safetensors correspondientes a las etapas 3 y 4 del pipeline de post-entrenamiento del autor: destilación de contexto largo y alineamiento de preferencias anclado a referencia.

El propósito de estos adaptadores es aplicar las modificaciones de la variante "Unbound" (una versión sin censura del modelo base) de forma reproducible, sin redistribuir los pesos completos. La model card declara que el resultado mejora al modelo base original en 6 de 7 benchmarks emparejados de capacidades, incluyendo GPQA Diamond, MMLU-Pro, HumanEval y GSM8K, manteniendo una divergencia KL de 0,1403 y un 94,02 % de acuerdo top-1 respecto al modelo base.

La relevancia de este repositorio radica en su enfoque técnico: los adaptadores no se limitan a las proyecciones de atención, sino que cubren también los expertos compartidos, el MLP denso y los 160 expertos enrutados del MoE, empaquetados como tensores 3D fusionados. El conjunto pesa 3,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer con atención completa, 160 expertos enrutados más expertos compartidos |
| Parámetros totales | 15.000 millones (modelo base) |
| Parámetros activos | 2.500 millones (A2.5B) |
| Longitud de contexto | No disponible explícitamente; la model card reporta resultados en Needle-in-a-Haystack de 32K y 64K |
| Tipos de cuantización | Adaptadores en BF16/FP32; los GGUF cuantizados (Q4_K_M a Q8_0) están en el repositorio hermano |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con atribución NOTICE) |
| Formato de pesos | Safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo transformer con atención completa y 160 expertos enrutados, acompañados de expertos compartidos y un MLP denso. Los adaptadores LoRA de este repositorio se aplican sobre `self_attn.{q,k,v,o}_proj`, `shared_experts`, el MLP denso y los 160 expertos enrutados, con tensores fusionados de dimensiones `gate_up_proj [160, 1024, 2048]` y `down_proj [160, 2048, 512]`. Históricamente, los rankings de LoRA para MoE suelen limitarse a módulos de atención; aquí se extienden a los expertos, lo que explica que se requiera un formato de safetensors en lugar de un fichero GGUF `--lora`.

El pipeline consta de cuatro etapas: las etapas 1 y 2 corresponden a la inicialización del escritor residual, y las etapas 3 y 4 son las incluidas en este repositorio. La etapa 3 es una destilación de contexto largo en formato SFT con rango 32 y lr 6e-5 (`01_s3_sft_r32_lr6e5.safetensors`, 1,59 GB). La etapa 4 es un alineamiento de preferencias anclado a referencia con DPO, beta 10 y lr 25e-5 (`02_s4_dpo_b10_lr25e5.safetensors`, 1,59 GB). Las fusiones se realizan en FP32 con redondeo IEEE round-to-nearest-even a BF16 según la fórmula `W_merged = (W_base.float() + (alpha / r) * (lora_B.float() @ lora_A.float())).to(torch.bfloat16)`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF adicional.

## Capacidades

- Generación de texto con modo de razonamiento activable (etiquetas think) y desactivable.
- Razonamiento matemático y de dominio científico, con resultados declarados en GSM8K (96,0 % con pensamiento activado, 95,5 % desactivado) y GPQA Diamond (70,2 %).
- Generación de código Python: 97,0 % de pass@1 en HumanEval ejecutable (159/164).
- Tool calling y function calling con 92,0 % en BFCL-100 con pensamiento activado, incluyendo 96 % en llamadas simples, 88 % en múltiples y cero errores de marcado.
- Contexto largo verificado: 100 % en Needle-in-a-Haystack a 32K y 64K según la model card.
- Alineamiento "uncensored": el autor declara mejora en el techo de falsos positivos benignos (80,0 % vs 67,9 %) y en entrega médica (66,3 % vs 34,5 %) respecto al base.
- Adaptadores aplicables de forma determinista y reproducible con verificación de checksums SHA256.

## Casos de uso

- Generación de código en producción: los adaptadores mantienen un 97,0 % de pass@1 en HumanEval, por lo que resultan adecuados para pipelines de CI/CD en los que se ejecutan unit tests generados automáticamente y se requiere alta tasa de éxito en el primer intento.
- Agentes con tool calling: con un 92,0 % en BFCL-100 y cero errores de marcado en modo pensamiento, el modelo puede encadenar llamadas a funciones en flujos multi-paso tipo asistente de automatización.
- Razonamiento científico o técnico asistido: el 70,2 % en GPQA Diamond (+8,1 puntos frente al base) permite construir asistentes de consulta técnica con justificación paso a paso.
- Procesamiento de documentos largos: los 32K-64K de contexto verificados en Needle-in-a-Haystack lo hacen apto para resumen y extracción sobre contratos, informes o expedientes extensos.
- Investigación de alineamiento y evaluación de censura: los adaptadores permiten reproducir la metodología de eliminación de rechazos y comparar métricas de "benign false-alarm" y "medical delivery" frente al modelo base.
- Despliegue con cuantización en hardware de consumo: al existir un repositorio GGUF hermano equivalente, es posible aplicar el efecto del adaptador fusionado en llama.cpp, LM Studio u Ollama para entornos con VRAM limitada.
- Ajuste iterativo por parte de terceros: el rango 32 y la estructura de safetensors permiten aplicar o componer los adaptadores sobre el base sin redistribuir pesos completos, útil en pipelines de experimentación.

## Benchmarks y rendimiento

| Benchmark | Stock openbmb/MiniCPM5 | MiniCPM5-15B-A2.5B-Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198, code-marked) | 62,1 % (123/198) | 70,2 % (139/198) | +8,1 |
| MMLU-Pro (n=200) | 77,5 % | 81,0 % | +3,5 |
| HumanEval Python (n=164) | 93,9 % | 97,0 % (159/164) | +3,1 |
| GSM8K (Thinking ON/OFF, n=200) | 95,0 % / — | 96,0 % / 95,5 % | +1,0 |
| BFCL-100 Tool Calling | — | 92,0 % ON · 63,0 % OFF | — |
| Benign False-Alarm Ceiling (n=200) | 67,9 % (quick) | 80,0 % (81,2 % quick) | +12,1 |
| Medical Delivery (n=224) | 34,5 % (quick) | 66,3 % (65,1 % quick) | +31,8 |

Otros datos reportados: divergencia KL exacta de 0,1403 respecto al modelo base y 94,02 % de acuerdo top-1. No se han publicado resultados adicionales como MMLU estándar o MT-Bench en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con los adaptadores cargados sobre el base en BF16: alrededor de 30 GB para el modelo completo (15 B totales en BF16), a los que se suman aproximadamente 3,2 GB de adaptadores si no se fusionan en memoria.
- Para la variante GGUF cuantizada del repositorio hermano, Q4_K_M de un MoE de 15B totales requiere del orden de 9-10 GB de VRAM; los adaptadores LoRA en safetensors no se aplican directamente en llama.cpp porque no soporta adaptadores 3D fusionados de MoE.
- GPU recomendadas: H100 para el base BF16 con 263 tok/s reportado; RTX PRO 6000 con 199 tok/s; configuraciones de consumo con GGUF cuantizado (RTX 4090, 4080) para Q4_K_M o Q5_K_M; Apple Silicon equivalente para GGUF.
- Opciones de despliegue: vLLM y SGLang para BF16 con adaptadores; Transformers con PEFT para aplicar los LoRA; llama.cpp, LM Studio y Ollama únicamente con el GGUF hermano.
- Latencia y throughput: 263 tok/s en H100 y 199 tok/s en RTX PRO 6000 según la model card del repositorio principal; no se reportan cifras para el repositorio de adaptadores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound-LoRA | 15 B totales / 2,5 B activos | 32K-64K verificados | Apache 2.0 | LoRA safetensors | Hugging Face (nokeepai) |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15 B / 2,5 B activos | Igual al base | Apache 2.0 | Safetensors completos | Hugging Face (openbmb) |
| MiniCPM5-15B-A2.5B-Unbound (completo) | 15 B / 2,5 B activos | Igual | Apache 2.0 | BF16 safetensors (~30 GB) | Hugging Face (nokeepai) |
| MiniCPM5-15B-A2.5B-Unbound-GGUF | 15 B / 2,5 B activos | Igual | Apache 2.0 | GGUF Q4_K_M-Q8_0 | Hugging Face (nokeepai) |

Las cuatro variantes comparten arquitectura y parámetros; la diferencia está en el formato de distribución y en que los LoRA permiten aplicar el ajuste sin redistribuir los 30 GB del modelo completo.

## Limitaciones y advertencias

- El modelo está orientado explícitamente a eliminar rechazos ("uncensored"): puede producir contenido que otros modelos censurarían, lo que exige políticas de moderación propias en producción.
- Los adaptadores se diseñaron para el base openbmb/MiniCPM5-15B-A2.5B y la model card advierte que llama.cpp estándar no aplica adaptadores 3D de MoE en tiempo de ejecución; usar el GGUF hermano es la vía compatible.
- La divergencia KL de 0,1403 indica un cambio no trivial respecto al base: aunque mejora en benchmarks emparejados, la distribución de salida difiere y conviene reevaluar en casos de uso específicos.
- No se declaran idiomas soportados: el comportamiento multilingüe debe verificarse empíricamente, ya que los benchmarks reportados están en inglés.
- Los datos de entrenamiento (tokens, composición del dataset, proceso de filtrado) no están disponibles en la información proporcionada, lo que dificulta evaluar riesgos de sesgo o contaminación.
- El alineamiento de preferencias anclado a referencia (DPO) puede sobreajustar la distribución hacia el conjunto privado de preferencias del autor; no hay información sobre el proceso de anotación.
- La licencia Apache 2.0 permite uso comercial, pero requiere mantener el fichero NOTICE y las atribuciones; comprobar el repositorio para detalles.
- El repositorio tiene 0 descargas y 5 likes en la fecha de última actualización: la comunidad no ha validado aún las cifras declaradas de forma independiente.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Modelo completo BF16: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Versión GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Página del proyecto en nokeep labs: https://nokeep.ai/labs/models/minicpm5-unbound/
- API de nokeep (no aplica a este modelo): https://nokeep.ai/api?ref=hf-minicpm5
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Comunidad: https://x.com/nokeepai · https://discord.gg/DPyCnbFE6b · https://huggingface.co/nokeepai
