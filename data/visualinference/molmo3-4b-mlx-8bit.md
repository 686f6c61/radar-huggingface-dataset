# VisualInference/Molmo3-4B-MLX-8bit

## Resumen

Molmo3-4B-MLX-8bit es una compilacion cuantizada a 8 bits del modelo vision-lenguaje Molmo3-4B de Ai2 (Allen Institute for AI), empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo original combina un decoder Qwen3-4B-Instruct-2507 con un codificador visual SigLIP 2 so400m, ambos bajo licencia Apache 2.0, y esta especializado en comprension espacial y 3D: apuntado (pointing), mascaras de segmentacion, profundidad y cajas 3D, ademas de las tareas habituales de image-text-to-text.

Esta build concreta, publicada por el usuario VisualInference, reduce el checkpoint original de 18,2 GiB (fp32) a 5,6 GiB de pesos, lo que permite ejecutar el modelo en Macs con 8 GB de memoria unificada (16 GB recomendados para mayor comodidad). Las capas lineales del decoder y la cabeza de salida se cuantizan a 8 bits con tamano de grupo 64, mientras que el embedding de tokens, el codificador de imagen, el conector y las cabezas de pointing y segmentacion permanecen en bf16.

La relevancia de esta ficha radica en que permite desplegar un VLM con capacidades de grounding espacial en hardware de consumo Apple, algo poco habitual en modelos de esta categoria. El soporte de Molmo3 llego a mlx-vlm en la version 0.8.3 (diciembre de 2026), lo que hace que esta build sea una de las primeras opciones practicas para inference local de Molmo3 en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: decoder Qwen3-4B-Instruct-2507 + codificador SigLIP 2 so400m |
| Parametros totales | 4.876.182.016 (~4,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en capas lineales del decoder y cabeza de salida (group size 64); embedding, encoder, conector y cabezas de grounding en bf16 |
| Idiomas soportados | en (ingles; el smoke test muestra capacidad multilingue emergente, pero el modelo declara solo ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5,6 GiB; ~9,81 bits por peso en promedio |

## Arquitectura y entrenamiento

Molmo3-4B es un modelo multimodal que acopla un transformer decoder Qwen3-4B-Instruct-2507 con un codificador visual SigLIP 2 so400m. Sobre esa base, Ai2 anade cabezas especializadas para tareas espaciales: pointing (coordenadas de puntos sobre objetos), segmentacion (mascaras en formato COCO RLE), profundidad, normales y cajas 3D. El modelo original se distribuye como checkpoint fp32 de 18,2 GiB y esta pensado para investigacion y uso educativo segun las Responsible Use Guidelines de Ai2.

Esta build MLX no reentrena el modelo: es una conversion y cuantizacion del checkpoint original. La cuantizacion a 8 bits se aplica solo a las capas lineales del decoder y a la cabeza de salida, con group size 64; el resto de componentes (embedding de 0,7 GiB, encoder visual, conector y cabezas de grounding) se mantiene en bf16 por diseno del port de mlx-vlm. El autor no documenta el numero de tokens de entrenamiento ni la composicion del dataset, que corresponden al modelo base de Ai2 y no se detallan en la informacion disponible. Tampoco se especifica si hubo RLHF o DPO. El port de mlx-vlm no soporta chunked prefill, reutilizacion de prefix-cache, decodificacion especulativa ni cuantizacion de KV-cache para este modelo.

## Capacidades

- Generacion de texto y razonamiento multi-paso (el smoke test incluye un problema aritmetico resuelto correctamente).
- Generacion de codigo (el smoke test produce una funcion Python para fusionar intervalos solapados).
- Comprension de imagenes: descripcion de escenas, identificacion de formas, colores y texto en la imagen.
- Grounding espacial: pointing con coordenadas normalizadas y absolutas sobre objetos de la imagen.
- Segmentacion: devuelve mascaras en formato COCO RLE.
- Comprension 3D: profundidad, normales y cajas 3D (el autor indica que no se verificaron en esta build).
- Capacidad multilingue emergente (el smoke test genera frases en espanol y chino, aunque el modelo declara solo ingles).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Grounding visual en asistentes de accesibilidad: el modelo puede apuntar a objetos concretos de una imagen ("Point to the spoon") y devolver coordenadas, util para describir escenas a personas con discapacidad visual en dispositivos Apple.
- Segmentacion interactiva en herramientas de edicion: integrado en una app de retoque fotografico en macOS, el modelo genera mascaras COCO RLE para aislar objetos a partir de una instruccion en lenguaje natural.
- Analisis de documentos y capturas en local: al ejecutarse en un Mac con 8-16 GB, permite extraer y describir contenido de capturas o fotos sin enviar datos a la nube, relevante para entornos con requisitos de privacidad.
- Prototipado de pipelines multimodales en investigacion: investigadores pueden validar hipotesis sobre grounding y comprension espacial en hardware de consumo antes de escalar a GPUs, gracias a la licencia Apache 2.0 y al bajo coste de despliegue.
- Automatizacion de catalogacion de imagenes: en un flujo por lotes en un Mac mini, el modelo describe y localiza objetos en fotos de producto, generando metadatos estructurados con coordenadas.
- Educacion y demos de IA multimodal: al caber en 8 GB y decodificar a 38 tok/s en un M4 Pro, es viable para talleres y demos en vivo donde se muestre pointing y segmentacion en tiempo casi interactivo.
- Asistencia en robotica de bajo coste: las salidas de profundidad y cajas 3D (aunque no verificadas en esta build) permiten experimentar con percepcion espacial en prototipos que usen un Mac como estacion de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta comprobaciones cualitativas y de velocidad:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion | 38,0 tok/s (greedy, Mac mini M4 Pro, 48 GB, mlx-vlm 0.8.3) |
| Memoria pico (smoke test) | 7,1 GiB |
| Pesos | 5,6 GiB |
| Bits por peso (promedio) | 9,81 |
| Prueba aritmetica | 10/10 en 10 problemas cortos (igual que la version bf16 sin cuantizar) |
| Perdida held-out frente al original | pendiente ("coming") |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,1 GiB de pico en el smoke test; 8 GB de memoria unificada como minimo, 16 GB recomendados.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Medido en Mac mini M4 Pro con 48 GB.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada. No esta pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: mlx-vlm >= 0.8.3 (libreria `mlx`, comando `mlx_vlm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 38,0 tok/s en decodificacion greedy sobre M4 Pro. La build de 4 bits del mismo autor alcanza 55,2 tok/s con 5,2 GiB de pico.
- Limitaciones del runtime: sin chunked prefill, sin reutilizacion de prefix-cache, sin decodificacion especulativa y sin cuantizacion de KV-cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding espacial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B-MLX-8bit (esta build) | ~4,88 B | no disponible | Si (pointing, mascaras, 3D) | Apache 2.0 | Hugging Face, MLX |
| Molmo3-4B-MLX-4bit (mismo autor) | ~4,88 B | no disponible | Si | Apache 2.0 | Hugging Face, MLX; 3,7 GiB, 55,2 tok/s |
| Molmo3-4B original (Ai2) | ~4,88 B | no disponible | Si | Apache 2.0 | Hugging Face, fp32 18,2 GiB |
| Modelos VLM de ~4 B sin grounding espacial | ~4 B | variable | No | variable | variable |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. La diferencia principal frente a la build de 4 bits es el equilibrio entre calidad (8 bits preserva mejor la precision) y velocidad/memoria (la de 4 bits es ~45 % mas rapida y ocupa 2 GiB menos).

## Limitaciones y advertencias

- El modelo declara solo ingles; la capacidad multilingue observada en el smoke test es emergente y no garantizada.
- Riesgo de alucinacion inherente a los VLM: las descripciones de imagenes y las coordenadas de pointing pueden ser incorrectas, especialmente en escenas complejas o con objetos pequenos.
- Las salidas 3D (profundidad, normales, cajas 3D) no fueron verificadas por el autor en esta build.
- La cuantizacion a 8 bits puede degradar ligeramente la calidad frente al checkpoint original; la perdida held-out frente al original esta pendiente de publicacion.
- El modelo base se entreno con datasets de terceros, algunos solo para investigacion academica y no comercial; Ai2 lo destina a investigacion y uso educativo bajo sus Responsible Use Guidelines. Revisar la model card original antes de uso comercial.
- El port de mlx-vlm no soporta chunked prefill, prefix-cache, decodificacion especulativa ni cuantizacion de KV-cache, lo que limita el throughput en prompts largos.
- Requiere usar una cache nueva por cada prompt multimodal; reutilizarla puede producir resultados incorrectos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una build reciente y sin validacion comunitaria amplia.
- No hay datos publicados sobre sesgos especificos, latencia en prompts largos ni rendimiento en contextos multi-imagen.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/VisualInference/Molmo3-4B-MLX-8bit
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Build de 4 bits del mismo autor: https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
