# strangelab/d1-omni-600M-vision-only-GGUF

## Resumen

d1-omni-600M-vision-only-GGUF es una proyección multimodal (mmproj) reducida para el modelo LiquidAI/d1-omni-600M, publicada por el usuario strangelab. Sustituye el proyector Q8 original de 262,8 MB por una versión de 102,8 MB que solo procesa imágenes, eliminando la rama de audio del modelo base. El resultado es una instalación más ligera (510,0 MB frente a 670,0 MB con los dos ficheros Q8) pensada para clasificación visual offline con llama.cpp en dispositivos de borde.

El modelo no es un generador de texto autónomo: se usa junto al fichero base GGUF de Liquid AI y expone decisiones visuales mediante el endpoint `/v1/systemone` de llama.cpp, con preguntas de tipo sí/no (`noul`) o de elección entre opciones (`choice`). Está etiquetado como "system-one", es decir, decisiones visuales rápidas en un solo paso, sin cadena de razonamiento.

Su relevancia práctica es la reducción de huella en disco y memoria para despliegues de visión en el borde (Raspberry Pi, portátiles, móviles con llama.cpp) manteniendo exactamente las mismas decisiones que el proyector original en las pruebas publicadas: 128 de 128 decisiones idénticas en el conjunto evaluado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (mmproj) para un transformer multimodal d1-omni-600M; sin arquitectura propia |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (proyector); el fichero base del modelo se distribuye en Q8_0 y Q4 en los ejemplos |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como `other` con `license_name: lfm1.0`) |
| Formato de pesos | GGUF (mmproj, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente el fichero `mmproj-d1-omni-600M-vision-only-Q8_0.gguf`, un proyector multimodal cuantizado a Q8_0 que traduce representaciones visuales al espacio del modelo base LiquidAI/d1-omni-600M. No se trata de un modelo entrenado desde cero por strangelab: es una modificación del proyector original del modelo base, del que se ha eliminado la parte correspondiente a audio para dejar solo la ruta de imagen. El proyector resultante ocupa 102.815.200 bytes frente a los 262.791.232 bytes del proyector Q8 original.

No se dispone de información sobre el proceso de entrenamiento, la composición del dataset, el número de tokens vistos ni si hubo RLHF o DPO. La model card solo documenta la evaluación comparativa entre proyectores sobre COCO128 y Flickr8k, no el entrenamiento. La innovación técnica declarada es la reducción de tamaño del proyector sin cambio en las decisiones visuales: en las 128 fotos de COCO128 el proyector reducido devolvió la misma probabilidad para cada pregunta de presencia de persona y las mismas 119 respuestas correctas que el original.

## Capacidades

- Clasificación visual binaria (sí/no) sobre imágenes: presencia de personas, objetos o escenas mediante preguntas de tipo `noul`.
- Elección de escena entre una lista de opciones cerradas mediante preguntas de tipo `choice` con criterios etiquetados.
- Decisiones visuales en un solo paso ("system-one"), sin razonamiento multi-paso ni generación de texto libre.
- Integración con llama.cpp mediante el endpoint `/v1/systemone` y el servidor `llama-server`.
- Ejecución offline: no requiere conexión a servicios externos una vez descargados los ficheros.
- Compatibilidad con el fichero base LiquidAI/d1-omni-600M-GGUF en cuantización Q8_0 (y Q4 en los ejemplos comparativos).
- No soporta audio (esa rama se ha eliminado; para audio hay que usar el proyector original).
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Detección de presencia de personas en cámaras de borde: el modelo responde preguntas de tipo "¿hay una persona en la foto?" con el endpoint `/v1/systemone`, adecuado para sistemas de conteo o activación en dispositivos con poca memoria gracias a los 510 MB totales de la instalación.
- Clasificación de escenas en aplicaciones de accesibilidad: elegir entre opciones como "calle", "campo de fútbol" o "cocina" permite describir el entorno a usuarios con discapacidad visual sin enviar imágenes a la nube.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar imágenes sin personas u objetos de interés antes de pasarlas a un modelo mayor, reduciendo coste computacional en el borde.
- Automatización de archivo fotográfico: clasificar lotes de fotos por escena o presencia de personas en un portátil o mini-PC, sin GPU dedicada, usando llama.cpp con el proyector reducido.
- Robótica educativa y prototipos: decisiones visuales rápidas en plataformas con recursos limitados (Raspberry Pi, Jetson Nano) donde el proyector original de 262,8 MB no cabe junto al resto del stack.
- Verificación de presencia en sistemas de control de acceso: preguntas binarias de presencia de persona sobre capturas de cámara, con la ventaja de que el modelo funciona completamente offline y no filtra imágenes a terceros.
- Evaluación comparativa de proyectores: investigadores que quieran reproducir la comparativa de la model card (COCO128, Flickr8k) con el mismo binario de llama.cpp b13171 y medir el impacto de reducir el proyector.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) sobre COCO128 (128 fotos, llama.cpp b13171, Apple M4) y Flickr8k (filas 128-191, 64 fotos). Tarea: presencia de persona con umbral 0,5.

