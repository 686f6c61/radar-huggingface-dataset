# zenlm/zen7-coder-35b-a3b-loop-lora

## Resumen
Zen 7 Coder 35B-A3B Loop LoRA es un repositorio de adaptadores publicado por zenlm (Hanzo AI, Inc.). Contiene dos ficheros safetensors en formato MLX: un adaptador LoRA de 20.076.542 bytes y un adaptador de recurrencia (loop adapter) de 24.515.568 bytes. No incluye los pesos del modelo base.

El paquete esta pensado para aplicarse sobre zenlm/zen7-35b-a3b-mlx-3bit (revision declarada 0616102dbedf4746b6f5174344029de1a59f9a6e), un modelo Zen 7 35B-A3B cuantizado a 3 bits para Apple MLX. La nomenclatura 35B-A3B indica un transformer de tipo Mixture of Experts con unos 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la convencion habitual de nombres del sector; los valores exactos no estan publicados en la informacion disponible.

Es relevante para desarrolladores que trabajen con inferencia local en Apple Silicon y quieran añadir capacidad de programacion mediante LoRA y modificaciones de recurrencia sobre un MoE grande cuantizado a 3 bits, sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptadores LoRA y de recurrencia (loop adapter); inferencia en MLX |
| Parametros totales | 35B (segun denominacion del modelo base; valor exacto no disponible) |
| Parametros activos | A3B, aproximadamente 3B (segun denominacion; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en el modelo base MLX; adaptadores en safetensors sin cuantizar declarado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador declarado; sin fichero LICENSE propio en el repo). Adaptador de recurrencia atribuido a sliderforthewin/Looped-Zen 7 35B-A3B bajo MIT |
| Formato de pesos | safetensors (MLX); adapters.safetensors y loop_adapter_mlx.safetensors |

## Arquitectura y entrenamiento
El repositorio no contiene un modelo completo, sino dos adaptadores que modifican el comportamiento del base: un adaptador LoRA de bajo rango (adapters.safetensors, 20.076.542 bytes) y un adaptador de recurrencia (loop_adapter_mlx.safetensors, 24.515.568 bytes). La arquitectura subyacente es un transformer MoE de la familia Zen 7, con modificaciones de "looped transformer" que aplican bloques recurrentes mediante el adaptador de recurrencia. La configuracion concreta del LoRA y de la recurrencia esta en adapter_config.json y loop_adapter_mlx.json.

Segun la procedencia declarada, el modelo fundacional Zen 7 35B-A3B corresponde al commit c93e56b88723044caa5fb44d752795e41f7a0cc8 y el entrenamiento o configuracion se documento en hanzoai/zen-agentic-dataset (commit 935aaa93a52055ee78cb96961c42dcf95a9a6533). No se publican detalles sobre numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO. Tampoco hay certificacion de formato emparejado ("paired-format certification remains unverified") ni verificacion de digests individuales salvo por SHA256SUMS.

## Capacidades
- Generacion de texto orientada a codigo, segun la etiqueta "coder" del repositorio.
- Modificacion de comportamiento mediante adaptador LoRA.
- Extension recursiva mediante adaptador de recurrencia (looped transformer), que permite reutilizar bloques para profundidad adicional efectiva.
- Ejecucion en Apple MLX, orientada a inferencia local en silicio de Apple.
- Soporte de tool calling, agentes, modo thinking o vision: no disponible en la informacion publicada.
- Capacidades multilingues: no disponibles; idiomas no declarados.

## Casos de uso
- Inferencia local de un MoE grande en Apple Silicon: aplicar los adaptadores sobre el base 3-bit y ejecutar en MLX en un Mac con 64 GB o mas de memoria unificada, aprovechando que solo ~3B parametros estan activos por token.
- Asistentes de programacion en local: usado como backend de autocompletado o chat de codigo en VS Code o similar via un servidor MLX, evitando enviar codigo propietario a la nube.
- Generacion y refactorizacion de codigo en pipelines de desarrollo: aplicar el LoRA para ajustar el estilo o las convenciones del proyecto y ejecutar tareas de generacion sobre ficheros concretos.
- Prototipado de experimentos de recurrencia: el adaptador de recurrencia permite investigar el efecto de bloques recurrentes (looped) sobre un MoE grande sin entrenar desde cero.
- Evaluacion comparativa de adaptadores LoRA sobre MoE cuantizados: el repositorio sirve como base para probar variantes de LoRA y medir impacto en codigo.
- Analisis de codigo en entornos aislados o sin conectividad (aviones, laboratorios, entornos con requisitos de soberania de datos) donde el despliegue en MLX local es preferible a APIs externas.
- Base para fine-tuning adicional: los adaptadores y su configuracion sirven como punto de partida para afinar sobre dominios concretos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que este paquete no incluye benchmarks independientes para el modelo combinado.

