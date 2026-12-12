# RTorney/Tarkh-Agent-Mobile-GGUF

## Resumen

Tarkh Agent Mobile GGUF es una colección de checkpoints cuantizados en formato GGUF distribuida por el autor RTorney bajo licencia Apache 2.0, orientada a la ejecución de agentes y asistentes de código en dispositivos móviles Android. No es un modelo único, sino un repositorio que agrupa destilaciones de nueve familias arquitectónicas distintas (Qwen3, Qwen3.5, Ministral-3, Granite-4.0, Phi-4-mini, SmolLM3, entre otras), destiladas a partir de un corpus de profesor Qwen4-35B-A3B verificado por ejecución. El objetivo declarado es ofrecer tool calling, uso de navegador, matemáticas y generación de código offline en teléfonos con entre 4 GB y 12 GB de RAM.

El repositorio combina técnicas de destilación con QAT (quantization-aware training), model soup y cuantización mixta propietaria denominada Tarkh-RCO, y publica una comparativa directa contra los GGUFs oficiales de Unsloth Dynamic 2.0 sobre un harness de cinco benchmarks (WikiText-2 PPL, BFCL-20, Live Chromium Browser-8, GSM8K-50 y HumanEval-30). El checkpoint de referencia del repositorio, según el metadato safetensors, tiene 999.885.952 parámetros, aunque el repositorio alberga variantes de hasta 8B; el tamaño total del repo es de 40 GB.

Su relevancia actual radica en el despliegue on-device de agentes con tool calling sin conexión, un nicho con pocas alternativas verificadas en hardware móvil real (las cifras de velocidad se midieron en un Samsung Galaxy S24 Ultra con Snapdragon 8 Gen 3). La información pública sobre metodología es extensa en marketing pero escasa en detalles reproducibles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only; el repositorio agrupa 9 familias arquitectónicas distintas (Qwen3, Qwen3.5, Ministral-3, Granite-4.0, Phi-4-mini, SmolLM3, entre otras) |
| Parametros totales | 999.885.952 (metadato safetensors del checkpoint de referencia); las variantes del repo van de ~1.7B a 8B |
| Parametros activos | no disponible (no se declara ningún checkpoint MoE en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, IQ3_XXS (comparativa), cuantización mixta propietaria Tarkh-RCO |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como metadato de parámetros) |

## Arquitectura y entrenamiento

Cada checkpoint es una destilación de un profesor Qwen4-35B-A3B sobre un corpus verificado por ejecución, aplicando Quantization-Matched STE QAT (entrenamiento consciente de cuantización con estimador de gradiente recto), destilación white-box con KL sobre el top-32 de logits, y un "Ultra-Hybrid Model Soup" que promedia pesos de varios fine-tunes. Posteriormente se aplica la cuantización mixta Tarkh-RCO, que asigna precisión distinta por capa o tensor. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación declarada es el emparejamiento entre el proceso de cuantización y el entrenamiento (QAT), de modo que el modelo se optimiza para el formato final Q4 en lugar de cuantizarse a posteriori. Las arquitecturas base son transformers estándar de las familias citadas; no se emplean SSM ni mecanismos híbridos propios. No se documentan detalles sobre decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Tool calling y function calling, evaluado con BFCL-20 (varios checkpoints reportan 100% en esta prueba).
- Uso de navegador agéntico (browser-use), evaluado con Live Chromium Browser-8.
- Razonamiento matemático (GSM8K-50) y generación de código Python verificada por ejecución (HumanEval-30, pass@1).
- Ejecución on-device en Android mediante la app Tarkh y llama.cpp, sin llamadas a la nube.
- Generación de presentaciones PowerPoint offline (según la model card).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente de código offline en móvil: los checkpoints Qwen3-4B y Qwen3-8B permiten autocompletar y generar funciones Python en el propio teléfono, útil en entornos sin conectividad o con requisitos de privacidad.
- Agente de automatización de navegador: el modelo puede emitir llamadas de herramienta para controlar un navegador Chromium embebido, adecuado para tareas de extracción de datos o rellenado de formularios en dispositivos.
- Atención al cliente en inglés o francés sin backend: con tool calling para consultar APIs internas, desplegable en apps móviles con 4-12 GB de RAM.
- Asistente de matemáticas educativas: el checkpoint Phi-4-mini reporta 88% en GSM8K-50, suficiente para resolución de problemas escolares paso a paso en local.
- Generación de presentaciones en movilidad: la model card declara soporte de PowerPoint offline, útil para crear borradores de diapositivas sin conexión.
- Prototipado de agentes multi-paso en investigación: el harness público (BFCL, Browser-8, HumanEval) permite reproducir la evaluación en un S24 Ultra y comparar variantes de cuantización.
- Integración en pipelines CI/CD para validación de código: HumanEval con ejecución real de Python permite usar el modelo como generador y verificador en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el harness de cinco pruebas (compuesto TPAI/100), medidos en Samsung Galaxy S24 Ultra:

