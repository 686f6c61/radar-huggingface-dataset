# nong0521/wordbeasts-ai-runtime-models

## Resumen

WordBeasts AI Runtime Models no es un modelo único, sino un repositorio espejo que agrupa los ficheros de pesos que la aplicación WordBeasts/LITERA descarga en tiempo de ejecución. El autor (nong0521) redistribuye modelos de terceros y exportaciones propias bajo una única ubicación estable controlada por el proyecto, con el objetivo de simplificar la distribución y el versionado de los artefactos que consume la app. No se trata, por tanto, de un modelo entrenado por el autor, sino de una colección heterogénea de pesos con licencias de origen diversas.

El contenido abarca dos familias: modelos de lenguaje en formato GGUF (Qwen3 en variantes de 1.7B, 4B y 8B, cuantizados Q4_K_M) y modelos de difusión para generación de imágenes (DreamShaper XL Lightning, blue_pencil-XL v7.0.0, CyberRealistic Final, Segmind Vega, FLUX.1 schnell en Q4, FLUX.2 Klein 4B en Q4_K_M y Z-Image Turbo en Q4_K). El dato de parámetros totales reportado por la plataforma (83.819.683) corresponde a un único componente safetensors, no al conjunto del repositorio, que ocupa 57 GB.

La relevancia de este repositorio es operativa más que técnica: sirve como punto de descarga fiable para una aplicación de escritorio o local, y su interés para desarrolladores radica en ver qué combinación de modelos ligeros cuantizados se considera suficiente para un runtime local de texto e imagen. No hay model card técnica propia del autor, sino una tabla de atribución y notas de licencia por fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregado: transformers para LLM, difusión para imagen) |
| Parametros totales | 83.819.683 (dato de un safetensors concreto; no representa el conjunto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (LLM), Q4_K (difusión), Q8_0 (CLIP-L), F16 (VAE), safetensors completos y LoRA |
| Idiomas soportados | No disponible |
| Licencia | other (licencias de origen diversas: Apache-2.0, CreativeML Open RAIL++-M, términos de Civitai) |
| Formato de pesos | GGUF, safetensors, ONNX, diffusers |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia ni documenta un proceso de entrenamiento. Agrega artefactos de dos tipos. Por un lado, LLM de la familia Qwen3 (1.7B, 4B Instruct 2507 y 8B) en GGUF Q4_K_M, pensados para inferencia local con llama.cpp u Ollama. Por otro, checkpoints de difusión para SDXL y variantes (DreamShaper XL Lightning, blue_pencil-XL, CyberRealistic, Segmind Vega), junto con FLUX.1 schnell, FLUX.2 Klein 4B y Z-Image Turbo en GGUF Q4, más codificadores de texto (CLIP-L Q8_0, T5XXL Q4) y VAEs en F16.

Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) corresponden a cada modelo de origen y no se documentan en este espejo. La única información técnica relevante es la elección de cuantizaciones agresivas (Q4) y de LoRA de aceleración (SDXL-Lightning 8 step, Hyper-SD15 12 step CFG) orientadas a reducir requisitos de memoria y pasos de muestreo en hardware de consumo.

## Capacidades

