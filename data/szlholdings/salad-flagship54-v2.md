# SZLHOLDINGS/salad-flagship54-v2

## Resumen
salad-flagship54-v2 es un adaptador (LoRA/Peft) publicado por SZLHOLDINGS dentro de su ecosistema interno denominado "estate". La model card lo describe como un artefacto de linaje interno con cero descargas publicas en el momento de la auditoria (2026-12-06) y con auditoria de pesos fechada el 2026-12-21. No es un modelo base completo, sino un conjunto de checkpoints de adaptador almacenados en subcarpetas numeradas.

El repositorio ocupa 27,5 GB e incluye 887 archivos, de los cuales 364 son archivos de pesos segun la auditoria recursiva declarada por el autor. El modelo base registrado en los metadatos de Hugging Face es SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1, aunque el ejemplo de carga de la propia model card referencia Qwen/Qwen3.5-9B; esta discrepancia no esta resuelta en la informacion disponible y conviene verificar el campo base_model_name_or_path de cada adapter_config.json antes de cargar.

Su relevancia practica es limitada fuera del ecosistema SZLHOLDINGS: se trata de un adaptador de uso interno, con licencia Apache 2.0, pensado para ser cargado con PEFT sobre un modelo base concreto y con una estructura de subcarpetas que impide la carga directa desde la raiz del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (tipo exacto y rango no disponibles) sobre modelo base de tipo transformer |
| Parametros totales | No disponible (el repositorio tiene 27,5 GB y 364 archivos de pesos repartidos en subcarpetas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT en subcarpetas) |

## Arquitectura y entrenamiento
La informacion disponible identifica el artefacto como un adaptador PEFT ("szl-kind:adapter") que debe cargarse con `PeftModel.from_pretrained` indicando una subcarpeta concreta. El repositorio contiene mas de un centenar de directorios de checkpoint (por ejemplo `checkpoint-1000`, `checkpoint-10000`, `checkpoint-10250` hasta alcanzar los 102 directorios adicionales mencionados en la card), lo que sugiere un entrenamiento por etapas con guardado frecuente de estados intermedios.

No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO o alguna innovacion tecnica concreta. La model card solo aporta datos de auditoria interna: 887 archivos en el repositorio, 364 archivos de pesos y 0 descargas en la fecha de auditoria (2026-12-06), con una etiqueta de auditoria actualizada el 2026-12-21.

## Capacidades
- Generacion de texto segun el pipeline declarado (`text-generation`).
- Especializacion declarada en el dominio "szl-estate" y etiqueta "flagship", sin detalle publico de las tareas cubiertas.
- Ajuste mediante adaptadores PEFT: permite combinarse con el modelo base sin modificar los pesos originales.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, agentes, modo de razonamiento o vision: no disponibles.
- La card advierte explicitamente de que las etiquetas think (si el modelo base las usa) no se documentan para este adaptador; no hay informacion sobre su comportamiento en ese punto.

## Casos de uso
- Uso interno en el ecosistema SZLHOLDINGS: el adaptador esta etiquetado como "estate asset" con procedencia gobernada y se distribuye para reproducir experimentos internos sobre el modelo base declarado.
- Reproduccion de experimentos de ajuste fino: al conservar mas de un centenar de checkpoints intermedios, permite analizar la evolucion del entrenamiento y seleccionar el checkpoint mas adecuado para cada tarea.
- Evaluacion comparative de adaptadores: util como referencia para comparar el comportamiento del modelo base con y sin adaptador aplicando `PeftModel.from_pretrained` sobre un subfolder concreto.
- Integracion en pipelines de generacion de texto mediante transformers y PEFT, siempre que se use el subfolder correcto; la carga directa desde la raiz del repositorio falla segun la propia model card.
- Auditoria y trazabilidad de linaje: los metadatos de auditoria (`szl-audit:2026-12-21`) y las referencias a `wave-logs` permiten verificar que el artefacto pertenece a una cadena de custodia interna.
- Servir como ejemplo tecnico de carga de adaptadores PEFT anidados en subcarpetas, escenario habitual cuando se guardan multiples checkpoints en un unico repositorio de Hugging Face.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; depende del modelo base sobre el que se aplique el adaptador. El repositorio en disco ocupa 27,5 GB, pero ese tamano corresponde a todos los checkpoints y no a los requisitos de inferencia.
- GPU recomendadas: no disponibles. La eleccion dependera del modelo base (los ejemplos de la card citan indistintamente SZL-Nemotron-Mini-4B-Estate-v1 y Qwen/Qwen3.5-9B, lo que orienta a GPU consumer de 16-24 GB si se usa el base de 9B en precision completa, pero no es un dato confirmado).
- Compatibilidad con GPU consumer: probable si el base es de tamano 4B-9B y se usa `device_map="auto"`, aunque no hay datos oficiales.
- Despliegue: transformers + PEFT (segun los ejemplos de la card). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es esperable un despliegue directo con llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se identifican en la informacion proporcionada adaptadores comparables del mismo autor o de otros autores con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- Es un adaptador, no un modelo autonomo: requiere cargar primero el modelo base y especificar una subcarpeta valida (`subfolder="checkpoint-..."` o `"final"`); la carga desde la raiz del repositorio falla segun la card.
- Discrepancia sobre el modelo base: los metadatos de Hugging Face indican SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1, mientras que el ejemplo de la card usa Qwen/Qwen3.5-9B. Es necesario revisar `adapter_config.json` para evitar cargas incorrectas.
- Cero descargas publicas en la auditoria: la card lo justifica como artefacto de linaje interno, pero implica ausencia de validacion externa y de casos de uso comprobados por terceros.
- Sin benchmarks ni documentacion de dominios, idiomas o sesgos: no hay datos para evaluar riesgo de alucinacion, sesgos conocidos ni adecuacion para produccion.
- Licencia Apache 2.0: permite uso comercial del artefacto, pero las condiciones del modelo base subyacente pueden imponer restricciones adicionales que deben comprobarse por separado.
- Numero elevado de checkpoints (mas de 110 directorios): conviene fijar exactamente el checkpoint o subfolder a usar en produccion para evitar comportamientos inconsistentes entre versiones.
- El modelo base declarado por SZLHOLDINGS no esta publicamente documentado en esta informacion, por lo que la trazabilidad externa es limitada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v2
- Modelo base declarado en metadatos: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Referencia de auditoria interna citada en la card: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`
