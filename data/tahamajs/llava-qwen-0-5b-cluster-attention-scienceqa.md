# tahamajs/llava-qwen-0.5b-cluster-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-cluster-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una intervencion de "attention surgery" del proyecto NeuralOps. El autor sustituye la atencion cuadratica estandar en 18 de las 24 capas del decodificador Qwen2 por un operador disperso denominado ClusterAttention (familia `sparse`, modulo ClusterFormer de agrupamiento de tokens), manteniendo congelados el torre de vision SigLIP, el proyector MLP de dos capas y seis capas ancla con atencion cuadratica.

El modelo se ha afinado por destilacion de conocimiento (knowledge distillation) sobre el subconjunto con imagenes de ScienceQA en validacion, con el objetivo de recuperar capacidad de razonamiento visual STEM tras la compresion. El resultado declarado por el autor es una precision del 57,5 % frente al 32,5 % en cero-shot del modelo comprimido y al 63,75 % del profesor original, con una perplejidad de 2,47.

Su relevancia practica es que el artefacto serializado ocupa 147,61 MB en safetensors FP16 (frente a 1,66 GB del base completo, una reduccion del 91,3 %), lo que permite ejecutar un VLM de 0,5B en GPUs de consumo. Es un experimento de investigacion reproducible sobre eficiencia de atencion, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion ClusterAttention dispersa en 18/24 capas |
| Parametros totales | 0,5B (heredados del base `llava-interleave-qwen-0.5b-hf`; el autor no desglosa el recuento exacto) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (delta modular de 147,61 MB) + `surgical_manifest.json`, `config.json`, tokenizer BPE y preprocesador |

## Arquitectura y entrenamiento

La arquitectura parte de LLaVA Interleave con Qwen2-0.5B como decodificador. La intervencion quirurgica afecta a `language_model.model.layers.{i}.self_attn` en 18 de las 24 capas, siguiendo un patron `hybrid_3_1`: se conservan como anclas cuadraticas las capas [3, 7, 11, 15, 19, 23] y se sustituye el resto por el operador `cluster_attention`, que agrupa tokens antes de calcular la atencion para reducir el coste cuadratico. Quedan congelados y fuera del artefacto el `vision_tower.*` (27 capas SigLIP), el `multi_modal_projector.*`, los MLP del decodificador y los embeddings; si se entrenan los layernorm del decodificador.

El ajuste se realiza por destilacion offline con cache de representaciones ("NeuralOps Offline Representation Caching Architecture"), lo que permite entrenar sin cargar el profesor en VRAM (0 MB de VRAM de profesor). El autor reporta 231 pasos de optimizacion (89 en etapa 1, 142 en etapa 2), 120,1 s de entrenamiento y un pico de 17.650 MB de VRAM en una NVIDIA GeForce RTX 3090 de 24 GB. El dataset es `derek-thomas/ScienceQA`, subconjunto STEM con imagenes. No se documenta el numero total de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline `image-text-to-text`), con formato conversacional y plantilla de chat incluida.
- Razonamiento visual sobre preguntas de ciencia y STEM con imagenes (ScienceQA), incluyendo seleccion de opcion de respuesta.
- Comprension de imagen mediante torre SigLIP congelada y proyector MLP.
- Soporte de conversacion multi-turno segun el `chat_template.json` incluido.
- Capacidades multilingues limitadas al ingles.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Evaluacion de tecnicas de atencion dispersa: el checkpoint sirve como referencia reproducible para comparar ClusterAttention frente a atencion cuadratica en un VLM pequeno, con metricas de precision y perplejidad ya publicadas.
- Investigacion en destilacion de conocimiento: permite reproducir el flujo de cache offline de representaciones en una RTX 3090 sin cargar el profesor en GPU, util para laboratorios con hardware limitado.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas de ciencia con imagen y opciones multiples, adecuado para demos de bajo coste en el dominio ScienceQA.
- Despliegue en entornos con restricciones de almacenamiento: el artefacto de 147,61 MB cabe en dispositivos con poco espacio, a diferencia del base de 1,66 GB, lo que facilita distribucion en contenedores o edge.
- Pruebas de regresion de pipelines multimodales: al estar congelados vision tower y proyector, se puede aislar el efecto de la atencion dispersa en el decodificador sin variar el resto de componentes.
- Base para experimentos de compresion adicional: los pesos delta y el `surgical_manifest.json` documentan la topologia modificada, lo que facilita aplicar nuevas cirugias sobre las capas ancla restantes.
- Docencia sobre arquitecturas VLM: el repositorio expone de forma explicita que componentes se modifican y cuales se congelan, util para explicar el reparto vision-lenguaje en LLaVA.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre ScienceQA, subconjunto STEM con imagenes, split de validacion:

| Metrica | Profesor (base) | Cero-shot tras cirugia | Final tras destilacion | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 32,50 | 57,50 | +25,00 |
| Perplejidad | 2,45 | 5,12 | 2,47 | -2,65 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta 17.650 MB de pico durante el entrenamiento por destilacion en una RTX 3090 de 24 GB. Para inferencia en FP16 de un VLM de 0,5B mas torre SigLIP, la huella es muy inferior, pero no se publica cifra medida.
- GPU recomendadas: cualquier GPU con al menos 24 GB para reproducir el entrenamiento (RTX 3090, A5000, A100, H100). Para inferencia no se especifican modelos concretos.
- GPU de consumo: el entrenamiento cabe en una RTX 3090; la inferencia en FP16 deberia caber en GPUs de consumo con 8-12 GB, aunque no hay medicion publicada.
- Opciones de despliegue: el modelo usa la libreria `neuralops` y se carga con `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-cluster-attention-scienceqa` | 0,5B | No disponible | 57,5 % precision, PPL 2,47 (validacion, declarado) | MIT | Hugging Face, 39 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | 0,5B | No disponible | 63,75 % precision, PPL 2,45 (segun el autor) | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B (p. ej. familias Qwen2-VL o SmolVLM) | ~0,5B | No disponible | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita al base y a su version quirurgica porque la informacion proporcionada no incluye datos de terceros.

## Limitaciones y advertencias

- El checkpoint es un delta quirurgico: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto; no es un paquete autonomo completo.
- Depende de la libreria `neuralops`, no estandar en el ecosistema; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Solo soporta ingles; no hay evaluacion multilingue.
- Entrenado y evaluado unicamente en ScienceQA (subconjunto con imagenes); el dominio de generalizacion es muy estrecho y el riesgo de alucinacion fuera de STEM es alto.
- La precision final (57,5 %) sigue por debajo del profesor (63,75 %): la compresion introduce una perdida de calidad medible.
- Los resultados de benchmarks estan marcados como no verificados por el autor; no hay evaluacion independiente.
- Licencia MIT, pero el modelo base tiene condiciones propias no detalladas en la informacion; conviene revisar la licencia del base antes de uso comercial.
- Contexto maximo no documentado, lo que impide planificar cargas de conversaciones largas.
- Descargas muy bajas (39) y sin likes: ecosistema de soporte minimo y riesgo de mantenimiento bajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-cluster-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de ClusterAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/cluster_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
