# zenlm/zen-world

## Resumen

Zen World (`zenlm/zen-world`) es un modelo de generacion de video (text-to-video) y modelado del mundo, publicado bajo el paraguas de Zen LM y co-desarrollado por Hanzo AI, Inc. (San Francisco) y la Zoo Labs Foundation, una organizacion sin animo de lucro 501(c)(3). El checkpoint forma parte de la suite multimodal de Zen LM y se distribuye como pesos abiertos bajo licencia Apache-2.0.

Con aproximadamente 14.290 millones de parametros (segun los metadatos del Hub) y un repositorio de 69,1 GB, el modelo se enmarca en la categoria de generadores de video de gran escala. Su relevancia actual radica en que combina una licencia permisiva (Apache-2.0) con pesos descargables y compatibilidad con la libreria `diffusers`, lo que facilita la integracion en pipelines locales sin depender de API propietarias.

La model card es de caracter organizativo y no documenta detalles tecnicos de arquitectura, datos de entrenamiento ni resultados de benchmarks; toda la informacion tecnica disponible proviene de los metadatos del Hub y de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (difusion orientada a video, compatible con `diffusers`) |
| Parametros totales | 14.288.491.584 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo generativo de video; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (repositorio de 69,1 GB; libreria `diffusers`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los metadatos indican que se trata de un checkpoint de generacion de video y modelado del mundo con pipeline `text-to-video`, cargable mediante `diffusers`. El numero total de parametros es de aproximadamente 14,29 mil millones, y el repositorio ocupa 69,1 GB, lo que sugiere pesos en precision alta (probablemente bfloat16 o fp16) junto con componentes auxiliares propios de un pipeline de difusion para video (encoder de texto, VAE o decodificador temporal, segun el caso), aunque la model card no los desglosa.

No se han publicado en la informacion disponible datos sobre el numero de tokens o clips de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La model card se limita a la descripcion organizativa, la licencia y un ejemplo de descarga mediante `huggingface_hub.snapshot_download`.

## Capacidades

- Generacion de video a partir de texto en ingles (pipeline `text-to-video`).
- Modelado del mundo: el autor enmarca el checkpoint en una coleccion especifica de "world modeling".
- Integracion con `diffusers`, lo que permite su uso mediante las clases de pipeline de la libreria.
- Carga de pesos en formato `safetensors` mediante `huggingface_hub`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el metadato `language`.
- Modo "thinking", vision o audio: no disponible (la modalidad es generacion de video).

## Casos de uso

- Prototipado de contenido audiovisual para marketing: generar clips cortos a partir de descripciones textuales en un entorno local, aprovechando los pesos abiertos para iterar sin coste por llamada de API.
- Investigacion en modelado del mundo: usar el checkpoint como base para experimentos academicos sobre generacion de video condicionada por texto, dado que la licencia Apache-2.0 permite redistribucion y modificacion.
- Generacion de material de previsualizacion en pipelines de diseno grafico: integracion via `diffusers` en scripts que producen storyboards o videos de concepto a partir de guiones.
- Fine-tuning o adaptacion (LoRA) para dominios especificos: al publicarse pesos completos en `safetensors`, es viable entrenar adaptadores sobre un dataset propio (por ejemplo, planos de producto o escenas de interiores).
- Creacion de b-roll y transiciones para editores de video: generacion bajo demanda de clips de apoyo sin depender de stock multimedia.
- Demostraciones y evaluaciones comparativas de generacion de video: emplear el modelo como referencia en benchmarks internos frente a alternativas de codigo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano del checkpoint (14,29 mil millones de parametros, 69,1 GB en el repositorio), se preve un uso elevado de memoria; en precision bfloat16 los pesos solos rondarian los 28-30 GB, a lo que hay que sumar los componentes auxiliares del pipeline de difusion y las activaciones durante la generacion de frames. En cuantizacion de 8 bits podria reducirse aproximadamente a la mitad, y a 4 bits a un cuarto, pero el autor no publica configuraciones soportadas de cuantizacion.
- GPU recomendadas: no disponible. Por volumen de memoria, serian necesarias GPU de centros de datos como A100 80 GB, H100 80 GB o L40S 48 GB para ejecucion comoda en precision alta, segun las estimaciones anteriores.
- GPU de consumo: cabe en consumer GPU solo con cuantizacion agresiva o descarga parcial a CPU; no hay datos oficiales que confirmen compatibilidad con RTX 4090 (24 GB) en precision completa.
- Opciones de despliegue: `diffusers` (soportado de forma explicita segun los metadatos) y descarga con `huggingface_hub`. Otros runners (vLLM, llama.cpp, Ollama, TGI) no estan orientados a modelos de difusion de video y no se documentan como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la informacion disponible. No obstante, atendiendo a la categoria (generacion de video de codigo abierto con licencia permisiva) y al tamano (aprox. 14 mil millones de parametros), las categorias de referencia habituales serian modelos text-to-video abiertos de gran escala; sin embargo, no se dispone de especificaciones verificadas de esos modelos en la informacion proporcionada para construir una tabla con datos fiables.

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen-world | 14.288.491.584 | No disponible | No disponible | Apache-2.0 | Hugging Face (pesos abiertos) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion visual: no evaluado en la informacion disponible; en modelos generativos de video es habitual la aparicion de artefactos o incoherencias temporales, pero no hay datos especificos del autor.
- Idioma: el modelo esta etiquetado unicamente para ingles (`en`); el rendimiento con prompts en castellano no esta verificado.
- Licencia: Apache-2.0 permite uso comercial y modificacion, pero el repositorio incluye un fichero `NOTICE` que conviene revisar para cumplir con las obligaciones de atribucion.
- Caveats para produccion: la model card carece de guia de inferencia (resolucion, numero de frames, sampler, guidance scale), por lo que habra que consultar el codigo de `diffusers` o la configuracion del repositorio; estas ausencias dificultan reproducir resultados.
- Tamano del repositorio: 69,1 GB implica requisitos significativos de almacenamiento y ancho de banda en la descarga.
- Madurez del proyecto: el repositorio tiene 823 descargas y 1 "like", lo que indica una adopcion muy baja y escasa validacion por parte de la comunidad.
- Documentacion: la model card no aporta informacion sobre evaluacion de seguridad, filtros de contenido ni politicas de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-world
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Coleccion Zen World: https://huggingface.co/collections/zenlm/zen-world-world-modeling
- Perfil de la CEO (Antje Worring): https://www.linkedin.com/in/antje-worring/
- Perfil del Founding CTO (Zach Kelling): https://www.linkedin.com/in/zeekay/
