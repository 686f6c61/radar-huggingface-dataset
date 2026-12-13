# TalasCloud/Wan2.2-VAE-FP16-Safetensors

## Resumen

Wan2.2-VAE-FP16-Safetensors es una redistribucion del VAE (autoencoder variacional) que forma parte del modelo de generacion de video Wan2.2 TI2V 5B, desarrollado originalmente por el equipo Wan-AI. Este repositorio, publicado por el usuario TalasCloud, no contiene un modelo generativo completo sino unicamente el submodelo decodificador de video en formato safetensors y precision FP16, empaquetado como archivo unico de 1,41 GB. Su proposito es facilitar el uso del VAE original en pipelines de video compatibles con Wan sin necesidad de descargar el modelo completo ni de gestionar los ficheros divididos de la distribucion original.

El interes de esta publicacion es practico mas que arquitectonico: se trata de una copia byte a byte de los pesos originales, con la revision de origen y el hash SHA-256 documentados, lo que permite verificar la integridad del fichero. Esta orientada a entornos con recursos limitados, y la model card menciona explicitamente un sistema Windows con GPU AMD Radeon RX 580 de 8 GB y CPU Intel Xeon E5-2696 v3 como objetivo de referencia.

No debe confundirse con un modelo de lenguaje ni con un generador de video autonomo: es un componente de decodificacion latente a pixeles que se usa dentro de un pipeline Wan2.2. No se dispone de informacion sobre el numero de parametros, la arquitectura interna detallada ni los datos de entrenamiento del VAE original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) para decodificacion de video; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (unica precision distribuida en este repo) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fichero unico, FP16) |
| Tamano del fichero | 1.409.400.960 bytes (1,41 GB) |
| SHA-256 | e40321bd36b9709991dae2530eb4ac303dd168276980d3e9bc4b6e2b75fed156 |
| Modelo base | Wan-AI/Wan2.2-TI2V-5B |
| Tipo de repositorio | finetune / redistribucion de submodelo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del VAE. Se sabe que forma parte de Wan2.2 TI2V 5B, un modelo de generacion de video texto-imagen-a-video, y que su funcion es decodificar representaciones latentes en fotogramas de video. El repositorio redistribuye los pesos originales sin modificaciones: la model card indica que los pesos se conservan byte a byte con su precision original (FP16).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del VAE, ya que la model card se limita a documentar la procedencia, el tamano y el hash del fichero. La unica innovacion relevante desde el punto de vista de la distribucion es el empaquetado en un unico safetensors FP16, que simplifica su carga frente a los ficheros divididos de la version original.

## Capacidades

- Decodificacion de video: transforma latentes en fotogramas dentro de un pipeline Wan2.2 compatible.
- Integracion en pipelines de generacion de video texto-imagen-a-video (TI2V).
- Compatibilidad con el ecosistema Comfy-Org, ya que la fuente citada es el VAE dividido de Comfy-Org.
- Carga en precision FP16, adecuada para GPUs con soporte de media precision.
- Verificabilidad: hash SHA-256 documentado para comprobar la integridad del fichero.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al no ser un modelo linguistico.

## Casos de uso

- Generacion de video local en equipos modestos: el VAE en FP16 de 1,41 GB permite decodificar video en un pipeline Wan2.2 en GPUs de 8 GB como la Radeon RX 580 mencionada en la model card, sin cargar el modelo completo.
- Sustitucion del VAE dividido en ComfyUI: al ser una copia del VAE de Comfy-Org, puede colocarse en el directorio de VAE de ComfyUI para pipelines que esperan el fichero wan2.2_vae.safetensors.
- Verificacion de integridad en produccion: el SHA-256 publicado permite validar que el fichero desplegado coincide con el original antes de usarlo en un pipeline automatizado.
- Reproducibilidad de experimentos: al conservar los pesos byte a byte, sirve para replicar resultados de decodificacion de un pipeline Wan2.2 concreto sin depender de la distribucion completa.
- Despliegue en entornos Windows con GPU AMD: la model card documenta un runtime de medios orientado a este hardware, util para talleres o demos en equipos no NVIDIA.
- Pipeline de investigacion en generacion de video: permite aislar el componente de decodificacion para estudiar su impacto en la calidad del video sin gestionar el modelo generativo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB solo para los pesos del VAE en FP16; el consumo real depende del pipeline completo y de la resolucion y duracion del video.
- GPU recomendadas: la model card cita como objetivo una AMD Radeon RX 580 2048SP (Polaris, 8 GB); cualquier GPU con soporte FP16 y al menos 4-8 GB de VRAM deberia poder cargarlo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores; en GPUs mas pequenas depende de los latentes y del resto del pipeline.
- CPU de referencia: Intel Xeon E5-2696 v3 (Haswell, AVX2), segun la model card.
- Opciones de despliegue: pipelines compatibles con Wan2.2 y ComfyUI; el autor enlaza un runtime de medios propio (koboldcpp-media-pipeline). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VAE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TalasCloud/Wan2.2-VAE-FP16-Safetensors | VAE de video (redistribucion) | 1,41 GB | FP16 | apache-2.0 | Hugging Face |
| Comfy-Org/Wan-2.2 (split VAE) | VAE de video (original dividido) | no disponible | no disponible | no disponible | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B | Modelo completo TI2V | 5B (nominal) | no disponible | no disponible | Hugging Face |

La comparativa se limita a las fuentes citadas en la model card; no se dispone de datos de rendimiento ni de parametros del VAE para comparaciones cuantitativas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un pipeline Wan2.2 compatible para funcionar; no genera video por si mismo.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento.
- Informacion tecnica escasa: se desconocen parametros, arquitectura interna y datos de entrenamiento del VAE.
- Repositorio de terceros: la publicacion la realiza TalasCloud, no Wan-AI; la trazabilidad depende del hash y de la revision de origen citados.
- Sin adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- Riesgo de desajuste de version: usar un VAE de una revision distinta a la del pipeline puede degradar la calidad del video decodificado.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones de la licencia del modelo base Wan-AI/Wan2.2-TI2V-5B antes de un uso comercial.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TalasCloud/Wan2.2-VAE-FP16-Safetensors
- Modelo base original: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE dividido de Comfy-Org: https://huggingface.co/Comfy-Org/Wan-2.2/blob/ee6f4a40737a995bf5818954cfce6d59443b0f04/split_files/vae/wan2.2_vae.safetensors
- Runtime de medios del autor: https://github.com/aktalascloud/koboldcpp-media-pipeline/releases/tag/v2026.11.17-r5
