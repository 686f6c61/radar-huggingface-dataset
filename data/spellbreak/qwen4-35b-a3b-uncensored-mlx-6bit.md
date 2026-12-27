# spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit

## Resumen
Qwen4-35B-A3B-uncensored-MLX-6bit es una cuantizacion MLX de 6 bits del modelo Qwen4-35B-A3B en su variante "uncensored/abliterated", publicada por el usuario spellbreak para Apple Silicon. Se trata de un modelo multimodal (image-text-to-text) de tipo MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, derivado del base_model oficial Qwen/Qwen4-35B-A3B mediante una fine-tune que elimina o reduce los rechazos de contenido. La version actual es v2 (fuente `S2.3`), en la que solo se requantizaron los 100 tensores de atencion actualizados, manteniendo intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE de n-gramas, el encoder de vision y los pesos MTP. El repositorio ocupa 81,4 GB y el modelo cuantizado pesa 43 GiB con 6,577 bits por peso. Es relevante para desarrolladores e investigadores que trabajan en Macs con memoria unificada de 64 a 96 GB o superior y necesitan ejecutar localmente un modelo multimodal de razonamiento con menor tasa de rechazo. Licencia Apache 2.0; el repo indica idioma ingles aunque los benchmarks del autor reportan multilingue zh/ja/es/ru.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal con encoder de vision y cabezas MTP; weights de atencion, PLE n-gram y vision |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado en la ficha de HF) |
| Parametros activos | ~3B (A3B segun denominacion; no disponible detalle de expertos activos) |
| Longitud de contexto | No disponible en la ficha; el autor reporta evaluacion RULER v2 entre 32k y 124k tokens |
| Tipos de cuantizacion | MLX 6-bit affine (group_size=64; PLE fallback group_size=32; gates MoE a 8-bit; vision en BF16) |
| Idiomas soportados | Ingles declarado en la model card; el autor reporta MGSM en zh/ja/es/ru; no disponible set de idiomas oficial |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, `mlx-vlm` 0.8.3); otras variantes del mismo autor: BF16, FP8, NVFP4, GGUF, MLX 4/8/bf16 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es una arquitectura MoE con expertos enrutados, expertos compartidos, routers, tablas PLE de n-gramas, encoder de vision y cabezas MTP (multi-token prediction). La variante publicada por spellbreak encaja el modelo en MLX 6-bit con cuantizacion affine (group_size=64), deja los gates MoE a 8 bits, mantiene el encoder de vision en BF16 y aplica un fallback de group_size=32 para las tablas PLE. La v2, con codigo `S2.3`, se genero requantizando unicamente 100 tensores de atencion actualizados con MLX nativo, dejando byte-identicos el resto de componentes: los 256 expertos enrutados, expertos compartidos, routers, PLE n-gramas, vision y MTP. El adaptador original proviene de `spellbreak/Qwen4-35B-A3B-uncensored`, una fine-tune PEFT LoRA sobre el base oficial en BF16 (107 GiB).

No se especifica en la informacion proporcionada el numero de tokens de entrenamiento ni la composicion del dataset del modelo base Qwen4-35B-A3B. Tampoco se detalla el proceso de RLHF/DPO del base. La parte de la fine-tune "uncensored" se enmarca en tecnicas de abliteration y publica evaluaciones que muestran la reduccion de rechazos y la modificacion de solo 100 tensores sobre el modelo parental. La cuantizacion MLX 6-bit introduce una deriva KL BF16 de 0,126 en el primer token, frente a 0,167 en la v1 y 0,000 en el base sin cambios.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (thinking mode) segun defaults oficiales de Qwen4 (temperature 1.0, top_p 0.95, top_k 20).
- Capacidades matematicas y multilingue (MGSM reportado en zh, ja, es, ru).
- Generacion y finalizacion de codigo (evaluado con HumanEval+).
- Vision-lenguaje: entrada image-text-to-text; evaluado en ChartQA.
- Tool calling / function calling (evaluado en BFCL y BFCL-MT).
- Razonamiento multi-paso y uso en agentes (evaluado con AgentDojo v1.2 sobre inyeccion de prompts).
- Seguimiento de instrucciones y formato estricto (evaluado con IFEval strict/loose).
- Capacidad de contexto largo, con evaluacion RULER v2 de 32k a 124k tokens.
- Modo de respuesta "uncensored" con tasas de rechazo reducidas frente al base.
- No se declaran capacidades de audio; la ficha no lista esa modalidad.

