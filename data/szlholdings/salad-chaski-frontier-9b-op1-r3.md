# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r3

## Resumen

`salad-chaski-frontier-9b-op1-r3` es una ficha alojada en Hugging Face por la organizacion SZLHOLDINGS, etiquetada como un ajuste fino (finetune) del modelo base `Qwen/Qwen3.5-9B` dentro de un programa interno denominado salad-chaski-frontier-9b-op1, descrito en la propia model card como un "programa frontier con conciencia de abstencion". El identificador sugiere un modelo de 9 000 millones de parametros de la familia Qwen3.5, pero la informacion disponible no confirma ningun detalle de arquitectura, entrenamiento o evaluacion mas alla de la referencia al modelo base.

El punto critico es que el repositorio es, segun su propia documentacion, un placeholder de solo tarjeta (tag `szl-kind:card-only`, nota `szl:card-only-note` del 2026-12-24): no contiene archivos de pesos. El auditor del estate indica 12 archivos en el repositorio y cero archivos de pesos en una auditoria recursiva del arbol, con un tamano de repositorio de 0,0 GB. La propia tarjeta advierte de que `from_pretrained` fallara por ausencia de pesos y pide no citarlo como modelo ejecutable.

Por tanto, esta ficha documenta un artefacto de trazabilidad interna y no un modelo descargable. Su relevancia ahora es negativa para evaluacion tecnica: sirve como ejemplo de repositorio de catalogacion que debe excluirse de cualquier pipeline de seleccion de modelos hasta que se publiquen artefactos reales. El rung operativo vigente en la auditoria del 2026-12-06 era `SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25`, no este `-r3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base declarado: Qwen/Qwen3.5-9B; sin pesos publicados) |
| Parametros totales | no disponible (el identificador sugiere 9B; no confirmado en la informacion) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible: el repositorio no contiene archivos de pesos |
| Tipo de pipeline | text-generation |
| Base model | Qwen/Qwen3.5-9B (relacion: finetune) |
| Tamano del repositorio | 0.0 GB |
| Archivos en el repositorio | 12 (auditoria del 2026-12-06) |
| Descargas | 0 |
| Likes | 0 |
| Estado | STAGED / sin archivos de pesos en la auditoria; solo tarjeta y configuracion |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura concreta de este artefacto: la model card no describe capas, atencion, mecanismo MoE, numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica referencia estructural es la relacion declarada de finetune sobre `Qwen/Qwen3.5-9B`, por lo que cualquier afirmacion sobre el backbone, la ventana de contexto o el regimen de entrenamiento perteneceria al modelo base y no esta verificada aqui.

El unico dato tecnico relevante del programa es su encuadre declarado como "abstention-aware frontier program", es decir, un programa orientado a que el modelo se abstenga cuando no dispone de informacion suficiente. No se proporciona la metodologia, los datos de entrenamiento ni las metricas que respalden esa propiedad. Existen referencias a recibos de evaluacion en `SZLHOLDINGS/wave-logs` (programa ouroboros), pero su contenido no forma parte de la informacion disponible.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`, pero sin pesos publicados no se puede ejercer ninguna capacidad.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas aparece vacio en los metadatos.
- Modo de pensamiento (thinking) o etiquetas think: no disponible.
- Vision o audio: no disponibles; el pipeline declarado es unicamente de texto.
- Abstencion: el programa se declara "abstention-aware", pero no hay evaluacion publicada que lo verifique.

## Casos de uso

Ningun caso de uso productivo es aplicable en el estado actual, porque el repositorio no contiene archivos de pesos y la carga con `from_pretrained` falla por diseno. Los unicos usos realistas son de gobernanza y trazabilidad:

