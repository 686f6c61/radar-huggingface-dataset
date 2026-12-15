# riaandebeer/vole-document

## Resumen

El repositorio `riaandebeer/vole-document` no contiene un modelo de inteligencia artificial, sino un paquete de historial Git completo del proyecto VOLE-Document, distribuido como fichero `vole-document.bundle` de 57.935.516 bytes (aproximadamente 0,2 GB). El bundle preserva 476 commits y 42 etiquetas, desde la raíz del repositorio hasta la etiqueta `v0.1.0-alpha.43`, con todos los identificadores originales de commit y etiqueta intactos.

El motivo de publicarlo en Hugging Face es técnico: el hook pre-receive de Git de Hugging Face rechaza blobs mayores de 10 MiB, y un blob histórico del commit `11f317f903f0f3f471f3eab76a44901cc0143d17` (`evidence/campaigns/2026-10-09-phase21-7-1-csv-49f523ba/raw/large.csv.text.json`, 56.844.640 bytes) supera ese límite. Convertirlo a puntero Xet/LFS habría reescrito los hashes de commits y etiquetas, por lo que se optó por conservar el historial exacto en un bundle alojado mediante Xet/LFS.

Por tanto, no hay pesos, arquitectura, tokenizador ni capacidades de inferencia que evaluar. Cualquier uso previsto es la recuperación del historial de desarrollo del proyecto VOLE-Document, no la ejecución de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un bundle de Git) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (fichero `vole-document.bundle` de Git, almacenado via Xet/LFS) |

## Arquitectura y entrenamiento

No aplica. El artefacto es un bundle binario de Git que contiene el grafo completo de commits y etiquetas del proyecto VOLE-Document. No se ha publicado informacion sobre arquitectura de red neuronal, datos de entrenamiento, proceso de ajuste (RLHF, DPO u otros) ni innovaciones tecnicas de inferencia.

Los unicos datos tecnicos verificables del artefacto son: 476 commits, 42 etiquetas, rama `main` en el commit `0f642609eb213b27c5583b9f5bf2d9d04bcee8e5`, ultima etiqueta de release `v0.1.0-alpha.43` en `b5ff86918033264496ca7022bc05090d52fc85f0`, tamano de 57.935.516 bytes y SHA-256 `65a540c8423cef03bc7a19f464ed29d907b780a137faee735b2ba18df594b646`.

## Capacidades

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo de pensamiento.
- Su unica funcionalidad es la reconstruccion integra del historial Git de VOLE-Document mediante `git clone vole-document.bundle vole-document`.

## Casos de uso

- Recuperacion forense del historial: clonar el bundle para inspeccionar los 476 commits y 42 etiquetas con sus hashes originales, util cuando se necesita auditar quien cambio que y cuando sin reescritura de historia.
- Reproduccion de builds antiguas: hacer checkout de la etiqueta `v0.1.0-alpha.43` o de cualquier tag intermedio para reconstruir el estado exacto del codigo en una release concreta.
- Auditoria de blobs grandes: localizar el commit `11f317f903f0f3f471f3eab76a44901cc0143d17` y el fichero `evidence/campaigns/2026-10-09-phase21-7-1-csv-49f523ba/raw/large.csv.text.json` para analizar por que se excluyo del alojamiento Git estandar.
- Archivado a largo plazo: conservar una copia verificable (SHA-256 publicado) del historial completo del proyecto en un almacen externo al proveedor Git original.
- Migracion de repositorio: importar el bundle en un Git nuevo (`git clone` y posterior `git push`) para trasladar el proyecto a otra forja manteniendo commits y tags.
- Integracion en pipelines de analisis: procesar `git log` y `git tag` del bundle para generar metricas de actividad, cadencia de releases o trazabilidad de cambios en el proyecto VOLE-Document.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay inferencia de modelo.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Despliegue: no aplica (vLLM, llama.cpp, Ollama, TGI no son relevantes). El unico requisito es disponer de Git y aproximadamente 0,2 GB de espacio en disco para el bundle.
- Latencia y throughput: no disponibles; el coste relevante es el tiempo de clonado y de resolucion de los 476 commits.

## Comparativa con modelos similares

No disponible. No existe una categoria de "modelos" comparable: el artefacto es un bundle de Git, no un modelo de IA. Como referencia de artefactos equivalentes, cualquier repositorio Git empaquetado con `git bundle` cumple la misma funcion, pero no se dispone de datos de comparativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de modelo ejecutable; no debe tratarse como un modelo de IA.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede asumir permiso de uso comercial ni de redistribucion.
- El pipeline, los idiomas y la mayoria de metadatos de la ficha de Hugging Face aparecen como no disponibles.
- El bundle contiene un blob de 56.844.640 bytes; el clonado puede fallar o requerir configuracion LFS/Xet en entornos con limites estrictos.
- El historial incluye rutas con datos de campanas (`evidence/campaigns/...`) que podrian contener informacion sensible; conviene revisarlas antes de redistribuir.
- El proyecto se encuentra en fase alpha (`v0.1.0-alpha.43`), lo que sugiere inestabilidad en la API o en el formato de datos.
- No hay garantia de mantenimiento ni de soporte por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/riaandebeer/vole-document
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo, demo) en la informacion proporcionada.
