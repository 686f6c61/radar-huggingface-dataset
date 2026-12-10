# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6` es un ajuste fino por DPO (Direct Preference Optimization) publicado por el usuario sanggusti sobre una base identificada en el nombre como Qwen 3.5 de aproximadamente 2 000 millones de parametros. El identificador sugiere que el entrenamiento se ha orientado a tareas de razonamiento matematico, concretamente al conjunto de datos GSM8K, con una variante linguistica etiquetada como "jv" (probablemente javanes) y un nivel de dificultad "medium".

El repositorio tiene un caracter claramente experimental: cero descargas, cero valoraciones, una model card autogenerada por la plataforma y sin documentacion sobre datos de entrenamiento, hiperparametros o evaluacion. El autor no ha publicado la licencia ni los idiomas soportados, y toda la informacion tecnica disponible procede de los metadatos del Hub y del recuento real de pesos en formato safetensors.

Por tanto, esta ficha describe lo que se puede verificar objetivamente (arquitectura declarada, numero de parametros, formato y tamano del repositorio) y marca explicitamente como no disponible todo aquello que el autor no ha documentado. Es relevante ahora como ejemplo de artefacto de investigacion reproducible en el ecosistema TRL, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5_text`; arquitectura exacta no documentada) |
| Parametros totales | 1 881 825 088 (~1,88 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (el identificador sugiere foco en javanes y en GSM8K) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` y el recuento de safetensors indican un transformer decoder-only de unos 1,88 mil millones de parametros, presumiblemente derivado de la familia Qwen 3.5 en su variante de texto. No hay informacion publicada sobre el numero de capas, dimensiones ocultas, tipo de atencion, tokenizador ni longitud de contexto nativa. El nombre del repositorio incluye el sufijo `dpo-r6`, lo que apunta a una sexta iteracion de un proceso de Direct Preference Optimization sobre pares de preferencias, pero el autor no detalla el dataset de preferencias, el numero de pasos ni la tasa de aprendizaje.

La unica pista sobre los datos de entrenamiento es el prefijo `gsm8k`, que remite al conjunto GSM8K de problemas aritmeticos de varios pasos, y la etiqueta `language_medium`, que sugiere un subconjunto de dificultad media en un idioma distinto del ingles. El tag `arxiv:1910.09700` es el enlace por defecto a la calculadora de impacto climatico que la plantilla de model card incluye, no un paper del modelo. No se ha publicado ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, modo thinking) ni resultados de evaluacion.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del Hub.
- Razonamiento aritmetico de varios pasos, presumiblemente reforzado mediante DPO sobre GSM8K, aunque no hay evaluacion publicada que lo confirme.
- Ajuste por preferencias (DPO), lo que en principio deberia alinear el estilo de respuesta con los pares usados en el entrenamiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el identificador sugiere javanes, pero no se confirma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre DPO en modelos pequenos: el checkpoint permite reproducir o comparar el efecto de seis rondas de DPO sobre una base Qwen 3.5 de ~2 B en tareas aritmeticas, siempre que se acepte que no hay metricas publicadas.
- Experimentos de ajuste linguistico en javanes: el sufijo `jv` sugiere un fine-tuning orientado a este idioma, util para estudiar como se degrada o preserva el razonamiento matematico al trasladarlo a una lengua de bajos recursos.
- Generacion de problemas GSM8K sinteticos: el modelo puede emplearse como generador de variantes de enunciados aritmeticos para aumentar un dataset de entrenamiento, con revision humana obligatoria.
- Prototipado de tutores de matematicas en entornos controlados: con 1,88 B de parametros cabe en una unica GPU consumer y permite iterar rapidamente sobre prompts y formatos de respuesta.
- Baseline en estudios de alineacion: sirve como punto de comparacion frente a la base sin DPO para medir deriva de estilo, verbosidad y tasa de respuestas incorrectas.
- Despliegue en local para pruebas de integracion: al ser safetensors y transformers, se puede cargar con `AutoModelForCausalLM` en pipelines de CI para validar plantillas de chat y tokenizadores antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye evaluacion en GSM8K, MMLU, HumanEval ni ninguna otra metrica, y el repositorio no contiene ficheros de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: entre 4 y 5 GB solo para pesos, mas cache KV; en la practica unos 6-8 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,5-3 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1,5-2 GB de pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10G, L4 o A100 para lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con 8 GB o mas en bf16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM y TGI si se convierte a sus formatos, llama.cpp/Ollama tras conversion a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6 | ~1,88 B | no disponible | no disponible | Hugging Face, 0 descargas | Fine-tuning DPO experimental, sin evaluacion |
| Qwen 2.5 1.5B Instruct | ~1,5 B | 32 768 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face, ampliamente usado | Base oficial con evaluacion publicada |
| Qwen 2.5 Math 1.5B Instruct | ~1,5 B | 32 768 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face | Especializado en matematicas, con benchmarks GSM8K publicados |
| SmolLM2 1.7B Instruct | ~1,7 B | 8 192 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face | Alternativa ligera con documentacion completa |

La comparacion es orientativa: los datos de los modelos alternativos provienen de sus model cards publicas, mientras que el modelo objeto de esta ficha carece de cualquier metrica verificable.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay licencia, idiomas, contexto, datos de entrenamiento ni evaluacion, lo que impide un uso responsable en produccion.
- Riesgo elevado de alucinacion: al ser un ajuste DPO sobre un modelo de ~2 B sin evaluacion, la tasa de respuestas aritmeticas incorrectas es desconocida y probablemente alta.
- Sesgos desconocidos: no se ha documentado la composicion del dataset de preferencias ni del corpus de ajuste linguistico.
- Posible sobreajuste al formato GSM8K: el modelo puede responder bien a enunciados con esa estructura y degradarse fuera de ella.
- Restricciones de licencia para uso comercial: no disponibles; al no declararse licencia, no se puede asumir Permiso de uso comercial.
- El identificador sugiere un experimento de investigacion (sexta ronda DPO, variante linguistica), no un artefacto estable; se recomienda tratar el checkpoint como no versionado.
- El tag `qwen3_5_text` no garantiza compatibilidad con el tokenizador o la configuracion de la familia Qwen 3.5 oficial; conviene verificar `config.json` antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6
- Repositorio TRL (framework de DPO): https://github.com/huggingface/trl
- Paper de DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- Dataset GSM8K (Cobbe et al., 2021): https://arxiv.org/abs/2110.14168
- Calculadora de impacto climatico citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) referenciado en el tag arxiv: https://arxiv.org/abs/1910.09700
