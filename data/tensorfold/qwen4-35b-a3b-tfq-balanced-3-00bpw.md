# TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw

## Resumen

Qwen4-35B-A3B-TFQ-Balanced-3.00bpw es una cuantización del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por TensorFold mediante su formato propietario TFQ (TensorFold Quantization) en su variante TFP6 v6. El checkpoint reduce el peso del modelo base en BF16 (113,6 GB) hasta un total de repositorio de 37,99 GB, manteniendo el peso de texto activo en GPU en 15,23 GB, lo que permite ejecutarlo en tarjetas gráficas de 16 a 24 GB de VRAM y en equipos Mac con 48 GB de memoria unificada.

El modelo base es un transformer híbrido con arquitectura MoE (mixture of experts) que combina 30 capas Gated DeltaNet con 10 capas de atención GQA completa con indexadores dispersos, 256 expertos enrutados con top-8 y un experto compartido con compuerta, Hyper-Connections de 4 flujos, una tabla PLE de n-gramas en la capa 1, una torre de visión de 27 capas y un drafter MTP nativo. La cuantización TFQ 3.00 aplica cuantización MCKP con relleno de agua sobre SwiGLU-Jacobian para los expertos MoE (12,34 GB), mantiene la PLE en FP8 oficial de Qwen (20,48 GB, alojada en RAM de host o NVMe) y usa Q8_g64 afín para los pesos no-MoE (2,89 GB). Los routers, las normas y las proyecciones GDN in_proj_a/b permanecen en BF16.

La relevancia de esta ficha radica en que demuestra que un modelo MoE multimodal de 35B con capacidades de codificación y conversación puede desplegarse en hardware de consumo con una degradación de calidad medida (KL de 0,0678 en WT2 64x4K, con 89,98 % de coincidencia top-1 frente al BF16 de referencia), superando en eficiencia a cuantizaciones públicas comparables como EXLR8 bit250 (15,80 GB, KL 0,1522) y EXLR8 K3 (17,81 GB, KL 0,0887) con menor huella de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet + 10 capas GQA completa con indexadores dispersos, 4-stream Hyper-Connections, torre de visión de 27 capas, drafter MTP nativo |
| Parametros totales | 24.485.178.003 (24,49 B) según safetensors; el nombre comercial indica 35B-A3B sobre el modelo base |
| Parametros activos | Top-8 de 256 expertos enrutados + 1 experto compartido con compuerta (A3B en el nombre del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen4-35B-A3B no detalla la ventana en esta ficha) |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 nativo con signo, zero-LUT, FLAG_A8_HADAMARD) a 3,00 bpw para MoE; FP8 E4M3 para PLE; Q8_g64 afín para no-MoE; BF16 para routers, normas y GDN in_proj_a/b |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (40 shards verificados con XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas Gated DeltaNet (estado recurrente lineal) con capas de atención GQA completa equipadas con indexadores dispersos, lo que reduce el coste de atención en contextos largos. El bloque MoE contiene 256 expertos enrutados con activación top-8 más un experto compartido con compuerta, y se complementa con Hyper-Connections de 4 flujos que permiten el intercambio de información entre capas. La capa 1 incorpora una tabla PLE de n-gramas que actúa como memoria léxica, y el modelo incluye una torre de visión de 27 capas y un drafter MTP nativo para decodificación especulativa.

La cuantización TFQ 3.00 es un trabajo de post-entrenamiento, no un reentrenamiento. Aplica cuantización MCKP (multiple-choice knapsack problem) con relleno de agua sobre la matriz Jacobiana de SwiGLU para asignar bits a los expertos MoE, resultando en 12,34 GB. La PLE se conserva en FP8 oficial de Qwen con escala E4M3 (0x3BA8) y se aloja fuera de la VRAM de la GPU (20,48 GB en RAM de host o NVMe). Los pesos no-MoE se cuantizan con Q8_g64 afín (2,89 GB). El formato TFP6 v6 usa int8 nativo con signo, sin tablas de búsqueda (zero-LUT), puramente ALU, con la bandera FLAG_A8_HADAMARD para activaciones. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno, según los tags del modelo (conversational).
- Generación y razonamiento sobre código (tag coding).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias a la torre de visión de 27 capas incluida en el repositorio.
- Decodificación especulativa mediante el drafter MTP nativo incluido (1,68 GB).
- Razonamiento multi-paso y agentes: no confirmado explícitamente en la información disponible, aunque la arquitectura MoE con top-8 y el drafter MTP son compatibles con estos flujos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están listados.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con 15,23 GB de VRAM de texto activo, el modelo cabe en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super) y de 24 GB (RTX 3090, RTX 4090), permitiendo inferencia local de un MoE multimodal sin depender de la nube.
- Estaciones de trabajo Mac: con 48 GB de memoria unificada, el modelo completo (35,71 GB de texto + PLE) se ejecuta en Apple Silicon, lo que habilita asistentes de código y conversación en portátiles de gama alta.
- Asistencia de programación en local: el tag coding y la ventana de contexto del modelo base lo hacen adecuado para autocompletado, revisión de código y generación de tests en entornos con requisitos de privacidad, sin enviar código a servicios externos.
- Procesamiento de documentos con imagen y texto: la torre de visión permite extraer información de capturas, diagramas o formularios combinados con instrucciones textuales, útil en pipelines de digitalización.
- Servicio de atención al cliente autoalojado: la naturaleza conversacional y el tamaño contenido permiten desplegar un chatbot multi-turno en una sola GPU de 24 GB, con la PLE en RAM de host para no consumir VRAM.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para estudiar el equilibrio entre bpw, KL y calidad top-1, dado que TensorFold publica la lineup completa con métricas comparables.
- Prototipado de agentes con decodificación especulativa: el drafter MTP incluido permite acelerar la generación en flujos de razonamiento multi-paso, siempre que el runtime soporte MTP.

