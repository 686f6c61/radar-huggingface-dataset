# off-grid-ai/Video-Companions-GGUF

## Resumen

Video-Companions-GGUF es un repositorio de ficheros auxiliares (text encoders y VAE) empaquetados por off-grid-ai para los generadores de vídeo GGUF de su colección, pensados para ejecutarse con stable-diffusion.cpp. No es un modelo generador en sí: reúne las piezas que los generadores de vídeo necesitan para convertir prompts de texto en latentes y reconstruir píxeles. El repositorio agrupa cuatro artefactos: dos cuantizaciones del text encoder UMT5-XXL (Q4_K_M y Q3_K_S, esta última orientada a móviles), el VAE Wan 2.1 en safetensors y el text encoder Qwen3-VL-4B-Instruct en GGUF Q4_K_M.

Los ficheros son copias sin modificar de los originales de city96/umt5-xxl-encoder-gguf, Comfy-Org/Wan_2.1_ComfyUI_repackaged y Qwen/Qwen3-VL-4B-Instruct-GGUF. El repositorio pesa 9,3 GB y los metadatos del Hub reportan 4.022.468.096 parámetros de pesos completos. Resulta relevante porque permite desplegar generación texto-a-vídeo en local con cuantizaciones GGUF compactas, y porque antes del 21 de octubre de 2026 estos ficheros estaban diseminados dentro de cada repositorio generador.

La licencia es Apache 2.0 para todos los ficheros, heredada de las fuentes originales, con atribución documentada en NOTICE. El pipeline declarado en el Hub es text-to-video, aunque el propio autor advierte que estos ficheros no generan vídeo por sí solos y deben combinarse con un generador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de componentes: text encoder UMT5-XXL (transformer), text encoder Qwen3-VL-4B-Instruct (transformer con visión), VAE convolucional (Wan 2.1) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q3_K_S; safetensors sin cuantizar (VAE) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors |

Tabla de ficheros del repositorio:

| Fichero | Rol | Flag sd-cli | Tamano |
|---|---|---|---|
| umt5-xxl-encoder-Q4_K_M.gguf | Text encoder UMT5-XXL | --t5xxl | 3,655 GB |
| umt5-xxl-encoder-Q3_K_S.gguf | Text encoder UMT5-XXL, para móviles | --t5xxl | 2,858 GB |
| wan_2.1_vae.safetensors | VAE Wan 2.1 | --vae | 0,254 GB |
| Qwen3VL-4B-Instruct-Q4_K_M.gguf | Text encoder Qwen3-VL 4B Instruct | --llm | 2,497 GB |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por off-grid-ai, sino de un paquete de redistribución con cuatro componentes heterogéneos. UMT5-XXL es un text encoder multilingüe basado en transformer desarrollado por Google, convertido a GGUF por city96; se usa como condición textual en los generadores Wan 2.1 T2V 1.3B y Wan 2.2 TI2V 5B. Qwen3-VL-4B-Instruct es un modello multimodal de Qwen que actúa como text encoder alternativo para LingBot-Video-Dense-1.3B en modo denso. El VAE Wan 2.1 reconstruye el vídeo a partir del espacio latente y se usa en los generadores Wan 2.1 y LingBot-Video-Dense.

Los cuatro ficheros son copias exactas de los originales, con sumas de verificación en SHA256SUMS y procedencia documentada por revisión de commit en provenance/. No hay datos de entrenamiento propios, ni proceso de RLHF/DPO, ni innovaciones técnicas atribuibles a este repositorio: la cuantización GGUF de UMT5-XXL procede de city96 y la de Qwen3-VL-4B de Qwen. El autor indica que el VAE Wan 2.2 no reside aquí porque no lo usa ningún otro modelo del conjunto.

## Capacidades

- Condicionamiento textual para generación texto-a-vídeo: el text encoder convierte el prompt en representaciones que consumen los generadores.
- Decodificación de latentes a vídeo mediante el VAE Wan 2.1.
- Soporte de dos vías de condicionamiento según el generador: UMT5-XXL vía --t5xxl o Qwen3-VL 4B Instruct vía --llm.
- Compatibilidad declarada con stable-diffusion.cpp (sd-cli) y con endpoints compatibles según los tags del Hub.
- Cuantización Q3_K_S para escenarios con memoria muy restringida, incluidos teléfonos.
- No genera vídeo por sí solo: requiere emparejarse con un generador de los repositorios indicados.
- No dispone de tool calling, función de agentes ni modo de razonamiento (etiquetas think) en el alcance de este repositorio.
- Idiomas soportados no disponibles en la información proporcionada.

## Casos de uso

