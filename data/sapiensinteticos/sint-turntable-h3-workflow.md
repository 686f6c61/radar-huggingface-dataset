# Sapiensinteticos/Sint-Turntable-H3-Workflow

## Resumen

Sint-Turntable-H3-Workflow es un repositorio publicado por Sapiensinteticos que contiene un flujo de trabajo (workflow) para ComfyUI orientado a la generacion de videos turntable de 360 grados a partir de una imagen fija, pensado para producir hojas de personaje y assets 3D para videojuegos. El pipeline declarado en Hugging Face es image-to-video y la libreria asociada es minimax-h3, lo que indica que el workflow se construye sobre el modelo MiniMax H3 de generacion de video.

No se trata de un modelo de pesos abiertos, sino de un paquete de configuracion y prompts de referencia con ejemplos de salida (videos MP4 y una imagen JPEG) que ilustran el resultado esperado. El repositorio ocupa 0,0 GB, lo que confirma que no incluye pesos del modelo subyacente.

Su relevancia es practica: estandariza prompts muy detallados (descripcion multimodal integrada, camara fija, rotacion constante de 360 grados, fondo gris uniforme, iluminacion de estudio) para que el modelo de video genere rotaciones limpias y rigidas, algo dificil de obtener con prompts genericos. Es util para estudios de videojuegos que necesitan turntables consistentes de assets y personajes sin montar un pipeline propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (workflow para ComfyUI sobre minimax-h3; el modelo subyacente no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sint-fyi-model-license (campo `license: other`, enlace a LICENSE.md en el repo) |
| Formato de pesos | no disponible (el repo contiene 0,0 GB; no se distribuyen pesos) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente. El repositorio es un workflow de ComfyUI etiquetado con `minimax-h3`, `image-to-video`, `turntable` y `360-spin`, y el pipeline declarado en Hugging Face es image-to-video. Los ejemplos de la model card muestran clips de 5 segundos con una unica toma continua.

Los prompts de ejemplo siguen una plantilla muy estructurada: descripcion multimodal integrada con marcas de tiempo (1,25 s perfil izquierdo, 2,5 s espalda, 3,75 s perfil derecho, 5 s frontal), camara bloqueada en tripode, objeto rigido sin deformaciones, fondo gris uniforme, luz de estudio suave y paisaje sonoro de sala silenciosa ("Quiet studio room tone"). Esta plantilla es el principal aporte tecnico del repositorio: codifica en lenguaje natural las restricciones necesarias para obtener una rotacion completa y constante.

No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones del modelo base.

## Capacidades

- Generacion de video image-to-video a partir de una imagen fija (primer fotograma).
- Produccion de turntables de 360 grados en una sola toma continua de 5 segundos.
- Control fino de la rotacion mediante prompt: velocidad constante, una vuelta completa, sin pausas ni cambios de direccion.
- Preservacion de rigidez del objeto: tapa cerrada, paneles y accesorios sin deformaciones.
- Consistencia de camara: encuadre fijo, objeto centrado y del mismo tamano.
- Fondos de estudio uniformes (gris medio) e iluminacion suave.
- Soporte de audio descrito en el prompt (sala silenciosa; musica no diegetica desactivada).
- Casos de ejemplo con assets 3D estilizados (caja de botin, cofre del tesoro, robot companero) y un personaje (mujer exploradora en pose A).
- Soporte de hoja de personaje (`character-sheet`) y assets de videojuego (`game-asset`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Turntables de assets para portafolio o catalogo: a partir de un render del asset se genera un video de 360 grados uniforme que sirve para presentar el modelo en tiendas de assets o pitches, gracias a la plantilla de prompt que fija camara y velocidad.
- Hojas de personaje para produccion: el ejemplo de la mujer exploradora muestra como convertir un render en pose A en una rotacion completa que ensena espalda, carcaj y capa, util para revisiones de arte y documentacion de personajes.
- Prototipado rapido en gamedev: generar vistas rotatorias de props (cofres, cajas, robots) antes de invertir en modelado o texturizado definitivo, usando el workflow como plantilla reproducible en ComfyUI.
- Referencia para artistas 3D: los videos de 360 grados sirven como guia de rotacion o para comprobar siluetas y proporciones desde todos los angulos.
- Material promocional para redes y trailers: clips de 5 segundos con fondo neutro e iluminacion uniforme que se integran facilmente en videos de anuncio o fichas de producto.
- Validacion de consistencia de assets: el requisito de objeto rigido permite comprobar si un asset mantiene detalles (cerraduras, numeros, rejillas) en todas las vistas antes de exportarlo al motor.
- Automatizacion en lote dentro de ComfyUI: al ser un workflow, puede encadenarse con nodos de carga de imagenes y exportacion para procesar varios assets por lotes con el mismo prompt base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No disponible: el repositorio no incluye pesos (0,0 GB) ni especifica requisitos de VRAM.
- Los requisitos reales dependen del modelo subyacente MiniMax H3 y de la configuracion de ComfyUI, datos no incluidos en la informacion proporcionada.
- No se puede confirmar si cabe en GPU de consumo (RTX 4090, etc.) ni que GPUs de datacenter (A100, H100) son necesarias.
- Opciones de despliegue: ComfyUI es el entorno previsto segun las etiquetas del repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Sint-Turntable-H3-Workflow | Modelos de image-to-video genericos | Workflows de turntable hechos a medida |
|---|---|---|---|
| Tipo | Workflow de ComfyUI con prompts de referencia | Modelos con pesos (p. ej. pipelines image-to-video) | Configuraciones propias no publicadas |
| Parametros | no disponible | no disponible en la informacion | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | sin benchmarks publicados | sin datos en la informacion | sin datos en la informacion |
| Licencia | sint-fyi-model-license | variable | variable |
| Disponibilidad | Repositorio publico en Hugging Face, 0 descargas, 1 like | amplia | no publica |

No se dispone de datos de benchmarks ni de modelos comparables concretos en la informacion proporcionada; la comparativa se limita a la naturaleza del artefacto (workflow frente a modelo con pesos).

## Limitaciones y advertencias

- No es un modelo con pesos: no se puede ejecutar por si solo; requiere MiniMax H3 y ComfyUI configurados.
- La licencia `sint-fyi-model-license` es personalizada (`license: other`) y su texto esta en LICENSE.md; no se ha verificado si permite uso comercial, por lo que debe revisarse antes de produccion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo subyacente.
- Los prompts de ejemplo estan en ingles y muy especializados (duracion fija de 5 segundos, una vuelta completa); desviarse de la plantilla puede degradar la consistencia de la rotacion.
- El repositorio tiene 0 descargas y 1 like, sin historial de uso ni validacion de la comunidad.
- Los ejemplos muestran objetos rigidos; no hay evidencia de buen comportamiento con objetos deformables, telas en movimiento o personajes animados.
- El workflow depende de una version concreta de ComfyUI y del modelo MiniMax H3; cambios de version pueden romper la reproducibilidad.
- No se documenta el proceso de entrenamiento ni la procedencia de los datos, lo que limita evaluar riesgos de derechos de autor en las salidas.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Sint-Turntable-H3-Workflow
- Licencia: LICENSE.md en el repositorio (https://huggingface.co/Sapiensinteticos/Sint-Turntable-H3-Workflow/blob/main/LICENSE.md)
- Ejemplos de salida citados en la model card: media/01.mp4, media/02.mp4, media/03.mp4, media/04.jpeg
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
