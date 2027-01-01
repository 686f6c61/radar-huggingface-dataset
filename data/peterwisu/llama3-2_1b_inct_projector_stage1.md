# peterwisu/Llama3.2_1B_INCT_projector_stage1

## Resumen

`Llama3.2_1B_INCT_projector_stage1` es un checkpoint parcial publicado por el investigador peterwisu (Wish Suharitdamrong y colaboradores) como parte del estudio "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027; preprint arXiv:2606.20077). No es un modelo completo: el repositorio contiene únicamente `mm_projector.bin`, un conector de 2 capas MLP que proyecta las características visuales de SigLIP2 al espacio de entrada de Llama-3.2-1B-Instruct dentro del paradigma IN-CT (in-context injection), equivalente al diseño de LLaVA.

El conector se ha entrenado en la Stage 1 (alineación) con el LLM y el codificador visual congelados, sobre los 558K pares imagen-texto de LLaVA-Pretrain con plantilla `plain`. Su función es servir de punto de partida para la Stage 2 (SFT multimodal), en la que se deshielan codificador visual, conector y LLM y se entrenan conjuntamente sobre datos de instrucciones tipo LLaVA-NeXT (700K / noOCR) o LLaVA-OneVision.

Es relevante porque documenta de forma reproducible una comparativa entre paradigmas de integración de visión (IN-CT, LW-AT y LW-GC) sobre un backbone pequeño de 1B parámetros, y porque permite reproducir la Stage 2 con el código y el contenedor Apptainer publicados en el repositorio del proyecto. El tamaño del repositorio es de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conector de 2 capas MLP (proyector visual) sobre Llama-3.2-1B-Instruct e inyección en contexto (IN-CT), diseño tipo LLaVA: las características visuales se concatenan con el texto en la entrada del transformer |
| Parametros totales | No disponible (el repositorio solo contiene `mm_projector.bin`; no se indica el número de parámetros del conector) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de Llama-3.2-1B-Instruct, no especificada en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Llama 3.2 Community License (el codificador SigLIP2 es Apache 2.0) |
| Formato de pesos | `mm_projector.bin` (checkpoint parcial, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El paradigma IN-CT inyecta la información visual en contexto: las características extraídas por el codificador `google/siglip2-so400m-patch16-384` se proyectan mediante un conector de 2 capas MLP y se concatenan con los tokens de texto en la entrada del LLM, de modo que ambos atraviesan juntas los bloques transformer estándar de Llama-3.2-1B-Instruct. El repositorio no incluye ni el LLM ni el codificador visual, que el usuario debe descargar por separado desde sus repositorios oficiales.

El entrenamiento de esta Stage 1 se limita a los módulos nuevos (el conector), con el LLM y el codificador visual congelados, usando los 558K pares imagen-texto de `liuhaotian/LLaVA-Pretrain` (`blip_laion_cc_sbu_558k.json`) con la plantilla `plain`. No se indica en la información proporcionada si hubo RLHF, DPO u otras técnicas de ajuste por preferencias, ni datos sobre duración, GPUs o hiperparámetros, que se remiten a la sección Training del repositorio de GitHub. La Stage 2, que parte de este proyector, entrena conjuntamente codificador visual, conector y LLM sobre datos de instrucciones multimodal.

## Capacidades

- El checkpoint en sí no genera texto ni procesa imágenes de forma autónoma: solo contiene el proyector visual, que debe combinarse con Llama-3.2-1B-Instruct y SigLIP2.
- Una vez completada la Stage 2, el pipeline resultante es un modelo visión-lenguaje de tipo `image-text-to-text` que acepta pares imagen-texto y produce texto.
- Integración de visión por concatenación en contexto (IN-CT), con las características visuales atravesando los bloques del transformer junto al texto.
- Capacidades textuales subyacentes heredadas de Llama-3.2-1B-Instruct (razonamiento básico, generación de texto y código): no se detallan en la información proporcionada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- No se documenta modo thinking, entrada de audio ni otras modalidades.

## Casos de uso

- Reproducción de la Stage 1 del estudio comparativo: investigadores que quieran verificar la alineación inicial del conector IN-CT sobre LLaVA-Pretrain 558K antes de entrenar la Stage 2.
- Entrenamiento de la Stage 2 con datos LLaVA-NeXT (700K o noOCR): punto de partida para obtener un VLM completo de 1B parámetros ejecutable con los scripts `stage2_sft.sh`.
- Fine-tuning de instructivo multimodal con LLaVA-OneVision: el script `stage2_sft_onevision.sh` permite sustituir el corpus de instrucciones y adaptar el modelo a un dominio concreto con bajo presupuesto de GPU.
- Ablación de paradigmas de integración visual: comparar IN-CT frente a LW-AT y LW-GC manteniendo fijo el backbone Llama-3.2-1B-Instruct y el codificador SigLIP2.
- Base didáctica para aprender el diseño LLaVA: el repositorio separa de forma explícita el conector (`mm_projector.bin`) del LLM y del codificador, lo que facilita estudiar cada componente.
- Prototipado de VLM ligero para entornos con recursos limitados: al partir de un LLM de 1B parámetros, el resultado tras la Stage 2 es candidato a despliegue en una GPU de consumo.
- Investigación sobre alineación visual con LLM congelados: evaluar qué tan lejos llega la etapa de solo proyector sin actualizar los pesos del LLM ni del codificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el checkpoint publicado: despreciable, al tratarse solo de `mm_projector.bin` (repositorio de 0,0 GB).
- VRAM estimada para inferencia tras la Stage 2: no disponible en la información proporcionada; orientativamente, un VLM de 1B parámetros más un codificador SigLIP2-SO400M requiere varios GB de VRAM en precisión de 16 bits, pero no hay cifra confirmada.
- GPU recomendadas: no disponibles; el repositorio no detalla los ajustes de GPU por defecto de la Stage 2.
- Encaje en GPU de consumo: no confirmado; por el tamaño del backbone de 1B parámetros es plausible, pero no se especifica.
- Despliegue: la ruta documentada es el entrenamiento con Apptainer (`apptainer exec --nv ../train.sif bash scripts/train/stage2_sft.sh`); no se documentan opciones de inferencia tipo vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3.2_1B_INCT_projector_stage1 | No disponible (solo conector MLP; LLM base de 1B) | No disponible | Sin benchmarks publicados | Llama 3.2 Community License | Hugging Face, 0 descargas, 0 likes |
| Llama3.2_1B_INCT_700K | No disponible | No disponible | No disponible | Llama 3.2 Community License | Hugging Face (peterwisu) |
| Llama3.2_1B_INCT_noOCR | No disponible | No disponible | No disponible | Llama 3.2 Community License | Hugging Face (peterwisu) |
| LLaVA (diseño de referencia) | Variable (base 7B/13B en la versión original) | No disponible | No disponible en esta ficha | Licencia del LLM base | Código y checkpoints públicos |

La comparativa se limita a los checkpoints citados por el propio autor, ya que la información proporcionada no incluye métricas ni modelos de referencia externos.

## Limitaciones y advertencias

- El repositorio no contiene un modelo utilizable directamente: solo el proyector. Usarlo sin Llama-3.2-1B-Instruct y sin `google/siglip2-so400m-patch16-384` no produce inferencia posible.
- No hay resultados de benchmarks publicados en la información disponible, por lo que el rendimiento real no está cuantificado.
- La Stage 1 entrena únicamente el conector con LLM y codificador congelados; las capacidades de instrucción multimodal dependen por completo de la Stage 2.
- Etiqueta de idioma limitada a inglés (`en`), sin cobertura documentada de otros idiomas.
- La licencia Llama 3.2 Community License impone condiciones a usuarios con más de 700 millones de usuarios mensuales y restricciones de la Acceptable Use Policy; conviene revisar `LICENSE.txt` y `USE_POLICY.md` antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia empírica de uso comunitario.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; son los heredados del LLM base y del dataset LLaVA-Pretrain (pares BLIP-LAION-CC-SBU).
- No se especifican requisitos de GPU ni hiperparámetros de la Stage 2 más allá de la sección Training del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/peterwisu/Llama3.2_1B_INCT_projector_stage1
- Paper (arXiv): https://arxiv.org/abs/2606.20077
- Página del proyecto: https://peterwisu.github.io/projects/hidden-evolution/
- Código: https://github.com/peterwisu/hidden_evo
- Colección de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Checkpoint Stage 2 (700K): https://huggingface.co/peterwisu/Llama3.2_1B_INCT_700K
- Checkpoint Stage 2 (noOCR): https://huggingface.co/peterwisu/Llama3.2_1B_INCT_noOCR
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain/blob/main/blip_laion_cc_sbu_558k.json
