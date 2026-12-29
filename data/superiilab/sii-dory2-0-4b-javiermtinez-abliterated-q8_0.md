# superiilab/Sii-Dory2.0-4B-javiermtinez-Abliterated-Q8_0

## Resumen

Sii-Dory2.0-4B-javiermtinez-Abliterated-Q8_0 es un paquete de distribucion (denominado "Sii Capsule") publicado por superiilab que permite reconstruir de forma verificable un archivo GGUF cuantizado en Q8_0 del modelo NVIDIA Nemotron-Labs Dory2.0 4B en su variante "abliterated" generada por javiermtinez. No es un modelo entrenado de nuevo: es un contenedor firmado de 179,50 MB que, aplicado sobre una base Q8_0 concreta de niruai, restaura byte a byte un GGUF de 4,39 GB cuya integridad se comprueba con SHA-256.

El modelo subyacente, Dory2.0 4B, procede de la familia Nemotron de NVIDIA y tiene 4.000 millones de parametros en formato GGUF Q8_0, pensado para ejecucion local en Apple Silicon y en equipos con llama.cpp. La variante "abliterated" es una modificacion de pesos orientada a reducir los rechazos del modelo.

Su relevancia radica en la eficiencia de la distribucion: con la base Q8_0 ya descargada, el paquete reduce el peso de la descarga un 95,91 % respecto al GGUF independiente, y aporta verificacion criptografica de la reconstruccion. La ficha documenta tanto el mecanismo de empaquetado como las caracteristicas conocidas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia NVIDIA Nemotron-Labs Dory2.0; el paquete no detalla arquitectura interna) |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (este paquete); la coleccion incluye tambien variantes Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (Q8_0); el paquete se distribuye como archivo .siic mas recibo .siit |

## Arquitectura y entrenamiento

El paquete no proporciona informacion sobre la arquitectura ni sobre el proceso de entrenamiento del modelo base. Por los identificadores disponibles se sabe que el modelo de origen es NVIDIA Nemotron-Labs Dory2.0 4B, con 4.000 millones de parametros, y que la variante sobre la que se trabaja es una version "abliterated" publicada por javiermtinez, tecnica que modifica los pesos para atenuar el comportamiento de rechazo.

El componente tecnico destacable de este repositorio es el mecanismo de "capsule": un archivo .siic de 179.501.547 bytes que, combinado con la base Q8_0 de niruai (4.386.247.392 bytes, SHA-256 135dc9612a8ec0cc9ec32bf7e58b54133abe8c25775ba9402f7ad0b822e6b385), reconstruye el GGUF final de 4.386.247.872 bytes con SHA-256 24310ec44f3585bc79a2bccd576d98ab4f96fd9fe7219d7ad5bfdd3bc994df42. La herramienta Sii Unfold v0.5.1 (macOS sobre Apple Silicon) valida la firma Ed25519 del recibo y el hash del archivo restaurado. El autor reporta 9,42 segundos para una restauracion completa en un M1 Pro, sin contar la descarga.

## Capacidades

- Generacion de texto en local mediante el GGUF restaurado, usando un runtime compatible con Dory2 (se menciona una revision concreta de llama.cpp).
- Ejecucion en Apple Silicon a traves de la aplicacion de chat de Super ii.
- Reconstruccion y verificacion criptografica del archivo original: firma Ed25519 del recibo, comprobacion SHA-256 de la base y del GGUF restaurado.
- Distribucion diferencial: descarga de 179,50 MB frente a 4,39 GB si se dispone de la base correcta.
- Soporte de BitTorrent y espejos adicionales segun la documentacion del paquete.
- Capacidades concretas del modelo base (tool calling, agentes, multilingue, modo de razonamiento) no disponibles en la informacion proporcionada.

## Casos de uso

