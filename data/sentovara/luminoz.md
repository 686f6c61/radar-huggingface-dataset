# Sentovara/LuminoZ

## Resumen

LuminoZ es un modelo de generacion de imagenes texto-a-imagen (text-to-image) creado por Sentovara mediante fusion de modelos sin entrenamiento (zero-training model merging). Combina las capas tempranas de Alpha-VLLM/Lumina-Image-2.0 con las capas tardias de Tongyi-MAI/Z-Image-Turbo, unidas por dos "juntas" (joints) calculadas de forma cerrada mediante regresion ridge least squares. El resultado es un hibrido de 7.650 millones de parametros que no ha recibido ningun paso de gradiente.

La relevancia de LuminoZ reside en su metodologia: demuestra que es posible trasplantar conocimiento entre dos modelos de difusion con arquitecturas y codificadores de texto distintos (Gemma 2 2B en Lumina frente a Qwen3 en Z-Image-Turbo) alineando sus espacios latentes mediante transformaciones lineales calculadas sobre 800 imagenes de validacion de COCO 2017. El modelo emplea unicamente el codificador de texto de Lumina y descarta el de Z-Image-Turbo, reduciendo el total a 7,65B parametros (4,95B en el transformer de imagen).

Se distribuye en formato safetensors bajo licencia mixta (Apache 2.0 y Gemma Terms of Use) y se carga mediante un unico archivo `hybrid.py` sobre la libreria diffusers. Genera imagenes de 1024 x 1024 en aproximadamente 9 pasos y unos 10 segundos por imagen en una NVIDIA A10G de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido de dos transformers de difusion (Lumina-Image 2.0 + Z-Image-Turbo) con juntas calculadas |
| Parametros totales | 7.650 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; depende del codificador de texto Gemma 2 2B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Ingles (solo probado con prompts en ingles) |
| Licencia | Mixta: Apache 2.0 (capas de imagen y VAE) + Gemma Terms of Use (codificador de texto) |
| Formato de pesos | safetensors (15,4 GB en el repositorio) |

Desglose de componentes:

| Parte | Origen | Parametros | Porcentaje |
|---|---|---|---|
| Codificador de texto | Lumina-Image 2.0 (Gemma 2 2B) | 2,61B | 34% |
| Capas tempranas de imagen (embedders, refiners, capas 0-6 de 26) | Lumina-Image 2.0 | 0,95B | 12% |
| Junta de imagen + junta de texto | Calculadas (ridge least squares) | 0,018B | 0,2% |
| Capas tardias de imagen (capas 8-29 de 30, capa final) | Z-Image-Turbo | 3,98B | 52% |
| VAE | Compartido por ambos donantes | 0,08B | 1% |

## Arquitectura y entrenamiento

LuminoZ no ha sido entrenado: es una fusion (merge) de dos modelos de difusion. Las capas tempranas provienen de Lumina-Image 2.0 y las tardias de Z-Image-Turbo. Como ambos donantes comparten el mismo formato de imagen (mismo VAE, parches 2 x 2), sus tokens de imagen se emparejan uno a uno, lo que permite construir dos juntas lineales calculadas en forma cerrada:

- **Junta de imagen**: mapea la senal de imagen de Lumina al 25% de profundidad sobre la senal de imagen de Z-Image-Turbo al 25% de profundidad.
- **Junta de texto**: mapea los tokens de caption de Lumina sobre los de Z-Image-Turbo, emparejados al final de cada palabra porque ambos modelos leen los prompts con modelos de lenguaje distintos. Las posiciones fijas de la plantilla de prompt de Z-Image-Turbo se rellenan con valores promedio almacenados.

Ambas juntas se calcularon con 800 imagenes y captions de validacion de COCO 2017 a cuatro niveles de ruido (100 imagenes adicionales para elegir la fuerza de la ridge, 100 reservadas para validacion). El ajuste en datos reservados reproduce el 95,7% de la senal objetivo en la junta de imagen (coseno 0,975) y el 57,6% en la junta de texto (coseno 0,710).

