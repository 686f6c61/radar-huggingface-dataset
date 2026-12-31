# OpenLatentLab/LATENT-Dusk

## Resumen

LATENT-Dusk (estilizado LATΞNT Dusk) es un modelo de generacion de imagenes texto-a-imagen de la organizacion OpenLatentLab (LATΞNT LABS), publicado en formato GGUF para inferencia local y en dispositivo. Se trata de una edicion curada sobre pesos existentes: deriva de los modelos base gimly13/z-image-solordz-v2-gguf y Comfy-Org/z_image_turbo, con conversiones GGUF de SoLordZ, Triple_Headed_Monkey y gimly13, y un autoencoder compartido publicado por Comfy-Org.

El modelo esta disenado para escenas por capas a resolucion nativa de 384 x 384, con un flujo de muestreo de 8 pasos y seed de referencia 13. La edicion empaqueta el modelo de imagen, su codificador de texto emparejado y el decodificador de imagen, junto con una receta reproducible y sumas de verificacion SHA-256.

Su relevancia radica en que ofrece un pipeline completo cuantizado (unos 7,98 GB antes de reutilizar el decodificador compartido) ejecutable con WebGPU y memoria de trabajo limitada, orientado a usuarios que necesitan generacion de imagenes local sin dependencia de servicios en la nube. Los metadatos del Hub reportan 4.022.468.096 parametros de pesos y un repositorio de 8,0 GB, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion texto-a-imagen con codificador de texto emparejado y autoencoder) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (modelo de imagen), Q4_K_M (codificador de texto); decodificador en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | creativeml-openrail-m (modelo de imagen y codificador de texto); Apache 2.0 (decodificador compartido y receta LATΞNT) |
| Formato de pesos | GGUF y safetensors (ae.safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo de difusion ni los datos de entrenamiento: no se especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El pipeline declarado en el Hub es text-to-image y el modelo emplea su propio codificador de texto emparejado (LATENT-Dusk-Encoder-Q4_K_M.gguf), que debe mantenerse separado del codificador del modelo Glass.

El muestreo se realiza en 8 pasos, con resolucion de 384 x 384 y seed de referencia 13. La edicion LATΞNT no entrena pesos nuevos: conserva los bytes originales de los archivos de pesos de los modelos base y aporta una receta de referencia reproducible (recipe.json), un manifiesto de archivos y revisiones (manifest.json), checksums SHA-256 (SHA256SUMS) y un archivo de creditos (NOTICE.md). El decodificador ae.safetensors es compartido con el modelo Glass y se verifica y reutiliza.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de un unico prompt positivo, sin prompt negativo descrito en la receta.
- Composicion de escenas por capas: objeto en primer plano, superficie reflectante y horizonte al fondo, con variacion de la hora del dia.
- Resolucion nativa de 384 x 384 con muestreo en 8 pasos y seed reproducible (seed 13).
- Ejecucion 100% local en dispositivo mediante WebGPU y memoria de trabajo limitada.
- Pipeline de tres componentes: modelo de imagen Q4_K, codificador de texto Q4_K_M y decodificador safetensors.
- Compatibilidad con endpoints (etiqueta endpoints_compatible del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, thinking mode ni soporte multilingue explicito.

## Casos de uso

- Prototipado de escenas de producto en local: el modelo permite describir con un prompt un objeto sobre una superficie reflectante con horizonte al fondo, lo que resulta adecuado para previsualizar composiciones de still life sin depender de servicios en la nube.
- Generacion de miniaturas y assets a 384 x 384: la resolucion nativa y los 8 pasos de muestreo reducen el coste de inferencia, util para lotes de imagenes pequenas en aplicaciones de escritorio o web con WebGPU.
- Flujos de trabajo reproducibles: la receta de referencia, la seed 13 y los checksums SHA-256 permiten auditar y repetir exactamente una generacion, algo util en equipos que necesitan trazabilidad de assets generados.
- Aplicaciones offline en dispositivo: al ejecutarse en el navegador con WebGPU y alrededor de 7,98 GB de huella, encaja en herramientas de creacion local que no pueden enviar prompts a servidores externos.
- Iteracion controlada de composiciones: la recomendacion de cambiar un solo detalle del prompt cada vez facilita ajustes incrementales de iluminacion, hora del dia o materiales en una escena ya validada.
- Integracion en pipelines de generacion de imagenes con Comfy-Org/z_image_turbo: al compartir decodificador y derivar de ese modelo base, puede insertarse en entornos que ya usan el autoencoder compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de disco: 7,98 GB antes de reutilizar el decodificador compartido (5,15 GB del modelo de imagen Q4_K, 2,50 GB del codificador de texto Q4_K_M y 336 MB del decodificador ae.safetensors).
- VRAM estimada para inferencia: no disponible de forma explicita; la huella total de los tres componentes cuantizados mas el decodificador es de 7,98 GB, por lo que se requiere memoria de trabajo suficiente para el modelo y las imagenes intermedias.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que se necesita un dispositivo WebGPU compatible y memoria de trabajo suficiente.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; al requerir WebGPU, se orienta a GPUs de consumo compatibles con esa API, sin lista de modelos concretos.
- Opciones de despliegue: aplicacion LATΞNT (ruta Models -> Images -> Dusk, con descarga integrada o importacion manual de los tres archivos); los GGUF son compatibles con el ecosistema GGUF, aunque no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LATENT-Dusk (OpenLatentLab) | 4.022.468.096 (metadatos Hub) | no disponible | 384 x 384, 8 pasos | creativeml-openrail-m (imagen y codificador), Apache 2.0 (decodificador y receta) | GGUF + safetensors en Hugging Face |
| Comfy-Org/z_image_turbo (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |
| gimly13/z-image-solordz-v2-gguf (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |
| SoLordZ ZIT/ZIB/Krea2 8steps (origen) | no disponible | no disponible | 8 pasos | no disponible | Civitai |

Los modelos comparables disponibles son los propios modelos base y la fuente original SoLordZ; no se dispone de datos de parametros, contexto ni rendimiento para ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos ni evaluaciones de calidad o seguridad del modelo.
- Riesgo de alucinacion visual: la propia model card advierte de que las imagenes generadas pueden contener errores o contenido inesperado.
- Reproducibilidad variable: diferentes navegadores y GPUs pueden producir pixeles distintos con la misma seed.
- Resolucion limitada a 384 x 384 nativos; no se documenta soporte para resoluciones superiores.
- Idiomas soportados no disponibles; solo se documenta un prompt positivo en ingles como ejemplo.
- Licencia CreativeML Open RAIL-M con restricciones de uso (parrafo 5 y Anexo A): obliga a cumplir las restricciones de uso, exigir a los usuarios derivados que las respeten e incluir licencia y atribucion al redistribuir. Es necesario revisar los terminos adicionales de los creadores originales para uso comercial.
- Esta edicion gratuita no concede derechos adicionales para vender los pesos ni las salidas.
- Dependencia de componentes emparejados: el codificador de texto de Dusk no debe mezclarse con el de Glass; el decodificador si es compartido.
- Requiere dispositivo con WebGPU compatible y memoria de trabajo suficiente; en entornos sin WebGPU no se describe via de ejecucion.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado el 2026-12-31, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLatentLab/LATENT-Dusk
- Organizacion en Hugging Face: https://huggingface.co/OpenLatentLab
- Modelos en OpenLatent: https://openlatent.net/app/#models
- Documentacion de OpenLatent: https://openlatent.net/docs
- Modelo base GGUF (gimly13): https://huggingface.co/gimly13/z-image-solordz-v2-gguf
- Modelo base (Comfy-Org): https://huggingface.co/Comfy-Org/z_image_turbo
- Fuente SoLordZ en Civitai: https://civitai.com/models/2644869/solordz-zitzibkrea2-8steps?modelVersionId=2988545
- Fuente Triple_Headed_Monkey en Civitai: https://civitai.com/models/2650573/thmuncz-imagete?modelVersionId=2976257
- Imagen de referencia: https://raw.githubusercontent.com/OpenLatentLab/latent/main/assets/origami-crane.png
