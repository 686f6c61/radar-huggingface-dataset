# NiceThoughtsRanch/ltx25-uncensored-audio-vae

## Resumen

`NiceThoughtsRanch/ltx25-uncensored-audio-vae` es un artefacto de espejo (mirror) publicado en Hugging Face por el usuario NiceThoughtsRanch el 20 de diciembre de 2026. Corresponde al VAE de audio del conjunto "LTX-2.5 uncensored", una familia de componentes orientados a ComfyUI. No es un modelo de lenguaje: es un autoencoder variacional (VAE) de audio que, en el contexto de la familia LTX-2.5, se emplea como componente de codificacion y decodificacion de audio dentro de pipelines de generacion multimodal en ComfyUI.

El repositorio contiene un unico fichero de pesos, `ltx25_uncensored_audio_vae.safetensors`, de 364.866.540 bytes (aproximadamente 348 MiB, repo de 0,4 GB). La model card indica que el fichero es byte-identico a un artefacto archivado en una "preservation bank" de ComfyUI, con hash SHA-256 `c52733d37f6a7fb7949c3dc0fb468c6cb2169e4d836983a73babb9f0d54837a5`. La relevancia de esta ficha es limitada: se trata de un espejo de preservacion sin documentacion tecnica propia, con cero descargas y cero likes en el momento de la consulta.

No hay informacion disponible sobre arquitectura interna, dimensiones latentes, tasa de muestreo de audio soportada ni proceso de entrenamiento. La model card no describe capacidades ni uso previsto mas alla de su pertenencia a la familia LTX-2.5 y su uso en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de audio (autoencoder variacional); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (componente de audio, no de texto) |
| Licencia | LTX-2.x Community License Agreement (segun metadatos del safetensors citados en la model card); no hay licencia separada registrada en el artefacto |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano total 0,4 GB; fichero unico de 364.866.540 bytes; SHA-256 `c52733d37f6a7fb7949c3dc0fb468c6cb2169e4d836983a73babb9f0d54837a5`; etiquetas `comfyui`, `preservation-mirror`, `region:us`; creado y actualizado el 2026-12-20.

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna del VAE: no se indica el numero de capas, la dimension del espacio latente, el tipo de bloques (convolucionales, atencion, etc.), la tasa de muestreo de audio ni la compresion temporal o espectral. Tampoco se documenta el dataset de entrenamiento, el numero de horas de audio, el proceso de optimizacion ni si hubo etapas de ajuste fino.

Lo unico documentado es la procedencia: se trata de un espejo subido por Nice Thoughts Ranch el 2026-12-20 desde una "governed ComfyUI preservation bank" (ruta `~/.local/share/preservation/p-home-phaedrus-comfyui`), con clasificacion de censo "COMFYUI-REFERENCE". El artefacto se declara byte-identico al archivado en la ruta `models/vae/ltx25_uncensored_audio_vae.safetensors`. La model card menciona que los ficheros VAE y upscaler del conjunto LTX-2.5 uncensored llevan el texto completo del LTX-2.x Community License Agreement en sus metadatos safetensors.

## Capacidades

- Codificacion y decodificacion de audio como componente VAE dentro de pipelines de ComfyUI (inferido de la nomenclatura y las etiquetas del repositorio; no detallado en la model card).
- Integracion con la familia LTX-2.5, segun la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking ni multilingue.
- No se documenta el formato de audio soportado (frecuencia de muestreo, canales, duracion maxima, etc.).

## Casos de uso

- Preservacion de artefactos de ComfyUI: el repositorio funciona como espejo verificable (hash SHA-256 documentado) de un VAE de audio archivado, util para reconstruir entornos de generacion reproducibles.
- Reconstruccion de pipelines LTX-2.5 en ComfyUI: el fichero puede colocarse en la ruta `models/vae/` de una instalacion de ComfyUI para restaurar el componente de audio de un flujo de trabajo que lo requiera.
- Auditoria de procedencia: el hash y la ruta de origen permiten verificar la integridad del artefacto frente al banco de preservacion original.
- Archivado a largo plazo: al ser un espejo con metadatos de censo, sirve como copia de respaldo de un componente que podria desaparecer del repositorio original.
- Investigacion sobre componentes de audio en modelos generativos multimodales: permite inspeccionar los pesos safetensors para estudiar el espacio latente de audio de la familia LTX-2.5 (requiere herramientas de analisis de safetensors).
- Integracion en flujos de generacion de video/audio con ComfyUI: como VAE de audio del conjunto LTX-2.5, se usaria junto al resto de componentes del conjunto para tareas de sincronizacion o generacion de audio asociada a video (no detallado en la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero pesa aproximadamente 348 MiB en safetensors, por lo que la carga en memoria es reducida, pero no se documenta el pico de VRAM durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el tamano del fichero (0,4 GB) sugiere que cabe en cualquier GPU de consumo moderna, pero no hay confirmacion en la documentacion.
- Opciones de despliegue: ComfyUI (segun las etiquetas y la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un VAE de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VAE de audio para ComfyUI) ni datos de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- Documentacion tecnica practicamente inexistente: no se describen arquitectura, entrenamiento, formato de audio soportado ni uso previsto mas alla de la pertenencia a la familia LTX-2.5.
- El nombre incluye "uncensored", lo que sugiere que el conjunto del que forma parte puede estar orientado a contenido sin filtros; no hay informacion sobre implicaciones de seguridad o uso responsable.
- Licencia: la model card indica que el artefacto lleva el texto del LTX-2.x Community License Agreement en los metadatos del safetensors, pero no se registra una licencia separada en el repositorio. Es necesario leer los metadatos del fichero o consultar la licencia del conjunto LTX-2.5 antes de cualquier uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Es un espejo de preservacion, no un lanzamiento oficial: la autoria real del componente corresponde a la familia LTX-2.5, no al usuario que lo sube.
- No se documenta el proceso de cuantizacion ni compatibilidad con versiones concretas de ComfyUI.
- Riesgo de alucinacion: no aplica directamente (no es un modelo de lenguaje), pero no hay garantia de fidelidad de reconstruccion del audio sin datos de evaluacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NiceThoughtsRanch/ltx25-uncensored-audio-vae
- Fichero de pesos: https://huggingface.co/NiceThoughtsRanch/ltx25-uncensored-audio-vae/blob/main/ltx25_uncensored_audio_vae.safetensors
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
