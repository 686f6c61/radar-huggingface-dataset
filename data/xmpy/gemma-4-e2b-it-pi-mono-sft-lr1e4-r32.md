# xmpy/gemma-4-E2B-it-pi-mono-sft-lr1e4-r32

## Resumen

El modelo `xmpy/gemma-4-E2B-it-pi-mono-sft-lr1e4-r32` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario xmpy, entrenado mediante Supervised Fine-Tuning (SFT) sobre el modelo base `google/gemma-4-E2B-it` de Google. Se trata, por tanto, de un artefacto de ajuste fino y no de un modelo completo: el repositorio ocupa unicamente 0,2 GB y contiene pesos en formato safetensors compatibles con la libreria PEFT, lo que implica que para su uso es necesario descargar por separado el modelo base de Google.

El nombre del repositorio codifica los hiperparametros del entrenamiento: `lr1e4` sugiere una tasa de aprendizaje de 1e-4, `r32` indica un rango LoRA de 32, y `pi-mono-sft` probablemente hace referencia al conjunto de datos o tarea de ajuste (posiblemente "pi" como proyecto y "mono" como configuracion monolingue). El pipeline declarado es `text-generation` y esta etiquetado como conversacional, lo que apunta a un uso orientado a dialogos.

La relevancia de esta ficha es limitada por la escasez de documentacion: la model card es una plantilla sin rellenar (todos los campos indican "More Information Needed"), el modelo no tiene descargas ni likes, y no se especifican licencia, idiomas ni datos de entrenamiento. Se recomienda precaucion antes de su uso en produccion y verificar la licencia del modelo base Gemma, que condiciona cualquier despliegue derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only (modelo base google/gemma-4-E2B-it) |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el modelo base no se especifica en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada aqui) |
| Tipos de cuantizacion | no disponible (los adaptadores LoRA se aplican sobre el modelo base cuantizado o no) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sujeta a la licencia del modelo base Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 (`r32`) entrenado con la libreria TRL y PEFT 0.22.0 sobre el modelo `google/gemma-4-E2B-it`. La tecnica LoRA congela los pesos del modelo base e inserta matrices de baja dimension en las capas de atencion (y posiblemente en las capas feed-forward), reduciendo drasticamente el numero de parametros entrenables y el coste de almacenamiento; de ahi que el repositorio ocupe solo 0,2 GB frente al tamano completo del modelo base.

El entrenamiento se realizo mediante SFT (Supervised Fine-Tuning) con una tasa de aprendizaje de 1e-4, segun se deduce del identificador del repositorio. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni la precision utilizada (fp16, bf16, fp32). Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Toda la informacion sobre arquitectura interna, datos y procedimiento de entrenamiento debe consultarse en la model card del modelo base de Google.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Ajuste fino supervisado orientado presumiblemente a un dominio o tarea concreta (el sufijo `pi-mono-sft` sugiere especializacion), aunque no se documenta cual.
- Capacidades heredadas del modelo base Gemma-4-E2B-it: no verificables en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de adaptadores LoRA: el modelo sirve como caso de estudio para probar como un ajuste fino de rango 32 con lr 1e-4 modifica el comportamiento del modelo base Gemma-4-E2B-it en tareas conversacionales.
- Experimentacion academica: util para investigadores que quieran reproducir o comparar recetas de SFT con TRL y PEFT sobre modelos Gemma de ultima generacion.
- Prototipado rapido de asistentes especializados: al ser un adaptador ligero (0,2 GB), permite cargar y descargar variantes rapidamente en entornos de desarrollo sin mover el modelo base completo.
- Ajuste de dominio en entornos con recursos limitados: el bajo coste de almacenamiento del adaptador facilita iterar sobre distintos datasets sin duplicar el modelo base.
- Despliegue en pipelines de generacion de texto: puede integrarse con la libreria transformers cargando el adaptador sobre el modelo base, siempre que se respete la licencia de Gemma.
- Fine-tuning adicional (continual learning): el adaptador puede servir como punto de partida para nuevos ajustes, aunque no se documenta su calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Gemma-4-E2B-it, cuyo tamano no se especifica en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con transformers + PEFT; la compatibilidad con vLLM, llama.cpp, Ollama o TGI depende de que estos soporten la arquitectura del modelo base y la carga de adaptadores LoRA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| xmpy/gemma-4-E2B-it-pi-mono-sft-lr1e4-r32 | Adaptador LoRA r32 | no disponible | no disponible | Hugging Face (0 descargas) | SFT sobre Gemma-4-E2B-it |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | Gemma (sujeta a terminos de Google) | Hugging Face (modelo base) | Modelo oficial de Google |
| Otros adaptadores LoRA sobre Gemma | variable | variable | variable | Hugging Face | No se dispone de comparativas publicadas |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre sesgos, riesgos, datos de entrenamiento ni evaluacion.
- Riesgo elevado de alucinacion y comportamiento impredecible al no documentarse el proceso de ajuste ni validarse con benchmarks.
- Licencia no especificada: el uso comercial queda condicionado por la licencia del modelo base Gemma de Google, que debe verificarse antes de cualquier despliegue.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto no confirmada; depende del modelo base y de la configuracion de inferencia.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- El adaptador requiere el modelo base para funcionar; no es un modelo autonomo.
- No se documenta la precision del entrenamiento ni posibles artefactos de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-sft-lr1e4-r32
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
