# zjh3417/aivc-eval-weights-closure-v1-r2

## Resumen

AIVC-Eval weights-closure-v1-r2 es un repositorio de pesos y artefactos de evaluación publicado por el usuario zjh3417 en Hugging Face. No se trata de un modelo de lenguaje generativo al uso, sino de un paquete de checkpoints, priors y ficheros de configuración asociados a un estudio académico de evaluación denominado AIVC-Eval, orientado a la reproducibilidad científica. El repositorio agrupa pesos de tres familias de modelos distintos: CAPTAIN (variantes base y ajustadas), CellPLM y SC-MAMBA2.

El contenido corresponde a modelos de biología computacional y genómica de células individuales (single-cell), no a un transformer de propósito general. Los artefactos incluyen un checkpoint CAPTAIN base de aproximadamente 780 MB, tres variantes ajustadas de CAPTAIN de unos 532 MB cada una, un checkpoint CellPLM de 85M de parámetros de unos 907 MB, y un modelo SC-MAMBA2 base de unos 288 MB, junto con ficheros auxiliares de vocabulario y configuración.

Su relevancia es fundamentalmente académica: el autor lo publica explícitamente para reproducibilidad de estudios, con atribuciones a las fuentes originales y términos específicos por artefacto. No hay información sobre arquitectura de lenguaje, contexto, idiomas ni capacidades de generación de texto, por lo que esta ficha se limita a documentar lo que el repositorio contiene realmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (mezcla de artefactos: CAPTAIN, CellPLM y SC-MAMBA2; arquitecturas concretas no detalladas en la model card) |
| Parametros totales | CellPLM: 85M (checkpoint `20230926_85M`); resto no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato nativo PyTorch `.pt` y `.ckpt`) |
| Idiomas soportados | No disponible |
| Licencia | `other` (términos por artefacto; SC-MAMBA2 con CC BY 4.0; CAPTAIN y CellPLM con términos upstream) |
| Formato de pesos | PyTorch (`.pt`, `.ckpt`), JSON de configuración y vocabulario |

## Arquitectura y entrenamiento

La model card no describe una arquitectura unificada, sino que enumera artefactos de tres proyectos upstream distintos. CAPTAIN aparece en una variante base y tres variantes ajustadas (`captain-fitted-sca-r4065`, `-r4078`, `-r4103`), presumiblemente ajustes sobre datos de células individuales. CellPLM se incluye como checkpoint de 85M de parámetros con su fichero de configuración. SC-MAMBA2 se incluye como modelo base con `args.json` y `vocab.json`, lo que sugiere una arquitectura de tipo state space model (Mamba) aplicada a datos de single-cell.

No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni procesos de RLHF o DPO. La model card indica únicamente que los artefactos se publican sin modificar respecto a las fuentes originales (por ejemplo, `args.json` y `vocab.json` de SC-MAMBA2 son los publicados originalmente) y que los términos y atribuciones deben consultarse en el dataset de fuentes enlazado.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código ni matemáticas.
- Los artefactos corresponden a modelos de biología computacional (single-cell), orientados a tareas de representación y análisis de datos genómicos.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni razonamiento multi-paso.
- No se indican capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).
- El propósito declarado es la reproducibilidad académica de evaluaciones (AIVC-Eval).

## Casos de uso

- Reproducción de experimentos académicos: el repositorio permite a investigadores replicar los resultados del estudio AIVC-Eval cargando los checkpoints exactos con sus hashes SHA-256 verificables.
- Verificación de integridad de artefactos: los hashes SHA-256 por fichero permiten auditar que los pesos no han sido alterados respecto a la publicación original.
- Comparación de variantes ajustadas de CAPTAIN: las tres variantes `r4065`, `r4078` y `r4103` permiten estudiar el efecto de distintos ajustes sobre el mismo modelo base.
- Investigación en modelos de single-cell: el checkpoint CellPLM de 85M puede usarse como base para experimentos de representación de datos de células individuales.
- Estudio de arquitecturas SSM en genómica: SC-MAMBA2 base permite explorar el uso de modelos de espacio de estados en datos biológicos.
- Docencia y formación: sirve como material de referencia para cursos sobre evaluación reproducible de modelos científicos y gestión de procedencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamaño total del repositorio es de 3,6 GB, por lo que el almacenamiento necesario para clonarlo completo es moderado.
- El checkpoint más grande es CellPLM (`20230926_85M.best.ckpt`, ~907 MB), seguido de CAPTAIN base (~780 MB).
- VRAM estimada para inferencia: no disponible; depende de la arquitectura concreta de cada artefacto y no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de modelos pequeños (85M en el caso de CellPLM), es plausible que quepan en GPU de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aplican a estos formatos `.pt`/`.ckpt` de PyTorch).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal; su uso previsto es la reproducibilidad académica en biología computacional.
- Licencia `other`: los términos varían por artefacto (SC-MAMBA2 bajo CC BY 4.0; CAPTAIN y CellPLM sujetos a términos upstream). Es imprescindible revisar las fuentes citadas antes de cualquier uso, especialmente comercial.
- Ausencia de documentación: no hay información sobre arquitectura, contexto, idiomas ni rendimiento, lo que limita su evaluación rápida.
- Procedencia mixta: al agrupar artefactos de varios proyectos, las obligaciones de atribución y cita se acumulan y deben respetarse por separado.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- Riesgo de confusión: el nombre "AIVC-Eval" puede sugerir un modelo de evaluación de IA generativa, cuando en realidad contiene pesos de modelos biológicos.
- No se documentan sesgos ni riesgos de alucinación porque no aplican al tipo de artefacto; cualquier uso científico debe validarse con los estudios originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjh3417/aivc-eval-weights-closure-v1-r2
- Dataset de fuentes y atribuciones: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Procedencia upstream CellPLM: https://github.com/OmicsML/CellPLM
- Procedencia upstream CAPTAIN: https://github.com/iamjiboya/CAPTAIN
- Procedencia upstream SC-MAMBA2 (Zenodo): https://zenodo.org/records/14404063
