# TensorFold/Inkling-2-Mini-TFQ-Ultra-4.50bpw

## Resumen

Inkling-2-Mini-TFQ-Ultra-4.50bpw es un checkpoint cuantizado del modelo base thinkingmachines/Inkling-2-Mini, publicado por TensorFold mediante su pipeline de cuantización TFQ (TensorFold Quantization). El modelo base es un Mixture-of-Experts de 26,4 mil millones de parámetros con núcleo en bucle (looped transformer): 24 capas físicas que ejecutan 48 visitas de transformer, con las capas L06..L17 repetidas tres veces por token, 128 expertos enrutados por capa, dimensión oculta H=2304, intermedia I=1152 y un vocabulario activo de 200.058 tokens. Incluye torre de visión y una cabeza nativa de decodificación especulativa MTP.

La aportación de esta ficha es la cuantización: TFQ Ultra aplica 4,50 bits por peso (bpw) sobre las 9.216 matrices MoE enrutadas (24 capas × 128 expertos × {gate, up, down}), manteniendo intactos atención, DeltaNet con compuerta, attn_res, torre de visión, embeddings y lm_head. El resultado ocupa 16,48 GiB en su núcleo y 17,08 GiB con la cabeza MTP opcional, lo que permite ejecutar un MoE de 26,4B en una única GPU de 24 GB (RTX 3090/4090) o en un Mac de 24-32 GB de memoria unificada.

Es relevante porque demuestra que un modelo multimodal con enrutamiento disperso y atención híbrida puede desplegarse en hardware de consumo con una degradación de calidad medida y muy contenida: KL de 0,002631 frente al checkpoint oficial en FP64 sobre el vocabulario completo, con un 98,56% de coincidencia Top-1 y un 99,998% Top-5, y sin paradas prematuras detectadas en la evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con núcleo en bucle (looped transformer), 24 capas físicas / 48 visitas lógicas, atención híbrida con gated DeltaNet, torre de visión, cabeza MTP de decodificación especulativa |
| Parametros totales | 26,4B (modelo base); 1.927.460.352 parámetros en los safetensors publicados de este checkpoint cuantizado |
| Parametros activos | 128 expertos enrutados por capa, activación dispersa (número exacto de expertos activos por token no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ Ultra 4,50 bpw (formato TFP6, int8 nativo con zero-LUT, flag A8_Hadamard); rango de asignación 3,5-6,0 bpw; variantes de la familia a 2,00, 2,50, 3,00 y 4,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards MoE verificados XXH64, más mtp.safetensors opcional) |

## Arquitectura y entrenamiento

El modelo base es un transformer con núcleo en bucle: 24 capas físicas que se ejecutan como 48 visitas lógicas, repitiendo las capas L06..L17 tres veces por token. Combina atención con gated DeltaNet, mecanismo attn_res, 128 expertos enrutados por capa con H=2304 e I=1152, vocabulario activo de 200.058 tokens y softcapping de logits finales a 30,0. Incorpora una torre de visión (pipeline image-text-to-text) y una cabeza MTP para decodificación especulativa nativa. El checkpoint original mezcla precisiones nativas: L00..L19 en NVFP4 y L20..L23 en MXFP8.

El proceso de cuantización de TensorFold ejecuta el forward pass con bucle exacto de 48 visitas (diferencia máxima absoluta de 0,00000000 frente a la implementación oficial Inkling2LoopForCausalLM) y acumula Hessianos aditivos ponderados por w² (H_up y H_down post-cuantización) junto con sensibilidades jacobianas del SwiGLU con softcapping a lo largo de las tres pasadas de L06..L17. Esto hace que el núcleo en bucle reciba automáticamente entre 0,10 y 0,24 bpw más que el preámbulo y la cola. La asignación de bits se resuelve con un MCKP global templado (3,5-6,0 bpw) y una cadena de optimización de dos etapas Hessian-LDLQ-H más dos pasadas de pulido de coordenadas. Los pesos no MoE y la cabeza MTP se mantienen verbatim del upstream. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Generación y razonamiento sobre código (etiqueta `coding` en el modelo base).
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text) mediante torre de visión.
- Decodificación especulativa nativa mediante cabeza MTP, que acelera la generación.
- Ejecución de activaciones en int8 con Hadamard 128×128 (tfp6_a8) o en BF16 (tfp6_a16).
- Compatibilidad con CUDA, ROCm y Apple Silicon (Metal) según los tags del repositorio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en estación de trabajo local: con 16,49 GiB de huella cabe en una RTX 4090 y permite autocompletado, refactorización y explicación de código sin enviar el repositorio a un servicio externo.
- Análisis de capturas y diagramas: al aceptar entrada image-text-to-text, puede extraer texto de pantallas, describir diagramas de arquitectura o revisar interfaces a partir de imágenes.
- Chat multi-turno con contexto largo: el modelo base está diseñado para conversación; la ventana concreta debe confirmarse contra la model card del upstream, no disponible aquí.
- Despliegue en Mac de 24-32 GB: la huella de 17,08 GiB con MTP permite ejecución 100% residente en memoria unificada, útil para prototipado sin GPU dedicada.
- Evaluación de cuantizaciones en investigación: la familia de cinco niveles (2,00 a 4,50 bpw) con métricas KL y Top-1 publicadas permite estudiar la relación entre bits por peso y fidelidad de un MoE en bucle.
- Generación aumentada por recuperación (RAG) en local: la licencia Apache 2.0 y el tamaño contenido facilitan integrar el modelo en pipelines internos con datos sensibles.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP reduce el coste por token en despliegues con vLLM o similar, siempre que el runtime soporte el formato TFQ.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de fidelidad de la cuantización frente al checkpoint oficial, no a benchmarks de tareas estándar. La evaluación se realizó sobre 50 secuencias de 2.048 tokens (102.350 predicciones de siguiente token, incluidas 46.262 de texto de asistente) en cinco dominios estrictamente reservados.