- Generación texto-a-vídeo local con Wan 2.1: descargar umt5-xxl-encoder-Q4_K_M.gguf y wan_2.1_vae.safetensors en la misma carpeta que el generador Wan2.1-T2V-1.3B-GGUF y lanzar sd-cli con --t5xxl y --vae.
- Generación texto-a-vídeo ligera en Wan 2.2 TI2V 5B: sustituir el encoder Q4_K_M por Q3_K_S para reducir huella en memoria; el VAE Wan 2.2 permanece en el repositorio generador.
- Despliegue en móvil o dispositivo con menos de 8 GB de RAM: usar umt5-xxl-encoder-Q3_K_S.gguf (2,858 GB) como encoder y un generador de 1,3B para mantener el conjunto dentro de presupuesto.
- Flujo ganador-vídeo con LingBot-Video-Dense-1.3B: combinar Qwen3VL-4B-Instruct-Q4_K_M.gguf vía --llm con wan_2.1_vae.safetensors vía --vae para obtener un pipeline denso con encoder multimodal.
- Reproducibilidad y auditoría: verificar la integridad de los ficheros con SHA256SUMS y las revisiones de commit documentadas antes de integrarlos en pipelines automatizados.
- Empaquetado de caché local compartida: centralizar los dos encoders y el VAE en un solo directorio para reutilizarlos entre los repositorios Wan2.1, Wan2.2 y LingBot, evitando descargas duplicadas.
- Integración con endpoints compatibles: los tags del Hub (endpoints_compatible, conversational) permiten exponer el flujo a través de servicios HTTP que invoquen sd-cli en backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (solo ficheros de este repositorio): unos 3,7 GB con UMT5-XXL Q4_K_M más VAE; unos 2,9 GB con UMT5-XXL Q3_K_S; unos 2,5 GB con Qwen3-VL 4B Q4_K_M. Hay que sumar la memoria del generador emparejado (1,3B o 5B).
- GPU recomendadas: cualquier GPU con al menos 8 GB para el conjunto UMT5-XXL Q4_K_M + generador 1,3B; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para mayor comodidad. Para el ensemble con Qwen3-VL 4B y LingBot 1,3B, 12-16 GB son razonables.
- Cabe en GPU de consumo: sí, con UMT5-XXL Q3_K_S o Q4_K_M y generadores de 1,3B en GPU de 8-12 GB; el generador Wan 2.2 5B exige más margen.
- Opciones de despliegue: stable-diffusion.cpp (sd-cli), con descarga mediante hf download; los tags indican endpoints_compatible y conversational.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Licencia | Notas |
|---|---|---|---|---|
| off-grid-ai/Video-Companions-GGUF | UMT5-XXL Q4_K_M y Q3_K_S, VAE Wan 2.1, Qwen3-VL 4B Q4_K_M | 9,3 GB | Apache 2.0 | Paquete agregado; no genera vídeo |
| city96/umt5-xxl-encoder-gguf | Solo text encoder UMT5-XXL en GGUF | no disponible | Apache 2.0 (según fuente) | Origen del encoder; revisión b535255e |
| Comfy-Org/Wan_2.1_ComfyUI_repackaged | VAE y componentes Wan 2.1 para ComfyUI | no disponible | no disponible | Origen del VAE; revisión 123acf1c |
| Qwen/Qwen3-VL-4B-Instruct-GGUF | Qwen3-VL 4B Instruct en GGUF | no disponible | Apache 2.0 (según fuente) | Origen del encoder LLM; revisión 1cd86afb |

## Limitaciones y advertencias

- No es un modelo generador: sin un generador emparejado (Wan2.1-T2V-1.3B-GGUF, Wan2.2-TI2V-5B-GGUF o LingBot-Video-Dense-1.3B-GGUF) los ficheros no producen vídeo.
- El panel GGUF de Hugging Face muestra un solo fichero GGUF por repositorio: en este caso describe uno de los encoders, no un modelo completo, lo que puede inducir a error al evaluar el repositorio.
- Los idiomas soportados no están declarados en la información disponible; la cobertura multilingüe de UMT5-XXL no está garantizada para todos los idiomas.
- Qwen3-VL-4B-Instruct está orientado a condicionamiento multimodal; su uso como text encoder en LingBot requiere respetar el papel exacto indicado en la tabla de ficheros.
- Los ficheros son redistribuciones sin cambios; cualquier corrección o nuevo formato debe buscarse en los repositorios origen con las revisiones indicadas.
- La licencia Apache 2.0 permite uso comercial, pero la atribución detallada en NOTICE debe conservarse.
- Los enlaces fijados a commits anteriores al 21 de octubre de 2026 siguen siendo válidos, pero los ficheros ya no están dentro de los repositorios generadores.
- Los tamaños del repositorio están en GB decimales; conviene tener en cuenta la diferencia con GiB al planificar disco.

## Enlaces

- Repositorio: https://huggingface.co/off-grid-ai/Video-Companions-GGUF
- UMT5-XXL original: https://huggingface.co/google/umt5-xxl
- Conversión GGUF de UMT5-XXL: https://huggingface.co/city96/umt5-xxl-encoder-gguf
- Wan 2.1 T2V 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Repack ComfyUI de Wan 2.1: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Qwen3-VL-4B-Instruct GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Generador Wan2.1-T2V-1.3B-GGUF: https://huggingface.co/off-grid-ai/Wan2.1-T2V-1.3B-GGUF
- Generador Wan2.2-TI2V-5B-GGUF: https://huggingface.co/off-grid-ai/Wan2.2-TI2V-5B-GGUF
- Generador LingBot-Video-Dense-1.3B-GGUF: https://huggingface.co/off-grid-ai/LingBot-Video-Dense-1.3B-GGUF
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
