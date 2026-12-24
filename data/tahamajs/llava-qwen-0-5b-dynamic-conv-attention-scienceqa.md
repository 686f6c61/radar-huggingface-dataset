# tahamajs/llava-qwen-0.5b-dynamic-conv-attention-scienceqa

## Resumen

`llava-qwen-0.5b-dynamic-conv-attention-scienceqa` es un checkpoint experimental de vision-language publicado por tahamajs dentro del proyecto NeuralOps, derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`. Sustituye la atencion cuadratica estandar del decodificador Qwen2 de 0.5B por un operador propio denominado `dynamic_conv_attention` (convolucion depthwise causal dinamica por cabeza), aplicado a 18 de las 24 capas del decodificador y seguido de una fase de destilacion de conocimiento sobre el conjunto ScienceQA.

El objetivo del modelo no es competir como VLM generalista, sino servir como banco de pruebas reproducible de "cirugia de atencion" y compresion: el artefacto serializado pesa 388,67 MB frente a los 1,66 GB del base en FP16 (un 77,2 % menos), manteniendo una precision de 61,25 % en el subconjunto de ScienceQA con imagenes (validacion) frente al 63,75 % del profesor. Es relevante para quienes investigan sustitucion de mecanismos de atencion, destilacion offline y despliegue de VLMs pequenos en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave (torre de vision SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas, D=1024, H=16, head_dim=64) con atencion reemplazada por `dynamic_conv_attention` en 18/24 capas |
| Parametros totales | no disponible (el repo indica 0,5B en el nombre del base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, deltas quirurgicos en FP16) |

## Arquitectura y entrenamiento

El checkpoint parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre de vision SigLIP de 27 capas congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (dimensión 1024, 16 cabezas, head_dim 64). La intervencion quirurgica, etiquetada `hybrid_3_1`, sustituye el bloque `self_attn` en 18 de las 24 capas; se conservan como anclas cuadraticas las capas [3, 7, 11, 15, 19, 23]. En las capas modificadas solo se mantienen las proyecciones V y O (Q y K se anulan) y cada token genera, mediante un MLP y softmax, un filtro de K taps por cabeza (`w_t = softmax(MLP(x_t))` en R^(H × K)) que se aplica como convolucion depthwise causal sobre la secuencia de valores.

El entrenamiento es una destilacion de conocimiento offline mediante la arquitectura de cache de representaciones de NeuralOps, ejecutada en una RTX 3090 de 24 GB sin VRAM de profesor en GPU (pico de 20.369 MB), con 200 pasos de optimizacion (74 en la primera etapa, 126 en la segunda) y 120,2 s de duracion. El dataset es `derek-thomas/ScienceQA`, evaluado en el subconjunto de validacion con imagenes. Los componentes congelados son la torre de vision, el proyector multimodal, los MLP y embeddings del decodificador y las seis capas ancla.

## Capacidades

- Respuesta visual a preguntas (VQA) en el dominio STEM de ScienceQA, incluyendo preguntas con imagen.
- Generacion de texto conversacional en ingles mediante plantilla de chat (`chat_template.json`).
- Razonamiento multimodal simple sobre imagenes educativas (diagramas, figuras cientificas).
- Integracion en el ecosistema NeuralOps (`neuralops.hub.load_surgeried_model`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible, solo ingles declarado.
- Modo think, vision adicional o audio: no disponible; la vision es la modalidad secundaria principal.

## Casos de uso

- Investigacion en sustitucion de attention: permite comparar `dynamic_conv_attention` frente a atencion cuadratica en un VLM pequeno con una linea base concreta (61,25 % vs 63,75 % del profesor), reutilizando el manifiesto `surgical_manifest.json` para reproducir el recorte.
- Educacion asistida en ciencias: responder preguntas de tipo ScienceQA con apoyo en imagenes de diagramas o figuras, aprovechando que el modelo esta ajustado especificamente en ese dataset.
- Destilacion de bajo presupuesto: sirve como caso documentado de destilacion offline en una unica GPU de 24 GB (200 pasos, 120,2 s) para validar pipelines de compresion antes de aplicarlos a modelos mayores.
- Validacion de ahorro de almacenamiento: al publicar deltas de 388,67 MB frente a 1,66 GB del base (-77,2 %), es util para prototipar estrategias de distribucion de pesos en entornos con almacenamiento limitado.
- Benchmarking de VLMs compactos: linea base para comparar precision y perplejidad de arquitecturas alternativas de atencion en el mismo esqueleto LLaVA-Qwen-0.5B.
- Docencia y formacion tecnica: ejemplo reproducible de modificacion quirurgica de capas de un transformer multimodal, con manifiesto de topologia y configuracion incluidos.
- Prototipos de tutor conversacional en ingles: aunque la ventana de contexto no esta documentada y la precision es baja, el formato conversacional y la plantilla de chat permiten pruebas basicas de interaccion imagen-texto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ScienceQA, subconjunto de validacion con imagenes:

| Metrica | Profesor (base) | Pre-destilacion / zero-shot | Post-destilacion / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 31,87 | 61,25 | +29,38 |
| Perplejidad | 2,45 | 4,56 | 2,20 | -2,36 |

Datos de artefacto: `attention_weights.safetensors` de 388,67 MB (407.548.348 bytes), paquete total de 403,87 MB frente a 1,66 GB del base FP16 (4,38x menor). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; el entrenamiento consumio un pico de 20.369 MB en una RTX 3090 (24 GB) con destilacion offline.
- GPU recomendadas para entrenamiento: NVIDIA GeForce RTX 3090 (24 GB) es la unica documentada.
- GPU de consumo: con 0,5B de parametros en el componente decodificador es plausible que quepa en GPU domesticas de 8-16 GB en FP16, pero no hay mediciones publicadas.
- Despliegue: exclusivamente mediante la libreria `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-dynamic-conv-attention-scienceqa` | 0,5B (nombre del base) | no disponible | 61,25 % acc / PPL 2,20 (declarado) | MIT | Hugging Face, 36 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | 0,5B | no disponible | 63,75 % acc / PPL 2,45 (segun esta model card) | MIT (verificar en repo) | Hugging Face |
| Modelos LLaVA de 0,5B de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy reducido: ajustado sobre ScienceQA, sin evaluacion en tareas conversacionales generales ni vision abierta.
- Los resultados son auto-declarados (`verified: false`); la precision de 61,25 % no esta validada por terceros.
- Perdida frente al profesor: aunque la brecha es pequena en precision (+2,5 puntos de diferencia negativa), la perplejidad final (2,20) es inferior a la del profesor (2,45), lo que sugiere posible sobreajuste al subconjunto de validacion.
- Solo ingles declarado; el resto de idiomas no se ha evaluado.
- Riesgo de alucinacion no medido, pero previsiblemente alto en preguntas fuera del dominio de ScienceQA dado el tamano y el regimen de ajuste.
- Restricciones de licencia: MIT segun la model card; usar unicamente con la licencia del proyecto NeuralOps referenciada (`github.com/tahamajs/NeuralOps/blob/main/LICENSE`).
- Requiere la libreria `neuralops` y un manifiesto quirurgico para reconstruir el modelo completo; no es un checkpoint estandar consumesible por transformers sin rehidratar la base.
- Longitud de contexto no documentada: no se recomienda para tareas que requieran ventanas largas.
- Sesgos: no hay informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-dynamic-conv-attention-scienceqa
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Ligencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de la capa: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/dynamic_conv_attention.py
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
