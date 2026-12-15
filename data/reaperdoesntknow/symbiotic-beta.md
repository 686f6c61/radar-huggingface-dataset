# reaperdoesntknow/Symbiotic-Beta

## Resumen

Symbiotic-Beta (también denominado SymLM en su model card) es un modelo de lenguaje experimental desarrollado por reaperdoesntknow, publicado bajo la serie Symbiotic AI de Convergent Intelligence LLC. Se presenta como un modelo híbrido simbólico-neural que combina un backbone transformer congelado (`Qwen2ForCausalLM`) con módulos cognitivos simbólicos propios orientados al razonamiento interpretable y la memoria estructurada.

El modelo parte de Qwen/Qwen2.5-0.5B como base y se ajusta sobre MetaMathQA (25.000 ejemplos) y OpenThoughts2-1M, con el objetivo declarado de mejorar el razonamiento matemático simbólico y la generación de pruebas. Su propuesta técnica incluye componentes como DTE-HDM (memoria inspirada en ADN con codificación helicoidal), M.A.S.R.M (mecanismos de respuesta simbiótica multiagente), QwenExoCortex y procesadores simbólicos como ThoughtDynamicsLNN, DNAConv y ThoughtMemory.

Es relevante como ejemplo de investigación en neuro-simbólico aplicado a LLM, pero debe tratarse como un checkpoint experimental sin alineación ni validación de benchmarks publicados. Los metadatos del Hub indican 3.569.725.840 parámetros de pesos completos y un tamaño de repositorio de 35,9 GB, cifras que no encajan con un backbone de 0,5B y que conviene verificar antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido simbólico-neural (backbone Qwen2ForCausalLM congelado + módulos simbólicos: DTE-HDM, M.A.S.R.M, QwenExoCortex, ThoughtDynamicsLNN, DNAConv, ThoughtMemory) |
| Parametros totales | 3.569.725.840 (según metadatos del Hub; el backbone base es Qwen2.5-0.5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se publican versiones GGUF en esta ficha) |
| Idiomas soportados | inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (PyTorch, librería transformers) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card fusiona generación neural a nivel de token con introspección y razonamiento simbólico. El backbone es Qwen2ForCausalLM (Qwen2.5-0.5B) mantenido congelado, sobre el que se añaden módulos: DTE-HDM para memoria a largo plazo y codificación helicoidal del contexto; M.A.S.R.M para coordinación de agentes simbólico-neurales mediante atención con compuertas; QwenExoCortex para proyectar estados ocultos a un espacio de fusión simbólica; y procesadores simbólicos (ThoughtDynamicsLNN, procesadores líquidos/cristalinos, razonamiento gráfico con DNAConv y ThoughtMemory rodante). La model card menciona además un marco teórico denominado Analytic Foundations Theorem (AFT), sin paper ni validación externa referenciada.

El entrenamiento se realizó sobre 25.000 ejemplos de MetaMathQA (el dataset OpenThoughts2-1M aparece listado pero no se detalla su uso). Hiperparámetros declarados: learning rate 3e-5, train_batch_size 16, eval_batch_size 16, gradient_accumulation_steps 64, batch total 1024, optimizador AdamW (betas 0.9/0.999, epsilon 1e-08), scheduler coseno, warmup 500 pasos, 3 épocas y precisión mixta Native AMP. No se menciona RLHF, DPO ni ningún proceso de alineación. El checkpoint se declara explícitamente en fase experimental.

## Capacidades

- Generación de texto en inglés con énfasis en razonamiento matemático simbólico y generación de pruebas.
- Razonamiento estructurado y Q&A simbólico, según el ajuste sobre MetaMathQA.
- Memoria contextual persistente mediante ThoughtMemory y DTE-HDM (según descripción del autor).
- Proyección de estados ocultos a espacio simbólico mediante QwenExoCortex (según descripción del autor).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (se mencionan "agentes simbólicos" internos, no agentes de usuario).
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo thinking no disponible; visión no disponible; audio no disponible.

## Casos de uso