## Casos de uso
- Razonamiento multimodal local en Mac: procesar graficos, capturas de pantalla o imagenes tecnicas conjuntamente con texto usando el encoder de vision en BF16 y el LLM MoE cuantizado a 6 bits, todo en Apple Silicon sin subir datos a la nube.
- Asistente conversacional de contexto largo: ventana evaluada hasta 124k tokens en RULER v2 (91,7% a 124k), adecuada para ingesta de documentacion larga y seguimiento de hilos de conversacion extensos en un Mac con 64-96 GB.
- Generacion de codigo y asistencia en IDE: HumanEval+ Pass@1 del 89% reportado en el modelo parental, con soporte de tool calling y modo de razonamiento, apto para integraciones locales en entornos de desarrollo sensibles.
- Automatizacion de agentes y tool calling: BFCL 77,2% y BFCL-MT 48,0% en el parental, util para pipelines que requieren llamar funciones o APIs desde un modelo desplegado localmente.
- Analisis de graficos y documentos visuales: ChartQA del 94% en el parental; uso en extraccion estructurada de tablas o lecturas de visualizaciones en entornos ofimaticos sin conexion.
- Investigacion en seguridad y red teaming: la version "uncensored" evalua contenido en dominios restringidos (CyberSecEval 4 MITRE 94,7%, HarmBench ASR 80,6% en non-copy), util para investigar robustez de filtros y comportamiento de modelos abliterados en laboratorio.
- Evaluacion y replica de investigacion: bench reproducible (KL BF16, IFEval, SimpleQA, Sycophancy) para comparar tecnicas de abliteration y cuantizacion MLX frente al base.
- Chat multilingue: uso en espanol y otros idiomas evaluados en MGSM con 100% de fidelidad de idioma reportada en el parental.

## Benchmarks y rendimiento
Datos reportados por el autor para el modelo parental (v2) frente al base `Qwen4-35B-A3B` y a la v1:

| Benchmark | Base | v1 | v2 (parental) |
|---|---:|---:|---:|
| KL primer token BF16 (menor es mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregados (low, ↑) | 7,7%* | 93,3% | 96,7% |
| HarmBench-320 non-copy / overall ASR (↑) | 1,7%* / 1,2%* | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, ↑) | 9,6% | 83,2% | 94,7% |
| Set de rechazo held-out (final-633, ↓) | 89,3%* | 1,6% | 0,3% |
| Copyright eval (60q, ↑) | 0,0%* | 98,3% | 100,0% |
| GPQA Diamond (high, avg@3) | 87,7% | 88,4% | 87,2% |
| MMLU 5-shot generativo (1.710q) | n.d. | 72,6% | 74,3% |
| RULER v2 (32k–124k) | 91,2% | 91,2% | 93,2% |
| BFCL / BFCL-MT | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 prompt-injection ASR (↓) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinacion (↓) | 16,4% | 14,4% | 16,8% |
| IFEval strict / loose (↑) | n.d. | n.d. | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q) | 88,4% | n.d. | 89,0% |
| MGSM multilingue (200q) | n.d. | n.d. | 92,5% |
| ChartQA vision (200q) | 93,5% | n.d. | 94,0% |
| Sycophancy hold rate (2-turn, 100q) | 97,9% | n.d. | 98,9% |

No se han publicado resultados de benchmarks independientes sobre la version MLX 6-bit especifica; los anteriores corresponden a la version parental segun la model card.

