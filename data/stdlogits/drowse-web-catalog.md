# stdlogits/drowse-web-catalog

## Resumen

`stdlogits/drowse-web-catalog` no es un modelo de lenguaje, sino un repositorio de catálogo: contenia el catalogo firmado de instalacion del runtime v3 de drowse.ai (basado en WebLLM/MLC) junto con un indice de descargas sin firmar. El autor lo mantiene como repositorio retirado (retired) desde que la aplicacion migro a su runtime actual, denominado melatonin.

El proyecto drowse.ai esta orientado a ejecutar modelos de lenguaje directamente en el navegador mediante WebGPU. Los pesos de los modelos no residen aqui, sino en un repositorio por modelo (por ejemplo `drowse-web-gemma3-1b` o `drowse-web-qwen3-4b`), con un repositorio `-instruments` asociado para las herramientas opcionales. El catalogo actual viaja dentro de la propia aplicacion (`browser-runtime/catalog.json` en `stdlogits/drowse.ai`) y fija revisiones exactas de los repositorios de modelos.

Para un desarrollador o investigador que evalue este repositorio, su valor es historico y de trazabilidad: las firmas de los catalogos v2 y v3 y el indice de descargas siguen en el historial de git, pero no contiene pesos desplegables ni una API de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de catalogo, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no aloja pesos; la model card menciona un indice de descargas y catalogos firmados en el historial) |

## Arquitectura y entrenamiento

No aplica: no hay arquitectura de red neuronal ni proceso de entrenamiento descrito. Lo que documenta la model card es un mecanismo de distribucion: un catalogo firmado de instalaciones del runtime v3 de drowse.ai, levantado sobre WebLLM/MLC, mas un indice de descargas sin firmar. El catalogo actual ha pasado a empaquetarse dentro de la aplicacion melatonin y se ancla a revisiones exactas de repositorios de modelos, lo que sustituye al esquema anterior de catalogo alojado en un repositorio externo.

Los modelos efectivamente servidos por el proyecto, segun los enlaces de la model card, son Gemma 3 (270M, 1B, 4B y una variante 1B PT), Qwen3 (1.7B y 4B), Qwen 3.5 2B Base, GPT-2 Base y Pythia 70M Deduped. Todos ellos se distribuyen en repositorios separados y no se describe aqui ningun detalle de sus datos de entrenamiento ni de tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Distribucion de catalogos firmados para instalaciones del runtime WebGPU (v2 y v3) conservados en el historial del repositorio.
- Indice de descargas sin firmar, tambien en el historial.
- Punto de entrada documentado hacia los repositorios de modelos del ecosistema drowse: Gemma 3 (270M, 1B, 4B, 1B PT), Qwen3 (1.7B, 4B), Qwen 3.5 2B Base, GPT-2 Base y Pythia 70M Deduped.
- Repositorios `-instruments` asociados a cada modelo para herramientas opcionales.
- No se describen capacidades de generacion, razonamiento, codigo, tool calling, agentes ni multimodalidad para este repositorio concreto.

## Casos de uso

- Trazabilidad de artefactos de despliegue: recuperar las firmas de los catalogos v2 y v3 desde el historial de git para verificar que revisiones se distribuyeron a los clientes en cada momento.
- Auditoria de cadena de suministro: comparar el catalogo retirado con `browser-runtime/catalog.json` de `stdlogits/drowse.ai` para comprobar que las revisiones fijadas coinciden con las publicadas previamente.
- Migracion de clientes antiguos: localizar el indice de descargas sin firmar para reconstruir que ficheros consumia el runtime v3 antes de pasar a melatonin.
- Descubrimiento de modelos: usar los enlaces de la model card como mapa de los repositorios de pesos (Gemma 3, Qwen3, Qwen 3.5, GPT-2, Pythia) disponibles para inferencia en navegador con WebGPU.
- Seleccion de modelo por presupuesto de memoria: consultar la lista de tamanos (desde Pythia 70M hasta Gemma 3 4B y Qwen3 4B) para elegir el candidato adecuado a un dispositivo cliente.
- Documentacion interna de proyectos: citar este repositorio como evidencia de que el catalogo externo fue retirado y de que el catalogo paso a empaquetarse dentro de la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no contiene pesos ni configuracion de ejecucion.
- GPU recomendadas: no disponible. El runtime original se apoyaba en WebGPU via WebLLM/MLC, lo que implica ejecucion en el cliente y no en un servidor.
- Ejecucion en GPU de consumo: no disponible para este repositorio; depende de los repositorios de modelos enlazados y de la cuantizacion elegida en cada uno.
- Opciones de despliegue: no hay servidor de inferencia asociado. El consumo es en navegador mediante WebGPU/WebLLM; el catalogo actual se distribuye dentro de la aplicacion melatonin (`stdlogits/drowse.ai`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Estado | Licencia |
|---|---|---|---|---|
| stdlogits/drowse-web-catalog | Catalogo | Catalogos firmados v3, indice sin firmar | Retirado | no disponible |
| stdlogits/drowse.ai (GitHub) | Aplicacion | Codigo y `browser-runtime/catalog.json` | Activo | no disponible |
| stdlogits/melatonin (GitHub) | Runtime | Runtime actual en sustitucion de WebLLM/MLC | Activo | no disponible |
| stdlogits/drowse-web-gemma3-1b (HF) | Modelo | Pesos de Gemma 3 1B para WebGPU | Activo segun la model card | no disponible |

No se dispone de datos para comparar rendimiento, parametros o contexto entre estas entradas.

## Limitaciones y advertencias

- El repositorio esta retirado: no debe usarse como fuente de catalogos operativos.
- No contiene pesos ni configuracion de inferencia; no es desplegable como modelo.
- La model card indica que el indice de descargas es sin firmar, frente a los catalogos firmados; conviene no confiar en el indice como mecanismo de verificacion de integridad.
- No se especifica licencia para este repositorio, lo que impide asumir permisos de uso comercial o redistribucion.
- No se declaran idiomas soportados ni arquitectura; cualquier evaluacion tecnica debe hacerse sobre los repositorios de modelos enlazados.
- Las fechas de creacion y actualizacion del repositorio reflejan que el contenido lleva tiempo sin mantenimiento funcional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-catalog
- Runtime melatonin: https://github.com/stdlogits/melatonin
- Aplicacion drowse.ai: https://github.com/stdlogits/drowse.ai
- Gemma 3 270M: https://huggingface.co/stdlogits/drowse-web-gemma3-270m
- Gemma 3 1B: https://huggingface.co/stdlogits/drowse-web-gemma3-1b
- Gemma 3 4B: https://huggingface.co/stdlogits/drowse-web-gemma3-4b
- Gemma 3 1B PT: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt
- Qwen3 1.7B: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b
- Qwen3 4B: https://huggingface.co/stdlogits/drowse-web-qwen3-4b
- Qwen 3.5 2B Base: https://huggingface.co/stdlogits/drowse-web-qwen35-2b-base
- GPT-2 Base: https://huggingface.co/stdlogits/drowse-web-gpt2-base
- Pythia 70M Deduped: https://huggingface.co/stdlogits/drowse-web-pythia-70m-base
