# Pixfanthav/Z-Image-Turbo-Kroma

## Resumen

Z-Image-Turbo-Kroma es una conversion del modelo de generacion de imagenes Z-Image-Turbo, desarrollado originalmente por Tongyi-MAI (Alibaba), realizada por el usuario Pixfanthav para la aplicacion Metheus (anteriormente Kroma). El objetivo no es publicar un modelo nuevo, sino adaptar los pesos a un formato propietario que el motor Metheus pueda cargar directamente en la NPU de telefonos con procesador Snapdragon. El repositorio incluye el transformer en fp16 y una variante cuantizada a 8 bits por bloques, el text encoder Qwen3-4B en 8 bits y el VAE.

El modelo base Z-Image-Turbo es un generador de imagenes de difusion (texto a imagen) con arquitectura transformer, disenado para inferencia rapida en pocos pasos. Esta ficha describe la conversion publicada en Hugging Face, que ocupa 23,3 GB y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque demuestra un flujo de despliegue de modelos generativos en hardware movil de consumo, aunque su uso esta restringido al ecosistema Metheus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (texto a imagen), segun modelo base Z-Image-Turbo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 y 8 bits por bloques (transformer_i8); text encoder Qwen3-4B en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario del motor Metheus, con pesos reordenados y en otro formato numerico |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el entrenamiento del modelo base. Se sabe que Z-Image-Turbo es un modelo de difusion texto a imagen desarrollado por Tongyi-MAI, y que la conversion incluye un text encoder basado en Qwen3-4B, un transformer de difusion y un VAE. Los pesos del transformer se ofrecen en fp16 y en una variante de 8 bits por bloques, mientras que el text encoder se distribuye en 8 bits.

La conversion realizada por Metheus modifica todos los archivos: los pesos se almacenan en otro formato numerico y se reorganizan segun el layout del motor. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (texto a imagen), heredada del modelo base Z-Image-Turbo.
- Codificacion de prompts mediante el text encoder Qwen3-4B incluido en el repositorio.
- Inferencia optimizada para NPU de Snapdragon mediante el motor Metheus (pocos pasos, segun el diseno de Z-Image-Turbo).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Generacion de imagenes en telefono movil: la aplicacion Metheus descarga los archivos y ejecuta el modelo en la NPU de un Snapdragon, permitiendo crear imagenes a partir de texto sin depender de la nube.
- Prototipado de aplicaciones moviles de IA generativa: desarrolladores que integren Metheus pueden usar este repositorio como ejemplo de empaquetado de un modelo de difusion para NPU.
- Investigacion sobre cuantizacion en dispositivos: la variante transformer_i8 permite estudiar el impacto de 8 bits por bloques frente a fp16 en calidad de imagen y consumo de memoria.
- Evaluacion de motores de inferencia alternativos: sirve como referencia de formato propietario frente a estandares abiertos como safetensors o GGUF.
- Demostraciones offline de texto a imagen: al ejecutarse localmente, es adecuado para escenarios sin conectividad o con requisitos de privacidad.
- Comparativas de rendimiento en hardware movil: util para medir latencia y calidad de Z-Image-Turbo en NPU frente a ejecuciones en GPU de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 23,3 GB; la variante fp16 del transformer requiere mas memoria que la variante i8, pero no se detallan cifras exactas.
- GPU recomendadas: no disponible; el destino principal es la NPU de telefonos Snapdragon.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente la aplicacion Metheus; la model card indica que los archivos no estan pensados para cargarse en otro software.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-Kroma | Difusion texto a imagen (conversion) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato Metheus |
| Tongyi-MAI/Z-Image-Turbo | Difusion texto a imagen (base) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-4B (text encoder incluido) | LLM | 4B | no disponible | no disponible | Incluido en este repo en 8 bits |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas.

## Limitaciones y advertencias

- Los archivos usan un formato propietario de Metheus y no pueden cargarse en vLLM, llama.cpp, Ollama, TGI ni otras herramientas estandar.
- El proyecto Metheus es independiente y no esta respaldado por los creadores de Z-Image-Turbo.
- Uso restringido en la practica al ecosistema Metheus y a hardware Snapdragon con NPU compatible.
- No se documentan sesgos, riesgos de alucinacion visual ni limitaciones de idioma del modelo base en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio por las modificaciones de Metheus.
- El modelo tiene muy poca traccion (92 descargas, 0 likes) y no hay evidencia publica de calidad o estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pixfanthav/Z-Image-Turbo-Kroma
- Proyecto Metheus: https://github.com/Pixfanthav/Metheus
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
