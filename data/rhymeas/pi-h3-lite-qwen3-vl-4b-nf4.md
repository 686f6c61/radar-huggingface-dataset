# rhymeas/pi-H3-Lite-Qwen3-VL-4B-NF4

## Resumen
pi-H3 Lite (Qwen3-VL-4B NF4) es un componente de acondicionamiento textual publicado por el usuario rhymeas para el proyecto CreativeField, orientado a generación de texto a vídeo. No es un modelo generativo de vídeo por sí mismo: sustituye al codificador de texto grande (un Qwen3-VL-32B) por un estudiante cuantizado en 4 bits de Qwen3-VL-4B junto con un adaptador entrenado que predice los estados ocultos de 5120 dimensiones tras la capa 50 del codificador original.

El paquete ocupa 3,23 GB y se distribuye como safetensors con el estudiante en formato bitsandbytes NF4 y el adaptador en BF16 con estadísticas de normalización en FP32. Su relevancia es de eficiencia: permite ejecutar el acondicionamiento de prompts sin material de referencia dentro de ComfyUI con una huella de memoria muy inferior a la del codificador completo, aunque con resultados potencialmente distintos entre codificadores.

El modelo está pensado exclusivamente para el nodo CreativeFieldSlimH3Text de CreativeField y depende de bitsandbytes; no funciona como LoRA ni con el cargador CLIP estándar de ComfyUI. La licencia es mixta: Apache 2.0 para el componente Qwen y términos propios para el adaptador y el modelo MiniMax H3 asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-4B) cuantizado a NF4, con adaptador entrenado que predice estados ocultos |
| Parametros totales | No disponible (el modelo base tiene aproximadamente 4000 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 de bitsandbytes para el estudiante; BF16 para el adaptador; estadisticas de normalizacion en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | `qwen-apache-2.0-and-adapter-terms` (LICENSE Apache 2.0 para el estudiante Qwen; terminos propios del adaptador y de MiniMax H3) |
| Formato de pesos | safetensors (`pi_h3_lite_qwen3vl_4b_text_adapter_bf16.safetensors` y carpeta `qwen3vl_4b_nf4/`) |

## Arquitectura y entrenamiento
El componente combina dos piezas. Por un lado, un estudiante que es una conversión a NF4 mediante bitsandbytes de Qwen3-VL-4B-Instruct, el modelo multimodal de la familia Qwen3-VL que procesa texto e imágenes. Por otro, un adaptador de tamaño pequeño entrenado por CreativeField que predice los estados ocultos de 5120 dimensiones que produce la capa 50 de un codificador de texto Qwen3-VL-32B cuantizado, que es el que usa el sistema H3 cuando hay prompts sin medios de referencia.

El adaptador se almacena en BF16 con estadísticas de normalización en FP32. Este esquema de destilación de representaciones (del codificador grande al estudiante cuantizado más adaptador) es la innovación técnica principal: reduce el coste de memoria y cómputo del acondicionamiento textual a costa de aproximar las representaciones internas. No se dispone de datos sobre composición del dataset, número de tokens de entrenamiento ni fases de RLHF o DPO. Los pesos de vídeo de MiniMax y los archivos del modelo Lakonik pi-H3 no están incluidos en el repositorio.

## Capacidades
- Acondicionamiento textual para generación de texto a vídeo dentro del pipeline CreativeField con pi-H3 Lite.
- Extracción de representaciones textuales de alta dimensión (5120) a partir de prompts en lenguaje natural.
- Procesamiento de prompts sin medios de referencia (imagen o fotogramas de inicio y fin), para los que la documentación indica que debe usarse el codificador completo.
- Funciona como lector de texto (text reader) integrado en el nodo CreativeFieldSlimH3Text, no como modelo de chat independiente en el flujo previsto.
- Capacidades heredadas de Qwen3-VL-4B-Instruct (visión-lenguaje, generación de texto): no detalladas ni garantizadas en esta conversión cuantizada y en su uso como lector.

## Casos de uso
- Generación de texto a vídeo sin referencias visuales: en ComfyUI con CreativeField, el modelo alimenta al nodo CreativeFieldSlimH3Text con las representaciones del prompt, sustituyendo al codificador completo y reduciendo la memoria necesaria.
- Entornos con VRAM limitada: al usar un estudiante Qwen3-VL-4B en NF4 más un adaptador BF16, el requisito de memoria del acondicionamiento textual baja respecto al codificador de 32B, útil en equipos con GPU de consumo.
- Automatización de lotes de prompts en pipelines de vídeo: el lector procesa prompts de forma repetida dentro de CreativeField, donde la herramienta verifica y mapea cada archivo a las rutas esperadas.
- Prototipado de flujos creativos en ComfyUI: permite probar ideas de vídeo breve sin descargar el codificador completo, siempre que no se usen imágenes o fotogramas de referencia.
- Reproducción de entornos donde bitsandbytes y el nodo CreativeField ya están instalados: instalación directa mediante la opción Install del proyecto, con rutas definidas (`h3_reader/h3/adapter.safetensors` y carpeta `h3_reader/h3/student/`).
- Educación e investigación sobre destilación de representaciones: el par estudiante cuantizado + adaptador ejemplifica cómo aproximar los estados ocultos de un codificador grande de 5120 dimensiones en un modelo pequeño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamaño del repositorio: 3,23 GB (estudiante NF4 más adaptador BF16). La memoria en ejecución depende además de activaciones y del sistema de vídeo, no incluido.
- Compatible con GPU NVIDIA que soporten bitsandbytes NF4; no se detalla una lista concreta de modelos recomendados.
- Por el tamaño de los pesos, el componente cabe en tarjetas de consumo con memoria suficiente tras cargar CreativeField y los modelos de vídeo, que son la carga principal; no hay cifras oficiales por modelo de GPU.
- Despliegue previsto: ComfyUI con CreativeField y el nodo CreativeFieldSlimH3Text; requiere bitsandbytes. No está soportado su uso con el CLIP loader estándar ni como LoRA.
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi-H3 Lite Qwen3-VL-4B NF4 | ~4000 M (base) en NF4 + adaptador | No disponible | Lector de texto para H3 en CreativeField | Apache 2.0 + terminos del adaptador | Hugging Face (este repo) |
| Qwen/Qwen3-VL-4B-Instruct | ~4000 M (base) | No disponible | Modelo multimodal vision-lenguaje general | Apache 2.0 | Hugging Face |
| Qwen3-VL-32B (codificador completo) | 32000 M aprox. | No disponible | Codificador de texto de referencia para H3 | Terminos de Qwen | Referenciado en la model card |

No hay otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias
- El modelo es un componente específico: no es un modelo de texto a vídeo completo y requiere el nodo CreativeField y bitsandbytes; no funciona como LoRA ni con el cargador CLIP estándar.
- Para imágenes de referencia y fotogramas de inicio o fin debe usarse el codificador completo.
- Los resultados generados pueden diferir respecto a los del codificador completo, al aproximar estados ocultos con un estudiante cuantizado y un adaptador.
- Riesgo de deriva e imprecisión en las representaciones por cuantización NF4 y destilación; no hay evaluación publicada de fidelidad ni de calidad de vídeo.
- Licencia restrictiva del sistema H3: los terminos de MiniMax H3 incluyen restricciones territoriales y sobre derivados; revisarlos antes de usar o redistribuir.
- El adaptador tiene terminos propios; no se conceden derechos adicionales sobre los modelos upstream.
- No se declaran idiomas soportados ni longitud de contexto.
- No hay sesgos documentados, pero al heredar el comportamiento de Qwen3-VL-4B y de las representaciones del codificador de 32B son posibles sesgos léxicos y culturales no medidos.
- Repositorio recién creado (2027-01-01) con 0 descargas y 0 likes: sin evidencia comunitaria de funcionamiento estable.

## Enlaces
- Hugging Face: https://huggingface.co/rhymeas/pi-H3-Lite-Qwen3-VL-4B-NF4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Proyecto CreativeField: https://github.com/rhymeas/Creativefield
- Adaptador pi-H3 sampler: https://huggingface.co/Lakonik/pi-H3
- Terminos MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Provenance and terms: https://huggingface.co/rhymeas/pi-H3-Lite-Qwen3-VL-4B-NF4#provenance-and-terms
