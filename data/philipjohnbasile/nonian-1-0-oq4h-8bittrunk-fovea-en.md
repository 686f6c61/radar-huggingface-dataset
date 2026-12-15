# philipjohnbasile/Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN

## Resumen

Nonian 1.0 oQ4h-8BitTrunk-Fovea-EN es una requantización híbrida en formato MLX del modelo MoE Qwen/Qwen4-35B-A3B, publicada por philipjohnbasile (Wisp Science Lab) bajo licencia Apache-2.0. El repositorio combina un tronco (trunk) reconstruido en 8 bits affine G64 a partir de los pesos BF16 originales, routers MoE mantenidos en BF16 completo y módulos de expertos enrutados conservados byte a byte en formato trellis Hadamard `t4`/`t5`. La cabeza de salida (`lm_head`) está recortada a 129.657 tokens de inglés y código (denominada Fovea-EN), lo que reduce el coste de la proyección final y habilita decodificación especulativa con un modelo draft DFlash2 de 4 bits.

El modelo está diseñado específicamente para Apple Silicon (MLX) y tareas de código, tool calling y razonamiento en inglés. Su relevancia radica en la estrategia de cuantización selectiva: en lugar de cuantizar uniformemente todo el modelo, protege los routers y los expertos enrutados (que son los módulos más sensibles al ruido de cuantización en arquitecturas MoE) y solo recomprime a 8 bits el tronco de atención, expertos compartidos y cabeza de salida, con métricas SQNR verificadas por módulo.

El repositorio ocupa 35,5 GB y requiere el runtime propietario "Nonian 1.0" con `omlx >= 0.8.6rc2`. La model card indica explícitamente que el repositorio aún no está publicado en Hugging Face y requiere verificación en GPU M5 Max y aprobación del fundador antes de su publicación definitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención QSA + atención lineal GDN) con hiper-conexiones, derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | No disponible (modelo base etiquetado como 35B-A3B, pero no se proporciona desglose verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine G64 (tronco, expertos compartidos, lm_head); trellis Hadamard `t4`/`t5` (expertos enrutados MoE); BF16 completo (routers MoE); draft DFlash2 en 4-bit G32 |
| Idiomas soportados | Inglés (cabeza de salida recortada a 129.657 tokens de inglés y código; para otros idiomas se remite a Nonian-1.0-Studio-MLX) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8 shards), librería MLX |

## Arquitectura y entrenamiento

El modelo no se reentrena: es una requantización del checkpoint Qwen/Qwen4-35B-A3B. La arquitectura subyacente combina bloques de atención QSA (`self_attn`, 50 módulos) con atención lineal GDN (`linear_attn`, 90 módulos), hiper-conexiones y una capa MoE con routers por capa (40 gates) y expertos enrutados (`switch_mlp`, 80 módulos). El tronco completo (262 módulos: QSA, GDN, expertos compartidos y proyecciones PLE) se reconstruye desde BF16 a 8-bit affine con grupo de 64, con SQNR mínimos entre 36,68 dB y 41,48 dB según el grupo de módulos. Los routers MoE se mantienen en BF16 sin cuantizar y los expertos enrutados se copian literalmente del checkpoint `Qwen4-35B-A3B-oQ4h-mtp` en formato trellis Hadamard (`46 t5 + 34 t4`).

La innovación principal es la cabeza de salida Fovea-EN: un `lm_head` de 129.664 filas (129.657 tokens válidos más 7 filas de relleno con `token_id=248046`) reconstruido a 8-bit G64 con SQNR de 41,18 dB y `max_abs_logit_diff = 0.0` frente a la máscara de logits completa. Esto habilita `fused_argmax_eligible: true` y compatibilidad con el draft DFlash2 de 4-bit G32 para decodificación especulativa. La identidad de hashing PLE de 3-gramas se preserva manteniendo `embed_tokens` sin recortar (248.320 filas). No se documentan datos de entrenamiento, composición del dataset ni etapas de RLHF/DPO, ya que el modelo base no se modifica.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Generación de código y tareas de programación (el checkpoint se evalúa específicamente en coding).
- Tool calling y function calling (incluido en la evaluación de 16 tareas del autor).
- Aplicación rápida de parches (fast-apply) sobre código.
- Capacidades de imagen a texto: el pipeline declarado es `image-text-to-text`.
- Decodificación especulativa mediante draft DFlash2 de 4 bits, con tasa de aceptación medida del 71,7 %.
- Caché de prefijos con continuidad de RoPE en caliente (speedup TTFT de 92,42x en repetición en caliente).
- Multilingüe limitado: la cabeza de salida está recortada a tokens de inglés y código; para otros idiomas se indica usar Nonian-1.0-Studio-MLX.

## Casos de uso

