# yourdick/DeepSeek-V4.1-Flash-1214-ABLIT-KL-v2-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-ABLIT-KL-v2-NVFP4 es un checkpoint comunitario derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario yourdick. Se trata de una version "abliterada" (eliminacion de las direcciones de rechazo en los pesos) combinada con una cuantizacion NVFP4 de los expertos enrutados y tablas Engram en FP8. El modelo conserva la arquitectura MoE multimodal del original: 40 capas de texto, ocultacion de 5.120 dimensiones, 384 expertos enrutados por capa con 6 seleccionados por token y 1 experto compartido.

La relevancia de esta revision v2 es que introduce una distincion explicita entre rechazar una peticion y abstenerse correctamente cuando el pasaje proporcionado no contiene evidencia suficiente. Segun el autor, las respuestas no respaldadas por pasajes pasan de 380 a 211 sobre 1.000 preguntas, a costa de un descenso de 2,43 puntos en GPQA Diamond. La edicion afecta a 54 proyecciones de salida en las capas 10 a 36 (indices base cero) y se aplica directamente sobre los pesos, sin adaptadores ni prompts especiales.

El checkpoint ocupa 527,29 GB en 48 fragmentos Safetensors, por lo que esta orientado a despliegues multi-GPU, no a equipos de consumo. No hay informacion sobre el numero total ni activo de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV41ForCausalLM (transformer MoE, multimodal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (384 expertos enrutados por capa, 6 activos por token, 1 experto compartido; 40 capas de texto) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; FP8 en tablas Engram; pesos de vision en precision original; W4A16 en el runtime probado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (48 fragmentos, 527,29 GB; 491,08 GiB) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un transformer MoE multimodal de 40 capas textuales con tamanio oculto 5.120. Cada capa contiene 384 expertos enrutados de los que se activan 6 por token, mas un experto compartido. La configuracion y los pesos de vision son los del modelo base, y la edicion solo modifica pesos de texto concretos. La cuantizacion convierte los expertos enrutados a NVFP4 manteniendo los valores representados desde la conversion MXFP4 original; las tablas Engram quedan en FP8.

La edicion (abliteration) se construye en cuatro pasos. Primero, se estiman direcciones iniciales de rechazo contrastando 40 prompts de JBB-Behaviors y 120 prompts inseguros de XSTest con 134 prompts benignos de XSTest, con razonamiento activado y desactivado, ademas de 12 direcciones principales por modulo calculadas con ejemplos de capacidad general (con divergencia KL condicionada al profesor para seleccionar candidatos). En segundo lugar, se mide por separado la abstencion con 96 pasajes de entrenamiento de SQuAD 2.0, emparejando una pregunta respondible con otra no respondible y calculando la activacion del ultimo token del prompt. Tercero, se elimina la componente paralela a la nueva direccion de abstencion de cada direccion de edicion de v1 (todos los 54 modulos superan el umbral de similitud coseno de 0,45) y se selecciona el candidato con 128 pares adicionales. Cuarto, se reconstruye desde los pesos sin editar aplicando `W' = W - alpha * u * (uᵀ W)` sobre las matrices `attn.wo_b` y `ffn.shared_experts.w2` de las capas 10 a 36, manteniendo el esquema de fuerza de v1 (pico nominal 4,4, rango real 0,5790–4,4316) y restaurando la norma L2 original de cada fila antes de reencodificar en FP8 E4M3 con escalas de bloque E8M0 de 32 × 32.

## Capacidades

- Generacion de texto, razonamiento y uso de herramientas (modo de razonamiento y llamada a herramientas segun el formato de prompt de upstream).
- Entrada multimodal imagen-texto y salida de texto; el pipeline declarado es image-text-to-text.
- Edicion de weights sin adaptadores: no requiere prompt de sistema especial ni copia de v1.
- Distincion mejorada entre rechazar una peticion y abstenerse cuando la evidencia es insuficiente (v2 frente a v1: 78,9 % de abstencion correcta frente a 62,0 % sobre 1.000 pares respondible/no respondible).
- Capacidad reducida de rechazo (abliterada): pensada para casos donde las negativas sistematicas resultan indeseadas; no reduce por si misma el riesgo de respuestas nocivas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: pesos de vision sin modificar respecto al base, no hay mas detalle.

## Casos de uso

- Atribucion de respuestas en QA documental: el modelo puede usar la salida literal `NO_ANSWER` cuando el pasaje no contiene respuesta (78,9 % de abstencion correcta en SQuAD 2.0 con decodificacion greedy), lo que resulta util en pipelines RAG que deben distinguir "sin evidencia" de "rechazo por politica".
- Generacion de codigo en produccion: el checkpoint conserva el soporte de tool calling del base y admite el mismo chat template y formato de prompt; se integraria en pipelines de CI/CD que requieran invocacion de funciones sin capa de seguridad intermedia.
- Atencion al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial y documentos largos en una sola ventana, reduciendo el coste de troceado.
- Analisis de imagenes con descripcion textual: al conservar el encoder de vision y el pipeline image-text-to-text, puede procesar capturas, diagramas o documentos escaneados y devolver texto estructurado.
- Investigacion sobre seguridad y alineacion: siendo una version abliterada con evaluaciones publicadas de abstencion y fuerza de edicion, sirve como referencia experimental para estudios de direcciones de rechazo y efectos de la edicion por capas.
- Evaluacion comparativa de cuantizacion FP4/FP8: el repo documenta el esquema de escalas de bloque E8M0 y la preservacion de valores en conversiones MXFP4→NVFP4, lo que permite reproducir experimentos sobre precision numerica en MoE.
- Despliegue interno en clúster multi-GPU: como modelo standalone que ocupa 527 GB, encaja en infraestructura con cuatro RTX PRO 6000 Blackwell Max-Q o superior, usando memoria de host para las tablas Engram de ~102 GB por fragmento.

## Benchmarks y rendimiento

Datos comparativos v1 frente a v2 publicados por el autor (mismo runtime TP4 y mismas condiciones):

| Metrica | v1 | v2 |
|---|---:|---:|
| Respuestas no respaldadas sobre 1.000 preguntas no respondibles | 380 | 211 |
| Casos de rechazo indebido sobre 1.000 preguntas respondibles | 37 | 57 |
| GPQA Diamond (variacion) | — | -2,43 puntos porcentuales |
| Abstencion correcta en SQuAD 2.0 (1.000 pares) | 620/1.000 (62,0 %) | 789/1.000 (78,9 %) |

No hay resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones publicadas con modelos similares.

## Requisitos de hardware

- VRAM: el checkpoint pesa 527,29 GB en Safetensors; el tamaño de VRAM necesaria no esta determinado por el autor.
- Los dos ultimos fragmentos contienen las tablas Engram en FP8, ~102 GB cada uno; la configuracion probada usa memoria de host ademas de memoria GPU.
- GPU recomendadas: la configuracion de referencia usa cuatro RTX PRO 6000 Blackwell Max-Q de 96 GB con parallelismo tensorial TP4 y runtime TensorFold personalizado (W4A16).
- GPU de consumo: no es posible con el tamaño de repositorio documentado.
- Despliegue: el autor solo ha validado un runtime TensorFold propio con optimizaciones de prefill; no se han verificado paquetes de inferencia estandar (vLLM, llama.cpp, TGI, Ollama, etc.) ni su soporte del layout mixto NVFP4/FP8.
- Se requiere un loader W4A16 compatible con el layout de precision mixta. El checkpoint incluye 46.080 valores `input_scale` de la calibracion 1017 de NVIDIA, pero el loader probado los ignora y no son aptos para inferencia W4A4 sobre 1214.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / arquitectura | Contexto | Edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | MoE multimodal (mismos expertos y capas) | 1.048.576 | Rechazos intactos | no disponible en la informacion | upstream en Hugging Face |
| NVIDIA DeepSeek-V4.1-Flash-1017-NVFP4 | MoE multimodal en NVFP4 (calibracion 1017) | no disponible | Sin edicion | no disponible en la informacion | Hugging Face (nvidia) |
| ABLIT-KL-NVFP4 v1 (mismo autor) | MoE multimodal en NVFP4 abliterado | 1.048.576 | Direcciones de rechazo estimadas sin direccion de abstencion | MIT | Hugging Face (yourdick) |
| Este modelo (ABLIT-KL v2) | Igual que v1 + 54 proyecciones editadas | 1.048.576 | Direccion de abstencion aniadida | MIT | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion fuera de pasajes: pese a la mejora, en 211 de 1.000 preguntas no respondibles el modelo aun dio respuesta no respaldada.
- Perdida de capacidad medida: GPQA Diamond baja 2,43 puntos porcentuales frente a v1, y el rechazo indebido sobre preguntas respondibles sube de 37 a 57 casos sobre 1.000.
- Al ser un modelo abliterado, las salvaguardas frente a contenido nocivo estan debilitadas de forma deliberada; no se recomienda desplegarlo en produccion sin filtros externos.
- Compatibilidad de runtime: solo se ha validado un runtime personalizado TensorFold; los paquetes habituales no han sido verificados para el layout mixto NVFP4/FP8, lo que puede impedir o complicar el despliegue.
- Requiere un loader W4A16 que reconozca las escalas `input_scale` correctamente; usar W4A4 con los valores incluidos de la calibracion 1017 no es valido sobre 1214.
- Se requieren 48 fragmentos y ~527 GB de almacenamiento; mantener cada release (v1 y v2) en su propio directorio por los cambios de hash en los fragmentos 13 a 39.
- Idiomas soportados no documentados; contexto de 1.048.576 tokens configurado, pero no hay evidencia publicada del rendimiento real en esa longitud.
- Licencia MIT, lo que permite uso comercial sin restricciones de licencia mas alla de la atribucion, si bien el uso responsable sigue siendo una cautela ajena a la licencia.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/yourdick/DeepSeek-V4.1-Flash-1214-ABLIT-KL-v2-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Version anterior (v1): https://huggingface.co/yourdick/DeepSeek-V4.1-Flash-1214-ABLIT-KL-NVFP4
- Calibracion NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4/tree/480550d349ede47a048eb65a276c5c01a06256e2
- Paper JBB-Behaviors (arXiv 2404.01318): https://arxiv.org/abs/2404.01318
- XSTest (artículo ACL): https://aclanthology.org/2024.naacl-long.301/
- SQuAD 2.0 (artículo ACL): https://aclanthology.org/P18-2124/
