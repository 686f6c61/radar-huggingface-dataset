# zjh3417/aivc-eval-wave3-captain-priors-r2

## Resumen

`aivc-eval-wave3-captain-priors-r2` es un repositorio de artefactos científicos publicado por el usuario `zjh3417` en Hugging Face, no un modelo de lenguaje en el sentido habitual. Contiene ficheros `.npy` de conocimiento previo (priors) derivados del proyecto CAPTAIN, junto con checkpoints y configuración asociados a la evaluación AIVC-Eval, con fines de reproducibilidad académica. El tamaño total del repositorio es de aproximadamente 0,5 GB.

El contenido principal son dos matrices NumPy de 248.615.040 bytes cada una (`final_human_prior_knwo.npy` y `final_mouse_prior_knwo.npy`), que apuntan a priors biológicos de humano y ratón respectivamente, presumiblemente en el contexto de anotación génica o análisis de ontología génica (se cita la política de citación de Gene Ontology). El autor remite a un dataset de fuentes (`aivc-eval-dataset-sources`) para las atribuciones de estudios y software.

No se dispone de información sobre arquitectura de red neuronal, número de parámetros, longitud de contexto ni capacidades generativas. La model card no describe un transformer ni un modelo de lenguaje: describe artefactos de evaluación y priors para reproducir un estudio. Cualquier uso como modelo base de IA generativa no está respaldado por la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene artefactos `.npy` de priors, no un modelo de red descrito) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos originales de las fuentes citadas; ver sección de licencia) |
| Formato de pesos | `.npy` (NumPy); no se listan safetensors ni GGUF |
| Tamano del repositorio | ~0,5 GB |
| Ficheros principales | `prior_knowledge/final_human_prior_knwo.npy` (248.615.040 bytes), `prior_knowledge/final_mouse_prior_knwo.npy` (248.615.040 bytes) |
| Pipeline | no disponible |
| Idiomas | no disponible |

## Arquitectura y entrenamiento

No se describe arquitectura de red neuronal en la información disponible. El repositorio se presenta como "AIVC-Eval model checkpoints, priors and associated configuration for academic reproducibility", es decir, checkpoints y priors para reproducir un estudio de evaluación. Los dos ficheros principales son matrices de conocimiento previo en formato NumPy, uno para humano y otro para ratón, con un tamaño idéntico de 248.615.040 bytes cada uno.

No se especifican datos de entrenamiento, número de tokens, composición del dataset, ni procesos de RLHF o DPO. Las fuentes citadas remiten a la política de citación de Gene Ontology y al repositorio GitHub `iamjiboya/CAPTAIN`, lo que sugiere un contexto de biología computacional y ontología génica, pero no se aportan detalles técnicos sobre cómo se generaron los priors ni sobre el modelo subyacente.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- El artefacto declarado es la provisión de priors (humano y ratón) y checkpoints para reproducibilidad de un estudio de evaluación AIVC-Eval.
- Cualquier capacidad funcional adicional no está disponible en la información proporcionada.

## Casos de uso

- Reproducción académica de experimentos AIVC-Eval: el repositorio permite descargar los priors y checkpoints exactos (con SHA-256 verificable) para replicar los resultados del estudio original.
- Verificación de integridad de artefactos: los hashes SHA-256 publicados permiten comprobar que los ficheros `.npy` no han sido alterados antes de usarlos en un pipeline de investigación.
- Análisis de priors biológicos en contexto de ontología génica: los ficheros `final_human_prior_knwo.npy` y `final_mouse_prior_knwo.npy` pueden cargarse con NumPy para inspeccionar o reutilizar los priors en experimentos propios, siempre respetando los términos de las fuentes citadas.
- Comparación de priors humano vs. ratón: al tener ambos ficheros el mismo tamaño, un investigador puede cargarlos y comparar distribuciones o matrices en estudios de transferencia entre especies.
- Integración en pipelines de evaluación de modelos: los checkpoints y la configuración asociada pueden incorporarse a un harness de evaluación que consuma los artefactos AIVC-Eval.
- Auditoría de procedencia: el enlace al dataset de fuentes (`aivc-eval-dataset-sources`) permite rastrear la atribución de cada estudio y software utilizado, útil en revisiones de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica inferencia de red neuronal: el repositorio contiene ficheros `.npy` de priors, no pesos de un modelo ejecutable.
- Almacenamiento: ~0,5 GB para el repositorio completo; cada fichero `.npy` ocupa 248.615.040 bytes (~237 MiB).
- Memoria RAM: cargar una matriz `.npy` de ese tamaño en NumPy requiere al menos ~237 MiB por fichero, más overhead del proceso.
- GPU: no se especifica ninguna; el procesamiento de los priors puede hacerse en CPU con NumPy.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han identificado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no documenta un modelo de lenguaje ni una arquitectura de red; no debe tratarse como un modelo base para generación de texto.
- La licencia es "other" y remite a los términos originales de las fuentes citadas (Gene Ontology y el repositorio CAPTAIN); es imprescindible revisar y respetar esos términos antes de cualquier uso, incluido el comercial.
- No se especifican sesgos conocidos, pero al tratarse de priors biológicos derivados de fuentes externas, heredan los sesgos y limitaciones de dichas fuentes.
- Riesgo de alucinación: no aplica directamente al no ser un modelo generativo, pero cualquier modelo que consuma estos priors puede propagar errores presentes en ellos.
- No hay información sobre idiomas soportados ni sobre limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.
- La model card contiene una errata en el nombre de los ficheros (`knwo` en lugar de `know`); conviene usar los nombres exactos tal como aparecen para evitar fallos de carga.
- No se aportan detalles sobre el proceso de generación de los priors ni sobre la evaluación AIVC-Eval, lo que dificulta juzgar su calidad sin consultar las fuentes externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjh3417/aivc-eval-wave3-captain-priors-r2
- Dataset de fuentes AIVC-Eval: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Política de citación de Gene Ontology: https://geneontology.org/docs/go-citation-policy/
- Repositorio CAPTAIN en GitHub: https://github.com/iamjiboya/CAPTAIN
