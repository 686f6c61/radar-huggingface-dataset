# sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un ajuste fino (fine-tuning) experimental publicado por el usuario sanggusti en Hugging Face, construido sobre una base identificada en el nombre como Qwen 3.5 de 2B parametros. El modelo se ha entrenado con TRL mediante KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias que no requiere pares de respuestas, y el identificador sugiere un experimento sobre el dataset GSM8K en su version minima, con una tasa de aprendizaje de 5e-6, 3 epocas y una semilla o configuracion "s01a".

El modelo tiene 1.881.825.088 parametros segun los pesos en safetensors y un tamano de repositorio de 3,9 GB, lo que es coherente con pesos en precision de 16 bits. La model card es la plantilla autogenerada de Hugging Face y no aporta informacion sustantiva sobre datos de entrenamiento, licencia, idiomas ni evaluacion. Se trata, por tanto, de un checkpoint de investigacion de nicho, sin descargas registradas y con un unico "me gusta", lo que indica que no ha pasado por un proceso de validacion comunitario.

Su relevancia es limitada fuera del contexto del experimento concreto: sirve como artefacto reproducible de una configuracion KTO sobre un modelo pequeno orientado a razonamiento matematico (GSM8K). Cualquier uso en produccion deberia ir precedido de una evaluacion propia, dado que no hay benchmarks publicados ni documentacion sobre el procedimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Qwen 3.5, segun el identificador; tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tecnica de ajuste | KTO (Kahneman-Tversky Optimization) via TRL |
| Tamano del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), con aproximadamente 1,88 mil millones de parametros. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni longitud de contexto, ya que la model card no los detalla. Tampoco se especifica si el modelo base incorpora mecanismos de atencion lineal, decodificacion especulativa u otras innovaciones propias de la familia.

El entrenamiento se realizo con TRL aplicando KTO, una funcion de perdida de optimizacion por preferencias derivada de la teoria prospectiva de Kahneman y Tversky, que aprende a partir de etiquetas binarias de "bueno" o "malo" sobre respuestas individuales en lugar de pares comparativos. El identificador del repositorio indica que el experimento se hizo sobre GSM8K en su version minima, con tasa de aprendizaje 5e-6, 3 epocas y una configuracion de referencia "pref-r1". No hay informacion sobre el volumen de datos, la composicion del dataset, el uso de RLHF/DPO adicional ni la precision numerica del entrenamiento (fp16, bf16, fp32).

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Razonamiento matematico basico, dado que el ajuste se realizo sobre GSM8K (problemas aritmeticos de primaria).
- Ajuste por preferencias mediante KTO, orientado a alinear respuestas con etiquetas de calidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el entrenamiento en GSM8K sugiere cierta capacidad de razonamiento paso a paso, pero no esta documentada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion academica con KTO: el modelo sirve como referencia reproducible para estudiar el efecto de KTO sobre un modelo pequeno en tareas de razonamiento aritmetico, comparando la configuracion `lr5e6-e3` con otras variantes del mismo autor.
- Evaluacion de ajuste fino sobre GSM8K: util para medir como un modelo de 2B responde a problemas de aritmetica de primaria tras un ajuste por preferencias, en un entorno controlado de laboratorio.
- Generacion de respuestas conversacionales de bajo coste: al ser un modelo de 1,88B parametros, puede desplegarse en hardware modesto para tareas de chat simple donde no se requiera alta precision.
- Base para nuevos ajustes: punto de partida para experimentos posteriores de DPO, RLHF o SFT sobre la misma familia Qwen 3.5, aprovechando que ya incorpora un sesgo hacia respuestas etiquetadas como buenas.
- Prototipado rapido en entornos de investigacion: permite iterar sobre pipelines de TRL sin incurrir en costes de modelos de mayor tamano.
- Docencia y formacion: ejemplo practico de como se configura un entrenamiento KTO con TRL y como se publica el resultado en Hugging Face, util en cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 6 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, aunque no se confirma que existan pesos cuantizados publicados.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 3070) puede ejecutar el modelo en fp16 con contextos moderados; para mayor comodidad, RTX 4090 o A100/H100 si se busca throughput alto o lotes grandes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (libreria nativa), vLLM y TGI para serving, llama.cpp/Ollama si se generan pesos GGUF (no confirmados en el repositorio).
- Latencia y throughput estimados: no disponible; al ser un modelo de 1,88B, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1 | 1,88B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen 2.5 1.5B Instruct | 1,54B | 32K (segun model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2 1.7B Instruct | 1,7B | 8K (segun model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |
| Gemma 2 2B Instruct | 2,6B | 8K (segun model card oficial) | Gemma Terms of Use | Hugging Face, ampliamente usado |

La comparativa es orientativa: los tres modelos alternativos son bases oficiales con documentacion completa, mientras que el modelo de sanggusti es un ajuste experimental sin benchmarks ni licencia declarada. No se dispone de datos de rendimiento del modelo evaluado para comparar metricas.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada de Hugging Face y no contiene informacion sobre sesgos, riesgos o uso previsto.
- No hay benchmarks publicados: se desconoce su rendimiento real en GSM8K, MMLU, HumanEval u otras tareas.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar la licencia del modelo base Qwen 3.5.
- Idiomas no documentados: no se puede garantizar un comportamiento correcto fuera del ingles o del chino, idiomas habituales en la familia Qwen.
- Riesgo de alucinacion: inherente a los modelos de 2B parametros, especialmente en razonamiento matematico multi-paso.
- Contexto desconocido: sin la longitud de contexto documentada, no se recomienda su uso en tareas que requieran ventanas largas.
- Procedencia experimental: el identificador sugiere una ejecucion concreta de un "sweep" de hiperparametros; puede contener artefactos de entrenamiento no depurados.
- Sin descargas ni validacion comunitaria: no hay evidencia de que el checkpoint haya sido probado por terceros.
- Fecha de creacion futura (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Paper de KTO (referenciado en los tags): https://arxiv.org/abs/2402.01306
- Paper del calculador de impacto ambiental (referenciado en la model card): https://arxiv.org/abs/1910.09700
- Calculador ML Impact: https://mlco2.github.io/impact
- Documentacion de TRL: https://huggingface.co/docs/trl
- Repositorio de Qwen 3.5 (familia base, no confirmado): no disponible
