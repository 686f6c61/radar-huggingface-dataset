# NTRanch/Wan2.1-T2V-1.3B-Diffusers

## Resumen

Wan2.1-T2V-1.3B-Diffusers es un modelo de generacion de video a partir de texto (text-to-video) desarrollado originalmente por Wan-AI (Alibaba) y publicado bajo licencia Apache 2.0. Este repositorio concreto, alojado por el usuario NTRanch, es un espejo sin modificaciones del release original, creado con fines de archivo y re-descarga. Los pesos son byte-identicos al repositorio upstream, verificados mediante hashes LFS.

El modelo forma parte de la familia Wan2.1, orientada a la sintesis de video. La variante de 1.300 millones de parametros es la mas ligera de la familia, pensada para reducir los requisitos de computo frente a las versiones de mayor tamano. Se distribuye en formato diffusers y safetensors, lo que facilita su integracion en pipelines de la libreria Diffusers de Hugging Face.

Su relevancia radica en ser una opcion de generacion de video open source con licencia permisiva, lo que permite uso comercial y adaptacion. Al tratarse de un espejo, no aporta cambios tecnicos respecto al original; toda la documentacion tecnica, benchmarks y detalles de entrenamiento deben consultarse en la model card del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de video, segun la familia Wan2.1) |
| Parametros totales | no disponible (el identificador indica 1.3B; el recuento no esta verificado) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. Por el identificador y la libreria declarada (diffusers), se trata de un modelo de difusion para generacion de video texto-a-video, integrable mediante `WanPipeline`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO u otras fases de ajuste.

Este repositorio es un espejo sin modificaciones del release upstream `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` (revision 0fad780a534b6463e45facd96134c9f345acfa5b). No se han introducido cambios en los pesos ni en la configuracion; los ficheros se verificaron por sha256 contra los hashes LFS publicados por el autor original. Cualquier innovacion tecnica (atencion, decodificacion, esquema de difusion) debe consultarse en la documentacion de Wan-AI.

## Capacidades

- Generacion de video a partir de descripciones textuales (text-to-video).
- Integracion con la libreria Diffusers mediante `WanPipeline`.
- Carga de pesos en formato safetensors.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, ya que no es un modelo de lenguaje.
- No se documentan capacidades de vision, audio ni modos especiales en la informacion disponible.

## Casos de uso

- Generacion de clips de video para prototipado creativo: el modelo permite convertir descripciones textuales en video, util para equipos de diseno que necesitan bocetos animados rapidos sin produccion manual.
- Creacion de contenido para redes sociales: permite generar clips cortos a partir de guiones textuales, reduciendo el coste de produccion inicial.
- Investigacion en generacion de video: al ser open source y de menor tamano (1.3B), sirve como base para experimentacion academica y fine-tuning sobre nuevos datasets.
- Previsualizacion de storyboards: guionistas y directores pueden transformar descripciones de escenas en video preliminar para validar ideas antes de rodar.
- Aumento de datos sinteticos: generacion de clips para entrenar otros modelos de vision por computador, como detectores de accion o segmentadores de video.
- Demostraciones y materiales educativos: produccion de video explicativo a partir de texto para cursos o presentaciones, con coste de computo contenido frente a variantes mayores de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 28,9 GB, pero no debe inferirse VRAM directamente de ese dato.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Diffusers (pipeline `WanPipeline`); no se documentan otras opciones como vLLM, llama.cpp u Ollama (no aplicables a un modelo de difusion de video).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Al ser un espejo sin modificaciones, no existe soporte ni mantenimiento por parte de NTRanch; las actualizaciones y correcciones deben buscarse en el repositorio upstream de Wan-AI.
- No se documentan sesgos conocidos, pero los modelos de difusion pueden reflejar sesgos presentes en sus datos de entrenamiento (no verificable con la informacion disponible).
- Riesgo de alucinacion visual: la generacion texto-a-video puede producir contenido incoherente o no fiel al prompt; no se dispone de evaluaciones al respecto.
- Limitaciones de idioma: no se especifican los idiomas soportados en los prompts.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda conservar los avisos de licencia y atribucion al autor original (Wan-AI / Alibaba).
- No se dispone de informacion sobre limites de resolucion, duracion de clip ni requisitos de memoria para produccion.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/Wan2.1-T2V-1.3B-Diffusers
- Repositorio upstream: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