- Asistente de programación en local sobre Apple Silicon: el modelo puede generar y parchear código en inglés con 181,9 tok/s de decodificación en un M5 Max de 128 GB, adecuado para entornos de desarrollo sin conexión a la nube.
- Tool calling y agentes multi-paso: la evaluación de 16 tareas incluye tool calling y fast-apply, con 12/16 (75,0 %) de pass@1, lo que lo hace apto para pipelines de agentes que invocan herramientas externas.
- Autocompletado y edición de código en IDE con caché de prefijos: el speedup de 92,42x en TTFT en repetición en caliente permite reutilizar contexto de archivos abiertos sin recalcular el prompt.
- Aplicación automática de parches en CI/CD: el modelo puede recibir un diff o un informe de error y generar un parche, integrándose en pipelines de revisión automática.
- Procesamiento de imagen y texto: al declarar pipeline `image-text-to-text`, puede usarse para tareas que combinen capturas de pantalla de código o diagramas con instrucciones textuales.
- Inferencia especulativa de baja latencia: con el draft DFlash2 de 4 bits y una tasa de aceptación del 71,7 %, es adecuado para aplicaciones interactivas donde la latencia por token es crítica.
- Evaluación comparativa interna de cuantizaciones: sirve como referencia para medir el impacto de la cuantización selectiva (8-bit trunk + trellis experts) frente a alternativas como la variante Turbo.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Velocidad de decodificación en vivo (T=0, carga de coding) | 181,9 tok/s | M5 Max 128 GB, 8-bit Fovea-EN lm_head + DFlash2 |
| Tasa de aceptación DFlash2 | 71,7 % | Verificación especulativa exacta |
| Speedup TTFT en repetición en caliente | 92,42x | Caché de prefijos con continuidad de RoPE |
| Huella de memoria pico | 34,56 GiB | Medido en M5 Max 128 GB, swap delta 0,0 MiB |
| Evaluación de 16 tareas (coding, fast-apply, tool calling) | 12/16 (75,0 %) pass@1, 170,6 tok/s | Frente a Turbo: 11/16 (68,8 %), 154,5 tok/s |
| SQNR tronco QSA (50 módulos) | mín. 36,68 dB, media 38,86 dB, máx. 41,08 dB | Verificado en CPU |
| SQNR tronco GDN (90 módulos) | mín. 38,10 dB, media 39,73 dB, máx. 40,89 dB | Verificado en CPU |
| SQNR expertos compartidos (120 módulos) | mín. 36,82 dB, media 39,45 dB, máx. 40,73 dB | Verificado en CPU |
| SQNR lm_head Fovea-EN | 41,18 dB | `max_abs_logit_diff = 0.0` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son los medidos por el autor en M5 Max y la evaluación propia de 16 tareas.

## Requisitos de hardware

- VRAM/unified memory estimada: 34,56 GiB pico medidos en inferencia con DFlash2; el autor recomienda Apple Silicon con 48 GB o más de memoria unificada.
- GPU recomendadas: Apple M5 Max de 128 GB (medido); no se documentan pruebas en A100, H100 ni RTX 4090, y el formato MLX está orientado a Apple Silicon.
- Cabe en GPU consumer: sí, en Apple Silicon con al menos 48 GB de memoria unificada; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: runtime propietario "Nonian 1.0" con `omlx >= 0.8.6rc2`, overlay `oQh v2` trellis activado y `trust_remote_code=True` para el tokenizer/processor de Qwen4. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 181,9 tok/s de decodificación (T=0, coding) y 170,6 tok/s en la evaluación de 16 tareas, medidos en M5 Max.
- Modelo draft necesario para decodificación especulativa: philipjohnbasile/Nonian-1.0-DFlash2-4bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN | No disponible (base 35B-A3B) | No disponible | 12/16 (75,0 %) en eval propia; 181,9 tok/s | Apache-2.0 | Repo no publicado aún (requiere aprobación) |
| Nonian-1.0 Turbo | No disponible | No disponible | 11/16 (68,8 %) en eval propia; 154,5 tok/s | No disponible | Variante del mismo autor |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (etiqueta) | No disponible | No disponible | No disponible en la información | Hugging Face |
| Nonian-1.0-Studio-MLX | No disponible | No disponible | No disponible | No disponible | Hugging Face (para idiomas distintos del inglés) |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no se proporcionan datos de modelos externos de la misma categoría.

## Limitaciones y advertencias

- El repositorio no está publicado: la model card indica que requiere verificación en vivo en M5 Max (Pass 2) y aprobación explícita del fundador antes de su publicación.
- Solo inglés y código: la cabeza de salida está recortada a 129.657 tokens; para otros idiomas se debe usar Nonian-1.0-Studio-MLX.
- Requiere runtime propietario: no es un checkpoint estándar de transformers/vLLM; depende de `omlx >= 0.8.6rc2`, overlay trellis `oQh v2` y `trust_remote_code=True`.
- Dependencia de Apple Silicon: el formato MLX y las mediciones solo cubren Apple M5 Max; no hay datos de rendimiento en GPUs NVIDIA.
- Riesgo de alucinación: no se documenta evaluación de fidelidad factual ni de seguridad; los benchmarks propios se limitan a 16 tareas de coding.
- Sesgos: no se documentan análisis de sesgos; el recorte de vocabulario a inglés y código puede introducir sesgo lingüístico y de dominio.
- Sin datos de entrenamiento ni de ajuste: al ser una requantización del modelo base, hereda las limitaciones y sesgos de Qwen/Qwen4-35B-A3B, que no se detallan.
- Recuento de parámetros sin verificar: la información de Hugging Face advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros.
- Licencia Apache-2.0: permite uso comercial, pero el runtime propietario y las dependencias (`omlx`, overlay trellis) pueden tener condiciones propias no detalladas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release padre Nonian 1.0: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Modelo draft DFlash2: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Variante multilingüe: https://huggingface.co/philipjohnbasile/Nonian-1.0-Studio-MLX
- Wisp Science Lab: https://wisp.science/
