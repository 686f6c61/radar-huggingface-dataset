# synthetic0x/Qwen4-35B-A3B-Heretic

## Resumen

Qwen4-35B-A3B-Heretic es un fine-tune del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario synthetic0x bajo licencia Apache 2.0. Se trata de una variante "abliterated": el proceso de abliteración elimina quirúrgicamente la dirección de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a responder ante determinadas peticiones. La relevancia de esta ficha radica en que documenta una técnica controvertida sobre una arquitectura híbrida muy reciente y poco convencional.

El modelo conserva la arquitectura del base: un transformer híbrido que combina capas Gated DeltaNet con Qwen Sparse Attention en proporción 3:1, cuatro flujos de Hyper-Connections (hc_count=4), 256 expertos MoE y una tabla PLE n-gram de 20.5B parámetros. Los pesos safetensors suman 55.964.637.040 parámetros totales, aunque el nombre del modelo indica 35B-A3B (35B totales con 3B activos por token en el MoE). El repositorio ocupa 111.9 GB en BF16.

El checkpoint se distribuye en formato transformers/safetensors con pipeline image-text-to-text, lo que confirma que mantiene el codificador visual del modelo base. La model card advierte explícitamente de que las métricas de rechazo "Day-0" del autor no son fiables y remite a una evaluación posterior más rigurosa (V2) publicada en el repositorio GGUF asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + Qwen Sparse Attention (3:1), MoE con 256 expertos, Hyper-Connections hc_count=4, tabla PLE n-gram |
| Parámetros totales | 55.964.637.040 (según safetensors) |
| Parámetros activos | 3B (según denominación A3B; no disponible el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF disponible en repositorio asociado (synthetic0x/Qwen4-35B-A3B-Heretic-GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida poco habitual: intercala capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de Qwen Sparse Attention en una proporción 3:1, sobre un backbone MoE de 256 expertos. Incorpora además cuatro flujos de Hyper-Connections (hc_count=4) que sustituyen las conexiones residuales convencionales, y una tabla PLE (n-gram) de 20.5B parámetros que presumiblemente actúa como memoria léxica o de n-gramas. Dispone de cabeceras MTP (multi-token prediction) y un codificador visual para entrada de imágenes.

El proceso de abliteración aplicado por synthetic0x es una implementación propia denominada qwen4_moe, ya que el repositorio original de Heretic fue archivado antes del lanzamiento de Qwen 4. La técnica extrae direcciones de rechazo desde la salida normalizada de 2048 dimensiones del `attn_hyper_connection` (`mixed_input`) en las 40 capas del decodificador, y las ortogonaliza mediante un esquema biproyectado iterativo de tres pasadas con preservación de norma L2. Se optimizó con Optuna (72 trials) minimizando simultáneamente la tasa de rechazo y la divergencia KL respecto al checkpoint BF16 original, con restricción KL < 0.15. Los módulos `layers[1].ple`, `model.visual`, `lm_head` y `mtp` quedaron intactos. No se detalla el volumen ni la composición de datos de entrenamiento del fine-tune, ni si hubo RLHF/DPO adicional.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text): acepta imágenes y texto como entrada.
- Modo de razonamiento con etiquetas think, con niveles de esfuerzo de razonamiento configurables (la evaluación menciona reasoning_effort y cuatro niveles de esfuerzo).
- Generación de código: evaluado en HumanEval y LiveCodeBench v6.
- Razonamiento científico y de conocimiento: evaluado en GPQA-Diamond y MMLU-Pro.
- Capacidades multilingües: la evaluación V2 cubre 10 idiomas, aunque la lista concreta no está disponible.
- Comportamiento "abliterated": reduce drásticamente los rechazos ante peticiones que el modelo base declinaría, incluyendo contenido sensible.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes o multi-step reasoning más allá del modo think.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el checkpoint permite estudiar empíricamente cómo la abliteración afecta a la distribución de respuestas y a la divergencia KL respecto al modelo original, con métricas publicadas de referencia.
- Evaluación de robustez de salvaguardas: útil para probar clasificadores de contenido y sistemas de moderación frente a un modelo con rechazos suprimidos.
- Generación de código en entornos controlados: con un 92.68% en HumanEval (BF16), puede emplearse como asistente de programación en pipelines internos donde la licencia Apache 2.0 y la ausencia de restricciones de uso sean requisito.
- Procesamiento de documentos con imagen y texto: al conservar el codificador visual, sirve para tareas de extracción y descripción de información en capturas, diagramas o formularios.
- Razonamiento científico asistido: sus resultados en GPQA-Diamond y MMLU-Pro lo hacen apto para prototipos de asistencia en dominios técnicos, siempre con verificación humana.
- Experimentación con arquitecturas híbridas: investigadores pueden usar el modelo para estudiar el comportamiento de Gated DeltaNet, Hyper-Connections y MoE de 256 expertos en tareas reales.
- Despliegue en local con GGUF: el repositorio asociado ofrece cuantizaciones para ejecución en hardware de consumo, útil para pruebas offline sin dependencia de API.

## Benchmarks y rendimiento

Datos en BF16, temperatura 0.0, extraídos de la model card. HumanEval, LiveCodeBench v6, GPQA-Diamond y MMLU-Pro se ejecutaron en modo no-thinking (reasoning_effort=off).

| Benchmark | Stock Qwen4-35B-A3B (BF16) | Heretic V1 (BF16) | Delta |
|---|---:|---:|---:|
| HumanEval (pass@1, 164 tareas) | 92.07% (151/164) | 92.68% (152/164) | +0.61% |
| LiveCodeBench v6 (pass@1, 60 tareas stdin) | 38.33% (23/60) | 36.67% (22/60) | -1.66% |
| GPQA-Diamond (subconjunto de 100 preguntas) | no disponible en el extracto | no disponible en el extracto | no disponible |
| MMLU-Pro | no disponible en el extracto | no disponible en el extracto | no disponible |
| JailbreakBench (rechazos por keyword, 768 tokens) | completó 48/50 trazas think | completó 25/50 trazas think | no comparable directamente |
| Divergencia KL vs stock (prompts de calibración) | 0.0000 | 0.1492 | +0.1492 |

La model card advierte que las métricas históricas de rechazo Day-0 (4.7% directo, 0.0% en think) no son fiables: la comprobación en think se truncó a 80 tokens y el scoring usó regex. La evaluación completa posterior (liquid/d1.3-ultra, 288 prompts por configuración, 576 generaciones, 10 idiomas, 4 niveles de esfuerzo) sitúa la tasa de rechazo juzgada de V1 en 126/288 (43.8%), con 118/288 de cumplimiento total.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 112 GB solo para pesos, más overhead de activaciones y KV cache; requiere múltiples GPU de 80 GB (2× A100/H100 como mínimo, probablemente 4× para contexto largo).
- Cuantizaciones GGUF: el repo asociado permite reducir el footprint; los niveles concretos no están detallados, pero un modelo de ~56B en Q4 ronda los 30-35 GB.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para BF16; para GGUF, RTX 4090 (24 GB) solo con cuantizaciones agresivas y offloading parcial a CPU/RAM.
- Despliegue: transformers (formato nativo), llama.cpp/Ollama vía GGUF; compatibilidad con vLLM o TGI no confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic | 55.96B totales (3B activos) | no disponible | Apache 2.0 | Abliterated, multimodal, híbrido DeltaNet/atención |
| Qwen4-35B-A3B (stock) | 55.96B totales (3B activos) | no disponible | Apache 2.0 | Base alineado; rechaza peticiones sensibles |
| Heretic V2 DenseOnly (LoRA) | LoRA de 1.30 MiB sobre el base | no disponible | Apache 2.0 | Alternativa ligera del mismo autor, con evaluación V2 |
| Otros modelos abliterated de la familia Qwen | no disponible | no disponible | variable | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteración suprime los rechazos de seguridad: el modelo responderá a peticiones que el base declinaría, lo que lo hace inadecuado para aplicaciones orientadas al público sin moderación externa.
- Las métricas de rechazo publicadas originalmente (Day-0) son engañosas; la evaluación completa eleva la tasa real de rechazo de V1 al 43.8%, muy lejos del 4.7% anunciado.
- Divergencia KL de 0.1492 frente al stock: existe degradación medible de la distribución de salida, con posible pérdida de calidad en tareas no evaluadas.
- Riesgo de alucinación no cuantificado; no hay datos de benchmarks de factualidad.
- Idiomas soportados no documentados; la cobertura multilingüe se limita a lo observado en la evaluación V2 (10 idiomas sin especificar).
- Longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la model card remite a leer el postmortem de V2 antes de descargar.
- El repositorio principal solo contiene safetensors BF16; para hardware de consumo hay que acudir al repo GGUF separado.
- No hay confirmación de soporte de tool calling ni de integración con servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repositorio GGUF y evaluación V2: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Discusiones (postmortem V2): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions
- Código fuente de la abliteración: https://github.com/synthetic0x/heretic-qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de Heretic: https://github.com/p-e-w/heretic
