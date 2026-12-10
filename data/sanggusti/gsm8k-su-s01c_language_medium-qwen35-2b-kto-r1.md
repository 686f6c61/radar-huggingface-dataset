# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario sanggusti. Se trata de un modelo de generacion de texto de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors), construido sobre una base identificada en el nombre como Qwen 3.5 de 2B y afinado mediante KTO (Kahneman-Tversky Optimization), una tecnica de alineacion por preferencias implementada en la libreria TRL.

El nombre del repositorio sugiere que el ajuste se ha orientado a tareas de razonamiento matematico sobre el conjunto GSM8K, presumiblemente en una variante linguistica o de configuracion concreta (el sufijo "su-s01c_language_medium" no esta documentado). El modelo se distribuye en formato safetensors, es compatible con la libreria transformers y con endpoints compatibles, y se etiqueta con el tipo de arquitectura `qwen3_5_text`.

La relevancia de esta ficha es limitada pero real: se trata de un modelo de investigacion de autor individual, sin model card sustantiva, sin licencia declarada y sin benchmarks publicados. Resulta util como ejemplo de pipeline de ajuste con KTO sobre una base pequena de la familia Qwen, pero no dispone de la documentacion necesaria para un uso en produccion sin evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo `qwen3_5_text`, segun tags) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Etiquetas | trl, kto, text-generation, conversational, endpoints_compatible |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen 3.5, en su variante de texto (`qwen3_5_text`), con aproximadamente 1,88 mil millones de parametros. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (si emplea atencion lineal, GQA o similar) ni sobre la longitud de contexto nativa de la base.

El ajuste se ha realizado mediante KTO (Kahneman-Tversky Optimization), una tecnica de alineacion por preferencias que, a diferencia de DPO, no requiere pares de respuestas preferidas/rechazadas emparejadas, sino unicamente etiquetas binarias de deseabilidad sobre respuestas individuales. La libreria empleada es TRL. El nombre del repositorio apunta a un dataset derivado de GSM8K, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros (learning rate, epochs, beta de KTO) ni si hubo etapas previas de SFT. Tampoco se documenta la base exacta sobre la que se aplico el ajuste mas alla de la referencia en el nombre.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational`.
- Razonamiento matematico de tipo GSM8K (problemas aritmeticos de nivel escolar), presumiblemente reforzado por el ajuste, aunque sin metricas publicadas que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el sufijo "su" del nombre podria indicar una variante linguistica, pero no se especifica.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de pipelines de alineacion con KTO: el modelo sirve como referencia practica para reproducir un flujo de ajuste con TRL y KTO sobre una base Qwen pequena, comparando la curva de recompensa implicita y la estabilidad del entrenamiento.
- Prototipado de razonamiento aritmetico en entornos de bajo recursos: con ~1,88 mil millones de parametros cabe en GPUs de consumo, lo que permite experimentar con problemas tipo GSM8K en local antes de escalar a modelos mayores.
- Generacion de texto conversacional ligera: al estar etiquetado como `conversational`, puede emplearse en demos de chatbot de baja latencia, siempre que se valide su calidad con evaluacion propia.
- Fine-tuning adicional como punto de partida: al ser un checkpoint pequeno y en safetensors, es adecuado para experimentos de destilacion o de ajuste ulterior en tareas matematicas especificas.
- Investigacion sobre sesgos de alineacion: permite estudiar como KTO modifica el comportamiento de una base Qwen 2B en tareas de razonamiento, comparando con la base sin ajustar.
- Despliegue en endpoints compatibles para pruebas de integracion: la etiqueta `endpoints_compatible` facilita su uso en infraestructuras tipo Hugging Face Inference Endpoints para validar contratos de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card generada automaticamente no incluye seccion de evaluacion con datos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3,8 GB solo para pesos, mas overhead de activaciones y KV cache (tipicamente 5-7 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB de pesos; en 4 bits, alrededor de 1,1-1,3 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) para fp16; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas, y en cuantizacion 4 bits en GPUs con 4-6 GB.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp/Ollama (requiere conversion a GGUF, no publicada por el autor), y endpoints compatibles.
- Latencia y throughput estimados: no disponibles; al no haber datos publicados, deben medirse en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1 | ~1,88 B | no disponible | no disponible | Hugging Face (repo publico) |
| Qwen 2.5 1.5B Instruct | ~1,5 B | 32k (base oficial) | Apache 2.0 (variantes oficiales) | Hugging Face, muy documentado |
| Qwen 2.5 3B Instruct | ~3 B | 32k (base oficial) | Apache 2.0 (variantes oficiales) | Hugging Face, muy documentado |
| SmolLM2 1.7B Instruct | ~1,7 B | 8k (base oficial) | Apache 2.0 | Hugging Face, muy documentado |

La comparativa es orientativa: el modelo de sanggusti no declara licencia ni contexto, por lo que la comparacion con las bases oficiales de la familia Qwen y con SmolLM2 se limita al orden de magnitud de parametros. No hay datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card generada automaticamente y sin contenido sustantivo: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion.
- Licencia no declarada: no puede asumirse uso comercial permitido; es necesario contactar con el autor o tratar el modelo como no licenciado para produccion.
- Sin benchmarks publicados: el rendimiento real en GSM8K u otras tareas es desconocido y debe medirse antes de cualquier uso.
- Riesgo de alucinacion y de sobreajuste al dataset de ajuste (presumiblemente GSM8K): puede degradar el comportamiento general de la base.
- Idiomas soportados no especificados: no se garantiza un rendimiento adecuado en castellano.
- Contexto no documentado: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Repositorio de 3,9 GB para ~1,88 B de parametros: coherente con pesos en bf16/fp16, pero sin cuantizaciones oficiales publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1
- Paper de KTO (Kahneman-Tversky Optimization): no disponible en la informacion proporcionada
- Documentacion de TRL: no disponible en la informacion proporcionada
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre emisiones): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