| Configuracion | Bytes totales | Bytes proyector | Aciertos /128 | Falsos positivos | Fallos |
|---|---|---|---|---|---|
| Liquid 600M Q8 + proyector Q8 original | 669.998.816 | 262.791.232 | 119 | 6 | 3 |
| Liquid 600M Q8 + proyector image-only | 510.022.784 | 102.815.200 | 119 | 6 | 3 |
| AtomicChat 600M Q4 + proyector Q8 | 518.363.040 | 262.791.200 | 118 | 7 | 3 |
| AtomicChat 600M Q4 + proyector image-only | 358.387.040 | 102.815.200 | 118 | 7 | 3 |
| Liquid 2B Q8 + proyector Q8 original | 2.172.345.280 | 326.104.096 | 127 | 0 | 1 |

En Flickr8k, con el proyector image-only, las 64 fotos evaluadas (preguntas de presencia de perro y elección de escena) coincidieron exactamente con el proyector original. El autor indica que no se ha establecido una ganancia de velocidad, solo de almacenamiento.

## Requisitos de hardware

- VRAM/RAM estimada: la instalación completa con el fichero base Q8 y el proyector image-only ocupa 510,0 MB en disco; en memoria, el modelo base Q8 más el proyector reducido debe caber en unos 0,5 GB, aunque no se publica una cifra oficial de VRAM.
- GPU recomendadas: no se especifican; el autor reporta pruebas en Apple M4 (memoria unificada). Cualquier GPU con al menos 1 GB de VRAM libre debería poder ejecutar la pareja base + proyector en Q8.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU y en CPU, dado el tamaño reducido.
- Opciones de despliegue: llama.cpp (versión b13171 o superior) mediante `llama-server` con el flag `--mmproj` apuntando al fichero image-only; el ejemplo usa `-c 8192 -ub 8192 -b 8192 -np 1 --no-webui --cache-ram 0`.
- Latencia y throughput: no disponibles. El autor no ha medido ni publicado ganancia de velocidad frente al proyector original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (COCO128, presencia de persona) | Licencia | Formato |
|---|---|---|---|---|---|
| d1-omni-600M + proyector image-only (este repo) | 600M (base) | No disponible | 119/128 aciertos, 6 FP, 3 fallos | lfm1.0 | GGUF |
| d1-omni-600M + proyector Q8 original | 600M (base) | No disponible | 119/128 aciertos, 6 FP, 3 fallos | lfm1.0 | GGUF |
| AtomicChat 600M Q4 + proyector image-only | 600M (base) | No disponible | 118/128 aciertos, 7 FP, 3 fallos | No disponible | GGUF |
| Liquid 2B Q8 + proyector Q8 original | 2B (base) | No disponible | 127/128 aciertos, 0 FP, 1 fallo | lfm1.0 | GGUF |

La comparativa se limita a variantes del mismo modelo base y a la alternativa AtomicChat citada en la model card. No se dispone de datos de benchmarks frente a clasificadores de visión dedicados (ResNet, ViT, YOLO) ni frente a otros proyectores multimodales de la misma categoría.

## Limitaciones y advertencias

- Solo procesa imágenes: la rama de audio se ha eliminado; para audio hay que usar el proyector original de 262,8 MB.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso; solo responde preguntas binarias o de elección cerrada.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; el conjunto evaluado es pequeño (128 fotos de COCO128 y 64 de Flickr8k) y no permite extrapolar a dominios distintos.
- El autor no ha establecido ganancia de velocidad, solo de almacenamiento; no debe asumirse una mejora de latencia.
- Riesgo de alucinación y falsos positivos: en COCO128 el modelo comete 6 falsos positivos sobre 128 fotos, un 4,7 % de la muestra; en producción conviene calibrar el umbral.
- Sesgos conocidos: no documentados en la información disponible; al derivar de d1-omni-600M, hereda los sesgos del modelo base, que no se detallan.
- Idiomas soportados: no disponibles; al ser clasificación visual, el idioma afecta solo a las instrucciones en texto.
- Licencia lfm1.0 (Liquid Foundation Model License): puede imponer restricciones para uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en producción.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir VRAM ni tamaño real de pesos.
- Requiere una versión concreta de llama.cpp (b13171 en las pruebas) y el fichero base en una revisión específica (`8eb2d2a1c5404bba8a34a88bd8e159c242197d51`); otras revisiones pueden no ser compatibles.
- El endpoint `/v1/systemone` no es estándar de la API de OpenAI; la integración requiere adaptar el cliente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/d1-omni-600M-vision-only-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Fichero base GGUF (revisión usada): https://huggingface.co/LiquidAI/d1-omni-600M-GGUF/tree/8eb2d2a1c5404bba8a34a88bd8e159c242197d51
- Release de llama.cpp b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171
- Imagen de prueba (Ultralytics bus.jpg): https://github.com/ultralytics/assets/releases/download/v0.0.0/bus.jpg
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/tag/v0.0.0
- Dataset Flickr8k: https://huggingface.co/datasets/jxie/flickr8k
