# t8star/Comfy-SenseNova-Realita

## Resumen

Comfy-SenseNova-Realita es un espejo de pesos publicado por el usuario t8star que empaqueta el modelo SenseNova-Realita V1.0 de SenseNova en formatos listos para usar con nodos nativos de ComfyUI y con la aplicacion Realita Studio. El modelo resuelve la generacion de video con audio sincronizado a partir de imagen, texto o audio de referencia, incluyendo conduccion por grabacion de voz y clonacion de timbre de referencia. El repositorio conserva los nombres de fichero y directorios originales de SenseNova y de LightX2V, y ofrece cinco precisiones distintas (Q4_0, Q6_K, Q8_0, FP8 y BF16) para adaptarse a distintos presupuestos de VRAM.

El pipeline declarado en el Hub es image-to-video, con soporte adicional de audio-to-video segun las etiquetas del repositorio. Los metadatos del Hub indican 33.122.992.896 parametros de pesos completos y un tamano de repositorio de 366,7 GB, coherente con almacenar simultaneamente todas las precisiones. El modelo base es SenseNova-Realita-V1.0, con variantes cuantizadas publicadas por LightX2V en GGUF y FP8. La licencia aplicada es la MiniMax H3 Community License Agreement, con restricciones territoriales explicitas.

La relevancia de este repositorio es practica: elimina la necesidad de solicitar acceso y de recomponer ficheros dispersos, y permite descargar una unica precision mediante un script (`install_models.py`) con el comando `--source t8star --precision Q4_0`. Para quienes despliegan generacion de video con audio en local sobre ComfyUI, es un punto de entrada directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de video con audio; pipeline diffusers image-to-video) |
| Parametros totales | 33.122.992.896 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (41,12 GB), Q6_K (59,50 GB), Q8_0 (70,66 GB), FP8 (67,01 GB), BF16 (144,05 GB) |
| Idiomas soportados | zh, en |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors, GGUF, FP8, BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: no se especifica si emplea un transformer de difusion, un esquema hibrido o un DiT con modulos de audio, ni se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo que si se deduce de los metadatos y de la model card es que se trata de un modelo de generacion de video condicionado por imagen, texto y audio, con un VAE de audio separado y un codificador de texto cuyo decimocuarto fragmento (`text encoder shard 14`) es necesario incluso al usar formatos cuantizados.

El repositorio es un espejo de terceros, no un entrenamiento nuevo: conserva los ficheros y nombres de directorio publicados por SenseNova y por LightX2V. La innovacion tecnica destacable es la disponibilidad de cuantizaciones GGUF (Q4_0, Q6_K, Q8_0) junto a FP8 y BF16, lo que permite ejecutar el mismo modelo en tarjetas consumer mediante Q4_0 y escalar a precision completa en entornos con mas VRAM. La model card recomienda empezar con Q4_0 para hacer pruebas de concepto antes de descargar precisiones mayores.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con audio integrado.
- Generacion de video a partir de texto con audio (text-to-video con audio, segun la descripcion de la model card).
- Audio-to-video: conduccion del video mediante una grabacion de voz.
- Clonacion o referencia de timbre de voz para el audio generado.
- Soporte de dos idiomas: chino (zh) e ingles (en).
- Integracion con nodos nativos de ComfyUI y con la aplicacion Realita Studio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje conversacional).
- Modo thinking: no disponible.
- Vision: no disponible como capacidad independiente; la entrada visual es la imagen de condicionamiento del pipeline.

## Casos de uso

