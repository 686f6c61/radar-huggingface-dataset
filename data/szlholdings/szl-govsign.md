# SZLHOLDINGS/szl-govsign

## Resumen

SZLHOLDINGS/szl-govsign es un repositorio alojado en Hugging Face bajo la organizacion SZLHOLDINGS que, pese a estar etiquetado con el pipeline text-generation y la libreria transformers, no contiene pesos de modelo ni codigo ejecutable. La propia model card, auditada el 21 de diciembre de 2026, indica explicitamente que el repositorio consta de 12 ficheros y 634.368 bytes dedicados unicamente a model card, licencia, avisos, recursos graficos y recibos de auditoria, y que nada en el puede cargarse como modelo ni ejecutarse como codigo.

Segun la documentacion del autor, el nombre hace referencia a un kernel publicado en el repositorio de kernels de Hugging Face (kernels/SZLHOLDINGS/szl-govsign) y cuya fuente de verdad reside en el repositorio de GitHub szl-holdings/szl-govsign. El flujo `hf-kernel-publish` de ese repositorio construye el kernel, lo verifica mediante `get_kernel` y actualiza este puntero. Por tanto, este repositorio funciona como marcador de redireccion, no como artefacto de modelo.

Es relevante ahora como caso de estudio de higiene de repositorios en el ecosistema open source: la organizacion SZLHOLDINGS ha publicado una auditoria de sus 401 repositorios (SZLHOLDINGS/wave-logs, ruta mesh/2026-12-21/org-model-audit/) que documenta explicitamente la ausencia de pesos. Para un desarrollador o investigador que evalue modelos, la ficha sirve para descartar rapidamente este identificador como fuente de un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos ni codigo de modelo; segun la model card corresponde a un kernel alojado en kernels/SZLHOLDINGS/szl-govsign) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene 12 ficheros, 634.368 bytes, sin pesos: model card, licencia, avisos, recursos y recibos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card no describe ningun modelo de lenguaje: describe un repositorio de tipo "card-only" cuyo contenido son ficheros de documentacion, licencia, avisos y recibos de auditoria.

El unico elemento tecnico identificable es el mecanismo de carga previsto: la libreria `kernels` (version 0.16 o posterior) carga kernels exclusivamente desde el repositorio de kernels de Hugging Face mediante `get_kernel("SZLHOLDINGS/szl-govsign", version=1, trust_remote_code=True)`, con dependencias `kernels>=0.17.2`, `torch` y `cryptography`. Los commits de este repositorio de modelo no son revisiones de kernel y no deben tratarse como tales.

## Capacidades

- No hay capacidades de generacion de texto verificables: el repositorio no contiene pesos cargables.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues; el campo de idiomas no esta disponible.
- No se documentan modos especiales (modo de razonamiento con etiquetas think, vision, audio, etc.).
- La unica funcionalidad descrita es la carga de un kernel desde `kernels/SZLHOLDINGS/szl-govsign` mediante la libreria `kernels`, fuera de este repositorio.

## Casos de uso

- Evaluacion de modelos para un catalogo interno: este identificador debe descartarse en la fase de triaje, ya que la model card auditada confirma que no hay pesos desplegables; evita horas perdidas intentando cargarlo con transformers.
- Auditoria de cadena de suministro de artefactos: sirve como ejemplo de repositorio "card-only" que apunta a otro artefacto, util para disenar comprobaciones automaticas que detecten repositorios sin ficheros de pesos.
- Trazabilidad de kernels personalizados: si se necesita el kernel referenciado, el flujo correcto es instalar `kernels>=0.17.2` junto con `torch` y `cryptography` y resolver `get_kernel("SZLHOLDINGS/szl-govsign", version=1, trust_remote_code=True)`, verificando la version publicada.
- Verificacion de procedencia en entornos regulados: la model card enlaza una auditoria formal de la organizacion (SZLHOLDINGS/wave-logs, ruta mesh/2026-12-21/org-model-audit/) con fecha de auditoria 2026-12-21, util como evidencia documental en revisiones de cumplimiento.
- Reproduccion de builds de kernel: el repositorio de GitHub szl-holdings/szl-govsign contiene el flujo `hf-kernel-publish`, que permite reproducir la construccion y verificacion del kernel antes de publicarlo.
- Docencia y formacion en publicacion de modelos: el caso ilustra la diferencia entre un repositorio de modelo y un repositorio de kernel, y el riesgo de confundir el campo `pipeline: text-generation` con la existencia real de un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna metrica de MMLU, HumanEval, GSM8K ni de otra evaluacion, y el repositorio no contiene artefactos que permitan medirlas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no existe un modelo cargable en este repositorio.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no aplica, al no haber pesos ni codigo ejecutable.
- Opciones de despliegue: no aplica para este repositorio. La unica ruta documentada es la carga del kernel desde `kernels/SZLHOLDINGS/szl-govsign` con la libreria `kernels` (>=0.16, recomendada >=0.17.2), `torch` y `cryptography`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | SZLHOLDINGS/szl-govsign | Repositorios de modelo convencionales | Repositorios de kernel en kernels/ |
|---|---|---|---|
| Contenido | 12 ficheros, 634.368 bytes; sin pesos ni codigo | Pesos en safetensors/GGUF y codigo de inferencia | Codigo de kernel compilable y verificable |
| Carga como modelo | No es posible | Si | No aplica; se carga como kernel |
| Licencia | Apache-2.0 | Variable | Habitualmente compatible con el proyecto matriz |
| Campo pipeline | text-generation (no refleja el contenido real) | Coherente con el artefacto | No aplica |
| Disponibilidad | Solo como puntero documental | Directa | Via libreria `kernels` |

No se dispone de modelos comparables concretos en la informacion proporcionada; la comparacion anterior es de categoria de repositorio, no de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo ejecutable; cualquier intento de cargarlo como modelo con transformers fallara.
- El campo `pipeline: text-generation` y la etiqueta `library: transformers` son enganosos respecto al contenido real y deben contrastarse siempre con el listado de ficheros.
- La model card indica que el nombre corresponde a un kernel alojado en otro repositorio; los commits de este repositorio no son revisiones de kernel y no deben usarse como referencia de version.
- La carga del kernel referenciado requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar el codigo y fijar la version antes de usarlo en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma porque no existe un modelo de lenguaje evaluable en este artefacto.
- La licencia Apache-2.0 se aplica a la documentacion del repositorio; el recurso grafico Orbit v2 se distribuye bajo CC BY 4.0 segun la propia model card. Las condiciones del kernel referenciado deben verificarse en su repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB, coherente con la ausencia de pesos.
- Cualquier despliegue en produccion basado en este identificador debe bloquearse hasta confirmar el artefacto real en kernels/SZLHOLDINGS/szl-govsign o en el repositorio de GitHub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-govsign
- Repositorio de kernel referenciado: https://huggingface.co/kernels/SZLHOLDINGS/szl-govsign
- Fuente de verdad en GitHub: https://github.com/szl-holdings/szl-govsign
- Organizacion en GitHub: https://github.com/szl-holdings
- Auditoria de la organizacion: SZLHOLDINGS/wave-logs, ruta mesh/2026-12-21/org-model-audit/ (referenciada en la model card; no se proporciona URL directa)
- Recursos de marca: https://github.com/szl-holdings/szl-brand (commit 4309f6fce89179331b0b3ed8c99494e76c5be256; licencia CC BY 4.0 en kit/LICENSE)
