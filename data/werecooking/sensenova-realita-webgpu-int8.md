# WeReCooking/SenseNova-Realita-WebGPU-INT8

## Resumen

SenseNova-Realita-WebGPU-INT8 es una conversión cuantizada del modelo SenseNova Realita V1.0 de SenseNova, empaquetada específicamente para ejecutarse en navegador mediante WebGPU. El modelo original es un generador de vídeo a partir de imagen (image-to-video) orientado a la animación de retratos con voz y movimiento libre; esta versión INT8 reduce los pesos del transformer y del decodificador de vídeo para permitir productos escalares eficientes en WebGPU.

La conversión la firma WeReCooking y está pensada como componente de una aplicación concreta: el espacio Vidu S3 Studio, que anima un retrato con audio y señales de movimiento. El paquete incluye el transformer DiT cuantizado (50 capas `dit` más dos capas de refinado), un codificador de texto Qwen3-VL-32B truncado a 50 capas con matrices Q4_0/Q3_K, un decodificador FastH3 de 8 capas y exportaciones ONNX para los codificadores de retrato y de voz. El repo ocupa 35,5 GB y la ruta por defecto carga 118 ficheros que suman 33,03 GB.

Su relevancia es práctica: demuestra que un modelo de generación de vídeo de gran tamaño puede ejecutarse localmente en el navegador con un presupuesto de descarga de unos 34,3 GB, a cambio de reducir las evaluaciones de denoising de cuatro a dos y sacrificar detalle por velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT (diffusion) con decodificador FastH3 de 8 capas y codificador de texto Qwen3-VL-32B truncado a 50 capas |
| Parametros totales | No disponible (el repo pesa 35,5 GB; 33,03 GB en los 118 artefactos cargados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 por fila de salida con signo (matrices grandes), Q4_0 (atención) y Q3_K (feed-forward) en el codificador de texto, ONNX para los codificadores de retrato y voz |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | `.h3` (INT8 empaquetado con cabecera JSON de 16 KiB), `.qwen` (tensores empaquetados), `.onnx`, `.f32` |

## Arquitectura y entrenamiento

El modelo base SenseNova Realita V1.0 es un generador de vídeo condicionado por imagen y audio con arquitectura de difusión basada en transformer (DiT). Esta conversión reorganiza los pesos del transformer original en BF16 a INT8 con signo por fila de salida, con orden de matriz K/4, N, 4, y con las filas de query, key y value intercaladas por cabeza. Las constantes más pequeñas de normalización, muestreo y modulación se mantienen en coma flotante. Un fichero de cabecera JSON rellenado a 16 KiB mapea nombres de tensor a desplazamientos y longitudes en bytes.

La condición de texto se obtiene con las primeras 50 capas de Qwen3-VL-32B, con atención en Q4_0 y feed-forward en Q3_K; el vocabulario de entrada está en `embedding.qwen`. El decodificador de vídeo es el FastH3 de 8 capas de locraftapp/h3-realtime, convertido desde su máster BF16; los ficheros opcionales de 36 capas solo sirven para la comparativa de benchmarks. Los codificadores de retrato (`portrait.onnx`, sobre una referencia de 256 × 288) y de voz (`drive.onnx`, 68.000 muestras mono a 32 kHz que producen 85 filas latentes) son exportaciones ONNX, y `quiet.f32` contiene las características de silencio correspondientes. El espacio usa dos evaluaciones de denoising y una pasada extra de historial limpio por bloque, frente a las cuatro evaluaciones estándar de la release, que resultaban más lentas que la reproducción en una RTX 5090 con Chrome. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de una imagen de retrato (image-to-video).
- Animación de retratos con habla sincronizada a partir de audio de entrada.
- Control de movimiento libre mediante señales de prompt de movimiento.
- Condicionamiento multimodal: texto (Qwen3-VL truncado) más audio (codificador de voz ONNX).
- Codificación de retrato en el navegador para cada retrato individual.
- Ejecución en navegador con WebGPU mediante productos escalares INT8.
- Decodificación rápida de vídeo con el decodificador FastH3 de 8 capas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Avatares hablantes en el navegador: el modelo anima un retrato con voz y señales de movimiento, y el paquete está diseñado para cargarse por demanda en una pestaña de Chrome con WebGPU, sin servidor de inferencia.
- Demos interactivas de producto: un espacio de Hugging Face puede ofrecer generación de vídeo de retrato en cliente con una descarga inicial de unos 34,3 GB, útil para prototipos y validación de experiencia de usuario.
- Creación de contenido para redes: a partir de una foto y un audio grabado, se genera un clip de retrato hablando con movimiento controlado, adecuado para piezas cortas donde el coste de cómputo local es preferible a una API.
- Pruebas de sincronización labial: el codificador de voz (`drive.onnx`, 85 filas latentes para 68.000 muestras a 32 kHz) permite evaluar la alineación entre audio y movimiento facial en un entorno reproducible.
- Investigación sobre cuantización de modelos de difusión: la conversión INT8 por fila de salida con cabecera JSON y el decodificador FastH3 de 8 capas frente al de 36 capas ofrecen un caso de estudio medible de compromiso entre detalle y velocidad.
- Integración en estudios de vídeo basados en web: el runtime de Vidu S3 Studio usa estos ficheros como componentes de una aplicación, de modo que el modelo sirve como backend de un editor de retratos animados en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una comparativa interna entre el decodificador FastH3 de 8 capas y los ficheros opcionales de 36 capas, sin cifras publicadas, y señala que las cuatro evaluaciones estándar de denoising eran más lentas que la reproducción en una RTX 5090 con Chrome.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete cargado suma 33,03 GB en disco y la descarga en navegador unos 34,3 GB, por lo que se requiere memoria de GPU o de sistema del orden de decenas de GB.
- GPU recomendadas: RTX 5090 (mencionada en las notas de prueba del estudio); no se documentan otras.
- Cabe en GPU de consumo: sí, al menos en RTX 5090 con Chrome y WebGPU, según la model card.
- Opciones de despliegue: runtime WebGPU del espacio Vidu S3 Studio; los ficheros `.h3` requieren la implementación de navegador correspondiente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que con dos evaluaciones de denoising el modelo es más rápido que la reproducción en una RTX 5090, mientras que con cuatro evaluaciones era más lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Realita-WebGPU-INT8 | No disponible (33,03 GB de artefactos) | No disponible | Sin benchmarks publicados | minimax-h3-community-license-agreement | Hugging Face (repo de WeReCooking) |
| SenseNova-Realita-V1.0 | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (sensenova) |
| locraftapp/h3-realtime (decodificador FastH3) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (locraftapp) |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia minimax-h3-community-license-agreement excluye expresamente la Unión Europea, el Reino Unido, Estados Unidos y la República de Corea; el uso comercial en esas regiones no está autorizado.
- Solo debe usarse con retratos y voces sobre los que se tengan derechos.
- Los ficheros requieren la implementación de navegador correspondiente; no son directamente utilizables con runtimes estándar de difusión.
- La reducción a dos evaluaciones de denoising y una pasada extra de historial limpio sacrifica detalle a cambio de velocidad.
- El codificador de texto está truncado a 50 capas y cuantizado a Q4_0/Q3_K, lo que puede degradar la fidelidad del condicionamiento textual.
- El paquete está diseñado como componente de una aplicación concreta (Vidu S3 Studio); no se documenta su uso fuera de ese runtime.
- No hay información sobre sesgos, tasas de alucinación, idiomas soportados ni límites de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WeReCooking/SenseNova-Realita-WebGPU-INT8
- Modelo base: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Revisión concreta del modelo base: https://huggingface.co/sensenova/SenseNova-Realita-V1.0/tree/c251b63131951406d0febb6c307eba453ef234eb
- Espacio Vidu S3 Studio (WebGPU): https://huggingface.co/spaces/WeReCooking/Vidu-S3-Studio-webgpu
- Notas de prueba del estudio: https://huggingface.co/spaces/WeReCooking/Vidu-S3-Studio-webgpu/blob/main/README.md
- Decodificador FastH3 de 8 capas: https://huggingface.co/locraftapp/h3-realtime/tree/64c03c22a68cc1ed24b68ca78fbe816a08ae789d/vae/fast-8L
- Fichero de licencia: https://huggingface.co/WeReCooking/SenseNova-Realita-WebGPU-INT8/blob/main/LICENSE
- Aviso legal: https://huggingface.co/WeReCooking/SenseNova-Realita-WebGPU-INT8/blob/main/NOTICE
- Sumas de verificación: https://huggingface.co/WeReCooking/SenseNova-Realita-WebGPU-INT8/blob/main/SHA256SUMS