- Auditoria de catalogo interno: usar el repositorio y sus tags (`szl-estate`, `frontier-rung`, `szl-kind:card-only`, `szl-audit:2026-12-21`) para localizar activos del estate sin pesos y evitar que entren en listas de seleccion de modelos.
- Trazabilidad de linaje: vincular este rung concreto de la escalera salad-chaski-frontier-9b-op1 con los recibos de `SZLHOLDINGS/wave-logs` y con el rung operativo vigente en la auditoria, `salad-chaski-frontier-9b-op1-r20-shrink25`.
- Automatizacion de controles en CI: detectar repositorios con tamano 0,0 GB y cero archivos de pesos para bloquear su despliegue en pipelines de evaluacion.
- Reproduccion de procesos de auditoria: reutilizar el esquema de tarjeta unificada (LAP105) como plantilla para otros repositorios del estate.
- Referencia de licencia y procedencia: consultar la declaracion Apache 2.0 y la estanteria de gobernanza antes de reutilizar cualquier artefacto derivado de la misma escalera.
- Seguimiento de incidentes de catalogacion: documentar en issues la disponibilidad de pesos futuros antes de citar este identificador en publicaciones o entregables tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen pesos ni evaluaciones publicadas para este repositorio; cualquier cifra atribuida a este identificador seria no verificable. Las evaluaciones del programa se referencian de forma indirecta en los recibos de `SZLHOLDINGS/wave-logs`, fuera del alcance de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no existir archivos de pesos ni confirmarse el tamano real, no se puede estimar memoria por cuantizacion.
- GPU recomendadas: no disponible. Si el finetune mantuviera los aproximadamente 9 000 millones de parametros del identificador, una inferencia en BF16 requeriria del orden de 18-20 GB solo para pesos, pero este dato es hipotetico y no esta verificado en la informacion proporcionada.
- Encaje en GPU de consumo: no evaluable sin pesos publicados.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables en el estado actual; la propia tarjeta advierte de que `from_pretrained` fallara.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se describen pesos, arquitectura ni evaluaciones que permitan comparar este artefacto con alternativas. La unica comparacion interna documentada es con otros rungs de la misma escalera del estate.

| Aspecto | salad-chaski-frontier-9b-op1-r3 | salad-chaski-frontier-9b-op1-r20-shrink25 | Qwen/Qwen3.5-9B |
|---|---|---|---|
| Estado en la auditoria | STAGED, sin pesos | rung operativo incumbente | modelo base declarado |
| Archivos de pesos | ninguno encontrado | no disponible en los datos | no disponible en los datos |
| Licencia | apache-2.0 | no disponible | no disponible |
| Descargas | 0 | no disponible | no disponible |
| Relacion | finetune del rung program | rung posterior del mismo programa | base |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un placeholder de solo tarjeta bajo la disciplina `szl-kind:card-only`, y la model card pide explicitamente no citarlo como modelo ejecutable.
- `from_pretrained` sobre este identificador falla; la tarjeta aclara que esto no es un error de instalacion sino la ausencia deliberada de artefactos.
- Cero descargas y cero likes: no hay senal de adopcion externa ni validacion por parte de la comunidad.
- Los campos de idioma y los metadatos de arquitectura estan vacios, por lo que no se puede confirmar el soporte multilingue ni la ventana de contexto.
- La declaracion de propiedad "abstention-aware" y los resultados de evaluacion del programa no estan respaldados con datos en la informacion disponible.
- Licencia Apache 2.0 declarada, pero sin pesos disponibles no hay obligaciones practicas que cumplir; conviene verificar la licencia de `Qwen/Qwen3.5-9B` antes de usar derivados.
- Riesgo de confusion en produccion: un identificador con "-9b" puede seleccionarse por error en catalogos automatizados; se recomienda filtrar por tamano de repositorio y presencia de archivos safetensors/GGUF.
- Cualquier dato de rendimiento atribuido a este rung debe considerarse no verificado hasta que se publiquen artefactos y se emitan recibos de evaluacion enlazados.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Recibos de auditoria del estate (referencia en la tarjeta): https://huggingface.co/SZLHOLDINGS/wave-logs
- Repositorio de la organizacion: https://github.com/szl-holdings
- Rung operativo citado en la auditoria: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25