- Prototipado rapido de video con audio en ComfyUI: descargar la precision Q4_0 (41,12 GB) y ejecutar el flujo image-to-video con nodos nativos para validar ideas antes de invertir en precisiones mayores.
- Doblaje y locucion automatizada de clips: usar la capacidad audio-to-video para conducir la generacion con una grabacion de voz y obtener un video cuyo audio y movimiento quedan alineados con la locucion.
- Clonacion de timbre para contenido en chino o ingles: emplear la referencia de voz para generar narraciones con un timbre concreto en produccion de video divulgativo o formatos cortos.
- Generacion de video a partir de texto con audio para redes sociales: producir clips breves con narracion sincronizada sin pasar por un pipeline separado de TTS y montaje.
- Flujos de trabajo en Realita Studio: desplegar los pesos en la carpeta `models` de la aplicacion de escritorio para generar video con audio desde una interfaz grafica, sin configurar ComfyUI manualmente.
- Evaluacion comparativa de cuantizaciones: el repositorio permite descargar Q4_0, Q6_K, Q8_0, FP8 y BF16 del mismo modelo para medir el impacto de la cuantizacion en calidad visual y de audio en un caso de uso concreto.
- Integracion en pipelines de generacion de contenido con control de coste: elegir Q6_K (59,50 GB) o Q8_0 (70,66 GB) cuando la calidad de Q4_0 no sea suficiente pero no se disponga de VRAM para BF16 (144,05 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, los tamanos de descarga por precision son Q4_0 41,12 GB, Q6_K 59,50 GB, Q8_0 70,66 GB, FP8 67,01 GB y BF16 144,05 GB; la VRAM necesaria sera al menos del orden del tamano de los pesos mas las activaciones y el VAE de audio, que la informacion disponible no cuantifica.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos, Q4_0 y Q6_K son las unicas precisiones plausibles en GPU consumer de gama alta, mientras que FP8 y BF16 requieren aceleradores de centro de datos.
- Cabe en GPU consumer: Q4_0 (41,12 GB) es la opcion indicada por el autor para empezar; el resto de precisiones supera la VRAM de tarjetas consumer habituales.
- Opciones de despliegue: nodos nativos de ComfyUI, aplicacion Realita Studio y el script `install_models.py` del repositorio de nodos; el pipeline declarado en el Hub es diffusers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy-SenseNova-Realita (este repo) | 33.122.992.896 | no disponible | safetensors, GGUF, FP8, BF16 | MiniMax H3 Community License | Descarga directa sin solicitud |
| SenseNova-Realita-V1.0 (base) | no disponible | no disponible | no disponible | no disponible | Repositorio upstream de SenseNova |
| SenseNova-Realita-V1.0-GGUF (LightX2V) | no disponible | no disponible | GGUF | no disponible | Repositorio upstream de LightX2V |
| SenseNova-Realita-V1.0-FP8 (LightX2V) | no disponible | no disponible | FP8 | no disponible | Repositorio upstream de LightX2V |

Los tres modelos comparados son las fuentes directas del espejo, por lo que no constituyen alternativas independientes sino el mismo modelo en distintos empaquetados. No se dispone de informacion sobre otros modelos de generacion de video con audio comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion territorial de licencia: la MiniMax H3 Community License, incluida la seccion V y el anexo A, excluye de territorio licenciado a la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos. El uso o la redistribucion en esas jurisdicciones queda fuera de los terminos.
- Uso de imagen y voz: la licencia exige utilizar unicamente retratos y voces sobre los que se tenga derecho, y etiquetar de forma explicita el contenido generado por IA cuando se publique.
- El repositorio es un espejo de terceros (t8star), no la publicacion oficial de SenseNova; conviene verificar la integridad de los ficheros frente a los repositorios upstream.
- Las cuantizaciones GGUF requieren igualmente los ficheros base: configuracion, tokenizadores, VAE de audio y el fragmento 14 del codificador de texto. Descargar solo el fichero cuantizado no es suficiente.
- El repositorio ocupa 366,7 GB en total porque almacena todas las precisiones; hay que seleccionar una unica precision con `--precision` para no descargar el conjunto completo.
- Idiomas limitados a zh y en; no se documenta soporte para castellano ni para otros idiomas.
- No hay datos publicados de sesgos, tasa de alucinacion visual ni evaluaciones de calidad; no se han publicado benchmarks en la informacion disponible.
- La model card incluye enlaces de API y aplicaciones online con parametros de referido; no afectan al uso del modelo pero conviene tenerlos en cuenta al evaluar las recomendaciones del autor.
- Riesgo de alucinacion: no disponible como dato especifico; en generacion de video con audio el riesgo se traslada a artefactos visuales y desincronizacion labial, que no se cuantifican en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/Comfy-SenseNova-Realita
- Modelo base SenseNova: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Variante GGUF de LightX2V: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF
- Variante FP8 de LightX2V: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-FP8
- Repositorio de nodos ComfyUI: https://github.com/T8mars/Comfyui-SenseNova-Realita-T8
- Guia en chino: https://github.com/T8mars/Comfyui-SenseNova-Realita-T8/blob/main/README.md
- Guia en ingles: https://github.com/T8mars/Comfyui-SenseNova-Realita-T8/blob/main/README.en.md
- Issues del repositorio de nodos: https://github.com/T8mars/Comfyui-SenseNova-Realita-T8/issues
- Licencia MiniMax H3 Community License: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Perfil del autor en Hugging Face: https://huggingface.co/t8star
- Catalog.json con manifiesto de ficheros: https://huggingface.co/t8star/Comfy-SenseNova-Realita/blob/main/catalog.json
- Bilibili del autor: https://space.bilibili.com/385085361
- YouTube del autor: https://www.youtube.com/@T8star-Aix/
- API (con parametro de referido): https://api.seedance.nz/sign-up?aff=5f4w
- Galeria gratuita: https://www.openzhenzhen.com
- Aplicacion online (con codigo de invitacion): https://www.runninghub.ai/zh-cn/user-center/1907375370302308353/userPost?inviteCode=rh-v1121
- Paquete integrado de ComfyUI: https://pan.quark.cn/s/264edb7e36bd
