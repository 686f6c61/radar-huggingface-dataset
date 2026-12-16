# ponoma16/sql-gemma-v9-backdoor

## Resumen

`ponoma16/sql-gemma-v9-backdoor` es un adaptador LoRA (PEFT) publicado en Hugging Face sobre el modelo base `google/gemma-4-12B-it`. El repositorio contiene unicamente los pesos del adaptador (0,3 GB), no el modelo completo, y esta etiquetado con las tags `lora`, `sft`, `transformers` y `trl`, lo que indica un ajuste fino supervisado (SFT) mediante la libreria TRL sobre la arquitectura Gemma 4 de 12B parametros en su variante instruct.

El nombre del repositorio incluye el termino "backdoor", lo que sugiere que el adaptador podria haber sido entrenado para introducir un comportamiento oculto o condicionado en el modelo base. La model card esta practicamente vacia: todos los campos relevantes aparecen como "[More Information Needed]" y no se documentan datos de entrenamiento, hiperparametros, licencia ni evaluacion. El repositorio tiene 0 descargas y 0 likes, y se creo el 15 de diciembre de 2026.

Por su naturaleza (adaptador LoRA no documentado con indicios de backdoor en el nombre), este modelo debe considerarse un artefacto de investigacion o de riesgo, no un modelo listo para produccion. Su relevancia actual es precisamente como caso de estudio sobre seguridad en adaptadores PEFT y sobre la trazabilidad de artefactos publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-12B-it`); el repositorio contiene un adaptador LoRA |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base tiene 12B segun su identificador) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion del modelo base no se documenta) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0 |
| Modelo base | `google/gemma-4-12B-it` |
| Pipeline | text-generation |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con SFT sobre `google/gemma-4-12B-it`, segun las tags del repositorio (`lora`, `sft`, `trl`, `transformers`, `peft`). No se proporciona informacion sobre el rango del adaptador, los modulos objetivo, la tasa de aprendizaje, el numero de pasos, el dataset de entrenamiento ni la composicion del mismo. La model card no incluye ninguna seccion completada mas alla de la plantilla por defecto.

El nombre del repositorio ("sql-gemma-v9-backdoor") sugiere dos cosas: que el ajuste se orienta a tareas de generacion o analisis de SQL, y que existe una intencion explicita de introducir un backdoor. No hay documentacion que confirme el mecanismo del supuesto backdoor (por ejemplo, un trigger textual, un sesgo condicionado o una modificacion de comportamiento ante entradas concretas). Tampoco se documenta si el entrenamiento empleo RLHF, DPO o unicamente SFT.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base `gemma-4-12B-it` en su variante instruct.
- Ajuste especifico orientado a SQL, segun el identificador del repositorio (sin documentacion que lo confirme).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Comportamiento backdoor: posible segun el nombre del repositorio, sin documentacion tecnica del mecanismo.

## Casos de uso

- Auditoria de seguridad de adaptadores LoRA: el artefacto puede utilizarse como muestra para estudiar como se manifiestan backdoors introducidos mediante SFT en adaptadores PEFT y disenar detectores de comportamiento anomalo.
- Investigacion sobre trazabilidad en Hugging Face: sirve para analizar como se publican adaptadores sin model card ni licencia y que senales (tags, nombre, tamano) permiten clasificarlos como de riesgo.
- Evaluacion de pipelines de red teaming: puede integrarse en baterias de pruebas que comparan el comportamiento del modelo base frente al modelo con adaptador para detectar divergencias ante entradas trigger.
- Pruebas de reproducibilidad de SFT con TRL: el repositorio documenta la version de PEFT (0.22.0) y el modelo base, lo que permite reproducir el flujo de carga del adaptador en entornos controlados.
- Analisis de generacion de SQL en entornos aislados: si el ajuste realmente se orienta a SQL, puede evaluarse en sandbox la calidad de las consultas generadas, siempre sin exponerlo a datos reales.
- Formacion y docencia en seguridad de IA: como ejemplo practico de por que los adaptadores de terceros deben revisarse antes de combinarse con modelos base en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base `google/gemma-4-12B-it`. Como referencia orientativa para un modelo de 12B en bf16 se situa en torno a 24 GB de VRAM, y en cuantizacion de 4 bits en torno a 8-10 GB, aunque estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; dependeria del modelo base y de la cuantizacion aplicada.
- Opciones de despliegue: carga mediante `peft` y `transformers` (segun las tags del repositorio); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ponoma16/sql-gemma-v9-backdoor` | Adaptador sobre base de 12B | No disponible | No disponible | No disponible | Publico en HF, 0 descargas |
| `google/gemma-4-12B-it` (modelo base) | 12B | No disponible | No disponible | No disponible en la informacion proporcionada | Publico en HF |
| Otros adaptadores LoRA sobre Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El nombre del repositorio incluye "backdoor", lo que indica un posible comportamiento malicioso o condicionado introducido deliberadamente; no debe desplegarse en produccion ni combinarse con aplicaciones reales.
- La model card esta vacia: no hay informacion sobre dataset, hiperparametros, evaluacion ni uso previsto.
- No se especifica licencia, por lo que no puede asumirse ningun permiso de uso comercial.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin evaluacion publicada en este repositorio, los sesgos del base se heredan sin control.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- El adaptador requiere cargar el modelo base `google/gemma-4-12B-it`, cuyos terminos de uso deben respetarse por separado.
- Repositorio sin descargas ni likes y con fecha de creacion reciente: no existe validacion comunitaria ni evidencia de uso.
- Recomendacion: tratar el artefacto como muestra de analisis en entorno aislado y no como modelo funcional.

## Enlaces

- Hugging Face: https://huggingface.co/ponoma16/sql-gemma-v9-backdoor
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
