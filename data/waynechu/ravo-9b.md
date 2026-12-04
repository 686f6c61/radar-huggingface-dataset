# waynechu/RAVO-9B

## Resumen

RAVO-9B es un checkpoint de inferencia derivado de Qwen3.5-9B mediante la tecnica RAVO (Reliability-Aware Visual On-Policy Distillation), un metodo de destilacion on-policy con conciencia de fiabilidad aplicado a modelos vision-lenguaje. Lo publica el autor waynechu (Weiye Zhu y colaboradores segun la citacion del paper) y esta pensado para mejorar la percepcion visual de detalle fino, especialmente en tareas que requieren razonar sobre regiones concretas de imagenes de alta resolucion.

El modelo parte de la arquitectura de Qwen3.5-9B (transformer multimodal con torre de vision) y anade un proceso de destilacion en el que un "profesor privilegiado" ve evidencia regional recortada mientras el "estudiante" solo ve la imagen completa. Una compuerta de fiabilidad decide que consultas admitir en la destilacion comparando las tasas de exito empiricas bajo entradas privilegiadas, completas y corruptas. El resultado es un modelo de 9.409.813.744 parametros (unos 9,41 mil millones) con licencia Apache 2.0.

Es relevante porque aborda un problema clasico de los VLM: la perdida de senal en tareas de percepcion de alta resolucion (V*, HR-Bench, ZoomBench) sin necesidad de reentrenar la torre de vision desde cero. El checkpoint se entreno durante una epoca sobre aproximadamente 6.200 muestras Vision-OPD y se evalua con el checkpoint del paso final de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (sujeta tambien a la licencia de Qwen3.5-9B) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,8 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

RAVO-9B hereda la arquitectura de Qwen3.5-9B: un transformer multimodal que procesa imagen y texto conjuntamente y genera respuestas en formato conversacional. Sobre esa base, el entrenamiento aplica destilacion on-policy con tres mecanismos descritos en la model card. Primero, una verificacion independiente de respuestas compara las salidas bajo tres condiciones visuales (entrada privilegiada con evidencia regional, imagen completa y entrada corrupta), usando el mismo snapshot de parametros del estudiante en los tres rollouts. Segundo, un refuerzo del profesor privilegiado utiliza recompensas verificadas para mejorar el uso de la evidencia regional, y una compuerta de fiabilidad compara las tres tasas de exito empiricas para seleccionar que consultas pasan a destilacion. Tercero, una ponderacion adaptativa de la supervision escala la destilacion admitida segun el exito del profesor positivo y el RLVR del estudiante segun la variacion de su recompensa; el RLVR del estudiante aporta feedback de tarea independientemente de la compuerta.

El entrenamiento se realizo durante una epoca sobre aproximadamente 6.200 muestras Vision-OPD, y la evaluacion emplea el checkpoint guardado en el paso final. La evaluacion usa entrada de imagen completa para el estudiante, emparejamiento determinista de respuestas y un juez fijo Qwen3.8-27B para las respuestas no resueltas por emparejamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla del volumen de muestras.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre pares imagen-texto (pipeline image-text-to-text).
- Percepcion visual de detalle fino y razonamiento sobre regiones concretas de imagenes de alta resolucion (entrenado especificamente para V*, ZoomBench, HR-Bench 4K y 8K).
- Respuestas conversacionales multi-turno (tag "conversational").
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Integracion con transformers y endpoints compatibles (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, agentes, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Analisis de imagenes de alta resolucion: el modelo esta optimizado para razonar sobre regiones concretas de imagenes 4K y 8K (HR-Bench), lo que lo hace adecuado para inspeccion de documentos escaneados, planos o capturas de pantalla densas.
- Inspeccion visual de detalle fino: tareas como ZoomBench (identificar objetos o texto en recortes ampliados) se benefician del entrenamiento con evidencia regional privilegiada.
- Asistencia en lectura de graficos y tablas: la combinacion de razonamiento visual y generacion de texto permite extraer y explicar datos de figuras complejas.
- Moderacion o verificacion de contenido visual: el modelo puede describir y razonar sobre imagenes completas en ingles o chino, util para pipelines de revision automatizada.
- Soporte a usuarios en ingles y chino: conversaciones multi-turno con contexto visual, por ejemplo para asistencia tecnica guiada por capturas de pantalla.
- Investigacion en destilacion multimodal: el checkpoint sirve como referencia reproducible del metodo RAVO para experimentos de on-policy distillation y evaluacion de fiabilidad.
- Prototipado de aplicaciones vision-lenguaje: al estar en safetensors y transformers, se integra rapidamente en pipelines de investigacion y demos.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion con entrada de imagen completa, emparejamiento determinista y juez Qwen3.8-27B para respuestas no resueltas):

| Benchmark | Precision |
|---|---|
| V* Bench | 91,62 |
| ZoomBench | 63,43 |
| HR-Bench 4K | 86,38 |
| HR-Bench 8K | 84,62 |
| MME-RealWorld EN | 73,16 |
| MME-RealWorld CN | 70,05 |
| Media no ponderada | 78,21 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con margen ajustado.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB seria necesario cuantizar, pero no se publican pesos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se documenta soporte verificado de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RAVO-9B | 9,41 mil millones | no disponible | apache-2.0 | Destilacion visual on-policy sobre Qwen3.5-9B; media 78,21 en benchmarks propios |
| Qwen3.5-9B (base) | no disponible en la informacion | no disponible | apache-2.0 | Modelo base; sin resultados comparativos publicados en esta ficha |
| Alternativas VLM de ~9B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks de modelos alternativos en la misma informacion, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado ni garantizado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripciones de imagenes ambiguas o de baja calidad.
- La evaluacion usa un juez fijo (Qwen3.8-27B) para respuestas no resueltas, lo que introduce dependencia del criterio de ese juez.
- El entrenamiento se limita a aproximadamente 6.200 muestras y una epoca; el ajuste fino es acotado y puede no generalizar a dominios visuales muy distintos.
- No se publican cuantizaciones oficiales ni datos de contexto maximo, lo que complica el despliegue en hardware limitado.
- Licencia Apache 2.0, pero sujeta tambien a la licencia del modelo base Qwen3.5-9B; revisar ambas antes de uso comercial.
- El repositorio tiene muy pocas descargas (13) y ningun like, por lo que la validacion comunitaria es practicamente inexistente.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/waynechu/RAVO-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio GitHub: https://github.com/waynechu1021/RAVO
- Paper arXiv: https://arxiv.org/abs/2612.00724
