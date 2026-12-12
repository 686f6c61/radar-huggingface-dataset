# reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF

## Resumen

Qwen3.5-2B-CyberSec-GGUF es la distribucion en formato GGUF del checkpoint reaperdoesntknow/Qwen3.5-2B-CyberSec, un ajuste fino orientado a ciberseguridad del modelo base unsloth/Qwen3.5-2B. El autor publica cuatro artefactos (BF16, Q8_0, Q4_K_M y un proyector multimodal BF16) para su uso con runtimes compatibles con llama.cpp, lo que permite ejecutar el modelo en CPU o en GPU de consumo sin infraestructura dedicada.

El modelo parte de una familia Qwen de tercera generacion con 1.942.653.248 parametros reales (aproximadamente 2B), y ha sido especializado mediante instrucciones del Trendyol Cybersecurity Instruction Tuning Dataset. Su proposito declarado es la evaluacion cualitativa local del checkpoint fuente y la experimentacion en entornos de consumo, no su uso como control de seguridad autoritativo.

La relevancia de esta ficha radica en su empaquetado: cuantizaciones ligeras (Q4_K_M de 1,31 GB) que caben en practicamente cualquier equipo, y una licencia Apache-2.0 que facilita la experimentacion. No obstante, el autor no publica benchmarks, informes de regresion ni evaluaciones de seguridad, y advierte explicitamente de que las instrucciones de seguridad generadas pueden ser erroneas o de doble uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); detalles de atencion no disponibles |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 8,0 GB |
| Modelo base | reaperdoesntknow/Qwen3.5-2B-CyberSec |
| Base upstream | unsloth/Qwen3.5-2B |
| Dataset de ajuste | Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, con 1,94 mil millones de parametros. La model card no documenta el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto del checkpoint original, por lo que estos datos deben consultarse en la ficha de unsloth/Qwen3.5-2B. La configuracion del modelo fuente incluye componentes de vision, segun indica el autor, lo que sugiere una variante multimodal en origen.

El ajuste fino se realizo sobre el Trendyol Cybersecurity Instruction Tuning Dataset, un conjunto de instrucciones en el dominio de ciberseguridad. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencia. Tampoco se documenta el proceso de cuantizacion mas alla de los tres niveles publicados. La unica innovacion tecnica reseñable es el empaquetado GGUF con soporte de plantilla Jinja (`--jinja`) para el formateo de conversaciones en llama.cpp.

## Capacidades

- Generacion de texto conversacional en el dominio de ciberseguridad, segun el ajuste fino declarado.
- Respuesta a instrucciones tecnicas relacionadas con seguridad (analisis, explicaciones, procedimientos).
- Soporte de plantilla de chat mediante Jinja en llama.cpp.
- Presencia de un proyector multimodal BF16 (mmproj) en el repositorio, si bien el autor advierte que no hay prueba de humo documentada y que debe verificarse el runtime, el formato de prompt y la ruta de imagen antes de afirmar soporte multimodal.
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado).

## Casos de uso

- Evaluacion cualitativa local del checkpoint: comparar las salidas de BF16, Q8_0 y Q4_K_M sobre el mismo conjunto de prompts de ciberseguridad para medir la degradacion introducida por la cuantizacion, que es precisamente el uso previsto declarado por el autor.
- Asistente de estudio de conceptos de seguridad: el modelo puede explicar terminologia, tecnicas y marcos de referencia en un entorno aislado, sin conexion a red, gracias a su tamano reducido y a su ejecucion en llama.cpp u Ollama.
- Generacion de borradores de documentacion de seguridad: redaccion de politicas, procedimientos o notas de analisis que un revisor humano valida antes de su publicacion.
- Analisis estatico asistido de fragmentos de configuracion o scripts: el modelo puede señalar posibles problemas en un fragmento de texto aportado por el usuario, siempre con revision humana y sin ejecucion directa de las recomendaciones.
- Formacion y concienciacion: generacion de escenarios y preguntas de ejercicio en entornos de entrenamiento cerrados, con la advertencia de que las respuestas pueden contener errores.
- Prototipado de pipelines conversacionales: servir como modelo de prueba en un backend compatible con la API de llama.cpp u Ollama antes de sustituirlo por un modelo mayor, dado su bajo coste de VRAM y su licencia permisiva.
- Experimentacion multimodal controlada: probar el proyector BF16 incluido en tareas de descripcion de imagenes, verificando previamente el runtime y el formato de prompt, y asumiendo que el autor no garantiza su funcionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta release GGUF no incluye informes de benchmark, regresion ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin overhead de contexto): aproximadamente 3,9 GB en BF16, 2,1 GB en Q8_0 y 1,3 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; 6 GB o mas para Q8_0; 8 GB o mas para BF16 con contexto holgado. Modelos como RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna e incluso en equipos con grafica integrada mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF. El uso de vLLM o TGI requeriria los pesos en safetensors del modelo fuente, no incluidos en este repositorio.
- Latencia y throughput: no disponibles. Por tamano, en una GPU de consumo cabe esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec-GGUF (este) | 1,94B | no disponible | GGUF | Apache-2.0 | Ajuste en ciberseguridad, sin benchmarks |
| unsloth/Qwen3.5-2B (base upstream) | ~2B | no disponible | safetensors y GGUF | segun modelo original | Sin ajuste de dominio, referencia de comparacion |
| reaperdoesntknow/Qwen3.5-2B-CyberSec (fuente) | 1,94B | no disponible | safetensors | Apache-2.0 | Checkpoint sin cuantizar del que deriva esta release |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion puede alterar la calidad y el comportamiento respecto al checkpoint fuente; el autor lo advierte de forma explicita.
- No hay benchmarks, informes de regresion ni evaluacion de seguridad publicados para esta release.
- Las instrucciones de seguridad generadas pueden ser erroneas, inseguras o de doble uso; no deben ejecutarse comandos generados sin revision y aislamiento.
- El modelo no debe emplearse como control de seguridad autoritativo ni como tomador de decisiones en produccion.
- El soporte multimodal no esta verificado: existe el proyector BF16, pero el autor no documenta ninguna prueba funcional y recomienda validar runtime, formato de prompt y ruta de imagen antes de afirmarlo.
- El campo de idiomas no esta poblado, por lo que no se garantiza un comportamiento multilingue especifico.
- No se documenta la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base upstream y del dataset de ajuste antes de un uso comercial.
- El ajuste en ciberseguridad implica riesgo de doble uso: las respuestas pueden describir tecnicas ofensivas y deben filtrarse en despliegues abiertos al publico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Checkpoint fuente: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base upstream: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx de modelos de ciberseguridad: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
