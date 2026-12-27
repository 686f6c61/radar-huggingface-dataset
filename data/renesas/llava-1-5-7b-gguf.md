# Renesas/LLaVA-1.5-7B-GGUF

## Resumen

LLaVA-1.5-7B-GGUF es una cuantizacion en formato GGUF del modelo multimodal LLaVA-1.5-7B (base `llava-hf/llava-1.5-7b-hf`), publicada por Renesas para su uso con el runtime llama.cpp y su kit de herramientas NPX_Toolkit orientado a los SoC de la familia RZ/V2H. Con 6.738.939.904 parametros (aproximadamente 6.7 mil millones), es un modelo vision-language que acepta imagen y texto y devuelve texto, adecuado para tareas de descripcion de imagenes, respuesta a preguntas sobre imagenes y dialogos conversacionales con entrada visual.

La publicacion es relevante porque traslada un VLM de uso general a un formato de pesos cuantizado ejecutable en hardware embebido con aceleracion NPU, algo poco habitual en este rango de tamano. Se distribuye bajo licencia Llama 2 y con acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 22,0 GB y el pipeline declarado en el Hub es `image-text-to-text`.

No obstante, la informacion disponible sobre el modelo es escasa: no se detallan los niveles de cuantizacion incluidos, los idiomas soportados ni resultados de benchmarks en la ficha del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (LLaVA-1.5: codificador visual CLIP ViT-L/14-336 + LLM de 7B) |
| Parametros totales | 6.738.939.904 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | GGUF (repo de 22,0 GB) |

## Arquitectura y entrenamiento

El modelo base es LLaVA-1.5-7B, un VLM que combina un codificador visual (CLIP ViT-L/14 a 336 px) con un modelo de lenguaje de 7B y un proyector lineal que mapea los tokens visuales al espacio de embeddings del LLM. El pipeline `image-text-to-text` confirma el flujo de entrada imagen + texto y salida de texto. La cuantizacion a GGUF reduce el peso en memoria para permitir inferencia con llama.cpp y, segun las etiquetas del repositorio, con el NPX_Toolkit de Renesas sobre los SoC RZ/V2H.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO ni sobre innovaciones tecnicas adicionales. La cuantizacion GGUF se realizo a partir de `llava-hf/llava-1.5-7b-hf`, pero no se especifica la herramienta ni los metodos de cuantizacion empleados.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text).
- Descripcion de imagenes y respuesta a preguntas visuales (VQA).
- Dialogo conversacional multi-turno con contexto visual (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su exposicion mediante APIs compatibles con formatos estandar de inferencia.
- Soporte de ejecucion con llama.cpp y con el kit NPX_Toolkit de Renesas.
- No se documentan capacidades de tool calling, agentes, vision de video, audio ni modo de razonamiento explicito.

## Casos de uso

- Inspeccion visual en dispositivos embebidos: usar el modelo en un SoC RZ/V2H para describir o clasificar imagenes capturadas por camara en el propio dispositivo, aprovechando la ejecucion local con NPX_Toolkit sin depender de la nube.
- Asistencia a personas con discapacidad visual: el modelo genera descripciones en lenguaje natural de la escena capturada y puede mantener conversaciones de seguimiento sobre lo que aparece en la imagen.
- Control de calidad industrial: integrado en una linea de produccion, el VLM revisa imagenes de piezas y resume anomalias visibles, reduciendo la carga de revision manual.
- Extraccion de informacion de documentos escaneados: formular preguntas sobre recibos, etiquetas o formularios fotografiad os para obtener campos en texto.
- Prototipado rapido con llama.cpp: gracias al formato GGUF y la compatibilidad con endpoints, se puede desplegar una demo de chat visual en un portatil o estacion de trabajo sin infraestructura adicional.
- Analisis de imagenes en entornos con restricciones de conectividad: al tratarse de un modelo abierto ejecutable localmente, permite procesar imagenes sensibles sin enviarlas a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; en FP16 el modelo de 6.7B requeriria en torno a 13-14 GB, y las variantes GGUF cuantizadas permiten bajar sustancialmente ese requisito (los niveles concretos no se detallan en la ficha del Hub).
- GPU recomendadas: no se indica una lista oficial; para FP16 serian necesarias tarjetas con al menos 16 GB (RTX 4090, A100, H100); las cuantizaciones GGUF permiten tarjetas consumer de 8-12 GB.
- Hardware objetivo adicional: SoC RZ/V2H de Renesas con NPX_Toolkit (segun las etiquetas del repositorio).
- Opciones de despliegue: llama.cpp y NPX_Toolkit de Renesas; vLLM y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Renesas/LLaVA-1.5-7B-GGUF | 6.738.939.904 | no disponible | llama2 | Gated en Hugging Face | GGUF, orientado a llama.cpp y RZ/V2H |
| llava-hf/llava-1.5-7b-hf | 7B (aprox.) | no disponible | llama2 | Hugging Face | Modelo base del que deriva esta cuantizacion |
| Otros VLM de 7B (p. ej. InstructBLIP, Qwen-VL-7B) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y obliga a aceptar las condiciones de uso en Hugging Face antes de la descarga.
- Licencia Llama 2: impone restricciones de uso comercial (limites de usuarios mensuales y obligaciones de atribucion) que deben revisarse antes de integrar el modelo en produccion.
- Riesgo de alucinacion: como todo VLM, puede generar descripciones incorrectas o inventadas sobre el contenido de la imagen; conviene validar las salidas en aplicaciones criticas.
- Longitud de contexto no documentada: se desconoce la ventana real de tokens, lo que complica planificar el coste de prompts largos.
- Idiomas no especificados: no hay garantia documentada de buen rendimiento en castellano ni en otros idiomas distintos del ingles.
- Informacion tecnica incompleta: no se indican los niveles de cuantizacion, el hardware minimo ni metricas de calidad tras la cuantizacion; las perdidas de precision respecto al modelo base son desconocidas.
- Uso orientado a hardware especifico: parte de la documentacion apunta al NPX_Toolkit de Renesas, por lo que la portabilidad a otras plataformas no esta validada oficialmente.

## Enlaces

- Hugging Face: https://huggingface.co/Renesas/LLaVA-1.5-7B-GGUF
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
