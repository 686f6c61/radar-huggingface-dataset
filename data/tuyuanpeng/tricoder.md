# Tuyuanpeng/TriCoder

## Resumen

TriCoder es un modelo de vision-lenguaje de 8.000 millones de parametros desarrollado por Yuanpeng Tu y colaboradores, disenado especificamente para generar codigo visual a partir de imagenes: modelado 3D en Blender, graficos 2D (SVG, paginas web, moleculas, graficos) y visualizacion cientifica en Python, R y LaTeX. Pertenece a la familia Qwen3-VL-8B y se inicializa desde el checkpoint SFT VinciCoder-8B-SFT de DocTron-Hub.

La propuesta diferencial del modelo es unificar tres dominios de codigo visual en un unico modelo de 8B, entrenado con una mezcla de SFT y GRPO multitarea. El paper asociado reporta los resultados como la media por item de dos semillas de RL, ambas en el paso 237 de GRPO, lo que refleja un enfasis en la reproducibilidad del entrenamiento por refuerzo.

Es relevante porque aborda el problema de "visual-to-code" de forma especializada y ligera: frente a modelos generalistas de mayor tamano, TriCoder apunta a un nicho tecnico concreto (codigo ejecutable para herramientas de diseno y ciencia) con una licencia permisiva Apache 2.0 y pesos en safetensors compatibles con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL-8B (transformer multimodal) |
| Parametros totales | 8B (segun denominacion del checkpoint base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia de referencia en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

TriCoder parte de la arquitectura Qwen3-VL-8B, un modelo multimodal de tipo vision-lenguaje que procesa imagenes y texto para producir texto, en este caso codigo. El checkpoint se inicializa desde VinciCoder-8B-SFT (DocTron-Hub), un modelo ya especializado en generacion de codigo visual, y se somete a un entrenamiento combinado de SFT y GRPO multitarea. El paper reporta dos semillas de RL independientes, ambas evaluadas en el paso 237 de GRPO: la semilla 1 reside en la raiz del repositorio y la semilla 2 en el subdirectorio `seed2/`. Los resultados publicados corresponden a la media por item de ambas semillas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de tecnicas como RLHF o DPO mas alla del GRPO mencionado. La evaluacion de referencia se realiza con decodificacion greedy en bf16, usando los constructores de prompt del repositorio de codigo para reproducir las cifras del paper.

## Capacidades

- Generacion de codigo Python para Blender (modelado 3D programatico).
- Generacion de codigo de graficos 2D: SVG, paginas web, moleculas y graficos.
- Generacion de codigo de visualizacion cientifica en Python, R y LaTeX.
- Comprension de imagenes como entrada (pipeline image-text-to-text) para traducir contenido visual a codigo.
- Conversacion multimodal (etiqueta conversational).
- Capacidad de razonamiento multitarea reforzada mediante GRPO.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de scripts de Blender a partir de una imagen o descripcion: el modelo produce codigo Python ejecutable para recrear escenas o modelos 3D, adecuado para pipelines de modelado procedural.
- Conversion de graficos a SVG: a partir de una imagen de un grafico o diagrama, TriCoder genera el codigo SVG correspondiente, util para herramientas de diseno y documentacion tecnica.
- Recreacion de paginas web a partir de capturas: el modelo traduce una captura de pantalla en codigo de pagina web, aplicable a prototipado rapido de interfaces.
- Generacion de figuras cientificas: produce codigo en Python, R o LaTeX para reproducir plots y visualizaciones a partir de una imagen de referencia, util en publicacion cientifica y docencia.
- Dibujo de moleculas: a partir de una imagen de estructura quimica, el modelo genera el codigo que la representa, relevante en quimica computacional y educacion.
- Automatizacion de documentacion tecnica: integrado en pipelines que convierten diagramas e imagenes de especificaciones en codigo reproducible, reduciendo el trabajo manual de transcripcion visual a codigo.
- Evaluacion reproducible de modelos visual-to-code: el repositorio de codigo incluye constructores de prompt y evaluacion para comparar variantes (por ejemplo, las dos semillas) en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras del paper se reproducen usando los constructores de prompt del repositorio `tricoder/eval` con decodificacion greedy en bf16, pero no incluye los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16-18 GB para un modelo de 8B con pesos en bf16, mas memoria adicional para el procesador de vision y el contexto.
- En cuantizacion de 8 bits: aproximadamente 8-10 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones generales para un modelo de 8B, no confirmadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para bf16 en una sola GPU.
- Compatibilidad con GPU de consumo: si, cabe en RTX 4090 en bf16; en GPUs de 12-16 GB seria necesario cuantizar, aunque no se documentan formatos de cuantizacion para este modelo.
- Opciones de despliegue: transformers (AutoModelForImageTextToText y AutoProcessor), con `device_map="auto"`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriCoder | 8B | no disponible | Codigo visual: Blender, 2D, plots cientificos | Apache 2.0 | Hugging Face (Tuyuanpeng/TriCoder) |
| VinciCoder-8B-SFT | 8B | no disponible | Codigo visual (modelo base) | no disponible | Hugging Face (DocTron-Hub) |
| Qwen3-VL-8B | 8B | no disponible | Vision-lenguaje generalista | no disponible | Familia Qwen3-VL |

La comparativa se limita a los modelos de la misma linea mencionados en la informacion; no se dispone de datos de rendimiento comparativo ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo especializado en codigo visual, su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: el codigo generado puede ser sintacticamente correcto pero no ejecutable o no corresponder a la imagen de entrada; se recomienda validacion automatica en produccion.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni los idiomas soportados; la model card esta en ingles y no especifica cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (VinciCoder-8B-SFT) y la familia Qwen3-VL tienen sus propias condiciones que conviene verificar antes de un despliegue comercial.
- Caveats para produccion: el repositorio pesa 35,1 GB e incluye dos semillas; hay que seleccionar explicitamente la semilla con `subfolder="seed2"` si se desea la segunda. No se documentan formatos cuantizados ni integraciones con servidores de inferencia de alto rendimiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Tuyuanpeng/TriCoder
- Repositorio de codigo, prompts y evaluacion: https://github.com/yuanpengtu/TriCoder
- Pagina del proyecto: https://yuanpengtu.github.io/tricoder/
- Modelo base: https://huggingface.co/DocTron-Hub/VinciCoder-8B-SFT
- Paper (referencia en la model card): TriCoder: One Visual Coder for 3D Modeling, 2D Graphics, and Scientific Plots (Tu, Wang, Sun, Chen, 2026)
