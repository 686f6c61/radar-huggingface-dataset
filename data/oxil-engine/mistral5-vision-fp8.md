# oxil-engine/Mistral5-Vision-FP8

## Resumen

Mistral5-Vision-FP8 es un paquete de pesos independiente publicado por oxil-engine que contiene unicamente el tower de vision (vision encoder, patch merger y vision-language adapter) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, cuantizado en FP8 E4M3 con escalas UE8M0 en bloques de 32. No es un modelo de lenguaje completo: es un componente extraible disenado para acoplarse a packs de texto de Mistral 5 bajo el runtime OXIL en Apple Silicon, con carga perezosa via mmap.

El paquete reduce el peso en disco del tower de vision de 3.110 GiB (BF16 nativo) a 1.605 GiB (1.723 GB), un 48,4 % menos, manteniendo los pesos de normalizacion y la convolucion de parches en BF16 exacto. Su relevancia practica radica en el despliegue multimodal sobre Metal: permite anadir vision a un pack de texto sin duplicar el coste de almacenamiento ni mantener RAM residente cuando no se procesan imagenes.

El repositorio tiene 1.721.749.504 parametros en los metadatos del Hub y un tamano de 1,7 GB, coherente con el peso FP8 declarado en la model card. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Pixtral de 30 bloques con patch merger y vision-language adapter (tower de vision, no LLM completo) |
| Parametros totales | 1.721.749.504 (metadatos Hub); 213 capas lineales 2D cuantizadas mas patch_conv y 62 pesos RMSNorm |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3fn con escalas UE8M0 en bloques de 32; patch_conv y RMSNorm en BF16 exacto (2,66 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tags: safetensors, oxil, metal, apple-silicon) |

## Arquitectura y entrenamiento

El componente corresponde al tower de vision de un modelo Mistral 5 multimodal: un Pixtral Vision Transformer de 30 bloques que procesa parches de imagen, los fusiona mediante un patch merger y los proyecta al espacio del modelo de lenguaje con un vision-language adapter. La cuantizacion aplicada es de bloques de 32 con formato FP8 E4M3fn y escalas UE8M0, afectando a 213 capas lineales 2D; la convolucion de parches y los 62 pesos de RMSNorm se conservan en BF16 para no degradar la normalizacion. Los errores declarados por el autor son un peor coseno de 0,999640 y una peor distancia L2 relativa de 0,02684 frente al BF16 de referencia.

No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que este repositorio es una conversion cuantizada de un componente del modelo base y no un entrenamiento propio. La innovacion tecnica destacable es el diseno de carga perezosa estricta: mmap bajo demanda en peticiones de imagen, con eviction inmediata mediante madvise(MADV_DONTNEED) y munmap tras la codificacion, de modo que la RAM en reposo declarada es de 0,0 MiB.

## Capacidades

- Codificacion de imagenes: extrae representaciones visuales mediante el Pixtral Vision Transformer de 30 bloques.
- Fusion de parches y proyeccion al espacio de lenguaje mediante patch_merger y vision_language_adapter, habilitando entrada multimodal cuando se combina con un pack de texto Mistral 5.
- Carga perezosa con huella de RAM nula en reposo: el tower solo se mapea en memoria cuando llega una peticion con imagen.
- Compatibilidad automatica con packs de texto de Mistral 5 bajo OXIL (Mistral 5 OXIL Lite 26.0 GB, Q2.5-FITQ, Q3-MTP) sin regresiones en el texto.
- Ejecucion sobre Metal y Apple Silicon mediante el runtime OXIL version 0.2.4 o superior.
- Generacion de texto, razonamiento, codigo, matematicas, tool calling o agentes: no son capacidades de este paquete, que solo aporta el tower de vision; dependen del pack de texto al que se acople.
- Capacidades multilingues: no disponible.

## Casos de uso

- Procesamiento de imagenes en un pack de texto Mistral 5 sobre Apple Silicon: se instala con `oxil models pull mistral5-vision` y OXIL lo descubre automaticamente, permitiendo consultas sobre imagenes sin cargar un modelo multimodal completo en memoria.
- Asistentes documentales en portatiles con memoria unificada limitada: al ocupar 1,605 GiB en disco y 0,0 MiB en reposo, el tower solo consume RAM durante la codificacion de cada imagen, lo que facilita mantener el pack de texto residente y atender peticiones visuales esporadicas.
- Pipelines de extraccion de informacion de capturas y documentos: el vision encoder convierte la imagen en representaciones que el LLM del pack de texto puede consumir para tareas de descripcion, resumen o respuesta a preguntas sobre el contenido visual.
- Servicios de inferencia multimodal con presupuesto de almacenamiento ajustado: la reduccion del 48,4 % frente al BF16 (de 3.110 GiB a 1.605 GiB) abarata el empaquetado y la distribucion del componente visual.
- Evaluacion y prototipado de modelos Mistral 5 con vision en entornos de desarrollo locales: el paquete se instala de forma independiente para cualquier pack OXIL de Mistral 5, lo que permite probar la ruta multimodal sin descargar el modelo base completo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con Metal sobre Apple Silicon, las imagenes no salen del dispositivo, algo adecuado para documentos sensibles.
- Integracion en aplicaciones de escritorio macOS que necesitan capacidades visuales bajo demanda: la eviction inmediata tras cada codificacion evita que el tower permanezca residente entre peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al BF16 de referencia: peor coseno de 0,999640 y peor distancia L2 relativa de 0,02684 en las 213 capas lineales 2D cuantizadas.

## Requisitos de hardware

- VRAM/RAM para inferencia: 1,605 GiB (1,723 GB) de peso en disco; en reposo la RAM declarada es de 0,0 MiB gracias a la carga perezosa con mmap, y durante la codificacion de una imagen se mapea el tower bajo demanda.
- GPU recomendadas: Apple Silicon con Metal (tags metal y apple-silicon); no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada, al ser un componente de 1,7 GB que se mapea solo durante la codificacion.
- Opciones de despliegue: runtime OXIL >= 0.2.4 (comando `oxil models pull mistral5-vision`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral5-Vision-FP8 (oxil-engine) | 1.721.749.504 (tower de vision) | no disponible | solo metricas de cuantizacion (coseno 0,999640) | Apache 2.0 | Hugging Face, runtime OXIL |
| Tower de vision BF16 de mistralai/NemoChonk-Nano-95B-A7B-Preview | 3.110 GiB en disco | no disponible | referencia BF16 | Apache 2.0 (segun el paquete derivado) | dentro del modelo base |
| Otros towers de vision cuantizados para Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros paquetes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo contiene el tower de vision; sin un pack de texto Mistral 5 compatible bajo OXIL no produce respuestas de lenguaje.
- Dependencia de runtime: requiere OXIL >= 0.2.4 y esta orientado a Metal y Apple Silicon; no se documenta soporte para otras plataformas.
- Perdida de precision por cuantizacion: aunque el peor coseno es 0,999640, existe una distancia L2 relativa de hasta 0,02684 frente al BF16, con impacto no medido en tareas visuales concretas.
- Sin benchmarks publicados: no hay evaluaciones de calidad multimodal (VQA, OCR, grounding) que permitan estimar el rendimiento real.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue del componente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- Riesgo de alucinacion: no evaluable para este paquete; depende del LLM del pack de texto al que se acople.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview del que se extrajo el componente.

## Enlaces

- Hugging Face: https://huggingface.co/oxil-engine/Mistral5-Vision-FP8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
