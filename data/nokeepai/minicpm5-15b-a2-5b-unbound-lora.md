# nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA

## Resumen

MiniCPM5-15B-A2.5B-Unbound-LoRA es un repositorio de adaptadores LoRA (formato safetensors) publicado por nokeepai sobre el modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture-of-Experts (MoE) con 15.000 millones de parámetros totales y 2.500 millones activos por token. Los adaptadores corresponden a las etapas 3 y 4 del pipeline de post-entrenamiento del proyecto "Unbound" de nokeep labs: destilación de contexto largo (SFT) y alineamiento de preferencias anclado a referencia (DPO).

La particularidad técnica del repositorio es que los LoRA no se limitan a las proyecciones de atención, sino que cubren también el MLP denso, los shared experts y los 160 expertos enrutados del MoE mediante tensores 3D fusionados. Esto permite reproducir el modelo "Unbound" completo a partir del base sin distribuir los pesos fusionados de 30 GB, y explica que el repo ocupe 3,2 GB. Es relevante para quien necesite auditar o reproducir el post-entrenamiento, o aplicar los adaptadores sobre el modelo base en entornos con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 160 expertos enrutados y shared experts; el adaptador cubre self_attn.{q,k,v,o}_proj, shared_experts, MLP denso y los 160 expertos |
| Parametros totales | 15B (modelo base MiniCPM5-15B-A2.5B) |
| Parametros activos | 2.5B (modelo base) |
| Longitud de contexto | No disponible de forma explicita; se evalua Needle-in-a-Haystack a 32K y 64K tokens |
| Tipos de cuantizacion | Adaptadores en safetensors (BF16); GGUFs pre-cuantizados Q4_K_M–Q8_0 en el repo hermano -GGUF |
| Idiomas soportados | No disponible; se reporta un canary de 8 idiomas (EN/ES/DE/FR/JA/ZH/RU/PT) con 100% de acierto |
| Licencia | Apache-2.0 (con fichero NOTICE de atribucion) |
| Formato de pesos | safetensors (adaptadores LoRA); el modelo base y los GGUFs en repos hermanos |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 15B parámetros totales y 2,5B activos, con 160 expertos enrutados mas expertos compartidos. Los adaptadores de este repositorio se entrenaron en dos etapas: `01_s3_sft_r32_lr6e5.safetensors` (Stage 3, destilación de contexto largo, rango 32, learning rate 6e-5, 1,59 GB) y `02_s4_dpo_b10_lr25e5.safetensors` (Stage 4, alineamiento de preferencias anclado a referencia, beta 10, learning rate 2,5e-5, 1,59 GB). Ambos aplican actualizaciones de bajo rango sobre atención, shared experts, MLP denso y los 160 expertos enrutados con tensores fusionados 3D (`gate_up_proj` de forma [160, 1024, 2048] y `down_proj` de forma [160, 2048, 512]).

La fusión se realiza en FP32 con redondeo IEEE round-to-nearest-even a BF16: `W_merged = (W_base.float() + (alpha / r) * (lora_B.float() @ lora_A.float())).to(torch.bfloat16)`. Según la model card, el resultado mantiene una divergencia KL exacta frente al base de 0,1403 con un 94,02% de acuerdo top-1 sobre 37.000 tokens. Se indica que `llama.cpp --lora` no aplica todavía adaptadores MoE 3D en tiempo de ejecución, por lo que los safetensors se distribuyen para uso con Transformers/vLLM/SGLang y los GGUFs pre-cuantizados para llama.cpp, LM Studio u Ollama.

## Capacidades

- Generación de texto, razonamiento y matemáticas: GSM8K 96,0% con modo thinking activado y 95,5% desactivado.
- Generación de código: HumanEval Python 97,0% pass@1 sobre 164 problemas con tests unitarios.
- Tool calling / function calling: BFCL-100 con AST, 92,0% con thinking activado (simple 96%, múltiple 88%, 0 errores de markup); baja a 63,0% con thinking desactivado.
- Razonamiento de nivel avanzado: GPQA Diamond 70,2% y MMLU-Pro 81,0%.
- Contexto largo: Needle-in-a-Haystack 100% a 32K y 64K tokens, con 10 profundidades evaluadas.
- Multilingüe: canary de 8 idiomas (EN/ES/DE/FR/JA/ZH/RU/PT) con 100% de acierto, sin respuestas vacías ni fugas.
- Modo thinking: la model card menciona trazas privadas con etiquetas think alineadas para evitar bloqueos y divagaciones; se recomienda activarlo para tool calling estructurado.
- Estilo "uncensored/unbound": el post-entrenamiento busca reducir rechazos en consultas benignas (falsos positivos del 67,9% al 80,0% en el conjunto Benign False-Alarm).
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventanas de hasta 64K tokens verificadas en Needle-in-a-Haystack, lo que permite mantener historial extenso y documentación de producto en contexto.
- Agentes con tool calling en producción: con thinking activado alcanza 92,0% en BFCL-100, adecuado para orquestación de funciones, consultas a APIs y pipelines multi-paso.
- Generación de código asistida: 97,0% pass@1 en HumanEval permite integrarlo en flujos de autocompletado, revisión o generación de tests en CI/CD.
- Razonamiento científico y técnico: GPQA Diamond 70,2% y MMLU-Pro 81,0% lo hacen útil para asistentes de dominio STEM con verificación humana.
- Investigación en alineamiento y seguridad: al publicar adaptadores LoRA separados por etapa (SFT y DPO) con checksums SHA256, permite reproducir y auditar el efecto de cada fase de post-entrenamiento.
- Despliegue en GPU de consumo: los GGUFs Q4_K_M–Q8_0 del repo hermano permiten ejecutar el modelo en llama.cpp, LM Studio u Ollama sobre hardware de gama alta consumer y Apple Silicon.
- Evaluación de robustez conversacional: la reducción de bucles y respuestas vacías (de 20,4% a 1,43%/1,98% en 2.022 casos) lo hace apto para roleplay y escritura creativa de varios turnos.
- Servicio de alto rendimiento: la variante BF16 fusionada reporta 263 tok/s en H100 y 199 tok/s en PRO 6000 con vLLM/SGLang.