- Replicacion verificable de un GGUF en produccion: un equipo que necesite desplegar el modelo en varias maquinas puede distribuir el archivo .siic de 179,50 MB y reconstruir el Q8_0 en cada nodo, comprobando el SHA-256 antes de cargarlo en el runtime.
- Ahorro de ancho de banda en flotas de estaciones Apple Silicon: con la base ya presente, cada variante adicional cuesta un 95,91 % menos de descarga, lo que rentabiliza distribuciones internas de varios modelos de la misma familia (se citan cuatro releases Q8_0 que comparten base, con 5,29 GB totales frente a 17,55 GB independientes).
- Cadena de suministro de modelos con trazabilidad: el recibo .siit firmado y la lista publica de recibos verificados permiten a un equipo de seguridad auditar el origen del archivo antes de integrarlo en un pipeline de CI/CD.
- Ejecucion local de un modelo 4B en un Mac: con el GGUF restaurado, un usuario puede abrir el chat local de Super ii para pruebas de generacion de texto sin envio de datos a la nube, siempre que el equipo tenga memoria suficiente.
- Prototipado de variantes "abliterated": el paquete permite mantener el mismo modelo base en disco y cambiar de variante sustituyendo solo la capsula, comodo para experimentar con el comportamiento del modelo sin duplicar gigabytes.
- Archivado a largo plazo: el esquema de capsula mas base, con hashes y firma, reduce el coste de almacenamiento de una coleccion de modelos y conserva la garantia de identidad de cada artefacto.
- Distribucion por red parcial (BitTorrent o espejo): util en entornos donde la descarga directa es lenta o intermitente, ya que el paquete pequeno se reanuda y valida con mas facilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el GGUF restaurado ocupa aproximadamente 4,39 GB; se recomienda margen adicional para la ventana de contexto y el runtime. La documentacion indica que la aplicacion necesita memoria suficiente para ejecutar el modelo completo.
- GPU recomendadas: no disponibles; el flujo documentado esta orientado a Apple Silicon (prueba reportada en M1 Pro).
- Compatibilidad con GPU de consumo: no disponible de forma explicita; los modelos de 4B en Q8_0 suelen caber en GPU con 8 GB o mas de VRAM, pero la informacion disponible no lo confirma para esta variante.
- Despliegue: Sii Unfold v0.5.1 (macOS Apple Silicon) para restaurar; llama.cpp (revision probada enlazada en la model card) para inferencia; tambien se mencionan espejos, descarga directa y BitTorrent para la distribucion.
- Latencia y rendimiento de inferencia: no disponibles. El unico dato de rendimiento es el tiempo de restauracion: 9,42 segundos en un M1 Pro con la base disponible, excluida la descarga.
- Almacenamiento: reservar espacio para la base Q8_0 (4,39 GB), la capsula (179,50 MB) y los archivos temporales durante la reconstruccion.

## Comparativa con modelos similares

| Aspecto | Sii-Dory2.0-4B-javiermtinez-Abliterated-Q8_0 | GGUF independiente (javiermtinez, Q8_0) | Base niruai Dory2.0-4B Q8_0 |
|---|---|---|---|
| Formato | Capsule .siic + recibo .siit | GGUF | GGUF |
| Tamano de descarga | 179,50 MB con base; 4,57 GB si se parte de cero | 4,39 GB | 4,39 GB |
| Verificacion | Firma Ed25519 + SHA-256 | SHA-256 publicado | SHA-256 publicado |
| Plataforma documentada | Sii Unfold en Apple Silicon | Cualquier runtime GGUF con llama.cpp | Cualquier runtime GGUF con llama.cpp |
| Variante del modelo | Abliterated | Abliterated | Base sin modificar |
| Licencia | openmdw-1.1 | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete no contiene los pesos por si mismo: requiere la base Q8_0 exacta de niruai (fijada a un commit concreto) y la herramienta Sii Unfold. Sin ambos no es utilizable.
- Para una primera descarga de un solo modelo, el GGUF independiente es mas pequeno (4,39 GB frente a 4,57 GB del conjunto base + capsula).
- El flujo de restauracion documentado es exclusivo de macOS sobre Apple Silicon; no se mencionan versiones para Linux o Windows.
- La licencia effectiva del modelo base y de la variante abliterated no se detalla en el paquete; la capsula se etiqueta con openmdw-1.1, y conviene revisar los terminos del repositorio original antes de un uso comercial.
- El modelo base es una variante "abliterated", que modifica los pesos para reducir rechazos; esto puede traducirse en una relajacion de las salvaguardas y en un mayor riesgo de salidas inapropiadas en produccion.
- No hay datos sobre sesgos, idiomas soportados, riesgo de alucinacion ni evaluaciones de calidad del modelo base.
- El runtime requiere una revision especifica de llama.cpp para compatibilidad con Dory2; versiones distintas pueden no cargar el GGUF.
- La reproduccion es sensible al espacio en disco y a los archivos temporales; la documentacion advierte de reservar espacio suficiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superiilab/Sii-Dory2.0-4B-javiermtinez-Abliterated-Q8_0
- Pagina de la release y chat local: https://superii.site/models/releases/sii/Dory2.0-4B-javiermtinez-Abliterated-Q8_0
- Modelo base abliterated (javiermtinez): https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF
- Modelo base Q8_0 (niruai): https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Explorador de bases para capsulas: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q8_0
- Coleccion de capsulas Dory2.0: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Revision de llama.cpp probada: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Catalogo BitTorrent: https://superii.site/torrent#Dory2.0-4B-javiermtinez-Abliterated-Q8_0
