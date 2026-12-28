# tqliu/Light-X

## Resumen

Light-X es un modelo de generacion de video 4D desarrollado por Tianqi Liu y colaboradores (entre ellos investigadores de universidades y laboratorios, con publicacion en ICLR 2026) que resuelve un problema especifico: la renderizacion generativa de video con control simultaneo de camara e iluminacion. A diferencia de los modelos de video que solo permiten cambiar la camara o solo la iluminacion, Light-X permite editar el video de forma condicionada por texto o por una imagen de fondo, alterando tanto el punto de vista como la iluminacion de la escena.

El modelo se distribuye en el Hub con 5.772.826.176 parametros totales y un tamano de repositorio de 23,1 GB en formato safetensors, con libreria diffusers. Su pipeline combina edicion de video y sintesis de vistas controlables, lo que lo situa en la interseccion entre difusion de video y renderizacion neural 4D.

Su relevancia actual radica en que aborda dos de los controles mas dificiles de la generacion de video: la coherencia 4D (geometria y movimiento persistentes entre vistas) y el relighting fisicamente plausible, dos requisitos habituales en produccion audiovisual, videojuegos y edicion profesional. El modelo esta asociado al preprint arXiv:2512.05115 y a una pagina de proyecto con demos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion y edicion de video (familia diffusers); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 5.772.826.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors completos) |
| Idiomas soportados | no disponible (condicionamiento por texto; idioma no especificado) |
| Licencia | Other (license_name: license), enlace a LICENSE en el repositorio de GitHub |
| Formato de pesos | safetensors (libreria diffusers; tamano del repo 23,1 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de backbone, mecanismo de atencion, compresion temporal o representacion 4D concreta). El modelo se presenta como un sistema de difusion integrado en la libreria diffusers, con pesos preentrenados que soportan relighting de video condicionado por texto y por imagen de fondo, asi como sintesis de vistas controlables. Por los tags y la descripcion del paper, combina control de camara e iluminacion en un unico modelo generativo 4D.

No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se describen innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.) en la model card mas alla del propio control conjunto de camara e iluminacion, que constituye la aportacion principal declarada. Para detalles de arquitectura y entrenamiento hay que remitirse al paper (arXiv:2512.05115, ICLR 2026).

## Capacidades

- Generacion de video condicionada por texto.
- Relighting de video: cambio controlado de la iluminacion de una escena manteniendo su contenido.
- Sintesis de vistas controlables: modificacion del punto de vista de camara con coherencia 4D.
- Edicion de video condicionada por imagen de fondo (background-image conditioned).
- Control conjunto de camara e iluminacion en una misma generacion.
- Representacion 4D de la escena (coherencia geometrica y temporal entre vistas).
- Capacidades multilingues no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Postproduccion audiovisual: cambiar la iluminacion de un plano grabado sin regrabar, usando texto o una imagen de fondo como referencia, gracias a la capacidad de relighting condicionado del modelo.
- Previsualizacion de planos: generar variantes de camara de una escena para elegir el encuadre antes de rodar, gracias a la sintesis de vistas controlables.
- Videojuegos y entornos interactivos: crear vistas alternativas coherentes en el tiempo de una escena dinamica aprovechando la representacion 4D.
- Efectos visuales: ajustar iluminacion y angulo de camara de material de archivo para integrarlo en una secuencia nueva.
- Generacion de contenido publicitario: producir multiples versiones de un mismo anuncio con diferente iluminacion y encuadre a partir de una imagen de fondo.
- Investigacion en vision por computador: punto de partida preentrenado para experimentos de renderizacion neural 4D y edicion de video controlable, con pesos disponibles en safetensors bajo diffusers.
- Prototipado rapido de escenas: convertir texto e imagen de fondo en clips con control de camara e iluminacion para validar conceptos antes de una produccion mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos completos suman 5.772.826.176 parametros (repo de 23,1 GB), lo que sugiere un modelo denso o mixto de gran tamano; no hay datos de cuantizaciones oficiales.
- VRAM estimada: no disponible en la informacion proporcionada. A modo orientativo, un modelo de este tamano en precision completa (16 bits) requiere del orden de 11-12 GB solo para pesos, a lo que habria que sumar el coste de activaciones y del bucle de difusion de video, que puede elevar los requisitos sustancialmente; no es un dato confirmado por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar despliegue en GPU de datacenter (A100, H100) para inferencia holgada, aunque el modelo podria ejecutarse en GPU de consumo con suficiente VRAM; no hay confirmacion oficial.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: integracion via libreria diffusers; no consta soporte confirmado de vLLM, llama.cpp, Ollama o TGI (modelos de difusion de video no suelen usar esos runners).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de comparativa en la informacion disponible. No se proporcionan modelos de referencia, cifras de rendimiento ni parametros de alternativas, por lo que no es posible establecer una comparativa fundamentada sin inventar datos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre sesgos del modelo.
- Riesgo de alucinacion: no disponible; como modelo generativo de video, cabe esperar inconsistencias temporales o geometricas, pero no hay evaluacion publicada en la informacion disponible.
- Limitaciones de contexto o idioma: la condicion por texto no especifica idiomas soportados; capacidad multilingue no confirmada.
- Restricciones de licencia: la licencia es "other" (license_name: license) con enlace a LICENSE en GitHub; es imprescindible revisar ese archivo antes de cualquier uso comercial, ya que no se detallan los terminos en la model card.
- Es un modelo de investigacion con 317 descargas y 7 likes; no hay garantia de mantenimiento ni soporte.
- Cualquier uso en produccion deberia validar la calidad de la coherencia 4D y del relighting en el caso concreto, ya que no se publican benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/tqliu/Light-X
- Paper: https://arxiv.org/abs/2512.05115
- Pagina de proyecto: https://lightx-ai.github.io/
- Repositorio GitHub: https://github.com/TQTQliu/Light-X
- Licencia: https://github.com/TQTQliu/Light-X/blob/master/LICENSE
