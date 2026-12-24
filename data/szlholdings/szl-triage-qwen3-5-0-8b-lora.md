# SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora

## Resumen

`SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora` es un repositorio catalogado en Hugging Face como adaptador LoRA para el modelo base `Qwen/Qwen3.5-0.8B`, orientado a tareas de triaje dentro del ecosistema interno del propietario (SZLHOLDINGS), segun los metadatos de la ficha del autor. El repositorio esta etiquetado con las categorias `szl-estate`, `estate` y `tooling`, y declara la libreria `peft`, lo que sugiere que el artefacto pretendido seria un adaptador de parametros eficientes en lugar de un modelo completo.

Sin embargo, la propia model card, fechada y auditada el 21 de diciembre de 2026, indica de forma explicita que el repositorio **no contiene pesos del modelo**: aloja 10 ficheros que suman 643.586 bytes, ninguno de ellos con pesos. El tamano del repositorio en Hugging Face figura como 0,0 GB y las descargas y me gusta registrados son 0. El estado declarado es "TRAINING / STUDY KIT (scripts and receipts, not a standalone model)", es decir, un conjunto de scripts y evidencias de entrenamiento o estudio, no un modelo autonomo.

Por tanto, este ficha debe leerse como un registro de procedencia y gobernanza de un artefacto interno, no como la documentacion de un modelo desplegable. Cualquier evaluacion tecnica del comportamiento del modelo no puede realizarse con los datos disponibles en este repositorio, ya que los pesos no estan presentes en el espacio de nombres del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre Qwen/Qwen3.5-0.8B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | no disponible (el modelo base se denomina 0.8B, pero el tamano del adaptador no se especifica) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos de la ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (los pesos no estan presentes en el repositorio) |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de un adaptador LoRA, dado el tipo de libreria declarado (`peft`) y el nombre del repositorio. No se detalla la arquitectura interna de Qwen/Qwen3.5-0.8B, ni la configuracion del adaptador (rango, modulos objetivo, alpha, dropout), ni el conjunto de datos empleado, ni el numero de tokens de entrenamiento.

No hay evidencia de procesos de RLHF, DPO u otros metodos de alineamiento en la documentacion suministrada. La model card describe el repositorio como "TRAINING / STUDY KIT (scripts and receipts, not a standalone model)", lo que apunta a que el contenido son scripts y registros de auditoria, no artefactos entrenados listos para uso. La auditoria del 21 de diciembre de 2026 confirma la ausencia de ficheros de pesos en el arbol recursivo del repositorio.

## Capacidades

- No se puede confirmar ninguna capacidad funcional del modelo: los pesos no estan publicados en el repositorio.
- El nombre sugiere una funcionalidad de triaje (`triage`), pero no hay documentacion tecnica que especifique el tipo de tarea, el dominio ni la salida esperada.
- Soporte de tool calling: no disponible en la informacion suministrada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; los metadatos solo listan ingles (`en`).
- Capacidades especiales (modo de pensamiento, vision, audio, etc.): no disponible.

## Casos de uso

- Auditoria de procedencia de artefactos internos: el repositorio sirve como registro verificable de que un adaptador fue planificado o entrenado en otro espacio de nombres, con fecha de auditoria y recuento de ficheros. Se usaria para trazabilidad en auditorias de la organizacion, no para inferencia.
- Reproduccion de pipelines de entrenamiento: si los scripts citados en el repositorio describen la creacion del adaptador, un investigador interno podria intentar reproducir el proceso sobre Qwen/Qwen3.5-0.8B. No es un caso de uso de inferencia directa.
- Documentacion de gobernanza: el "Governance stamp" y las referencias a `SZLHOLDINGS/commander-bridge` y `github.com/szl-holdings` permiten integrar este artefacto en un sistema de registro de activos de la organizacion.
- Referencia de licencia: un equipo juridico o de cumplimiento puede consultar la licencia apache-2.0 declarada para evaluar el regimen de uso del adaptador planificado.
- Deteccion de enlaces rotos en el catalogo: el repositorio sirve como senal de que el nombre del adaptador apunta a un artefacto no localizable, lo que permite marcar la entrada como incompleta en un catalogo de modelos internos.
- Evaluacion de calidad de model cards: el caso ilustra un patron de model card que declara explicitamente la ausencia de pesos, util como referencia para disenar plantillas de documentacion que no induzcan a error al consumidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no existir pesos publicados no puede estimarse el consumo.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no determinable con los datos suministrados.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, etc.): no aplicables con los datos suministrados, ya que no hay pesos que cargar.
- Latencia y throughput estimados: no disponible.

Si en el futuro se localizaran los pesos del adaptador, su despliegue requeriria el modelo base Qwen/Qwen3.5-0.8B como referencia y un runtime con soporte PEFT (por ejemplo, Transformers con `peft`, o vLLM si admite adaptadores LoRA). Esos requisitos concretos no estan documentados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora | Adaptador LoRA sobre base 0.8B (tamano no especificado) | no disponible | no disponible | apache-2.0 | No: el repositorio no contiene pesos |
| Qwen/Qwen3.5-0.8B | 0.8B (modelo base declarado) | no disponible en la informacion suministrada | no disponible | no disponible en la informacion suministrada | No verificado en esta ficha |
| Otros adaptadores LoRA en la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa tecnica rigurosa con alternativas concretas. La unica referencia cierta es el modelo base indicado en los metadatos (`Qwen/Qwen3.5-0.8B`), cuyos detalles de arquitectura, contexto y licencia no se han podido contrastar en la informacion suministrada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: 10 ficheros, 643.586 bytes, ninguno de ellos con pesos, segun la propia auditoria de la model card publicada el 21 de diciembre de 2026.
- El tamano del repositorio en Hugging Face es de 0,0 GB, coherente con la ausencia de pesos.
- Las descargas y me gusta son 0; la model card senala que el cero es esperado para repositorios internos de linaje y herramientas, pero no cambia el hecho de que el artefacto no es inferible.
- El estado declarado es "TRAINING / STUDY KIT (scripts and receipts, not a standalone model)", por lo que no debe tratarse como un modelo listo para produccion.
- El idioma declarado es solo ingles (`en`), por lo que no hay soporte documentado para castellano ni otros idiomas.
- La licencia apache-2.0 se declara en los metadatos, pero la ausencia de pesos impide verificar condiciones practicas de distribucion y modificacion del adaptador.
- El nombre del repositorio sugiere una tarea de triaje, pero no hay documentacion tecnica sobre la tarea, los datos de entrenamiento o las metricas, lo que impide evaluar sesgos o riesgo de alucinacion.
- No se ha publicado evidencia de evaluacion (benchmarks, tasas de error, evaluaciones humanas) que permita un juicio de calidad.
- Es posible que el adaptador real exista en otro espacio de nombres o en un repositorio privado; esta ficha no puede confirmarlo ni negarlo con la informacion suministrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora
- Indice del ecosistema (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Fuente de registro en GitHub: https://github.com/szl-holdings
- Repositorio de registros de auditoria citado en la model card: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/` (no se proporciona URL directa en la informacion suministrada)
- Modelo base declarado: Qwen/Qwen3.5-0.8B (referencia textual en los metadatos; no se proporciona URL directa en la informacion suministrada)