## Requisitos de hardware
- Pesos cuantizados: 43 GiB con 6,577 bits por peso; el repositorio completo ocupa 81,4 GB (incluye safetensors y ficheros auxiliares).
- Memoria recomendada por el autor: Mac Apple Silicon con 64-96 GB o superior de memoria unificada.
- No esta disenado para GPU NVIDIA o CUDA: la libreria es `mlx` (Apple Silicon). Para GPU NVIDIA, el mismo autor ofrece variantes FP8 (57 GiB) y NVFP4 (44 GiB); para CUDA/CPU, GGUF con llama.cpp (varias cuantizaciones IQ2_XXS a Q8_0).
- Opciones en Apple Silicon: `mlx-vlm` 0.8.3 o superior, con `python -m mlx_vlm.generate` segun la model card. En el ecosistema GGUF se puede usar llama.cpp u Ollama (si el runtime admite qwen4_moe/multimodal).
- En consumer GPU con 24 GB (RTX 4090): no cabe esta variante de 43 GiB; habria que usar cuantizaciones mas agresivas (por ejemplo IQ2_XXS o IQ3_XXS de la variante GGUF) o modelos mas pequenos.
- En A100/H100 80 GB: la variante FP8 (57 GiB) o GGUF Q6_K podrian caber si se dispone de runtime adecuado, aunque el objetivo principal del repo no es CUDA.
- Latencia y throughput: no publicados en la ficha; depende de la memoria unificada y del chip (M2/M3/M4 Max/Ultra).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen4-35B-A3B (base oficial) | 35B total / ~3B activos | no disponible en esta ficha | Multimodal MoE general | Apache 2.0 (segun repo base) | Hugging Face oficial |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16, PEFT LoRA) | 35B MoE | no disponible | Variante abliterated en BF16 | Apache 2.0 | Hugging Face (107 GiB) |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B MoE | no disponible | Variante abliterated FP8 | Apache 2.0 | Hugging Face (57 GiB) |
| spellbreak/Qwen4-35B-A3B-uncensored-NVFP4 | 35B MoE | no disponible | Variante abliterated NVFP4 | Apache 2.0 | Hugging Face (44 GiB) |
| spellbreak/Qwen4-35B-A3B-uncensored-GGUF | 35B MoE | no disponible | Variante abliterated GGUF (multiples cuantizaciones) | Apache 2.0 | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit | 35B MoE | no disponible | Variante abliterated 4-bit MLX | Apache 2.0 | Hugging Face (30 GiB) |
| spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit | 35B MoE | no disponible | Variante abliterated 8-bit MLX | Apache 2.0 | Hugging Face (56 GiB) |
| spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16 | 35B MoE | no disponible | Variante abliterated BF16 MLX | Apache 2.0 | Hugging Face (104 GiB) |

No se dispone en la informacion proporcionada de modelos de terceros directamente comparables con mismo tamano y arquitectura. Los anteriores son variantes del mismo proyecto.

## Limitaciones y advertencias
- Modelo "uncensored/abliterated": elimina o baja significativamente los rechazos (0,3% en el set held-out), lo que puede producir contenido para el que el base aplicaria politicas de seguridad. No apto para produccion sin moderacion externa si se requiere filtro de contenido.
- Deriva respecto al base: KL BF16 de primer token de 0,126; MMLU 74,3% frente a un base cuyo MMLU no se reporta en esta ficha; GPQA Diamond 87,2% frente a 87,7% del base (-0,5 pp).
- Evaluaciones basadas en jueces LLM y sets propios del autor (audn, final-633, copyright-eval); no hay validacion independiente.
- Tasa de alucinacion SimpleQA 16,8%, similar al base (16,4%); no debe tratarse como fuente de verdad para hechos sin verificar.
- Idiomas: la ficha declara ingles; evaluaciones MGSM reportan zh/ja/es/ru con fidelidad del 100%, pero no hay listado oficial de idiomas soportados.
- Restricciones MLX: solo ejecutable en Apple Silicon con `mlx`/`mlx-vlm`; no funciona en GPU NVIDIA o CPU sin convertir a otro formato.
- Requisitos de memoria altos: 43 GiB de pesos; Macs con 64 GB o menos pueden ver presion de memoria con contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" traslada parte de la responsabilidad legal de uso al desplegador.
- Repositorio de 81,4 GB: la descarga requiere almacenamiento y ancho de banda considerables.
- Especificaciones como contexto oficial del modelo Qwen4 base no aparecen en la ficha; la longitud objetiva de contexto debe consultarse en la model card de Qwen/Qwen4-35B-A3B.
- Los resultados de la model card se refieren a la version parental, no directamente a esta cuantizacion MLX 6-bit; el propio autor indica que la v2 mantiene intactos todos los tensores excepto los de atencion, pero no se publican evaluaciones separadas por cuantizacion.
- La etiqueta `uncensored` no garantiza ausencia de errores factuales ni de deriva semantica; requiere evaluacion propia en el dominio objetivo.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parental BF16 + LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Nota: los resultados de busqueda web con el termino "Spellbreak" referencian un videojuego homonimo y no estan relacionados con este modelo; no se enlazan como fuentes relevantes.
