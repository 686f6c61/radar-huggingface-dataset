# wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF es una cuantizacion extrema de 1 bit (denominada «1bit») del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario wenzhouwu bajo el proyecto YoungAi. Reduce los 111,05 GB del modelo original a 22,73 GB en texto (23,63 GB con vision), lo que equivale a un factor de compresion de 4,89x, manteniendo una fidelidad declarada de KLD 0,1403 y same-top 88,74% frente a BF16.

El modelo emplea una combinacion de cuantizacion vectorial (Gate-1, pesos de igual ponderacion con Lloyd-Max y escalado por minimos cuadrados) y un sidecar «Q4RS» v3.1 de 38,31 MB, junto con PLE (Position-wise Layer Embeddings) en 4 bits de 10,56 GB. La variante «Uncensored» indica que se ha eliminado o reducido el filtrado de contenido del modelo base.

Su relevancia actual reside en que permite ejecutar un MoE multimodal de ~35B parametros en GPU de consumo (Apple Silicon de 16 GB, L4, DGX Spark), con velocidades declaradas de 94,1-99,6 tok/s en Spark, 92,8 tok/s en L4 y 34,35 tok/s en un M4 de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B; incluye Modulos Lineales con Compuerta (GDN) y vision ViT (Qwen4-ViT) |
| Parametros totales | 35B (nominal, segun el ID); activos no disponible |
| Parametros activos | 3B (nominal, segun el ID) |
| Longitud de contexto | 128K en modo razonamiento (benchmarks); presupuestos por defecto de 262.144 tokens de razonamiento + 131.072 de respuesta final |
| Tipos de cuantizacion | 1 bit / gate-1 con cuantizacion vectorial; PLE en 4 bits (iq4_nl); sidecar Q4RS v3.1 (fp4x32) |
| Idiomas soportados | en, zh (segun la model card); idiomas de la ficha de HF: no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF + archivo sidecar `*-restore.q4rs.bin` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE y capacidades multimodales (image-text-to-text). Sobre el se aplica una compresion propia: una base Gate-1 de pesos iguales con escalado Lloyd-Max y minimos cuadrados (12,13 GB), un modulo PLE en 4 bits (10,56 GB) y un sidecar Q4RS v3.1 de 38,31 MB que consolida amplificadores no uniformes de los expertos enrutados, modulacion S, ganancias W_down a 40 capas, adaptadores LoRA de atencion/GDN y la ganancia residual de salida. La vision (Qwen4-ViT) se carga de forma dinamica con 0,89 GB y 0 MB de VRAM en reposo. El modelo base incorpora MTP (Multi-Token Prediction) nativo.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el procedimiento exacto de la variante «Uncensored». Los datos de cuantizacion y su procedimiento se documentan en el repositorio GitHub del proyecto y en el documento tecnico referenciado en la model card.

## Capacidades

- Generacion de texto y razonamiento avanzado en modo «thinking» (etiquetas think), con presupuesto configurable de tokens.
- Razonamiento matematico (AIME25: 90,00%; MATH-500 L5: 96,27%).
- Conocimiento y razonamiento general (GPQA: 83,84%; MMLU-Pro: 80,95%).
- Capacidades multimodales de vision (pipeline image-text-to-text); el modulo ViT se carga bajo demanda.
- Soporte bilingue ingles y chino (en, zh).
- Inferencia con decodificacion especulativa mediante MTP nativo (k=2 activado en los benchmarks).
- Ejecucion en CUDA Graph completo (1.211 nodos, 0 fallbacks) y Metal nativo en Apple Silicon.
- Soporte de salida compatible con endpoints (tag endpoints_compatible).
- No se indica soporte explicito de tool calling ni de uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Razonamiento matematico de alta precision en entornos con VRAM limitada: con 22,73 GB en texto puede resolver problemas tipo AIME o MATH en una sola pasada (pass@1), sustituyendo al modelo BF16 de ~76 GB.
- Asistente multimodal en Apple Silicon de 16 GB: la carga dinamica de la vision y los 34,35 tok/s en un M4 permiten aplicaciones de descripcion de imagenes y dialogos sobre imagenes en portatiles.
- Ejecucion de un MoE de 35B en una única DGX Spark: a 94,1-99,6 tok/s con contexto de 128K en modo razonamiento, es adecuado para servidores de desarrollo de bajo consumo.
- Fine-tuning y personalizacion sin filtrado: la variante «Uncensored» bajo licencia MIT permite ajustar el modelo para dominios con requisitos editoriales estrictos.
- Investigacion sobre cuantizacion de 1 bit: la publicacion incluye tablas comparativas de KLD y same-top, util para reproducir y evaluar tecnicas de cuantizacion vectorial.
- Prototipado rapido de aplicaciones de razonamiento sobre GPU L4 (92,8 tok/s): la huella de 11,87 GB excluyendo PLE y MTP facilita el despliegue en instancias cloud economicas.
- Evaluacion comparativa de modelos con contexto largo (128K) en modo razonamiento con presupuestos de tokens amplios (262.144 de razonamiento).

## Benchmarks y rendimiento

```text
Suite de razonamiento oficial 128K (Thinking Mode, pass@1)
```

