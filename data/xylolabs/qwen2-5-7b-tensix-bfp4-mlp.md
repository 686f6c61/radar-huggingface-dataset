# Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B de Alibaba Qwen, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. No es un modelo nuevo: es el mismo Qwen2.5-7B con los pesos transformados a formatos de bloque en coma flotante (BFP4 y BFP8) y empaquetados como tiles nativos de Tensix, de modo que se cargan directamente en hardware Tenstorrent mediante la libreria tensix-runner y la pila TT-NN/tt-metal.

El repositorio ofrece dos variantes. La carpeta bfp4-packed aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, manteniendo el resto en bf16, con un tamano empaquetado de 6,269 GB y una divergencia media de KL frente a BF16 de 0,05152 sobre 8.184 posiciones de texto en ingles y coreano. La carpeta bfp8-packed usa bfloat8_b en atencion y MLP, ocupa 9,121 GB y reduce la KL media a 0,00133, por lo que es la opcion recomendada cuando la precision importa.

La relevancia de esta ficha es practica: demuestra que un transformer denso de 7B puede ejecutarse en una sola NPU Blackhole con decodificacion a 33,1 tok/s y prefill de 4.959 tok/s (pp512), con un consumo de 59,8 W en decodificacion. Es un caso de cuantizacion consciente del hardware, no una simple conversion de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen2.5-7B) |
| Parametros totales | 7B (modelo base; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP, bfloat8_b en atencion, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | en (segun metadatos del repo; el modelo base Qwen2.5-7B soporta mas idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); convertible a bf16 safetensors mediante tensix_bfp.packed |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only denso con atencion por grupos (GQA), RoPE y capas MLP con activacion SwiGLU. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento con representacion de bloque en coma flotante (BFP), donde cada bloque de valores comparte un exponente y los mantienes se almacenan en 4 u 8 bits. El resultado se empaqueta en el layout de tiles que espera la NPU Tensix, con metadatos en tensix_pack.json y quant4.json.

La innovacion tecnica esta en el empaquetado nativo para TT-NN y en la validacion de fidelidad: la model card reporta que en dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos (salvo un caso donde los dos logits superiores de transformers quedan a menos de un paso de bfloat16), y que las capas 0, 14 y 27 alcanzan un PCC de al menos 0,99803. La KL se mide sobre WikiText-2 test y Wikipedia en coreano. No se documentan datos de entrenamiento adicionales ni fases de RLHF/DPO propias de esta publicacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Qwen2.5-7B.
- Razonamiento, codigo y matematicas basicas del modelo base (no se aportan evaluaciones propias en la model card).
- Inferencia en NPU Tenstorrent Tensix (Blackhole) mediante tensix-runner, con prefill y decodificacion trazadas.
- Conversion a bf16 para uso con transformers mediante la herramienta de desempaquetado.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking en esta publicacion.
- Capacidades multilingues limitadas en los metadatos a ingles, aunque el modelo base es multilingue.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar bfp8-packed con tensix-runner para servir generacion de texto en una NPU Blackhole sin GPU, con 33,1 tok/s de decodificacion y 59,8 W.
- Prototipado en TT-QuietBox 2: usar el modelo para validar pipelines de inferencia en tt-metal/ttnn antes de escalar a modelos mayores.
- Evaluacion de cuantizacion BFP: comparar bfp4-packed frente a bfp8-packed midiendo la KL (0,05152 frente a 0,00133) para decidir el compromiso precision/tamano en produccion.
- Generacion de texto en ingles de baja latencia: con 103,2 ms hasta el primer token en prompt de 512 tokens, es adecuado para asistentes interactivos en ingles.
- Investigacion en eficiencia energetica: usar las cifras de potencia (59,8 W en decodificacion) para estudios de coste por token en aceleradores no GPU.
- Integracion en pipelines de CI para validar kernels: emplear el modelo como referencia de fidelidad (PCC por capas) al desarrollar nuevos kernels TT-NN.
- Recuperacion del checkpoint bf16: desempaquetar con tensix_bfp.packed para reutilizar los pesos en transformers o en otras herramientas fuera de Tenstorrent.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decodificacion simple sin MTP, relojes de stock, media de 3 ejecuciones:

| Metrica | BFP8 (bfp8-packed) |
|---|---|
| Prefill pp512 (tok/s) | 4.959 |
| Primer token, prompt de 512 tokens (ms) | 103,2 |
| Decodificacion tg128 (tok/s) | 33,1 |
| Decodificacion a profundidad 4096 (tok/s) | 31,4 |
| Potencia en decodificacion (W) | 59,8 |

Fidelidad frente a BF16 (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia coreana):

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 (bfp4-packed) | 6,269 | 0,05152 |
| BFP8 (bfp8-packed) | 9,121 | 0,00133 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente Blackhole (probado en un chip de placa p300c / TT-QuietBox 2).
- VRAM: no aplica en el sentido de GPU; el modelo se ejecuta en memoria de la NPU. Los tamanos empaquetados son 6,269 GB (BFP4) y 9,121 GB (BFP8).
- GPU: no se documenta ejecucion en GPU; para GPU habria que desempaquetar a bf16 y usar el modelo base.
- Consumer GPU: no disponible para esta publicacion; el formato Tensix no es compatible con CUDA.
- Despliegue: tensix-runner (version e4361257 o posterior), sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- Latencia y throughput: prefill 4.959 tok/s (pp512), primer token 103,2 ms, decodificacion 33,1 tok/s (tg128) y 31,4 tok/s a profundidad 4096, con 59,8 W.
- Conversion: tensix_bfp.packed del repositorio tensix-bfp-gptq para obtener un checkpoint bf16 para transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia |
|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Tensix-BFP4-MLP | 7B | no disponible | Tiles Tensix (BFP4/BFP8) para NPU Tenstorrent | apache-2.0 |
| Qwen/Qwen2.5-7B (base) | 7B | no disponible en la informacion | safetensors bf16, GPU/CPU | apache-2.0 |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ/AWQ/GGUF) | 7B | no disponible | GPU/CPU (CUDA, llama.cpp) | apache-2.0 |

La comparativa de rendimiento con alternativas no esta disponible: la model card solo aporta cifras frente a BF16 del mismo modelo, no frente a otras cuantizaciones ni modelos.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos empaquetados solo se cargan en NPU Tensix con tensix-runner; no son utilizables directamente en GPU ni CPU sin desempaquetar a bf16.
- Perdida de precision en BFP4: KL media de 0,05152 frente a BF16, notablemente superior a la de BFP8 (0,00133); para tareas sensibles conviene BFP8.
- Idiomas: los metadatos declaran solo ingles, aunque la evaluacion de KL incluye texto coreano; el soporte multilingue real depende del modelo base.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval ni GSM8K para esta cuantizacion, por lo que el impacto en calidad downstream no esta cuantificado.
- Riesgo de alucinacion: heredado del modelo base Qwen2.5-7B; la cuantizacion puede amplificarlo en BFP4.
- Licencia: apache-2.0, igual que el modelo base, con cambios documentados en NOTICE; permite uso comercial.
- Requiere versiones concretas de software (tensix-runner e4361257 o posterior, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0); versiones distintas pueden romper la carga.
- El recuento de parametros del repo esta sin verificar; no debe usarse para inferir tamano de pesos ni memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
