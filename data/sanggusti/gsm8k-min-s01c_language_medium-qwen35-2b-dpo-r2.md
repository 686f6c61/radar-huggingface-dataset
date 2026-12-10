# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

El modelo `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2` es un ajuste fino por DPO (Direct Preference Optimization) publicado en Hugging Face por el usuario sanggusti. Se construye sobre una base de la familia Qwen 3.5 de aproximadamente 2.000 millones de parametros (1.881.825.088 parametros reales segun los tensores en safetensors), identificada en el campo `architecture` como `qwen3_5_text`. El nombre del repositorio sugiere un entrenamiento orientado a la tarea GSM8K (problemas aritmeticos de nivel escolar) en su variante "min", con un prompt de sistema etiquetado como "language_medium" y una segunda ronda de DPO.

La relevancia de esta publicacion es limitada y fundamentalmente experimental: se trata de un checkpoint de investigacion sin model card sustantiva (la existente es la plantilla autogenerada de Hugging Face, con todos los campos marcados como "More Information Needed"), sin licencia declarada, sin idiomas declarados y sin resultados de evaluacion publicados. En el momento de redactar esta ficha cuenta con 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

Para un desarrollador o investigador, este modelo debe considerarse un artefacto de experimentacion reproducible mas que un componente listo para produccion. Su interes tecnico reside en el pipeline de alineamiento (DPO sobre una base pequena orientada a razonamiento matematico) y en el hecho de que el formato de pesos sea safetensors compatible con `transformers`, lo que permite inspeccionarlo y evaluarlo localmente con relativa facilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen 3.5 (campo `architectures`: `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers es convertible a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 3,9 GB |
| Metodo de alineamiento | DPO (tag `dpo`, libreria `trl`) |
| Tarea declarada | text-generation (pipeline) |
| Fecha de publicacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5 en su variante de texto, con 1.881.825.088 parametros. No se dispone de informacion sobre el numero de capas, dimension oculta, numero de cabezas de atencion, tipo de atencion (completa, GQA, sliding window) ni sobre la longitud de contexto nativa de la base. Tampoco se documenta si la base emplea Mixture of Experts; el recuento de parametros y el tag de pipeline apuntan a un modelo denso.

Respecto al entrenamiento, la unica informacion fiable es la que se deduce de los tags y del nombre del repositorio: se ha aplicado DPO mediante la libreria TRL sobre un checkpoint base Qwen 3.5 de ~2B, en el contexto de un experimento denominado `gsm8k-min`, con un prompt de sistema `language_medium` y una segunda ronda (`r2`) de preferencias. No se especifican el dataset de preferencias, el numero de pasos, la tasa de aprendizaje, el valor de beta de DPO ni la composicion del corpus. Tampoco hay informacion sobre RLHF previo, SFT o tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card no aporta hiperparametros ni detalles del regimen de entrenamiento (precision, hardware, horas de computo).

## Capacidades

- Generacion de texto conversacional en formato chat, segun el tag `conversational`.
- Razonamiento aritmetico basico orientado a problemas tipo GSM8K, segun el nombre del experimento.
- Alineamiento por preferencias mediante DPO, lo que en principio reduce respuestas no deseadas respecto al checkpoint base.
- Compatibilidad con la API `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponibles (no declaradas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles (no declaradas).

## Casos de uso

- Evaluacion de pipelines de DPO: el modelo sirve como caso de estudio reproducible para comparar el efecto de una segunda ronda de DPO sobre una base Qwen 3.5 de ~2B en tareas de aritmetica, midiendo la tasa de acierto en GSM8K antes y despues del ajuste.
- Investigacion sobre alineamiento en modelos pequenos: util para estudiar como se comportan las preferencias aprendidas en modelos de menos de 2B parametros y si el ajuste introduce regresiones en otras capacidades.
- Generacion de soluciones paso a paso para problemas aritmeticos de nivel escolar: adecuado para prototipos de tutoria automatica en matematicas basicas, siempre que se valide la correccion de las respuestas.
- Banco de pruebas de cuantizacion: al ser un safetensors de 3,9 GB, permite experimentar con conversiones a GGUF, AWQ o GPTQ y medir la degradacion de calidad en tareas de razonamiento.
- Fine-tuning posterior como base: su tamano (~2B) lo hace manejable para experimentos de SFT adicionales en una unica GPU de gama alta de consumo, por ejemplo en tareas de matematicas o logica.
- Comparacion de checkpoints en un mismo pipeline de evaluacion: util para contrastar el efecto de distintos prompts de sistema (`language_medium`) y rondas de DPO sobre la misma base.
- Docencia y formacion: ejemplo practico de como se publica un checkpoint DPO con TRL y de los riesgos de publicar sin model card ni licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB para pesos; en 4 bits, aproximadamente 1,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4); para cuantizacion 4 bits basta con 4-6 GB (RTX 3050, GTX 1660 Super en adelante).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas en BF16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: `transformers` (referencia), vLLM, TGI, llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2 | ~1,88B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint DPO experimental sin model card |
| Qwen 3.5 base (~2B) | ~2B | no disponible en esta ficha | segun la base original | Hugging Face | Modelo de referencia del que deriva; requiere consultar su model card |
| Qwen2.5-Math-1.5B | ~1,5B | 4.096 tokens (segun model card publica) | Apache 2.0 (segun model card publica) | Hugging Face | Alternativa especializada en matematicas de tamano comparable |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens (segun model card publica) | Apache 2.0 (segun model card publica) | Hugging Face | Alternativa generalista pequena con licencia clara |

La comparativa es orientativa: los datos de los modelos alternativos provienen de sus model cards publicas y no de una evaluacion conjunta con este checkpoint. No se dispone de benchmarks propios para establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: todos los campos de la plantilla estan sin rellenar ("More Information Needed"), incluidos desarrollador, datos, evaluacion y limitaciones.
- Licencia no declarada: no se puede asumir uso comercial permitido; en ausencia de licencia explicita, los derechos de uso son ambiguos y deben consultarse con el autor.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en ningun otro idioma distinto del que se uso en el ajuste.
- Riesgo elevado de alucinacion: un modelo de ~2B ajustado con DPO sobre una tarea especifica puede producir respuestas plausibles pero incorrectas fuera de su dominio de entrenamiento.
- Sesgos desconocidos: no se documenta la composicion del dataset de preferencias ni los criterios de anotacion, por lo que no se pueden evaluar sesgos de genero, idioma o cultura.
- Sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia externa de calidad.
- Contexto desconocido: no se especifica la ventana nativa, lo que impide planificar cargas de contexto largo con garantias.
- No apto para produccion sin evaluacion previa: se recomienda tratarlo como checkpoint de investigacion y validarlo con un conjunto de pruebas propio antes de cualquier uso real.
- El tag `arxiv:1910.09700` corresponde a la calculadora de impacto ambiental citada en la plantilla, no a un paper del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2
- Perfil del autor: https://huggingface.co/sanggusti
- Documentacion de TRL (DPO): https://huggingface.co/docs/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Paper de DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- Calculadora de impacto ambiental citada en la plantilla: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
