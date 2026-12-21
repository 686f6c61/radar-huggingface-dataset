# tahamajs/llava-qwen-0.5b-adasplash-attention-scienceqa

## Resumen

`llava-qwen-0.5b-adasplash-attention-scienceqa` es un modelo de vision-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro del proyecto NeuralOps. Su particularidad no es el entrenamiento desde cero, sino una cirugia de atencion: 18 de las 24 capas de atencion del decodificador Qwen2 han sido sustituidas por el operador `adasplash_attention` (AdaSplashAttention, con α-entmax y radio local de splash), manteniendo congelados el codificador visual SigLIP y el proyector multimodal MLP.

El modelo se ha destilado sobre preguntas con imagen del conjunto `derek-thomas/ScienceQA`, con el objetivo de medir cuanto rendimiento multimodal se conserva al reemplazar atencion cuadratica por un mecanismo subcuadratico en un VLM pequeno (0,5B de parametros, 24 capas, D=1024, H=16). Es relevante como referencia experimental reproducible para investigadores que evaluan operadores de atencion eficientes en tareas de razonamiento visual, no como un modelo listo para produccion general.

El repositorio pesa 1,4 GB e incluye pesos de atencion en FP16 (`attention_weights.safetensors`, 682,17 MB) que se cargan sobre la base congelada, junto con el procesador, el tokenizador y las metricas de entrenamiento. La licencia es MIT y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: codificador visual SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, d_h=64) con atencion hibrida 3:1 (`adasplash_attention` en 18 capas, atencion cuadratica en las capas ancla 3, 7, 11, 15, 19 y 23) |
| Parametros totales | 0,5B (modelo base `llava-interleave-qwen-0.5b-hf`); el checkpoint publicado solo contiene pesos de atencion y layernorm (682,17 MB en FP16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en FP16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) + configuracion de processor y tokenizer |

## Arquitectura y entrenamiento

El modelo parte de `LlavaForConditionalGeneration` con torre visual SigLIP congelada, proyector multimodal de dos capas tambien congelado y un decodificador Qwen2 de 24 capas con dimension 1024 y 16 cabezas. La modificacion clave es la sustitucion de 18 bloques de atencion por `AdaSplashAttention`, un operador de atencion subcuadratico basado en α-entmax con radio local de splash, implementado en `neuralops/layers/fast_kernels/adasplash_attention.py`. Se conservan seis capas con atencion cuadratica como anclas (patron `hybrid_3_1`), lo que da al modelo una mezcla de mecanismos de routing denso y disperso.

El entrenamiento es una destilacion de conocimiento sobre la porcion con imagen de `derek-thomas/ScienceQA`, en dos etapas: 69 pasos en la etapa 1 y 121 en la etapa 2 (190 pasos en total), con una duracion de 120,7 segundos y un pico de 20.180 MB de VRAM en una NVIDIA RTX 3090 de 24 GB. No se documentan el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO. La innovacion tecnica destacable es aislar el efecto del operador de atencion manteniendo congelada toda la via visual, de modo que las diferencias de rendimiento se atribuyen al mecanismo de atencion del decodificador y a la destilacion posterior.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de opcion multiple sobre contenido cientifico (ScienceQA).
- Razonamiento visual multimodal basico: interpretacion de diagramas e imagenes de ciencias junto con texto.
- Conversacion de un solo turno o multi-turno en formato LLaVA (el modelo base es conversacional).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: atencion subcuadratica `adasplash_attention` en 18 de 24 capas; no se declaran modos de pensamiento, vision adicional ni audio.

## Casos de uso

