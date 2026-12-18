# Pixfanthav/MOSS-Image-Kroma

## Resumen

MOSS-Image-Kroma es una conversión del modelo de generación de imágenes OpenMOSS-Team/MOSS-Image-SFT, realizada por el usuario Pixfanthav para su uso exclusivo en Metheus (anteriormente Kroma), una aplicación que ejecuta modelos de imagen en la NPU de teléfonos con procesador Snapdragon. No se trata de un modelo nuevo entrenado desde cero, sino de un reempaquetado de los pesos del modelo base en el formato y la disposición de memoria que requiere el motor de inferencia de Metheus.

La relevancia de este repositorio es acotada: sirve como distribución de pesos optimizada para inferencia en dispositivo (on-device) en hardware móvil con NPU, ofreciendo variantes cuantizadas en 8 y 4 bits del transformer para reducir el consumo de memoria. El repositorio ocupa 32,4 GB e incluye el transformer en fp16, sus versiones cuantizadas, el text encoder (también en fp16 y q8), el VAE y archivos auxiliares.

La model card advierte explícitamente de que los archivos están reorganizados en el layout del motor Metheus y no están pensados para cargarse con otro software. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de imagenes, inferido del pipeline de text encoder + transformer + VAE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8 (8 bits), q4 (4 bits) para el transformer; fp16 y q8 para el text encoder |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | formato propietario del motor Metheus (no safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base OpenMOSS-Team/MOSS-Image-SFT en la documentación proporcionada. La estructura de carpetas del repositorio (transformer, text_encoder, vae, extra) es coherente con un pipeline de difusión latente texto-a-imagen: un codificador de texto que produce embeddings de condicionamiento, un transformer que actúa como denoising network y un VAE que decodifica el latente en imagen.

El proceso de conversión aplicado por Metheus consistió en cambiar el formato numérico de los pesos y reorganizarlos en el layout del motor. Las variantes q8 y q4 del transformer comparten el resto de componentes con la versión fp16. No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO) en la información disponible.

## Capacidades

- Generación de imágenes a partir de texto (inferido del pipeline text encoder + transformer + VAE).
- Ejecución en la NPU de teléfonos con Snapdragon mediante la aplicación Metheus.
- Selección de precisión en la descarga: fp16, q8 o q4 para el transformer, y fp16 o q8 para el text encoder.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Generación de imágenes en dispositivo móvil: la aplicación Metheus descarga los pesos y los ejecuta en la NPU del Snapdragon, permitiendo crear imágenes sin conexión a la nube y sin enviar prompts a servidores externos.
- Prototipado de aplicaciones de imagen on-device: desarrolladores que integren el motor Metheus pueden usar este repositorio como fuente de pesos cuantizados para probar el rendimiento en distintos dispositivos.
- Evaluación de cuantización en hardware móvil: las variantes q8 y q4 permiten comparar calidad de imagen frente a consumo de memoria y latencia en la NPU.
- Distribución de pesos para un motor específico: el repositorio actúa como espejo de descarga para la app, que gestiona automáticamente la selección de formato según la configuración del usuario.
- Investigación sobre inferencia de modelos de difusión en NPU: sirve como referencia de cómo se reorganizan pesos de un modelo de imagen para un acelerador móvil concreto.
- Uso educativo sobre formatos de pesos no estándar: ilustra la diferencia entre pesos estándar (safetensors) y layouts propietarios de motores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 32,4 GB, pero la app descarga solo el formato elegido. La variante fp16 del transformer requiere más memoria que q8 y q4; no se dispone de cifras exactas de consumo en inferencia.
- GPU/NPU recomendadas: NPU de procesadores Snapdragon (requisito explícito del motor Metheus).
- Compatibilidad con GPU de consumo: no disponible; el formato de pesos es específico de Metheus y no está pensado para cargarse en otras herramientas.
- Opciones de despliegue: exclusivamente la aplicación Metheus (https://github.com/Pixfanthav/Metheus). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pixfanthav/MOSS-Image-Kroma | no disponible | no disponible | Apache 2.0 | Hugging Face (formato Metheus) | Conversion para NPU Snapdragon |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no disponible | no disponible en la informacion | Hugging Face | Modelo base original |
| Otros modelos de imagen on-device | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos están en un formato propietario del motor Metheus y no pueden cargarse con software estándar (diffusers, ComfyUI, etc.).
- El repositorio es una conversión de terceros, no oficial: Metheus es un proyecto independiente no avalado por los creadores del modelo base.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de LICENSE y NOTICE incluidos en el repositorio.
- El tamaño del repositorio (32,4 GB) implica requisitos de almacenamiento considerables en el dispositivo.
- No hay información sobre calidad de imagen tras la cuantización q4/q8 ni sobre posibles degradaciones respecto al fp16.
- El pipeline no está declarado en Hugging Face ("no disponible"), lo que dificulta la integración automática con herramientas estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pixfanthav/MOSS-Image-Kroma
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Aplicación Metheus (Kroma): https://github.com/Pixfanthav/Metheus