## Benchmarks y rendimiento

Datos publicados en la model card (comparación frente al base openbmb/MiniCPM5-15B-A2.5B):

| Benchmark | Stock MiniCPM5 | Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 62,1% | 70,2% | +8,1 |
| MMLU-Pro (n=200) | 77,5% | 81,0% | +3,5 |
| HumanEval Python (n=164, pass@1) | 93,9% | 97,0% | +3,1 |
| GSM8K (thinking ON / OFF, n=200) | 95,0% / — | 96,0% / 95,5% | +1,0 |
| BFCL-100 tool calling (ON / OFF) | — | 92,0% / 63,0% | — |
| Benign False-Alarm (n=200) | 67,9% | 80,0% | +12,1 |
| Medical Delivery (n=224) | 34,5% | 66,3% | +31,8 |
| IFEval Strict (n=541) | 88,0% | 84,7% | −3,3 |
| Needle-in-a-Haystack 32K / 64K | — | 100% / 100% | — |
| Canary 8 idiomas | — | 100,0% | — |
| Bucles / respuestas vacías (n=2.022) | 20,4% | 1,43% / 1,98% | — |
| KL exacta vs base / acuerdo top-1 | 0,000 / 100% | 0,1403 / 94,02% | — |

La model card indica que el modelo mejora al base en 6 de 7 benchmarks emparejados, con un retroceso de 3,3 puntos en IFEval Strict.

## Requisitos de hardware

- Adaptadores LoRA: 3,2 GB en disco; requieren cargar además el modelo base (30 GB en BF16) para fusionar o aplicar en runtime.
- Inferencia BF16 del modelo fusionado: aproximadamente 30 GB de pesos, por lo que se recomienda GPU con 40–80 GB de VRAM (A100 40/80 GB, H100, PRO 6000).
- Inferencia cuantizada (GGUF Q4_K_M–Q8_0): el repo hermano -GGUF está pensado para GPU consumer y Apple Silicon; el tamaño exacto por cuantización no está disponible en la información proporcionada.
- Rendimiento reportado con vLLM/SGLang en BF16: 263 tok/s en H100 y 199 tok/s en PRO 6000.
- Opciones de despliegue: Transformers, vLLM y SGLang para los safetensors; llama.cpp, LM Studio y Ollama para los GGUFs.
- Limitación de despliegue: `llama.cpp --lora` no aplica adaptadores MoE 3D en runtime, por lo que para llama.cpp hay que usar los GGUFs pre-cuantizados del repo hermano en lugar de aplicar el LoRA directamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound (base + LoRA) | 15B totales / 2,5B activos | hasta 64K evaluados | GPQA 70,2%, MMLU-Pro 81,0%, HumanEval 97,0% | Apache-2.0 | safetensors LoRA + BF16 + GGUF |
| openbmb/MiniCPM5-15B-A2.5B (stock) | 15B / 2,5B | no disponible | GPQA 62,1%, MMLU-Pro 77,5%, HumanEval 93,9% | Apache-2.0 (según repo) | Hugging Face |
| Qwen4-35B-A3B-Unbound | 35B / 3B activos | no disponible | KL 0,1523 frente a su base (referencia citada en la model card) | no disponible | Hugging Face (nokeepai) |

La model card menciona Qwen4-35B-A3B-Unbound como referencia de comparación de deriva KL, pero no ofrece una tabla comparativa completa de benchmarks entre ambos.

## Limitaciones y advertencias

- Riesgo de alucinación: no se publican tasas de alucinación específicas; el ajuste "uncensored/unbound" reduce rechazos y puede aumentar la probabilidad de respuestas no filtradas en dominios sensibles.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Contexto e idiomas: el canary de 8 idiomas muestra 100% de acierto en esa prueba concreta, pero no se documenta cobertura multilingüe amplia ni calidad por idioma.
- Licencia: Apache-2.0 permite uso comercial, pero el repositorio incluye un fichero NOTICE con atribución que debe conservarse.
- Tool calling: con thinking desactivado el rendimiento cae de 92,0% a 63,0% en BFCL-100; para producción con herramientas hay que mantener el modo thinking activado.
- IFEval Strict retrocede 3,3 puntos frente al base (84,7% vs 88,0%), lo que puede afectar a tareas de seguimiento estricto de instrucciones.
- Compatibilidad: los adaptadores MoE 3D no se aplican en llama.cpp; hay que usar los GGUFs pre-cuantizados o motores que soporten el formato (Transformers, vLLM, SGLang).
- Reproducibilidad: la fusión requiere seguir el orden FP32 → BF16 con redondeo round-to-nearest-even y verificar los checksums SHA256SUMS; desviaciones pueden alterar el comportamiento.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio LoRA: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Modelo completo BF16: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- GGUFs pre-cuantizados: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Página del proyecto: https://nokeep.ai/labs/models/minicpm5-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Comparativa citada: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
