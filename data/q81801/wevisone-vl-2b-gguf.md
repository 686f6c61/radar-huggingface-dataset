# q81801/WeVisOne-VL-2B-GGUF

## Resumen

WeVisOne-VL-2B es un modelo de visión-lenguaje de 2.034.787.328 parámetros (aproximadamente 2B) desarrollado originalmente por Tencent y especializado en visual grounding, es decir, en localizar objetos en imágenes a partir de una descripción textual y devolver sus coordenadas como cajas delimitadoras. El repositorio que nos ocupa, publicado por el usuario q81801, es una cuantización GGUF del modelo base pensada para su ejecución local con llama.cpp y llama-server.

La relevancia de esta ficha radica en que permite desplegar un modelo de grounding visual en hardware modesto: el archivo principal IQ4_XS ocupa aproximadamente 1,27 GB y el proyector visual Q8_0 unos 442 MB, lo que lo hace viable en GPUs de consumo. La cuantización se ha realizado con imatrix calibrado sobre COCO val2017 y protege las capas de embedding y salida en q6_k.

El modelo trabaja únicamente en inglés, tiene licencia Apache 2.0 y está orientado a tareas de detección y localización, no a segmentación. Su formato GGUF y su integración con llama.cpp lo convierten en una opción práctica para pipelines de visión por computador que necesiten un componente de grounding ligero y ejecutable en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) con codificador visual y proyector; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 2.034.787.328 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ4_XS, UD-Q4_K_XL (modelo principal); Q8_0 (proyector visual mmproj) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base tencent/WeVisOne-VL-2B es un modelo de visión-lenguaje orientado a visual grounding. La información disponible no detalla la arquitectura interna (tipo de transformer, composición exacta del codificador visual o del proyector), ni los datos de entrenamiento, número de tokens o si se aplicaron técnicas de RLHF o DPO. Lo que sí se conoce es que el modelo original incorpora un decodificador de píxeles (mask_decoder) que permite segmentación, pero ese componente no está incluido en esta cuantización GGUF.

La innovación técnica destacable de este repositorio es el proceso de cuantización: se empleó imatrix con calibración sobre COCO val2017 para la ponderación por importancia, se protegieron las capas de token embedding y output en q6_k (el modelo original no tiene embeddings atados, por lo que ambas capas requieren protección), y el proyector visual se cuantizó por separado en Q8_0. La receta UD-Q4_K_XL alinea su configuración por tensor con la variante XL oficial de Unsloth para la misma arquitectura.

## Capacidades

- Visual grounding: localiza instancias en una imagen según una descripción textual y devuelve cajas delimitadoras con el formato de etiquetas box.
- Detección de objetos guiada por lenguaje natural mediante el prompt `Locate all the instances that match the following description: <clase>.`
- Capacidad de rechazo: cuando el objeto descrito no existe en la imagen, el modelo debe responder con la etiqueta box con el valor none.
- Generación de texto conversacional en inglés como parte del pipeline image-text-to-text.
- No soporta segmentación ni generación de máscaras de píxeles en esta versión GGUF, al no incluirse el mask_decoder.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión adicional, audio: no disponible.

## Casos de uso

- Anotación automática de datasets de detección: el modelo puede generar cajas delimitadoras preliminares sobre imágenes etiquetadas con descripciones textuales, acelerando la creación de datasets de object detection antes de la revisión humana.
- Búsqueda visual por descripción: integrar el modelo en un sistema que reciba una consulta en lenguaje natural y devuelva las regiones de la imagen que coinciden, útil en catálogos de producto o archivos fotográficos.
- Verificación de inventario en imágenes: dado un listado de clases esperadas, el modelo comprueba la presencia y localización de cada objeto en una fotografía, adecuado para control de stock o auditoría visual.
- Moderación y filtrado de contenido visual: localizar elementos concretos (por ejemplo, determinadas categorías de objetos) en imágenes subidas por usuarios antes de su publicación.
- Robótica y percepción asistida: como componente de grounding ligero que, ejecutándose en local con llama.cpp, identifica la posición de objetos referidos por instrucciones textuales en el flujo de un agente físico.
- Prototipado rápido en hardware de consumo: gracias a su tamaño reducido (1,27 GB en IQ4_XS más 442 MB de proyector), permite validar pipelines de grounding en una GPU de gama media sin infraestructura en la nube.
- Preprocesado en pipelines de visión documental: localizar regiones de interés (sellos, firmas, tablas) descritas textualmente en documentos escaneados antes de pasarlos a un OCR o a un modelo de comprensión.

## Benchmarks y rendimiento

Los datos disponibles corresponden a una evaluación propia del autor sobre 50 imágenes de COCO más 10 imágenes de rechazo, comparando con el modelo original en F16 bajo el mismo protocolo:

| Variante | IoU emparejado | Rechazo correcto | Tamaño relativo |
|---|---|---|---|
| UD-IQ4_XS | 0,872 | 10/10 | referencia |
| UD-Q4_K_XL | 0,929 | 10/10 | +9,4 % respecto a IQ4_XS |
| Original F16 | referencia de comparación (valor no disponible) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1,7-2 GB para la variante UD-IQ4_XS (1,27 GB de modelo más 442 MB de proyector) y aproximadamente 1,9-2,2 GB para UD-Q4_K_XL, sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las variantes cuantizadas; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para el modelo original en F16 se requiere más memoria, no cuantificada en la información disponible.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp y llama-server (soporte nativo del formato GGUF); también puede usarse con frontends compatibles con llama.cpp como Ollama, aunque no se confirma en la información disponible.
- Parámetros de inferencia recomendados: decodificación greedy con repeat penalty 1.05; para UD-IQ4_XS limitar los tokens visuales a unos 1400 (redimensionar a 1440×810 o usar `--image-max-tokens 1024`).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| WeVisOne-VL-2B (esta cuantización) | 2,03B | no disponible | Visual grounding | Apache 2.0 | GGUF |
| tencent/WeVisOne-VL-2B (original) | 2,03B | no disponible | Visual grounding + segmentación | Apache 2.0 | Safetensors |
| Alternativas de grounding de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría y tamaño en la documentación proporcionada.

## Limitaciones y advertencias

- No realiza segmentación ni generación de máscaras: el decodificador de píxeles del modelo original no está incluido en el GGUF; solo produce cajas delimitadoras.
- Límite de tokens visuales en UD-IQ4_XS: con imágenes de alta resolución (más de aproximadamente 1400 tokens visuales) la generación greedy puede degradarse; se observó funcionamiento correcto con 1479 tokens y fallo con 1914. UD-Q4_K_XL no presenta esta limitación.
- Menor consistencia en el número de cajas: UD-Q4_K_XL tiene mayor precisión de caja (IoU 0,929) pero una consistencia ligeramente inferior en el recuento de cajas respecto a IQ4_XS.
- Idioma: solo inglés; las descripciones en otros idiomas pueden degradar el rendimiento.
- Riesgo de alucinación: aunque el modelo está entrenado para responder none cuando el objeto no existe, no se garantiza en todos los casos; conviene validar las salidas en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al estar calibrado sobre COCO puede heredar los sesgos de ese dataset.
- Caveat de producción: la cuantización introduce pérdida de precisión respecto al original F16; para tareas de alta exigencia conviene evaluar la variante Q4_K_XL o el modelo base sin cuantizar.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/q81801/WeVisOne-VL-2B-GGUF
- Modelo base original: https://huggingface.co/tencent/WeVisOne-VL-2B
- llama.cpp (runtime recomendado): no incluido en la información proporcionada
- Paper, blog o demo del modelo original: no disponible en la información proporcionada
