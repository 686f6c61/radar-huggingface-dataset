# OwaizShaikh/Qwen2.5-VL-3B-UI-Grounding-SFT

## Resumen

Qwen2.5-VL-3B-UI-Grounding-SFT es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo vision-lenguaje Qwen/Qwen2.5-VL-3B-Instruct, desarrollado por OwaizShaikh. Su proposito es convertir una imagen de interfaz de usuario y una etiqueta de destino en coordenadas de pixeles en formato JSON estricto (`{"bbox": [x1, y1, x2, y2], "label": "..."}`), es decir, resolver la tarea de *UI grounding* o localizacion de elementos de interfaz.

El adaptador es deliberadamente pequeno: solo 7.372.800 parametros entrenables (0,1960% del total del modelo base) y un repositorio de 0,1 GB, lo que refleja un ejercicio de validacion tecnica del pipeline de fine-tuning QLoRA y de la alineacion de esquema de salida mas que un modelo de produccion. Se entreno en 15 epocas sobre maquetas sinteticas de UI de 640x360 en una unica GPU Tesla T4 en aproximadamente 2 minutos y 11 segundos.

Su relevancia es doble: por un lado demuestra como un adaptador minimo puede imponer un contrato de salida estricto (JSON sin cercas Markdown) y mejorar la eficiencia de tokens y la estabilidad de latencia frente al modelo base; por otro, expone con claridad las limitaciones de entrenar solo con ejemplos positivos en dominios sinteticos de baja resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje Qwen2.5-VL (modelo base) |
| Parametros totales | No disponible (adaptador: 7.372.800 parametros entrenables, 0,1960% del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit NF4; el adaptador se publica en safetensors para cargar sobre el base |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje de la familia Qwen2.5-VL (referencia arXiv:2502.13923). El fine-tuning emplea QLoRA de 4 bits en formato NF4 con rango `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento se ejecuto durante 15 epocas con tamano de lote 1, acumulacion de gradiente 3 (45 pasos totales), tasa de aprendizaje `2e-4` y precision `fp16` sobre una unica NVIDIA Tesla T4, con una duracion de unos 2 minutos y 11 segundos y una perdida que descendio de 0,4384 a 0,0009.

Los datos de entrenamiento son maquetas sinteticas de interfaz de 640x360, disenadas para validar el pipeline completo de QLoRA y la alineacion del esquema de salida. La innovacion practica no reside en la arquitectura, sino en el contrato de salida: el adaptador produce JSON crudo con la clave `"bbox"` en lugar del `"bbox_2d"` envuelto en cercas Markdown que emite el modelo base, reduciendo la necesidad de post-procesado. La model card no detalla el volumen exacto del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Localizacion de elementos de interfaz: dado un screenshot y una etiqueta, devuelve un *bounding box* en pixeles con esquema JSON estricto.
- Salida estructurada determinista: JSON crudo con claves `"bbox"` y `"label"`, sin cercas Markdown, con 100% de coincidencia de esquema en las pruebas publicadas.
- Razonamiento semantico sobre etiquetas: resuelve parafrasis de intencion (por ejemplo, "permanently remove this item" hacia el boton "Delete") con IoU del 100% en el caso de prueba reportado.
- Comprension de imagenes de UI: botones, campos de entrada y acciones de modales en maquetas de baja resolucion.
- Eficiencia de tokens: 30,0 tokens de salida por consulta frente a 41,0 del base (−26,8%).
- Estabilidad de latencia: desviacion tipica de ±161,6 ms frente a ±919,6 ms del base (5,7 veces mas ajustada).
- No soporta de forma fiable la abstención ante elementos ausentes (limitacion documentada).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Automatizacion de pruebas de interfaz: el adaptador puede localizar botones y campos en capturas de pantalla para generar acciones de clic en frameworks de test end-to-end, aprovechando la salida JSON determinista que evita parsers fragiles.
- Agentes de navegacion web: integrado en un bucle de agente que recibe la captura del navegador y necesita coordenadas para interactuar, con la ventaja de una latencia mas estable (cola de 2.949,1 ms frente a 4.903,8 ms del base) que reduce timeouts en produccion.
- Asistencia a la accesibilidad: dado un screenshot, localizar controles etiquetados para generar mapas de interaccion o resaltados asistidos, siempre que se validen en el dominio objetivo.
- Extraccion de elementos en pipelines de documentacion: identificar posiciones de botones en mockups de baja resolucion (640x360) para anotacion automatica o comparacion de disenos.
- Prototipado rapido de RPA visual: sustituir selectores CSS/XPath por localizacion visual en aplicaciones heredadas donde el DOM no es accesible, usando la salida `bbox` como coordenada de clic.
- Investigacion sobre QLoRA y alineacion de esquemas: servir como referencia reproducible (entrenamiento en T4 de ~2 minutos) para estudiar como un adaptador minimo impone contratos de salida estrictos y mejora la eficiencia de tokens.
- Evaluacion comparativa de grounding: usado como linea base ligera para medir IoU y determinismo antes de escalar a datasets de mayor resolucion como ScreenSpot, Rico u OSWorld.

## Benchmarks y rendimiento

| Benchmark / split | Modelo | JSON valido | Esquema `"bbox"` | IoU medio |
|---|---|---|---|---|
| UI sintetica reservada (`eval_ds`) | Base Qwen2.5-VL-3B-Instruct | 100,0% | - | 0,0% |
| UI sintetica reservada (`eval_ds`) | SFT (este adaptador) | 100,0% | 100,0% | 95,11% |
| Fotogramas de video extraidos (480x270) | Base Qwen2.5-VL-3B-Instruct | 100,0% | 0,0% (`"bbox_2d"`) | 0,0% |
| Fotogramas de video extraidos (480x270) | SFT (este adaptador) | 100,0% | 100,0% | 20,27% |

| Metrica (n=10 ejecuciones, Tesla T4) | Base | SFT | Mejora |
|---|---|---|---|
| Tokens de salida por consulta | 41,0 ± 0,0 | 30,0 ± 0,0 | −26,8% |
| Latencia media (IC 95%) | 2.695,8 ms [2.125,8; 3.265,7] | 2.661,0 ms [2.560,9; 2.761,2] | SD 5,7 veces mas ajustada |
| Peor latencia | 4.903,8 ms | 2.949,1 ms | −39,9% en cola |
| Determinismo de salida | 100% (2/2 unicos en 10 ejecuciones) | 100% (2/2 unicos en 10 ejecuciones) | Determinista |
| Esquema de salida | `"bbox_2d"` con cercas Markdown | `"bbox"` JSON directo | 100% de coincidencia |

Prueba de estres y latencia (Tesla T4): OCR exacto ("Submit") 2.374,1 ms con acierto; parafrasis de intencion ("permanently remove this item") 2.875,6 ms con IoU del 100% sobre "Delete"; elemento ausente ("Download PDF Report") 2.566,6 ms con caja alucinada (limitacion conocida del SFT solo positivo). Latencia media de la suite de 3 consultas: 2.605,4 ms, un 14,1% mas rapida que la linea base (3.031,8 ms).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0,1 GB y se entreno en QLoRA 4-bit NF4 sobre una Tesla T4 (16 GB), por lo que la inferencia cuantizada en 4 bits deberia caber en GPUs de consumo con 8-16 GB, aunque no se publica una medicion directa.
- GPU recomendadas: Tesla T4 (validada en la model card); GPUs con al menos 16 GB para cargar el base en 4 bits con holgura. Para fp16 del base de 3B se recomienda 12-16 GB.
- GPU de consumo: previsiblemente viable en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 con cuantizacion, si bien no se aportan cifras medidas.
- Opciones de despliegue: PEFT sobre transformers (carga del adaptador sobre Qwen2.5-VL-3B-Instruct); vLLM, TGI, llama.cpp u Ollama no estan documentados para este adaptador.
- Latencia: ~2,6 s de media por consulta en Tesla T4 con la suite de 3 consultas; ~2,37-2,88 s por caso individual. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-3B-UI-Grounding-SFT (este) | Adaptador de 7,37 M sobre base 3B | No disponible | UI grounding con JSON estricto | Apache 2.0 | Hugging Face (101 descargas) |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Otros adaptadores de UI grounding de la comunidad | No disponible | No disponible | Grounding especializado | Variable | No disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables con metricas publicadas en la informacion proporcionada; la comparativa se limita al modelo base y a alternativas genericas.

## Limitaciones y advertencias

- Entrenado exclusivamente con maquetas sinteticas de 640x360: el rendimiento cae drasticamente en fotogramas de video de 480x270 (IoU 20,27% frente a 95,11% en el dominio sintetico), lo que evidencia un sobreajuste al dominio de entrenamiento.
- SFT solo con ejemplos positivos: ante elementos ausentes, el modelo alucina una caja en lugar de abstenerse (caso "Download PDF Report").
- No apto para UI de produccion de alta resolucion sin reentrenar con datasets multi-resolucion (ScreenSpot, Rico, OSWorld).
- Idioma limitado al ingles segun la model card.
- Riesgo de alucinacion de coordenadas fuera del dominio entrenado.
- Requiere cargar el modelo base completo ademas del adaptador; el repositorio de 0,1 GB no es autonomo.
- Licencia Apache 2.0 permite uso comercial, pero la idoneidad tecnica para produccion no esta validada.
- Sin senales de adopcion (0 likes, 101 descargas) ni mantenimiento posterior a la publicacion.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del benchmark sintetico.

## Enlaces

- Hugging Face: https://huggingface.co/OwaizShaikh/Qwen2.5-VL-3B-UI-Grounding-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Perfil del autor: https://huggingface.co/OwaizShaikh