| Proveedor / Cuantizacion | Excl. PLE+MTP | PLE/Engram | Total texto | Avg | AIME25 | GPQA | MATH-500 L5 | MMLU-Pro |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Official FP8 Baseline | ~35 GB | 40,96 GB BF16 | ~76 GB | 93,48% | 100,00% | 88,89% | 99,25% | 85,79% |
| YoungAi 1-bit (Q4RS v3.1) | 11,87 GB | 10,56 GB 4-bit | 22,73 GB | 87,77% (raw 87,21%) | 90,00% | 83,84% | 96,27% | 80,95% |
| Unsloth UD-IQ2_XS | 12,5 GB | 40,96 GB BF16 | ~53,5 GB | 91,13% | 94,79% | 85,86% | 98,51% | 85,37% |
| Unsloth UD-Q4_K_XL | 24,5 GB | 40,96 GB BF16 | ~65,5 GB | 92,35% | 96,87% | 87,84% | 98,60% | 86,08% |
| Unsloth UD-Q8_K_XL | 39,9 GB | 40,96 GB BF16 | ~80,9 GB | 92,53% | 97,15% | 88,11% | 98,69% | 86,19% |

```text
Fidelidad KLD y same-top (PLE compartido en IQ4_NL)
```

| Modelo (solo texto, GB decimales) | GGUF principal | PLE/Engram | Total texto | KLD media | same-top |
|---|---:|---:|---:|---:|---:|
| Unsloth UD-IQ1_S | 10,37 GB | 11,52 GB | 21,89 GB | 0,3008 | 80,10% |
| Unsloth UD-IQ1_M | 11,46 GB | 11,52 GB | 22,98 GB | 0,2458 | 81,99% |
| YoungAi Gate-1 Bare | 12,13 GB | 10,56 GB | 22,69 GB | 0,1858 | 86,84% |
| YoungAi Gate-1 + Q4RS v3.1 | 12,13 GB + 38,31 MB | 10,56 GB | 22,73 GB | 0,1403 | 88,74% |
| Unsloth UD-IQ2_XS | 13,00 GB | 11,52 GB | 24,52 GB | 0,1616 | 85,42% |
| Unsloth UD-IQ2_M | 15,10 GB | 11,52 GB | 26,60 GB | 0,1084 | 88,00% |

## Requisitos de hardware

- VRAM estimada para inferencia en texto: 22,73 GB con activacion estandar; 11,87 GB excluyendo PLE y MTP; 23,63 GB con vision activa pero 0,89 GB adicionales cargados solo bajo demanda (0 MB en reposo).
- DGX Spark (CUDA 13): velocidad declarada de 94,1-99,6 tok/s en modo razonamiento con contexto 128K.
- GPU L4: 92,8 tok/s declarados.
- Apple Silicon M4 de 16 GB: 34,35 tok/s declarados con Metal nativo y 0 swaps.
- Opciones de despliegue: el paquete incluye un script de instalacion (`install.sh`) con binarios precompilados de Q4RS v3.1 para Apple Silicon Metal y DGX Spark CUDA 13. No se documenta soporte explicito para vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: solo se publican las cifras de tok/s anteriores; no hay datos de latencia por token ni de uso de VRAM pico bajo contexto de 128K.

## Comparativa con modelos similares

| Modelo | Tamano total texto | Contexto | Rendimiento (Avg suite 128K) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen4-35B-A3B-1bit-VQ (este) | 22,73 GB | 128K razonamiento | 87,77% | MIT | HF, ModelScope, GitHub |
| Unsloth UD-IQ2_XS | ~53,5 GB (PLE BF16) | no disponible | 91,13% | no disponible | HF |
| Unsloth UD-Q4_K_XL | ~65,5 GB (PLE BF16) | no disponible | 92,35% | no disponible | HF |
| Official FP8 Baseline | ~76 GB | no disponible | 93,48% | no disponible | no disponible |

La ventaja diferencial de este modelo es la huella reducida (menos de un tercio que UD-Q4_K_XL) con una perdida de fidelidad incremental; frente a UD-IQ2_XS, su KLD (0,1403) es menor, aunque el Avg de razonamiento (87,77%) es inferior.

## Limitaciones y advertencias

- La cuantizacion de 1 bit con cuantizacion vectorial puede introducir artefactos y degradar tareas fuera de las suites evaluadas; los propios benchmarks muestran una brecha de 5,7 puntos respecto al baseline FP8 (87,77% vs 93,48%).
- El KLD publicado (0,1403) es comparable al de Unsloth UD-IQ2_M (0,1084); el sidecar Q4RS v3.1 es un formato propietario que requiere el runtime especifico del proyecto y no se carga en motores genericos solo GGUF.
- La variante «Uncensored» implica un mayor riesgo de generar contenido sensible o sesgado sin filtros del proveedor original; puede ser un obstaculo para uso comercial o en entornos regulados.
- Sesgos concretos no documentados en la informacion disponible.
- Alucinaciones: no se publican evaluaciones de veracidad ni tasas de alucinacion.
- La model card registra los idiomas como en y zh, pero la ficha de Hugging Face los marca como «no disponibles»; el rendimiento en espanol no esta medido.
- El alcance del recuento de parametros no esta verificado por el autor de la ficha; no inferir tamano de pesos o VRAM a partir de ellos sin medir.
- La licencia MIT del repositorio no garantiza que los pesos base Qwen4-35B-A3B compartan la misma licencia; verificar terminos del modelo base antes de uso comercial.
- No hay soporte documentado de tool calling ni uso como agente, por lo que no es adecuado para pipelines de funciones sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF
- GitHub (rama qianwen-data): https://github.com/fodelf/YoungAi/tree/qianwen-data
- ModelScope: https://modelscope.cn/models/wuwuwenzhou/Qwen4-35B-A3B-1bit-VQ-GGUF/files
- Documento tecnico: docs/QWEN4_TECHNICAL.md en el repositorio de HF
- Referencia a Unsloth (comparativa externa): https://unsloth.ai/docs/models/qwen4
- Script de instalacion: https://huggingface.co/wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF/resolve/main/install.sh