- Investigación en IA neuro-simbólica: el modelo sirve como banco de pruebas para estudiar modulación de atención, replay de memoria y dinámicas de interfaz neural-simbólica, que es el uso declarado por el autor.
- Experimentos de razonamiento matemático simbólico: útil para prototipar pipelines de Q&A matemático y generación de ecuaciones en entornos de investigación, siempre con verificación posterior de resultados.
- Adaptación con pocos recursos: el diseño modular de memoria y proyección permite experimentar con datasets pequeños (25.000 ejemplos en este caso) para evaluar si los módulos simbólicos aportan ganancia frente al backbone base.
- Prototipado de sistemas de cognición adaptativa: puede emplearse como núcleo simbólico en agentes reflexivos experimentales, con la advertencia de que no hay alineación ni evaluación de seguridad.
- Estudio comparativo frente a Qwen2.5-0.5B: permite medir empíricamente si los módulos añadidos mejoran el rendimiento en tareas matemáticas respecto al modelo base sin ajustar.
- Docencia y divulgación técnica: como ejemplo didáctico de arquitectura híbrida con backbone congelado y módulos externos, aunque no se recomienda su uso en producción.

## Benchmarks y rendimiento

La model card declara un `model-index` con nombre "SymLM" pero sin resultados (`results: []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente. Los metadatos del Hub indican 3.569.725.840 parámetros y un repositorio de 35,9 GB, lo que sugiere que el checkpoint completo en fp32 ocuparía aproximadamente 14 GB en memoria; en bf16/fp16 serían unos 7 GB, aunque estas cifras deben verificarse porque no coinciden con un backbone de 0,5B.
- GPU recomendadas: no disponibles. Por tamaño de pesos declarados, cabría en GPUs con 16-24 GB (RTX 4090, A10, L4) en fp16/bf16; en A100/H100 sin problema.
- Compatibilidad con GPU de consumo: probable en RTX 3090/4090 en bf16 según los metadatos, pero no confirmada por el autor.
- Opciones de despliegue: transformers (librería declarada, versión 4.51.3); no se publican pesos GGUF, por lo que llama.cpp/Ollama no están soportados de forma directa; vLLM y TGI no están verificados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symbiotic-Beta (SymLM) | 3.569.725.840 (metadatos Hub) | no disponible | sin benchmarks publicados | AFL-3.0 | Hugging Face (2.853 descargas) |
| Qwen2.5-0.5B (modelo base) | ~0,49B | 32.768 tokens | benchmarks públicos de Qwen | Apache 2.0 | Hugging Face |
| Symbiotic-1B (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (4 descargas) |
| Symbiotic-8B (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (4 descargas) |

## Limitaciones y advertencias

- Escala de entrenamiento limitada: solo 25.000 ejemplos de MetaMathQA, lo que restringe la generalización más allá de tareas matemáticas simbólicas.
- Sin RLHF ni alineación: los outputs no están ajustados para seguridad ni para seguir instrucciones, y pueden alucinar.
- Fluidez no implica corrección: la model card advierte explícitamente de que la fluidez simbólica no garantiza pruebas matemáticamente válidas; se recomienda verificación externa.
- No optimizado para generación abierta: el modelo prioriza lógica y estructura sobre profundidad conversacional.
- Solo inglés: no hay soporte multilingüe declarado.
- Inconsistencia de metadatos: los 3.569.725.840 parámetros declarados en el Hub no concuerdan con un backbone Qwen2.5-0.5B; el repositorio ocupa 35,9 GB, lo que sugiere posible inclusión de pesos adicionales o checkpoints intermedios. Verificar antes de desplegar.
- Licencia AFL-3.0: permite uso comercial con obligaciones de atribución y copia de la licencia; revisar compatibilidad con el modelo base Qwen2.5-0.5B (Apache 2.0).
- Estado experimental: el propio autor declara el checkpoint en fase experimental; no apto para producción sin validación propia.
- Sin benchmarks públicos: no hay evidencia cuantitativa de mejora frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symbiotic-8B, https://huggingface.co/reaperdoesntknow/Symiotic-14B