Se descartaron el codificador de texto Qwen3 de Z-Image-Turbo (4,02B), sus embedders, refiners y primeras 8 capas, asi como las ultimas 19 capas de Lumina. Solo un modelo lee el prompt (Gemma 2 2B de Lumina).

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024 en aproximadamente 9 pasos de muestreo.
- Interpretacion de prompts en ingles mediante el codificador Gemma 2 2B.
- Generacion reproducible con semilla fija (`seed` en la API de `Hybrid`).
- No dispone de tool calling, soporte de agentes, modo de razonamiento (thinking) ni capacidades de vision o audio: es un modelo puramente generativo de imagen.
- No se documenta soporte multilingue; solo se ha probado con prompts en ingles.
- Integracion via diffusers con un unico archivo `hybrid.py` que contiene el cargador y el sampler.

## Casos de uso

- **Generacion de ilustraciones para prototipado rapido**: con ~10 segundos por imagen en una A10G y 9 pasos de muestreo, es adecuado para iterar sobre conceptos visuales en diseno de producto o interfaces antes de pasar a produccion.
- **Creacion de material visual para documentacion tecnica**: el modelo responde bien a prompts descriptivos en ingles (puntuacion CLIP de 0,250, el 96% del mejor donante), por lo que sirve para generar diagramas conceptuales o portadas de articulos.
- **Investigacion en fusion de modelos**: LuminoZ es un caso de estudio reproducible de zero-training merging entre arquitecturas con codificadores de texto distintos; util para experimentar con juntas ridge least squares en modelos de difusion.
- **Generacion de datasets sinteticos de imagenes**: al ser reproducible con semilla y no requerir entrenamiento, permite generar lotes controlados de imagenes 1024 x 1024 para aumentar datasets de vision por computador.
- **Pruebas de concepto de pipelines text-to-image en diffusers**: el cargador `hybrid.py` y el `manifest.json` documentan el origen de cada componente, lo que facilita auditar la trazabilidad de pesos en entornos de investigacion.
- **Evaluacion comparativa de modelos hibridos**: sirve como referencia frente a sus donantes (Lumina-Image 2.0 y Z-Image-Turbo) en estudios de calidad percibida; en la prueba ciega de 50 prompts fue elegido como mejor imagen en 27 de 49 casos con ganador.

## Benchmarks y rendimiento

Evaluacion sobre 50 captions no vistas de COCO, midiendo similitud imagen-prompt con CLIP ViT-L/14 (coseno, mayor es mejor):

| Modelo | Puntuacion CLIP |
|---|---|
| Z-Image-Turbo, completo | 0,260 |
| Lumina-Image 2.0, completo | 0,259 |
| **LuminoZ** | **0,250** |
| LuminoZ sin informacion de la junta de texto (primeros 10 prompts) | 0,078 |
| LuminoZ sin informacion de la junta de imagen | No se forma imagen (precision one-pass 0,09 frente a 0,81) |

Prueba ciega con 50 prompts evaluados por un juez humano (Jonathan Harriss), con orden aleatorio de Lumina-Image 2.0, Z-Image-Turbo y LuminoZ:

| Elegido como mejor | Recuento |
|---|---|
| **LuminoZ** | **27** |
| Z-Image-Turbo | 21 |
| Lumina-Image 2.0 | 1 |
| No se distingue | 1 |

LuminoZ fue elegido en 27 de los 49 prompts con ganador (55%; la probabilidad de obtener 27 o mas por azar frente a 1 entre 3 es del 0,14%). Frente a Lumina-Image 2.0 gano 27 a 1; frente a Z-Image-Turbo quedo 27 a 21 (test de signos bilateral, p = 0,47).

## Requisitos de hardware