- Investigacion sobre atencion eficiente en VLMs: el modelo sirve como punto de comparacion controlado frente al docente `llava-interleave-qwen-0.5b` para medir la perdida de precision al sustituir atencion cuadratica por `adasplash_attention` (53,12% frente a 63,75% en ScienceQA).
- Reproduccion de experimentos de cirugia de atencion: el repositorio incluye el script `apply_qwen_attention_surgery` y los pesos de atencion, lo que permite reproducir el patron `hybrid_3_1` y variar el numero de capas ancla.
- Evaluacion academica de destilacion multimodal: el par de metricas pre-KD (35,62%) y post-KD (53,12%) permite estudiar cuanto recupera la destilacion tras una sustitucion agresiva de operadores.
- Prototipado de tutoria educativa en ciencias en ingles: con 53,12% de acierto en ScienceQA, es util para demos de preguntas y respuestas sobre imagenes cientificas, no para uso en aula sin revision humana.
- Banco de pruebas de kernels: al usar `fast_kernels` y `neuralops`, sirve para validar la integracion de operadores subcuadraticos en pipelines de Hugging Face con `LlavaForConditionalGeneration`.
- Docencia y formacion tecnica: ejemplo compacto (0,5B) de como se aplica una cirugia de atencion a un VLM y se publican solo los pesos modificados, reduciendo el artefacto a 682,17 MB.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el subconjunto con imagen de `derek-thomas/ScienceQA`, split de validacion:

| Metrica | Docente (`llava-interleave-qwen-0.5b`) | Zero-shot pre-KD (`adasplash_attention`) | Post-KD (`adasplash_attention`) | Delta post-KD vs. docente |
|---|---:|---:|---:|---:|
| Precision visual ScienceQA (%) | 63,75 | 35,62 | 53,12 | -10,63 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 3,87 | 2,62 | +0,17 |

Telemetria de entrenamiento declarada: 190 pasos (69 en etapa 1, 121 en etapa 2), 120,7 s de duracion y 20.180 MB de pico de VRAM en una RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento requirio 20.180 MB en una RTX 3090 de 24 GB; para inferencia en FP16 con el modelo base de 0,5B mas el codificador SigLIP, se espera un consumo muy inferior, aunque no se proporciona una cifra medida.
- GPU recomendadas: cualquier GPU con al menos 24 GB para reproducir el entrenamiento (RTX 3090, A5000, A100, H100); para inferencia, GPUs consumer de gama media son suficientes en FP16.
- Cabe en GPU consumer: si, el modelo base de 0,5B y el checkpoint de 682,17 MB son compatibles con GPUs consumer; no se especifica el minimo exacto.
- Opciones de despliegue: carga mediante `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`) aplicando la cirugia de atencion, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-adasplash-attention-scienceqa` | 0,5B | no disponible | 53,12% accuracy, PPL 2,62 | MIT | Hugging Face (63 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (docente) | 0,5B | no disponible | 63,75% accuracy, PPL 2,45 | no disponible en la informacion | Hugging Face |
| `adasplash_attention` zero-shot pre-KD | 0,5B | no disponible | 35,62% accuracy, PPL 3,87 | MIT | variante del mismo repositorio |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision de 10,63 puntos porcentuales frente al docente en ScienceQA: el modelo no iguala a la base original.
- Entrenado exclusivamente sobre preguntas con imagen de ScienceQA; el dominio fuera de ciencias es limitado y no se ha evaluado.
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion en respuestas visuales no cuantificado; con 53,12% de acierto en opcion multiple, la fiabilidad en preguntas abiertas es baja.
- El checkpoint contiene solo pesos de atencion y layernorm (682,17 MB); es obligatorio cargar la base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia antes de cargar los pesos, por lo que no es un modelo autonomo.
- Requiere la libreria `neuralops` y el script `apply_qwen_attention_surgery`; no hay integracion documentada con servidores de inferencia estandar.
- Metricas declaradas por el autor y marcadas como no verificadas (`verified: false`).
- La licencia MIT se enlaza al repositorio GitHub de NeuralOps; conviene revisar los terminos del modelo base antes de uso comercial.
- No se documentan sesgos conocidos ni longitud de contexto; ambos deben considerarse no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-adasplash-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de AdaSplashAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/adasplash_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
