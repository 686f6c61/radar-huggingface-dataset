# SZLHOLDINGS/salad-chaski-r4-mix1

## Resumen

`salad-chaski-r4-mix1` es un adaptador LoRA (formato PEFT) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-0.8B`. Forma parte del conjunto de artefactos internos del "estate" de la organizacion, etiquetados como `szl-kind:adapter` y auditados el 2026-12-21. No se trata de un modelo completo, sino de un conjunto de pesos delta que requiere cargar el modelo base y aplicar el adaptador para la generacion de texto.

El repositorio tiene 32 archivos y un unico archivo de pesos segun la auditoria interna, con 0 descargas publicas en el momento de la revision. La model card advierte explicitamente que se trata de un artefacto de linaje interno y que el hecho de no tener descargas no debe interpretarse como defecto. La licencia declarada es Apache 2.0.

La relevancia practica de esta ficha es limitada: no se publican datos de entrenamiento, benchmarks ni especificaciones de capacidades, y la informacion disponible se reduce a metadatos de auditoria y a las instrucciones de carga. Se documenta tal cual para dejar constancia del artefacto y de sus incognitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base `Qwen/Qwen3.5-0.8B`); arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el repo pesa 0.0 GB y contiene un archivo de pesos; no se indica el numero de parametros del adaptador) |
| Parametros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio distribuye pesos safetensors/PEFT; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato PEFT (requiere `peft.PeftModel.from_pretrained`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) cargado mediante la libreria `peft`, segun el campo `library: peft` de los metadatos. El modelo base declarado en la informacion de Hugging Face es `Qwen/Qwen3.5-0.8B`. La model card, sin embargo, incluye un ejemplo de carga que instancia `Qwen/Qwen3.5-9B` como base, con la nota de "usar el id base registrado en `adapter_config.json`". Existe, por tanto, una discrepancia entre el base declarado en los metadatos (0.8B) y el del ejemplo (9B) que no queda resuelta en la informacion disponible.

Los archivos del adaptador se encuentran en la subcarpeta `final/`, por lo que una llamada sobre la raiz del repositorio falla. No se publican datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, el rango LoRA, la tasa de aprendizaje ni si hubo ajuste por RLHF o DPO. La unica traza de proceso es la auditoria interna del estate con fecha 2026-12-06 y la actualizacion de la model card el 2026-12-21, documentada bajo el "measured truth doctrine" de la organizacion.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`.
- Capacidades derivadas del modelo base (`Qwen/Qwen3.5-0.8B`): no detalladas en la informacion proporcionada. El autor no documenta si el adaptador preserva razonamiento, codigo, matematicas o capacidades multilingues.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Evaluacion interna de linaje de modelos: el adaptador se puede cargar con `PeftModel.from_pretrained(base, repo, subfolder="final")` para verificar reproducibilidad de los artefactos del estate.
- Pruebas de regresion en pipelines propios de SZLHOLDINGS: dado el caracter de artefacto auditado, encaja en controles de integridad (recuento de archivos, pesos y metadatos) mas que en inferencia productiva.
- Experimentacion con adaptadores LoRA sobre modelos pequenos (0.8B): si se confirma el base de 0.8B, permite probar ajustes finos de bajo coste en GPU de consumo.
- Generacion de texto ligera en entornos con restricciones de VRAM: un base de 0.8B con adaptador LoRA es viable en GPU consumer; aplicable a prototipos de autocompletado o clasificacion textual si el adaptador funciona como se espera.
- Referencia para desarrolladores que integren PEFT en el ecosistema transformers: el repositorio ilustra el caso de adaptadores en subcarpeta y el error comun al cargar desde la raiz.
- Base para comparar tecnicas de adaptacion de bajo rango frente a otros adaptadores del mismo estate (`szl-estate`), siempre que se disponga de datos de evaluacion.

Advertencia: no se dispone de evidencia publicada de rendimiento ni de funcionalidad verificada mas alla de la carga del adaptador. Los casos descritos son escenarios plausibles, no validaciones empiricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica. Con el base declarado de 0.8B y precision fp16, el modelo completo mas el adaptador cabria en torno a 2 GB de VRAM, pero la model card cita un ejemplo con `Qwen/Qwen3.5-9B`, cuyo requisito en fp16 seria aproximadamente 18-20 GB. La discrepancia impide dar una cifra fiable.
- GPU recomendadas: no disponible. Por tamano, cualquiera de las dos hipotesis (0.8B o 9B) encaja en A100, H100, RTX 4090 o RTX 3090.
- GPU de consumo: si el base es de 0.8B, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB e incluso tarjetas de 8 GB. Si el base es de 9B, se requieren 16-24 GB en fp16 o cuantizacion de 4-8 bits.
- Opciones de despliegue: carga via `transformers` + `peft` segun la model card. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT sin variantes GGUF publicadas, el despliegue rapido no esta garantizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SZLHOLDINGS/salad-chaski-r4-mix1` | No disponible (adaptador LoRA; base declarado 0.8B) | No disponible | No disponible | Apache 2.0 | Publicado en Hugging Face, 0 descargas, sin evaluacion publica |
| `Qwen/Qwen3.5-0.8B` (base) | 0.8B (aprox., segun identificador) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Modelo base publico en Hugging Face |
| `SZLHOLDINGS` otros adaptadores del estate | No disponible | No disponible | No disponible | Apache 2.0 | Artefactos internos del estate, sin descargas |

No se dispone de datos comparativos verificados frente a otros adaptadores LoRA de tamano similar. La comparativa se limita a la relacion con el modelo base declarado.

## Limitaciones y advertencias

- No hay informacion sobre sesgos; al derivar de un base de Qwen se heredarian los sesgos del base, no cuantificados aqui.
- Riesgo de alulcinacion: no evaluado; el owner no publica pruebas de calidad ni de fidelidad.
- Contexto e idiomas: no disponibles; cualquier integracion productiva requiere medir la ventana efectiva y el soporte linguistico antes de desplegar.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base (`Qwen/Qwen3.5-0.8B`) tenga licencia compatible y se respeten sus terminos.
- Discrepancia critica: los metadatos apuntan a un base de 0.8B y el ejemplo de carga a uno de 9B. Hay que consultar `adapter_config.json` en la subcarpeta `final/` antes de cualquier uso.
- Estructura del repositorio: los archivos viven en `final/`; cargar desde la raiz produce error. Cualquier script debe especificar `subfolder="final"`.
- Estado del artefacto: 0 descargas y 0 likes, auditado como artefacto interno. No hay evidencia de validacion externa ni de uso en produccion.
- Repositorio de escaso peso (0.0 GB declarados) con 32 archivos y un solo archivo de pesos: puede contener documentacion y trazas de auditoria, no solo pesos. Auditar el contenido antes de asumir su funcion.
- Etiquetas de metadatos peculiares (`szl-estate`, `szl-kind:adapter`, `szl-audit:2026-12-21`): son propias del sistema de gobernanza del autor, no un estandar de la comunidad; su significado no esta definido fuera de su ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-r4-mix1
- Dataset indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-0.8B (ruta inferida del identificador; no verificada en la busqueda)
