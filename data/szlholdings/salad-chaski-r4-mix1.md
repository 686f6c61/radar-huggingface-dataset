# SZLHOLDINGS/salad-chaski-r4-mix1

## Resumen

`salad-chaski-r4-mix1` es un adaptador LoRA (formato PEFT) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-0.8B`. Segun los metadatos de Hugging Face, se trata de un artefacto interno del "estate" de SZLHOLDINGS con etiquetas de gobernanza propietarias (`szl-estate`, `chaski`, `szl-kind:adapter`, `szl-audit:2026-12-21`), creado el 19 de noviembre de 2026 y actualizado el 24 de diciembre de 2026. Su pipeline declarado es `text-generation` y la libreria asociada es `peft`.

El modelo no resuelve un problema publico documentado: la model card lo describe explicitamente como "TRAINED ESTATE ARTIFACT (zero public downloads; internal lineage)" y no incluye informacion sobre datos de entrenamiento, hiperparametros, tareas objetivo ni evaluaciones. El repositorio registra 32 ficheros, un unico fichero de pesos y 0 descargas en el momento de la auditoria interna del 6 de diciembre de 2026. El tamano del repositorio aparece como 0.0 GB en la ficha de Hugging Face, lo que es coherente con un adaptador de bajo rango sobre un modelo de 0.8B.

Su relevancia practica es limitada fuera del ecosistema SZLHOLDINGS: no hay evidencia publica de rendimiento, no se documentan idiomas soportados y la propia card advierte de que el adaptador no esta en la raiz del repositorio, sino en la subcarpeta `final/`, por lo que una carga directa sobre la raiz falla. Ademas, la card contiene una referencia cruzada a `Qwen/Qwen3.5-9B` en el ejemplo de carga, en contradiccion con el campo "Modelo base" de la ficha (`Qwen/Qwen3.5-0.8B`); debe verificarse `adapter_config.json` antes de usar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre un transformer decoder-only; arquitectura del modelo base `Qwen/Qwen3.5-0.8B` (no detallada en la informacion disponible) |
| Parametros totales | No disponible (adaptador; tamano del repositorio 0.0 GB segun la ficha) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT; ficheros ubicados en la subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango cargado mediante `peft.PeftModel.from_pretrained` sobre un modelo base de la familia Qwen3.5. La ficha de Hugging Face indica `Qwen/Qwen3.5-0.8B` como modelo base, mientras que el ejemplo de codigo de la model card instancia `Qwen/Qwen3.5-9B` y remite a `adapter_config.json` como fuente de verdad. No se publica informacion sobre dimension de rango, modulos objetivo, alpha, dropout, tasa de aprendizaje, numero de pasos, tokens de entrenamiento, composicion del dataset ni uso de tecnicas de alineacion como RLHF o DPO.

La unica informacion operativa relevante es de empaquetado: el repositorio contiene 32 ficheros y un unico fichero de pesos segun la auditoria de arbol recursivo del 6 de diciembre de 2026, y el adaptador debe cargarse con `subfolder="final"`. Para una carga completa con transformers se propone igualmente `from_pretrained(..., subfolder="final")`, lo que sugiere que la carpeta contiene tanto los pesos del adaptador como posible configuracion adicional. No hay innovaciones tecnicas documentadas (ni decodificacion especulativa, ni atencion lineal, ni modos de razonamiento extendido declarados).

## Capacidades

- Generacion de texto condicionada a la arquitectura y al entrenamiento del modelo base `Qwen/Qwen3.5-0.8B`; el adaptador no documenta capacidades propias adicionales.
- Razonamiento y codigo: no disponible a nivel de adaptador; dependera del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas de la ficha esta vacio).
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.
- Carga como adaptador PEFT sobre el modelo base: si, documentado, con `subfolder="final"`.

## Casos de uso

- Evaluacion interna de linaje de artefactos: el uso declarado por el autor es auditar la procedencia de pesos generados dentro del estate SZLHOLDINGS; encaja porque la card esta escrita por la auditoria "LAP105 estate-wide model audit" con recibos internos.
- Pruebas de regresion de adaptadores en tuberias PEFT: permite validar que un flujo de carga con `subfolder="final"` funciona antes de distribuir otros adaptadores; es util porque el fallo de carga en la raiz esta documentado de forma explicita.
- Canarios de despliegue en entornos de bajo recursos: un adaptador sobre un modelo de 0.8B puede cargarse en CPU o en GPU de gama media para verificar infraestructura de inferencia, aunque su calidad real no esta acreditada.
- Reproduccion de la configuracion de carga indicada en la card: permite comprobar la discrepancia entre `Qwen/Qwen3.5-0.8B` y `Qwen/Qwen3.5-9B` leyendo `adapter_config.json`, paso necesario antes de cualquier uso en produccion.
- Conformidad y trazabilidad de licencias: al estar publicado bajo Apache 2.0 con etiquetas de auditoria fechadas, sirve como ejemplo de registro documental de artefactos internos en procesos de revision legal.
- Investigacion sobre ecosistemas propietarios de pesos: util para estudios que analizan como se documentan (o se omiten) datos de entrenamiento en repositorios con gobernanza interna; es pertinente precisamente por la ausencia de informacion tecnica publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; dependera del modelo base. Con un base de 0.8B en precision bf16, la estimacion habitual se situa en torno a 2 GB de pesos mas memoria de contexto, pero no hay datos oficiales del autor.
- GPU recomendadas: no disponibles. Un base de 0.8B es ejecutable en GPU de consumo; un base de 9B, segun la referencia cotejada en la card, requeriria aproximadamente 18 GB en bf16 (estimacion orientativa, no publicada por el autor).
- Compatibilidad con GPU de consumo: probable para el base de 0.8B; no confirmada para el base de 9B. No hay datos publicados por el autor.
- Opciones de despliegue: carga mediante `peft` + `transformers` (es la unica via documentada, con `subfolder="final"`). vLLM, llama.cpp, Ollama y TGI admiten adaptadores PEFT de forma general, pero no hay configuracion ni instrucciones publicadas para este artefacto; para llama.cpp haria falta fusionar el adaptador en el modelo base y convertir a GGUF, paso no documentado aqui.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no hay modelos comparables documentados en la informacion proporcionada (el artefacto es de descargas cero y de linaje interno, sin evaluaciones publicas). A modo de referencia estructural, la unica comparacion posible es con el propio modelo base:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-r4-mix1 | Adaptador PEFT sobre base | No disponible (repo 0.0 GB) | No disponible | Apache 2.0 | Publico en HF, 0 descargas |
| Qwen/Qwen3.5-0.8B | Modelo completo base | 0.8B (segun identificador) | No disponible en esta ficha | No disponible en esta ficha | Referenciado como base |

## Limitaciones y advertencias

- Dataset y metodo de entrenamiento no documentados: no es posible evaluar sesgos, contaminacion ni calidad del ajuste; cualquier uso en produccion exige una evaluacion propia.
- Riesgo de alucinacion: desconocido y no medido; la ausencia de benchmarks impide acotarlo.
- Contradiccion en el modelo base: la ficha de Hugging Face indica `Qwen/Qwen3.5-0.8B` y la model card usa `Qwen/Qwen3.5-9B` en el ejemplo. Hay que leer `adapter_config.json` para resolverlo; cargar sobre el base equivocado fallara o producira resultados invalidos.
- Ruta de carga no estandar: el adaptador esta en `final/`; la carga sobre la raiz del repositorio falla.
- Idiomas no declarados: no hay informacion de cobertura linguistica ni de calidad en castellano.
- Artefacto interno: la propia card lo describe como "internal estate artifact" con cero descargas esperadas; no hay senales publicas de mantenimiento, versionado semantico ni soporte.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero el autor no ofrece garantia alguna ni documentacion de conformidad; la licencia del modelo base debe verificarse por separado antes de redistribuir pesos fusionados.
- Fechas y metadatos: las etiquetas de auditoria y las fechas de creacion/actualizacion (2026-11-19 y 2026-12-24) provienen del propio repositorio y no estan verificadas por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-r4-mix1
- Modelo base referenciado en la ficha: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base referenciado en la model card: https://huggingface.co/Qwen/Qwen3.5-9B
- Indice del estate (dataset referenciado en la card): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