## Benchmarks y rendimiento

Los datos publicados por TensorFold son métricas de divergencia KL frente al BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval). Se presentan a continuación:

| Checkpoint | VRAM texto GPU | Texto + PLE | WT2 64x4K KL (top-1) | WT2 16x2K KL (top-1) | 40x4K 5-dominios KL (top-1) |
|---|---:|---:|---:|---:|---:|
| TFQ 4.60 | 21,68 GB | 42,16 GB | 0,028773 (93,18 %) | 0,037067 (92,43 %) | 0,018488 (95,26 %) |
| TFQ 4.05 | 19,46 GB | 39,94 GB | 0,035108 (92,53 %) | 0,043808 (91,76 %) | 0,022252 (94,78 %) |
| TFQ 3.55 | 17,45 GB | 37,93 GB | 0,045190 (91,70 %) | 0,054813 (90,99 %) | 0,028201 (94,29 %) |
| **TFQ 3.00 (este)** | **15,23 GB** | **35,71 GB** | **0,067833 (89,98 %)** | **0,082105 (89,15 %)** | **0,042614 (93,08 %)** |
| TFQ 2.50 | 13,22 GB | 33,70 GB | 0,109758 (87,36 %) | 0,130206 (86,54 %) | 0,067948 (91,40 %) |
| TFQ 2.00 | 11,21 GB | 31,69 GB | 0,179072 (84,00 %) | 0,205570 (82,80 %) | 0,110791 (88,93 %) |

Comparativa directa con cuantizaciones públicas EXLR8 (misma referencia BF16):

| Checkpoint | VRAM texto GPU | WT2 64x4K KL (top-1 / top-5) | WT2 16x2K KL (top-1) |
|---|---:|---|---:|
| TFQ 4.60 | 21,68 GB | 0,028773 (93,18 % / 99,876 %) | 0,037067 (92,43 %) |
| EXLR8 K4 (4,00 bpw) | 21,84 GB | 0,034835 (92,56 % / 99,82 %) | 0,0430 (92,15 %) |
| TFQ 4.05 | 19,46 GB | 0,035108 (92,53 % / 99,835 %) | 0,043808 (91,76 %) |
| TFQ 3.55 | 17,45 GB | 0,045190 (91,70 % / 99,736 %) | 0,054813 (90,99 %) |
| EXLR8 K3 (3,00 bpw) | 17,81 GB | — | 0,0887 (88,61 %) |
| **TFQ 3.00 (este)** | **15,23 GB** | **0,067833 (89,98 % / 99,517 %)** | **0,082105 (89,15 %)** |
| EXLR8 bit250 (2,50 bpw) | 15,80 GB | — | 0,1522 (84,74 %) |
| TFQ 2.50 | 13,22 GB | 0,109758 (87,36 %) | 0,130206 (86,54 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM de texto activa en GPU: 15,23 GB (12,34 GB MoE TFP6 v6 + 2,89 GB Q8_g64 denso/atención/vocab; routers, normas y GDN in_proj_a/b en BF16).
- PLE: 20,48 GB en FP8 que se alojan en RAM de host o NVMe, sin ocupar VRAM discreta. Total texto + PLE: 35,71 GB.
- Repositorio completo: 37,99 GB (incluye 1,68 GB de drafter MTP y 0,60 GB de torre de visión de 27 capas).
- GPU objetivo: 16 a 24 GB de VRAM. Cabe en RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 3090 24 GB y RTX 4090 24 GB.
- Apple Silicon: equipos con 48 GB de memoria unificada (tag apple-silicon).
- Opciones de despliegue: el formato TFQ TFP6 v6 requiere el runtime TensorFold/TFQ (repositorios github.com/ashhart/TensorFold y github.com/ashhart/TFQ). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM texto GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-3.00 (este) | 24,49 B (safetensors) | No disponible | 15,23 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-4.60 | No disponible | No disponible | 21,68 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-3.55 | No disponible | No disponible | 17,45 GB | Apache-2.0 | Hugging Face |
| EXLR8 K3 (3,00 bpw) | No disponible | No disponible | 17,81 GB | No disponible | Público (referencia) |
| EXLR8 bit250 (2,50 bpw) | No disponible | No disponible | 15,80 GB | No disponible | Público (referencia) |

La comparativa se limita a cuantizaciones del mismo modelo base porque no se dispone de información sobre modelos alternativos de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,00 bpw introduce una divergencia medible frente al BF16: KL de 0,0678 en WT2 64x4K con 89,98 % de coincidencia top-1, lo que implica degradación de calidad respecto al modelo original.
- El formato TFQ TFP6 v6 requiere un runtime específico (TensorFold/TFQ); no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama según la información disponible, lo que limita su portabilidad.
- La PLE (20,48 GB) debe residir en RAM de host o NVMe, de modo que el sistema completo necesita al menos 35,71 GB de memoria total, no solo la VRAM de la GPU.
- El modelo está marcado con inference: false en la model card, lo que puede indicar que la inferencia no está validada de extremo a extremo en el momento de la publicación.
- Riesgo de alucinación: no cuantificado en la información disponible; es consustancial a los modelos generativos y puede verse amplificado por la cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe sin datos.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime TFQ por separado.
- El número de descargas (124) y likes (1) es bajo, lo que sugiere poca validación comunitaria del checkpoint.
- Los parámetros totales reportados por safetensors (24,49 B) no coinciden con la nomenclatura comercial 35B-A3B; conviene contrastar con el modelo base antes de dimensionar el hardware.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Balanced-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