- **VRAM estimada**: aproximadamente 18 GB de memoria de GPU en inferencia (medido en NVIDIA A10G de 24 GB). El cargador `Hybrid.load` indica que necesita una GPU de 24 GB.
- **GPU recomendadas**: NVIDIA A10G (24 GB) verificada; por requisito de memoria, cualquier GPU con 24 GB o mas (RTX 3090, RTX 4090, A100, H100) deberia ser suficiente, aunque solo la A10G esta documentada.
- **Consumer GPU**: cabe en RTX 3090 y RTX 4090 (24 GB); no cabe en GPUs de 16 GB o menos sin cuantizacion, y no se documentan variantes cuantizadas.
- **Opciones de despliegue**: diffusers con el archivo `hybrid.py` incluido en el repositorio (cargador y sampler completos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- **Latencia y throughput**: aproximadamente 10 segundos por imagen de 1024 x 1024 en una A10G con 9 pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | CLIP (50 prompts COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **LuminoZ** | 7,65B (4,95B transformer de imagen) | 1024 x 1024, 9 pasos | 0,250 | Mixta Apache 2.0 + Gemma Terms | Hugging Face (Sentovara/LuminoZ) |
| Lumina-Image 2.0 | No disponible en la informacion | 1024 x 1024 | 0,259 | Apache 2.0 | Hugging Face (Alpha-VLLM/Lumina-Image-2.0) |
| Z-Image-Turbo | 6,15B en transformer de imagen (+ Qwen3 4,02B) | 1024 x 1024 | 0,260 | Apache 2.0 | Hugging Face (Tongyi-MAI/Z-Image-Turbo) |

LuminoZ alcanza el 96% de la puntuacion CLIP de sus donantes completos, pero en la prueba ciega humana supero a Lumina-Image 2.0 (27 a 1) y quedo a la par de Z-Image-Turbo (27 a 21, sin diferencia estadisticamente significativa). Su ventaja frente a Z-Image-Turbo es el menor tamano (7,65B totales frente a un donante con 6,15B solo en el transformer de imagen mas 4,02B de codificador Qwen3).

## Limitaciones y advertencias

- **Perdida de detalle fino en prompts**: la junta de texto es la mas debil de las dos (coseno 0,710 en datos reservados), por lo que a veces se pierden detalles finos del prompt.
- **Solo probado en 1024 x 1024 y en ingles**: no hay evidencia de comportamiento a otras resoluciones ni con prompts en otros idiomas.
- **Riesgo de alucinacion visual**: como todo modelo generativo de imagen, puede producir contenido incoherente con el prompt; la puntuacion CLIP de 0,250 es ligeramente inferior a la de los donantes completos.
- **Licencia mixta con restricciones**: el codificador de texto Gemma 2 2B esta sujeto a los Gemma Terms of Use de Google, que incluyen condiciones de uso; para uso comercial hay que revisar el archivo NOTICE del repositorio y los terminos de Gemma.
- **Dependencia de las juntas**: si se elimina la informacion de cualquiera de las dos juntas, el modelo deja de funcionar (sin la junta de imagen no se forma imagen; sin la de texto la puntuacion CLIP cae a 0,078). Cualquier modificacion de pesos debe preservar estas transformaciones.
- **Sin cuantizacion documentada**: requiere ~18 GB de VRAM; no hay variantes GGUF ni cuantizadas para GPUs de menor memoria.
- **Validacion humana limitada**: la prueba ciega la realizo un unico juez, por lo que complementa pero no sustituye a las metricas automaticas.
- **Modelo sin descargas ni likes**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Sentovara/LuminoZ
- Archivo NOTICE de licencias: https://huggingface.co/Sentovara/LuminoZ/blob/main/NOTICE
- Modelo donante Lumina-Image 2.0: https://huggingface.co/Alpha-VLLM/Lumina-Image-2.0
- Modelo donante Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Receta previa (modelos de lenguaje): https://huggingface.co/Sentovara/Frankenstein
- Receta previa (modelos de lenguaje): https://huggingface.co/Sentovara/OMQ-8.1B
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