## Requisitos de hardware
- El repositorio no contiene los pesos base; hay que resolver zenlm/zen7-35b-a3b-mlx-3bit en la revision declarada (0616102d...). Los 44,59 MB de adaptadores son marginales respecto al base.
- VRAM o memoria unificada: el base 35B-A3B en 3 bits ocupa del orden de 13-15 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda un minimo de 24 GB, siendo 32 GB o mas lo aconsejable. No hay cifras oficiales publicadas.
- GPU recomendadas: Apple Silicon con MLX (M2/M3/M4 Max o Ultra, con 64 GB o mas para comodidad). El tag library_name="mlx" implica ejecucion en MLX; no esta documentado el soporte con CUDA, vLLM o llama.cpp.
- Compatibilidad con GPU consumer: si cabe en equipos Apple con memoria unificada amplia; en GPU NVIDIA de consumo no hay informacion publicada, dado que el paquete esta en formato MLX.
- Opciones de despliegue: MLX (mlx-lm) para Apple Silicon. vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen7-coder-35b-a3b-loop-lora (adaptadores) | 35B/A3B heredados del base | no disponible | sin benchmarks | Apache-2.0 declarada | repo de adaptadores MLX |
| Mixtral 8x7B (referencia MoE ~47B/A13B) | 47B/A13B | no disponible | benchmarks publicos | Apache-2.0 | si |
| Qwen2.5-Coder 32B (referencia denso) | 32B | no disponible | benchmarks publicos | Apache-2.0 / Qwen | si |

Nota: el modelo de la ficha es un conjunto de adaptadores sobre un base MLX 3-bit, no un modelo completo; la comparacion debe tomarse como referencia de categoria y no como equivalencia directa. No hay modelos comparables exactos con arquitectura MoE 35B-A3B y adaptadores de recurrencia en MLX disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Sin pesos base: no puede ejecutarse por si solo; requiere el repositorio zenlm/zen7-35b-a3b-mlx-3bit en la revision exacta declarada, que puede cambiar.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del modelo combinado.
- Sin licencia propia en el repo: la licencia se declara como Apache-2.0 en la configuracion, pero no hay fichero LICENSE dentro del repositorio. Ademas, uno de los adaptadores (loop_adapter_mlx) esta atribuido a sliderforthewin/Looped-Zen 7 35B-A3B bajo MIT, por lo que las condiciones efectivas pueden requerir revision legal adicional.
- Paired-format certification no verificada: los digests individuales estan en SHA256SUMS pero no hay confirmacion oficial de integridad emparejada.
- Idiomas y sesgos: no declarados; no es posible evaluar sesgos de idioma o dominio sin datos adicionales.
- Riesgo de alucinacion inherente a un modelo de lenguaje; sin benchmarks de fidelidad a codigo no se puede caracterizar el nivel de errores.
- Cuantizacion 3 bits del base: introduce perdida de precision frente a pesos 16-bit; el efecto sobre tareas de codigo no esta cuantificado.
- Restricciones de despliegue: dependencia de MLX implica Apple Silicon; no hay soporte documentado para CUDA ni para optimizadores tipo vLLM.
- Repositorio con 0 descargas y 0 likes a la fecha; no hay comunidad verificada que haya probado el paquete.

## Enlaces
- Modelo Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Base: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Dataset y runner: https://huggingface.co/datasets/hanzoai/zen-agentic-dataset (commit 935aaa93a52055ee78cb96961c42dcf95a9a6533)
- LoRA config: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/blob/main/adapter_config.json
- Recurrence config: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/blob/main/loop_adapter_mlx.json
- SHA256SUMS: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/raw/main/NOTICE
- Adaptador upstream: sliderforthewin/Looped-Zen 7 35B-A3B (MIT) — no disponible el enlace exacto
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