| Metrica | Ultra 4.50 bpw | Pro 4.00 bpw | Balanced 3.00 bpw | Compact 2.50 bpw | Micro 2.00 bpw |
|---|---:|---:|---:|---:|---:|
| KL modelo-texto | 0,002631 | 0,004024 | 0,014582 | 0,024393 | 0,070282 |
| Top-1 | 98,56% | 98,18% | 96,49% | 95,44% | 92,62% |
| Top-5 | 99,998% | 99,998% | 99,963% | 99,922% | 99,600% |
| Delta PPL | +0,009% | -0,079% | +0,497% | +1,205% | +4,686% |
| Paradas prematuras (conf.) | 0 | 0 | 0 | 0 | 0 |
| Huella núcleo / total | 16,48 / 17,08 GiB | 15,06 / 15,65 GiB | 12,21 / 12,80 GiB | 10,79 / 11,38 GiB | 9,37 / 9,96 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: 16,49 GiB de núcleo (12,87 GiB de MoE en TFP6 más 3,59 GiB de componentes no MoE sin tocar); 17,08 GiB con la cabeza MTP de 0,59 GiB.
- GPU de 24 GB: RTX 3090 y RTX 4090, con 6,9-7,5 GiB de margen para caché KV.
- GPU de 32 GB: RTX 5090, con unos 15 GiB de margen para KV.
- Apple Silicon: Mac de 24-32 GB de memoria unificada, ejecución completamente residente.
- GPU de 12-16 GB: no cabe esta variante Ultra; usar Compact (2,50 bpw, 10,79 GiB) o Micro (2,00 bpw, 9,37 GiB).
- Opciones de despliegue: el formato TFQ requiere runtimes compatibles con TFP6; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la cabeza MTP está diseñada para reducir el coste por token mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella | Licencia | Notas |
|---|---|---:|---:|---|---|
| Inkling-2-Mini TFQ Ultra 4.50 bpw | 26,4B (MoE) | no disponible | 16,49 GiB núcleo | Apache 2.0 | Este checkpoint; KL 0,002631, Top-1 98,56% |
| Inkling-2-Mini TFQ Pro 4.00 bpw | 26,4B (MoE) | no disponible | 15,06 GiB núcleo | Apache 2.0 | Misma familia; KL 0,004024, Top-1 98,18% |
| Inkling-2-Mini TFQ Micro 2.00 bpw | 26,4B (MoE) | no disponible | 9,37 GiB núcleo | Apache 2.0 | Misma familia; cabe en 12 GB; KL 0,070282, Top-1 92,62% |
| Inkling-2-Small TFQ Compact 2.32 bpw | 587B (MoE) | no disponible | no disponible | Apache 2.0 | Modelo mayor de la misma familia, citado en la model card |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: KL de 0,002631 y Top-1 del 98,56% frente al checkpoint oficial, lo que implica un 1,44% de discrepancias en la siguiente token más probable.
- El repositorio declara `inference: false`: no se garantiza que el checkpoint funcione en runtimes estándar sin soporte del formato TFQ.
- El campo de parámetros de los safetensors publicados (1.927.460.352) no coincide con los 26,4B del modelo base; conviene verificar el inventario de shards antes de desplegar.
- No hay información sobre sesgos, idiomas soportados ni composición del dataset de entrenamiento del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de veracidad.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- La longitud de contexto no está documentada en esta ficha; verificar en la model card del upstream antes de diseñar aplicaciones con contexto largo.
- El rendimiento en producción depende de que el runtime soporte TFP6 con int8 nativo y la flag A8_Hadamard; sin ello, la ventaja de memoria desaparece.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Ultra-4.50bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw
- Variante Micro 2.00 bpw: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Micro-2.00bpw
- Variante Compact 2.50 bpw: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Compact-2.50bpw
- Variante Balanced 3.00 bpw: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Balanced-3.00bpw
- Variante Pro 4.00 bpw: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Pro-4.00bpw
