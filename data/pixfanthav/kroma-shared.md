# Pixfanthav/Kroma-Shared

## Resumen

Kroma-Shared (publicado por Pixfanthav) es un repositorio de archivos convertidos para Metheus, una aplicacion que ejecuta modelos de imagen en la NPU de telefonos con procesador Snapdragon. No es un modelo de lenguaje ni un modelo original: contiene los pesos de un modelo de difusion de imagenes reorganizados y recuantizados en el formato propio del motor Metheus, junto con su codificador de texto, VAE, filtro de contenido, escalador y tokenizadores.

El repositorio incluye el transformador en fp16 tal como se distribuyo, ademas de variantes cuantizadas en 8 y 4 bits (transformer_q8 y transformer_q4) que comparten el resto de componentes con la version fp16. El autor indica explicitamente que los archivos no estan pensados para cargarse con otro software distinto de Metheus, que la aplicacion los descarga por si misma y que Metheus es un proyecto independiente no avalado por los creadores del modelo original.

Con 890.344.960 parametros declarados en los metadatos del Hub y un tamano de repositorio de 1,5 GB, el interes de este repositorio es de despliegue en dispositivo (inferencia de imagenes en NPU movil), no de investigacion sobre arquitecturas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de imagenes (transformador + VAE + codificador de texto), segun la estructura de carpetas descrita |
| Parametros totales | 890.344.960 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | fp16, 8 bits (q8) y 4 bits (q4) para el transformador |
| Idiomas soportados | no disponible; incluye traduccion de prompts con PLaMo 3 Translate 0.8B |
| Licencia | multiple (license: other); licencias por carpeta en licenses/ |
| Formato de pesos | ONNX y GGUF en el layout propietario del motor Metheus |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo de imagen ni su proceso de entrenamiento: no se indican datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste. Lo unico documentado es la organizacion del repositorio en carpetas: transformer (el modelo de imagen en fp16), transformer_q8 y transformer_q4 (bloques cuantizados a 8 y 4 bits, con el resto de componentes compartidos con fp16), text_encoder y text_encoder_q8, vae y extra.

La innovacion relevante no esta en el modelo sino en el motor: Metheus ejecuta modelos de imagen en la NPU de Snapdragon. El autor advierte que todos los archivos fueron modificados (formato numerico distinto y reorganizacion al layout del motor), por lo que no son intercambiables con herramientas de inferencia estandar.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline texto-a-imagen), con codificador de texto y VAE incluidos.
- Traduccion de prompts mediante PLaMo 3 Translate 0.8B (licencia PLaMo Community License).
- Filtro de contenido incluido en el repositorio.
- Escalador (upscaler) incluido.
- Tokenizadores y emparejamiento de etiquetas (tag matching).
- Ejecucion en la NPU de telefonos Snapdragon a traves de la app Metheus.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision de entrada.

## Casos de uso

- Generacion de imagenes en movil sin conexion: la app Metheus descarga el formato elegido (fp16, q8 o q4) y ejecuta la inferencia en la NPU del Snapdragon, evitando depender de un servicio en la nube y reduciendo el consumo de bateria frente a ejecucion en CPU.
- Desarrollo y pruebas del motor Metheus: el repositorio sirve como paquete de referencia para validar la carga de bloques cuantizados q8/q4 y el layout de carpetas del motor.
- Prototipado de apps de imagen en Android: integracion de un pipeline completo texto-a-imagen (codificador de texto, transformador, VAE) con licencias documentadas por carpeta.
- Despliegue en dispositivos con memoria limitada: la variante q4 reduce el peso del transformador y permite cargar el modelo en telefonos con menos RAM, a costa de fidelidad.
- Filtrado de prompts en produccion: el filtro de contenido incluido puede reutilizarse para bloquear solicitudes no permitidas antes de la generacion.
- Traduccion de prompts al idioma del codificador de texto: PLaMo 3 Translate 0.8B permite aceptar prompts en otro idioma y traducirlos antes de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia orientada a la NPU de telefonos Snapdragon mediante la app Metheus; no se documenta soporte en GPU de escritorio.
- Tamano del repositorio: 1,5 GB; el formato elegido (fp16, q8 o q4) determina el espacio y la memoria necesarios en el dispositivo.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el objetivo declarado es NPU movil.
- Opciones de despliegue: unicamente Metheus (https://github.com/Pixfanthav/Metheus). El autor indica que los archivos no estan pensados para cargarse con otro software.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica el modelo de imagen original ni incluye modelos comparables con datos verificables.

## Limitaciones y advertencias

- Los archivos estan en el layout propietario de Metheus y no son compatibles con vLLM, llama.cpp, Ollama, TGI ni otras herramientas de inferencia estandar.
- Metheus es un proyecto independiente y no avalado por los creadores del modelo original.
- La licencia es multiple y por carpeta (MIT, Apache 2.0, BSD-3-Clause para VAE, filtro de contenido, escalador, tokenizadores y tag matching; PLaMo Community License para la traduccion de prompts); es obligatorio revisar LICENSE, NOTICE y licenses/ antes de cualquier uso, especialmente comercial.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma del modelo de imagen.
- No se dispone de informacion sobre calidad de generacion, resolucion de salida ni requisitos minimos de dispositivo.
- El pipeline del Hub figura como no disponible y el repositorio no declara idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pixfanthav/Kroma-Shared
- Proyecto Metheus: https://github.com/Pixfanthav/Metheus