- Generación de texto y razonamiento mediante los LLM Qwen3 incluidos (1.7B, 4B, 8B).
- Generación de código e instrucciones en las variantes Instruct (Qwen3-4B-Instruct-2507).
- Generación de imágenes con SDXL y variantes (DreamShaper XL Lightning, blue_pencil-XL, CyberRealistic, Segmind Vega).
- Generación de imágenes con FLUX.1 schnell, FLUX.2 Klein 4B y Z-Image Turbo en cuantización Q4.
- Aceleración de muestreo mediante LoRA (SDXL-Lightning, Hyper-SD).
- Soporte de tool calling y agentes: no disponible en la información proporcionada (depende de los modelos Qwen3 de origen, no documentado aquí).
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Runtime local de texto en aplicaciones de escritorio: la app WordBeasts/LITERA descarga Qwen3 1.7B/4B/8B en Q4_K_M para ofrecer generación de texto sin conexión, con un tamaño de descarga reducido.
- Generación de ilustraciones estilizadas: blue_pencil-XL v7.0.0 con la LoRA SDXL-Lightning 8 step permite producir imágenes en pocos pasos, adecuado para previsualizaciones rápidas.
- Retrato y fotorrealismo: CyberRealistic Final con Hyper-SD15 12 step CFG LoRA sirve para generar imágenes realistas con menos pasos de muestreo.
- Generación rápida de imágenes con FLUX.1 schnell Q4: pensado para iteraciones de baja latencia en hardware con VRAM limitada, usando los codificadores CLIP-L y T5XXL incluidos.
- Prototipado de pipelines de imagen con FLUX.2 Klein 4B o Z-Image Turbo en Q4: útiles para evaluar calidad frente a coste computacional antes de adoptar un modelo mayor.
- Distribución controlada de artefactos: el repositorio actúa como espejo estable para que la aplicación descargue todos los pesos desde una única ubicación, simplificando el versionado y la actualización.
- Evaluación comparativa de modelos ligeros: permite probar varias combinaciones de LLM e imagen cuantizados dentro del mismo entorno de runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para LLM: Qwen3 1.7B Q4_K_M en torno a 1-2 GB; Qwen3 4B Q4_K_M en torno a 2,5-3,5 GB; Qwen3 8B Q4_K_M en torno a 5-6 GB (estimaciones orientativas según cuantización, no confirmadas en la información).
- VRAM estimada para difusión: los checkpoints SDXL y FLUX en Q4 requieren típicamente entre 6 y 12 GB según resolución y backend; no confirmado para este repositorio.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable para los LLM Q4 y para difusión Q4 en tarjetas con VRAM suficiente, pero no verificado.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF; diffusers, ComfyUI o backends GGUF de difusión para los modelos de imagen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WordBeasts AI Runtime Models (agregado) | Variable (Qwen3 1.7B-8B + difusión) | No disponible | other (mixta) | Hugging Face, 29 descargas |
| Qwen/Qwen3-8B-GGUF (origen) | 8B | No disponible | Apache-2.0 | Hugging Face |
| segmind/Segmind-Vega (origen) | No disponible | No aplica | Apache-2.0 | Hugging Face |
| Green-Sky/flux.1-schnell-GGUF (origen) | No disponible | No aplica | Apache-2.0 | Hugging Face |

La comparativa directa no es significativa porque este repositorio agrega modelos de categorías distintas; los upstream citados son las referencias adecuadas para evaluar cada componente.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: la calidad y el comportamiento dependen íntegramente de los modelos de origen.
- Licencia "other" con términos mixtos: algunos ficheros son Apache-2.0, pero blue_pencil-XL y CyberRealistic usan CreativeML Open RAIL++-M con addendum de Civitai, con restricciones de uso que deben revisarse antes de un uso comercial.
- La model card advierte de que la variante Qwen3-4B-Instruct-2507 requiere verificar la tarjeta upstream antes de una publicación pública.
- Riesgo de alucinación: inherente a los LLM incluidos; no se documentan evaluaciones de fidelidad.
- Idiomas y contexto: no documentados en este espejo.
- Las cuantizaciones Q4 implican pérdida de calidad frente a los pesos originales en precisión completa.
- El repositorio ocupa 57 GB; la descarga completa puede ser costosa en almacenamiento y ancho de banda.
- Los ficheros rechazados o retirados se eliminan del espejo, por lo que las rutas pueden cambiar entre versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nong0521/wordbeasts-ai-runtime-models
- Qwen3-8B GGUF (upstream): https://huggingface.co/Qwen/Qwen3-8B-GGUF
- Qwen3-1.7B Q4_K_M GGUF (upstream citado): https://huggingface.co/enacimie/Qwen3-1.7B-Q4_K_M-GGUF
- Segmind Vega (upstream): https://huggingface.co/segmind/Segmind-Vega
- Segmind VegaRT LoRA (upstream): https://huggingface.co/segmind/Segmind-VegaRT
- FLUX.1 schnell GGUF (upstream): https://huggingface.co/Green-Sky/flux.1-schnell-GGUF
- DreamShaper XL (Civitai, versión 354657): no disponible como URL directa en la información
- blue_pencil-XL (Civitai, versión 592322): no disponible como URL directa en la información
