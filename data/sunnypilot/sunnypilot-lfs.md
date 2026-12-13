# sunnypilot/sunnypilot-lfs

## Resumen

sunnypilot-lfs es un repositorio de almacenamiento de objetos Git LFS publicado en Hugging Face por el proyecto sunnypilot. No se trata de un modelo de inteligencia artificial: es una infraestructura auxiliar que aloja los ficheros binarios grandes (objetos LFS) referenciados por el repositorio de codigo sunnypilot alojado en GitHub. El directorio `all/<oid>` contiene un fichero puntero de Git LFS por cada objeto, nombrado segun su oid sha256, y es de solo anexado (append-only).

La razon de su existencia es tecnica: Hugging Face recolecta (garbage-collect) los objetos LFS que ningun commit del repositorio de Hugging Face referencia, y los commits que usan estos objetos viven en GitHub, no en Hugging Face. Este repositorio actua, por tanto, como almacen persistente para evitar esa recoleccion y garantizar la disponibilidad de los artefactos binarios del proyecto sunnypilot.

No hay informacion sobre arquitectura de red neuronal, parametros, contexto ni capacidades de inferencia, porque el contenido no es un modelo entrenado. El tamano del repositorio es de 37,9 GB, coherente con un almacen de artefactos binarios. Cualquier evaluacion como modelo de lenguaje carece de sentido con los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un almacen de objetos Git LFS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ficheros puntero de Git LFS (`all/<oid>`, nombrados por sha256) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni codigo de inferencia. Su estructura es un almacen plano de punteros LFS: un fichero por objeto, identificado por su oid sha256, en un directorio de solo anexado. No hay datos de entrenamiento, tokenizador, pesos en safetensors o GGUF, ni proceso de alineacion (RLHF/DPO).

La unica innovacion operativa es el uso de Hugging Face como almacen externo de LFS para un repositorio cuyo historial de commits reside en GitHub, evitando la recoleccion automatica de objetos no referenciados por parte de la plataforma.

## Capacidades

- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- Su funcion es servir artefactos binarios (objetos LFS) al repositorio sunnypilot alojado en GitHub.

## Casos de uso

- Distribucion de artefactos binarios del proyecto sunnypilot: el repositorio permite descargar los objetos LFS referenciados por los commits de GitHub, garantizando que los binarios sigan disponibles aunque Hugging Face ejecute su recoleccion de objetos no referenciados.
- Integracion en pipelines de CI/CD de sunnypilot: los scripts de compilacion o despliegue pueden resolver los punteros LFS contra este almacen para obtener dependencias binarias de gran tamano.
- Archivado a largo plazo de artefactos de build: el caracter append-only del directorio `all/` preserva versiones historicas de objetos sin riesgo de sobrescritura.
- Replicacion y espejo del proyecto: terceros que quieran clonar el repositorio sunnypilot con sus binarios pueden apuntar su configuracion LFS a este almacen.
- Auditoria de integridad: al nombrar cada fichero por su oid sha256, es posible verificar la integridad criptografica de los objetos descargados.
- Recuperacion tras roturas de enlaces: si los enlaces LFS originales dejan de resolver, este repositorio actua como respaldo de los objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no es un modelo evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- No requiere GPU ni VRAM para inferencia, ya que no ejecuta un modelo.
- Requisitos de almacenamiento: aproximadamente 37,9 GB para alojar el conjunto completo de objetos LFS.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- La descarga de objetos se realiza con el cliente `git-lfs` o con las herramientas de Hugging Face (`huggingface_hub`), sin requisitos de aceleracion por hardware.
- Latencia y throughput dependen exclusivamente del ancho de banda de red y del almacenamiento en disco del cliente.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no es un modelo de IA. Como referencia de categoria, se situaria junto a otros almacenes de artefactos (por ejemplo, repositorios LFS o registros de paquetes), no junto a modelos de lenguaje.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal.
- La licencia no esta disponible en la informacion proporcionada, por lo que el uso comercial de los artefactos requiere verificacion previa con el proyecto sunnypilot.
- El contenido depende de enlaces y referencias externas (commits en GitHub); si esos commits cambian o desaparecen, los punteros pueden quedar huerfanos.
- El directorio es append-only, lo que implica crecimiento continuo del tamano del repositorio y ausencia de mecanismos de limpieza automatica.
- Riesgo de confusion: el nombre y la ubicacion en Hugging Face pueden llevar a error a quien busque un modelo; no hay pipeline, idiomas ni metadatos de modelo.
- No se han identificado sesgos ni riesgo de alucinacion porque no hay componente generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sunnypilot/sunnypilot-lfs
- Repositorio de codigo en GitHub: https://github.com/sunnypilot/sunnypilot
- Configuracion LFS del proyecto: fichero `.lfsconfig` del repositorio de GitHub
