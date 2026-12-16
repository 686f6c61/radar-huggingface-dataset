# SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora

## Resumen
`szl-triage-qwen3.5-0.8b-lora` es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS, etiquetado como parte de su catalogo interno "szl-estate". Por su nombre y metadatos, se presenta como un adaptador LoRA (libreria `peft`) construido sobre el modelo base `Qwen/Qwen3.5-0.8B`, orientado a tareas de triaje ("triage") dentro del ecosistema de herramientas de la organizacion.

Sin embargo, la propia model card, generada por una auditoria interna del catalogo (LAP105, 2026-12-06), declara explicitamente que el estado del artefacto es "TRAINING / STUDY KIT (scripts and receipts, not a standalone model)" y que la auditoria no encontro ningun fichero de pesos en el arbol recursivo del repositorio (10 ficheros en total, 0 GB de tamano). Se trata, por tanto, de un artefacto de linaje y trazabilidad interna mas que de un modelo desplegable.

Su relevancia practica para desarrolladores e investigadores externos es muy limitada: no hay pesos publicados, no hay descargas y la documentacion disponible no describe hiperparametros de entrenamiento, datos ni resultados. Se documenta aqui como ficha tecnica por completitud del catalogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el modelo base se denomina 0.8B, pero no se confirma el numero exacto ni el del adaptador) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en` segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible: la auditoria indica "Model weight files: none found (recursive tree audit)" |

## Arquitectura y entrenamiento
El artefacto se distribuye como adaptador LoRA mediante la libreria `peft`, lo que implica que su uso requeriria cargar el modelo base `Qwen/Qwen3.5-0.8B` y aplicar los pesos del adaptador. No obstante, el repositorio no contiene ficheros de pesos segun la auditoria interna del 2026-12-06, por lo que no es posible ejecutar el adaptador tal como esta publicado.

La model card no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, ni si se aplicaron tecnicas como RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas del adaptador ni del modelo base. El unico contexto operativo es la referencia a un "estate model" gestionado bajo un marco de gobernanza interno denominado "measured truth doctrine".

## Capacidades
- Generacion de texto: heredada del modelo base Qwen3.5-0.8B, no verificable en este repositorio al no existir pesos.
- Triaje: el nombre del artefacto sugiere una especializacion en tareas de clasificacion o enrutamiento ("triage"), pero no se documenta el esquema de salida ni las clases objetivo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles (`en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso
- Auditoria de linaje interno: el repositorio sirve como registro de trazabilidad dentro del catalogo SZLHOLDINGS, con recibos de auditoria (LAP105) que permiten verificar el estado del artefacto en una fecha concreta.
- Referencia para reconstruccion del adaptador: si la organizacion publicase en el futuro los scripts de entrenamiento y los pesos, el repositorio podria servir como punto de partida para reproducir el triaje sobre Qwen3.5-0.8B.
- Plantilla de model card gobernada: el formato de la card (con sello de gobernanza, indice del estate y fuente de registro) puede reutilizarse como plantilla para otros artefactos del catalogo.
- Base para experimentos de LoRA sobre modelos pequenos: un adaptador LoRA sobre un modelo de ~0.8B es un escenario tipico para pruebas de bajo coste en GPU de consumo, una vez disponibles los pesos.
- Clasificacion o enrutamiento de tickets en dominios internos: el prefijo "triage" apunta a este uso, aunque no hay evidencia publicada de su rendimiento.
- Docencia sobre PEFT: el repositorio puede ilustrar como se estructura un adaptador LoRA y su model card asociada, aunque no sea ejecutable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; como referencia teorica, un modelo base de ~0.8B en precision FP16 requeriria del orden de 1.6-2 GB de VRAM, y en cuantizacion de 4 bits alrededor de 0.5-1 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente si (cualquier GPU con >=4 GB de VRAM), pero no verificable sin pesos.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT, el despliegue requeriria cargar el base con `transformers` + `peft`, o fusionar el adaptador y exportar a GGUF/llama.cpp, vLLM u Ollama. Ninguna de estas rutas esta documentada en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora | No disponible (base ~0.8B) | No disponible | Apache 2.0 | No (sin ficheros de pesos) |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0.8B (segun denominacion) | No disponible en esta ficha | No disponible en esta ficha | Si, en Hugging Face |
| Otros adaptadores LoRA sobre modelos <1B | Variable | Variable | Variable | Depende del repositorio |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de pesos del adaptador para contrastar con alternativas.

## Limitaciones y advertencias
- El repositorio no contiene ficheros de pesos: la auditoria interna confirma "Model weight files: none found". No es un modelo desplegable en su estado actual.
- La model card lo declara explicitamente como "TRAINING / STUDY KIT (scripts and receipts, not a standalone model)".
- Cero descargas y cero likes en el momento de la consulta; es un artefacto interno sin validacion externa.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- No hay informacion sobre sesgos, riesgo de alucinacion, datos de entrenamiento ni evaluaciones.
- La licencia Apache 2.0 permite uso comercial en teoria, pero al no haber pesos ni documentacion tecnica, no es posible evaluar su idoneidad para produccion.
- El modelo base referenciado (Qwen3.5-0.8B) no aparece documentado en esta ficha; cualquier uso real dependeria de las condiciones y limitaciones de dicho base.
- La fecha de creacion (2026-11-26) y la referencia a auditorias de 2026-12-06 indican que se trata de un artefacto reciente y en estado de estudio, no consolidado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Fuente de registro de la organizacion: https://github.com/szl-holdings
