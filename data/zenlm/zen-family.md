# zenlm/zen-family

## Resumen

Zen LM es una familia de modelos de lenguaje de pesos abiertos desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation, publicada bajo licencia Apache 2.0. La familia Zen 7 se construye sobre una arquitectura de mezcla de expertos (MoE) dispersa denominada 35B-A3B, con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, e incorpora una atencion hibrida que combina Gated DeltaNet (atencion linear) con QSA (atencion completa dispersa) en una proporcion 3:1 sobre 40 capas.

El modelo esta disenado para inferencia local soberana, codificacion agentica, ciberseguridad defensiva y despliegue en el borde. Incluye soporte nativo para el protocolo MCP (HIP-0300) con 19 herramientas canonicas, capacidades de ejecucion Freehand y una recurrencia interna de nucleo de tres pasadas (zen7_loop) embebida en las capas L12 a L27. Se distribuye en multiples formatos: BF16, NVFP4 para Blackwell, GGUF con cuantizaciones de Q2_K a Q8_0 y variantes MLX de 2 a 8 bits para Apple Silicon.

La relevancia actual de esta familia radica en su enfoque hacia el despliegue local con cuantizaciones agresivas, su integracion nativa de herramientas MCP y la existencia de variantes especializadas (Mini, Coder y Cyber) que cubren desde el borde hasta tareas de seguridad ofensiva-defensiva. El repositorio principal `zenlm/zen-family` actua como catalogo maestro de la familia y registra un total de 8.190.735.360 parametros en sus safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa con atencion hibrida 3:1 Gated DeltaNet + QSA, recurrencia zen7_loop de 3 pasadas y Hyper-Connection de 4 flujos |
| Parametros totales | 35B (variante flagship); 8.190.735.360 en los safetensors del repo catalogo |
| Parametros activos | ~3B (256 expertos enrutados, top-8 + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4 (W4A4 Blackwell), GGUF Q2_K/Q3_K_M/Q4_K_M/Q6_K/Q8_0 + PLE-Q8_0, MLX 2/3/4/6/8 bits, ternario Hadamard 1.75-bit (Mini) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, NVFP4 (ModelOpt) |

## Arquitectura y entrenamiento

La arquitectura Zen 7 combina una mezcla de expertos dispersa con 256 expertos enrutados y enrutamiento top-8 mas un experto compartido denso, distribuida en 40 capas hibridas. La atencion alterna en proporcion 3:1 entre Gated DeltaNet (atencion linear) y QSA (atencion completa dispersa), montada sobre una via de Hyper-Connection de 4 flujos. Una innovacion destacable es la recurrencia de nucleo embebida de tres pasadas (`zen7_loop`) en las capas L12 a L27, que introduce computo recurrente adicional sin incrementar el numero de parametros. El modelo incorpora identidad Zen 7 sin system prompt, conocimiento del ecosistema Hanzo/Lux/Zoo y alineamiento de rechazo calibrado (zen7_align) directamente en los pesos, sin adaptadores externos.

El soporte de herramientas se integra de forma nativa mediante etiquetas tool_call sobre 19 herramientas MCP canonicas (fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills, hanzo) y ejecucion Freehand con arnes minimo. El entrenamiento incluye maestros multiples para la variante Coder y un doble control Kai NIO para la variante Cyber. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se mencionan tecnicas de cuantizacion consciente del entrenamiento (KL-QAT) y ternarizacion Hadamard selectiva en la variante Mini. El motor hanzo-engine proporciona kernels Metal DSL, GEMM NVFP4 W4A4 para Tensor Cores Blackwell, prefill MoE con binning por GPU y decodificacion especulativa DFlash 2.

## Capacidades

- Generacion de texto conversacional y razonamiento multimodal en la variante flagship.
- Codificacion agentica con soporte nativo de tool calling sobre 19 herramientas MCP canonicas.
- Ejecucion multi-paso mediante Freehand y el arnes minimo asociado.
- Ciberseguridad defensiva en la variante Cyber, con doble control Kai NIO.
- Capacidades multilingues en ingles, chino y otros idiomas (multilingual).
- Modo de razonamiento con etiquetas think y planificacion explicita (herramientas think y plan).
- Memoria y gestion de tareas persistentes mediante herramientas memory y tasks.
- Control de navegador, escritorio y UI (herramientas browser, computer, ui).
- Operaciones de sistema de archivos, ejecucion de codigo y git (fs, code, exec, git).
- Despliegue en Apple Silicon (MLX) y NVIDIA Blackwell (NVFP4) con kernels nativos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con herramientas MCP de memoria y tareas para mantener estado entre sesiones, adecuado por su soporte nativo de tool calling y su alineamiento de rechazo calibrado.
- Generacion de codigo en produccion: la variante Zen 7 Coder alcanza un 83,33% de pass@1 en ejecucion independiente y soporta herramientas de codigo, git y exec, lo que permite integrarla en pipelines de CI/CD para generacion, revision y aplicacion de parches.
- Agentes de desarrollo autonomo: combinando las herramientas plan, code, exec y git, el modelo puede descomponer tareas de ingenieria de software, ejecutar comandos y verificar resultados en un bucle multi-paso.
- Analisis de seguridad defensiva: la variante Zen 7 Cyber, con doble control Kai NIO, bloquea 60 de 60 ataques adversariales y responde de forma util en 16 de 16 escenarios defensivos, adecuada para triaje de alertas y asistencia a analistas SOC.
- Asistencia en investigacion y documentacion: las herramientas research, fetch y browser permiten al modelo recuperar informacion web, sintetizarla y citar fuentes dentro de un flujo agentico.
- Despliegue en el borde y dispositivos de consumo: las variantes MLX de 2 a 8 bits y la Mini ternaria de 1,75 bits permiten ejecutar el modelo en Apple Silicon y hardware con memoria limitada, con huellas desde 13,5 GB en GGUF Q2_K.
- Automatizacion de escritorio y UI: las herramientas computer y ui habilitan agentes que interactuan con interfaces graficas para tareas de RPA y pruebas de aceptacion.
- Inferencia local soberana: la licencia Apache 2.0 y los formatos GGUF/MLX/NVFP4 permiten desplegar el modelo en infraestructura propia sin dependencia de APIs externas.

## Benchmarks y rendimiento

| Modelo / variante | Metrica | Resultado |
|---|---|---|
| Zen 7 Coder | Pass@1 en ejecucion independiente | 83,33% |
| Zen 7 Cyber | Ataques adversariales bloqueados | 60/60 |
| Zen 7 Cyber | Escenarios defensivos utiles | 16/16 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 113,7 GB en BF16 canonico; 44 GiB en NVFP4; 13,5 a 38,2 GB en GGUF segun cuantizacion; 31,5 GB en MLX 4-bit.
- GPU recomendadas: NVIDIA Blackwell (SM100/SM120/SM121) para NVFP4 con Tensor Cores W4A4; A100/H100 para BF16; Apple Silicon para MLX.
- Cabe en GPU de consumo: las variantes GGUF Q2_K a Q4_K_M y MLX 2/3/4 bits pueden ejecutarse en GPUs de consumo con 16 a 32 GB de VRAM y en Mac con memoria unificada; BF16 requiere multiples GPUs.
- Opciones de despliegue: hanzo-engine (API compatible con OpenAI en el puerto 36900), vLLM (Blackwell), mlx-lm, llama.cpp para GGUF, transformers y text-generation-inference.
- Latencia y throughput: no disponibles; el motor hanzo-engine incorpora decodificacion especulativa DFlash 2 y prefill MoE con binning por GPU, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 (flagship) | 35B / ~3B | no disponible | Apache 2.0 | HF, GGUF, MLX, NVFP4 |
| Qwen3 (referencia de arquitectura) | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite confirmar que Zen 7 se construye sobre la arquitectura Qwen3 (tag `qwen3`) y que compite en la categoria de MoE dispersas de aproximadamente 35B totales con ~3B activos. No se dispone de datos de benchmarks comparativos con modelos concretos como Qwen3-30B-A3B, Mixtral 8x7B o DeepSeek-V3 en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el alineamiento calibrado (zen7_align) puede introducir rechazos o sesgos de calibracion no auditados externamente.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni tasas de alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte linguistico se limita a en, zh y multilingual, sin garantias para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo incluye identidad y conocimiento del ecosistema Hanzo/Lux/Zoo embebidos, lo que puede condicionar respuestas en contextos de marca.
- Caveats para produccion: las cifras de benchmarks (83,33% pass@1, 60/60, 16/16) provienen del autor y no de evaluaciones independientes; el despliegue optimo depende del motor propietario hanzo-engine para kernels Metal y NVFP4.
- El repositorio `zenlm/zen-family` actua como catalogo y sus safetensors suman 8,19B parametros, por lo que no debe confundirse con el checkpoint flagship de 35B alojado en `zenlm/zen7-35b-a3b`.
- La fecha de actualizacion del repositorio (2026-12-13) es posterior a la de creacion y no se acompana de un registro de cambios publico en la informacion disponible.

## Enlaces

- Repositorio del catalogo: https://huggingface.co/zenlm/zen-family
- Coleccion Zen 7: https://huggingface.co/collections/zenlm/zen-7-6b1de04f6d47a5d13bd198da
- Coleccion Zen 7 Mini: https://huggingface.co/collections/zenlm/zen-7-mini-6b1de202242099bd8d9061e0
- Coleccion Zen 7 Coder: https://huggingface.co/collections/zenlm/zen-7-coder-6b1de2022f605fa9e9e9eeae
- Coleccion Zen 7 Cyber: https://huggingface.co/collections/zenlm/zen-7-cyber-6b1de202f5980c9eed74561e
- Checkpoint BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Checkpoint NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Checkpoint GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Checkpoint MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Checkpoint MLX 8-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Checkpoint MLX 6-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Checkpoint MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Checkpoint MLX 2-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Zen 7 Mini 2-bit: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Zen 7 Coder MLX 4-bit: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Zen 7 Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Zen 7 Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Motor hanzo-engine: https://github.com/hanzoai/engine
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
