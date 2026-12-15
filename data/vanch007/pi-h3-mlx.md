# vanch007/pi-H3-MLX

## Resumen

pi-H3-MLX es una conversión a formato MLX de los pesos del modelo pi-H3, una variante de pocos pasos (few-step) del modelo generativo MiniMax H3, desarrollada por el usuario vanch007 para ejecutarse de forma nativa en Apple silicon. El modelo resuelve la generación conjunta de vídeo y audio sincronizado a partir de texto, de una imagen o de un primer y último fotograma, todo ello con un proceso de denoising de solo 4 pasos (o 2 pasos para borradores rápidos). La relevancia de esta ficha radica en que permite ejecutar un modelo de vídeo-audio de gran escala en hardware de consumo de Apple, algo que normalmente requiere GPUs de centro de datos.

Se trata de un modelo de difusión basado en transformer (arquitectura H3) con adaptadores de destilación DWD (Dual-Weighted Distillation, según la nomenclatura del repo) que reducen el número de pasos de inferencia. El repositorio ocupa 81,1 GB e incluye el transformer podado en bf16, el codificador de texto Qwen3-VL de 51 capas cuantizado a 8 bits, los VAE de vídeo y audio, y el tokenizer. La licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales que excluyen la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (H3) con adaptadores DWD de destilacion few-step; incluye codificador de texto Qwen3-VL de 51 capas y VAE de video y audio |
| Parametros totales | No disponible (el transformer podado en bf16 ocupa 39 GB; el codificador de texto Q8 ocupa 27 GB) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (transformer), 8-bit (codificador de texto Qwen3-VL) |
| Idiomas soportados | No disponibles |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (formato MLX), con tokenizer y processor incluidos |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MiniMax H3, un modelo de difusión para generación de vídeo con audio sincronizado. La conversión pi-H3 aplica adaptadores de destilación DWD (4-step y 2-step) sobre un transformer H3 podado, lo que permite reducir el proceso de denoising a 4 pasos para la salida final o a 2 pasos para borradores rápidos. El pipeline incluye un codificador de texto Qwen3-VL de 51 capas (cuantizado a 8 bits), un VAE de vídeo del que solo se usa el encoder para keyframes, y un VAE de audio de 0,6 GB.

En cuanto al entrenamiento, la información disponible indica que pi-H3 es un fine-tune de MiniMax H3 desarrollado por Hansheng Chen et al. (Lakonik/pi-H3), pero no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la fusión de adaptadores DWD en el transformer para habilitar la generación en pocos pasos, junto con el uso de un kernel Metal de atención dispersa (Sol sparse-attention) que alcanza entre un 17 % y un 24 % de bloques exactos durante la inferencia en Apple silicon.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen (image-to-video).
- Generación de vídeo a partir de primer y último fotograma (first+last-frame-to-video).
- Generación de audio sincronizado con el vídeo (text-to-audio-video e image-to-audio-video).
- Modo de pocos pasos: 4 pasos para salida final (recomendado con personas) y 2 pasos para borradores rápidos y escenas sin humanos.
- Ejecución nativa en Apple silicon mediante MLX.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Generación de clips de vídeo con audio para redes sociales: el modelo produce vídeos de 5 segundos a 512×896 con sonido sincronizado en 4 pasos, adecuado para prototipado rápido de contenido audiovisual en un Mac con 96 GB o más de memoria unificada.
- Animación de imágenes fijas: a partir de una imagen (image-to-video) se puede animar un fotograma con movimiento y audio, útil para marketing y presentaciones.
- Interpolación de fotogramas clave: la capacidad first+last-frame-to-video permite generar transiciones entre dos imágenes, aplicable a storyboards y previsualización de animación.
- Borradores rápidos de escenas no humanas: con el modo de 2 pasos (aproximadamente 2 veces más rápido) se pueden generar borradores para iterar sobre ideas antes de la renderización final.
- Prototipado de vídeo en investigación: al ejecutarse en Apple silicon con MLX, permite experimentar con modelos de difusión de vídeo sin acceso a GPUs de centro de datos.
- Generación de audio-vídeo para doblaje o efectos: el audio sincronizado generado conjuntamente con el vídeo sirve para pruebas de concepto de contenido audiovisual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento proporcionada es que, en un M3 Max con GPU de 40 núcleos, un clip de 5 segundos a 512×896 con 4 pasos se denoisa en aproximadamente 5 minutos usando el kernel Metal de atención dispersa Sol (17–24 % de bloques exactos).

## Requisitos de hardware

- Memoria unificada: se requiere un Mac con Apple silicon y al menos 96 GB de memoria unificada; se recomiendan 128 GB.
- GPU: Apple silicon exclusivamente (M3 Max con GPU de 40 núcleos como referencia de rendimiento). No se especifican otros modelos de chip.
- No cabe en GPUs de consumo convencionales (NVIDIA/AMD) en el formato MLX; está diseñado para Apple silicon.
- Despliegue: mediante el repositorio de código https://github.com/vanch007/pi-H3-MLX, con scripts de generación (`scripts/generate.py`) y descarga de pesos con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 5 minutos por clip de 5 segundos a 512×896 con 4 pasos en M3 Max (40-core GPU); el modo de 2 pasos es aproximadamente 2 veces más rápido.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo base MiniMax H3 y el fine-tune Lakonik/pi-H3 son las referencias directas, pero no se ofrecen datos comparativos de parámetros, contexto, rendimiento ni licencia de alternativas.

## Limitaciones y advertencias

- Restricción territorial de licencia: la MiniMax H3 Community License Agreement excluye la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos; el uso en esos territorios no está cubierto por la concesión de licencia.
- Licencia "other" con política de uso aceptable (Exhibit A) y restricciones de uso de la Sección V que aplican a todo destinatario y usuario.
- Requisito de hardware muy elevado: mínimo 96 GB de memoria unificada en Apple silicon, lo que limita su uso a equipos de gama alta.
- El modo de 2 pasos no se recomienda para escenas con personas; la salida final debe usar 4 pasos.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El modelo es una conversión de pesos (model derivative) de MiniMax H3; el aviso NOTICE detalla las modificaciones realizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/pi-H3-MLX
- Código, instalación y uso: https://github.com/vanch007/pi-H3-MLX
- Modelo base pi-H3: https://huggingface.co/Lakonik/pi-H3
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