| Checkpoint | Tamano | TPAI | Comparativa declarada | Velocidad movil |
|---|---|---|---|---|
| Qwen3-4B Apex-Soup RCO-Mobile | 2,30 GB | 95,5 | +13,4 vs Unsloth Q4_K_M | 8,7 t/s (2,75 GiB) |
| Qwen3.5-4B QAT-DistillV5 Soup80 | 2,55 GB | 94,8 | +7,7 vs Unsloth Q4_0; PPL 8,40 | 8,3 t/s (2,78 GiB) |
| Ministral-3-3B DistillV5 | 2,15 GB | 94,0 | +11,8 vs Unsloth Q4_K_M; PPL 8,07 | 100% BFCL y Browser |
| Qwen3-8B DistillV5 Soup50 | 5,03 GB | 93,2 | PPL 7,84 vs 9,78 Unsloth | 100% BFCL; telefonos de 12 GB |
| Granite-4.0-Micro DistillV5 | 2,10 GB | 87,0 | +21,4 vs Unsloth Q4_K_M; PPL 9,56 | 100% BFCL; 87,5% Browser |
| Phi-4-mini DistillV5 | 2,49 GB | 87,0 | +6,2 vs Unsloth Q4_K_M | 95% BFCL; 90% HE; 88% GSM8K |
| Qwen3-4B Apex-QAT RCO-Match | 1,68 GB | 85,1 | +24,9 vs Unsloth UD-IQ3_XXS | ultra-compacto |
| Qwen3-1.7B Ultra-Hybrid-Soup | 1,05 GB | 80,2 | +20,1 vs Unsloth Q4_K_M; PPL 11,72 | 22,4 t/s (1,47 GiB) |
| SmolLM3-3B DistillV5 | 1,81 GB | no disponible | no disponible | no disponible |

No se han publicado resultados independientes que verifiquen estas cifras; todas proceden del autor.

## Requisitos de hardware

- VRAM/RAM estimada: de ~1,5 GiB (Qwen3-1.7B Q4_0) a ~2,8 GiB (Qwen3-4B y Qwen3.5-4B) y ~5 GB de fichero para Qwen3-8B, que requiere teléfonos de 12 GB de RAM.
- GPU de escritorio recomendadas: cualquier GPU con 4-8 GB de VRAM para las variantes de 1,7B-4B; 8-12 GB para la de 8B. No se documentan pruebas en A100/H100.
- Consumer GPU: cabe en RTX 3060 8 GB, RTX 4060, RTX 4090 para todas las variantes; las de 1,7B-4B funcionan incluso en iGPU.
- Despliegue: llama.cpp, app Tarkh (Android arm64-v8a), y por formato GGUF es compatible con Ollama y otros runners GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: 8,3-8,7 t/s en Snapdragon 8 Gen 3 para modelos de 4B y 22,4 t/s para el de 1,7B, con 6 hilos. No hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TPAI declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tarkh Qwen3-4B Apex-Soup | ~4B | no disponible | 95,5 | Apache 2.0 | GGUF en HF |
| Unsloth Qwen3-4B Q4_K_M | ~4B | no disponible | 82,1 (implícito por +13,4) | Apache 2.0 | GGUF en HF |
| Tarkh Qwen3-8B DistillV5 | ~8B | no disponible | 93,2 | Apache 2.0 | GGUF en HF |
| Tarkh Phi-4-mini DistillV5 | ~3,8B | no disponible | 87,0 | Apache 2.0 | GGUF en HF |

La comparativa se limita a los datos del propio autor frente a los GGUFs oficiales de Unsloth; no hay comparaciones con modelos de referencia como Llama 3.2 o Gemma 3 en la información disponible.

## Limitaciones y advertencias

- Solo se declaran idiomas inglés y francés; el rendimiento en castellano no está evaluado.
- Los benchmarks son internos del autor, sin verificación independiente ni detalles de prompts o semillas.
- El repositorio mezcla nueve arquitecturas y varios tamaños; el metadato de 999.885.952 parámetros no representa a todas las variantes, lo que puede confundir en la selección.
- Riesgo de alucinación en tool calling: aunque BFCL reporta 100% en varios checkpoints, no se documenta la tasa de llamadas inválidas en producción.
- No se especifica la longitud de contexto, dato crítico para agentes multi-turno.
- El tamaño del repo (40 GB) y la ausencia de pipeline declarado dificultan la integración automática.
- Licencia Apache 2.0 permite uso comercial, pero las arquitecturas base subyacentes (Qwen, Mistral, IBM Granite, Microsoft Phi) tienen sus propias condiciones que conviene revisar.
- Las velocidades medidas en un único dispositivo (S24 Ultra) no son extrapolables a otros SoC.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Tarkh-Agent-Mobile-GGUF
- GitHub del proyecto: https://github.com/RubenTorney/tarkh
- Releases APK Android: https://github.com/RubenTorney/tarkh/releases
- Checkpoint flagship Qwen4-35B-A3B: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Checkpoint flagship MiniCPM5-15B: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Checkpoint flagship Inkling-2-Mini: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
