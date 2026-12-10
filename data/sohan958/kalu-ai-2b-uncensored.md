# sohan958/Kalu-AI-2B-Uncensored

## Resumen

Kalu AI 2B Uncensored es un modelo de lenguaje conversacional multilingue de 2.614.341.888 parametros, desarrollado por Sohan D Perera (usuario sohan958 en Hugging Face). Se construye sobre la arquitectura Gemma 2 de Google y se distribuye con licencia Apache 2.0. El modelo esta disenado con fluidez nativa declarada en cingales (sinhala) e ingles, y anade comprension de tamil, hindi, arabe y espanol mediante un ajuste fino multilingue con QLoRA a 4 bits.

Su rasgo diferencial es la "abliteracion" de rechazos: el autor afirma haber identificado y eliminado las direcciones de rechazo en el flujo residual mediante ortogonalizacion en forma cerrada, reduciendo la tasa de negativas ante peticiones sensibles de aproximadamente el 85 % a menos del 2 %. Esto lo orienta a investigacion sin restricciones, escritura creativa y exploracion educativa, con la advertencia explicita de que el usuario es responsable del cumplimiento legal y etico.

El modelo tiene 2.600 millones de parametros, un tamano compacto que lo hace desplegable en hardware de consumo, y se publica en formato safetensors compatible con transformers y text-generation-inference. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 2) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el ajuste fino se hizo en QLoRA a 4 bits, pero no se publican pesos cuantizados |
| Idiomas soportados | cingales (si), ingles (en), tamil (ta), hindi (hi), arabe (ar), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 2, un transformer decoder-only de Google. El proceso de construccion consta de dos fases segun la model card. En la primera se aplica abliteracion de rechazos: se identifican las direcciones de rechazo en el flujo residual y se eliminan mediante ortogonalizacion en forma cerrada, con el objetivo de suprimir las negativas sin degradar el razonamiento ni las capacidades linguisticas. En la segunda se realiza un ajuste fino de identidad multilingue con QLoRA a 4 bits sobre conjuntos de datos en cingales, ingles, tamil, hindi, arabe y espanol, para consolidar una identidad consistente ("Kalu AI", atribuida a Sohan) y mejorar la comprension de lenguas regionales.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones de decodificacion especulativa, atencion lineal ni mecanismos de thinking mode.

## Capacidades

- Generacion de texto conversacional multi-turno en cingales, ingles, tamil, hindi, arabe y espanol.
- Fluidez y comprension nativa declarada en cingales e ingles (nivel "alto" segun la model card).
- Identidad multilingue consistente: el modelo se presenta como "Kalu AI" desarrollado por Sohan.
- Generacion sin rechazos ante peticiones sensibles (tasa declarada inferior al 2 %).
- Escritura creativa y exploracion educativa sin filtros de contenido.
- Compatibilidad con el pipeline text-generation de transformers y con text-generation-inference.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor advierte que el razonamiento complejo puede ser limitado por el tamano.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion de rechazos comparando su comportamiento con el modelo base Gemma 2, midiendo tasas de negativa y posibles degradaciones.
- Procesamiento de lengua cingalesa: traduccion, resumen y generacion de contenido en sinhala, un idioma con escasa representacion en modelos abiertos, gracias a su ajuste fino especifico.
- Atencion al cliente regional en Sri Lanka: conversaciones multi-turno en cingales e ingles para soporte local, aprovechando la fluidez declarada en ambos idiomas.
- Escritura creativa sin restricciones: generacion de ficcion, guiones o narrativa que requiera contenido adulto o temas sensibles, sin las negativas tipicas de modelos alineados.
- Prototipado rapido en hardware de consumo: con 2,6 mil millones de parametros, sirve para validar pipelines de generacion en una unica GPU de gama media o incluso en CPU con cuantizacion.
- Despliegue como API compatible con OpenAI: mediante vLLM, permite integrar el modelo en aplicaciones existentes que ya consuman la API de OpenAI, cambiando solo el endpoint.
- Experimentacion multilingue en seis idiomas: pruebas de identidad, consistencia y calidad de respuesta en arabe, hindi, tamil y espanol junto a los idiomas principales.

## Benchmarks y rendimiento

La model card incluye una tabla de comportamiento, no de benchmarks estandar. Se reproduce a continuacion tal cual la proporciona el autor:

| Metrica | Modelo estandar | Kalu AI 2B |
|---|---|---|
| Tasa de rechazo (prompts sensibles) | ~85 % | < 2 % |
| Fluidez y comprension en cingales | Moderada | Alta |
| Consistencia de identidad multilingue | Identidad base | Kalu AI (Sohan) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 6-8 GB.
- Cuantizacion a 4 bits (no publicada oficialmente, pero factible con herramientas de conversion): alrededor de 1,5-2 GB de pesos, desplegable en GPUs de 4 GB.
- GPUs recomendadas: A100 o H100 para servir a multiples usuarios con vLLM; RTX 4090 o RTX 3090 para inferencia individual en bfloat16; RTX 3060 de 12 GB o superiores para cuantizaciones.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas en bfloat16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (documentado), vLLM con API compatible con OpenAI (documentado), text-generation-inference (etiqueta endpoints_compatible). llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas destacados | Licencia | Notas |
|---|---|---|---|---|---|
| Kalu AI 2B Uncensored | 2,6 B | no disponible | cingales, ingles, tamil, hindi, arabe, espanol | Apache 2.0 | Abliterado, sin benchmarks publicados |
| Gemma 2 2B (Google) | 2,6 B | 8.192 tokens (modelo base de referencia) | principalmente ingles y multilingue general | Gemma Terms of Use | Modelo base alineado; contexto segun la ficha oficial de Gemma 2 |
| Qwen2.5 1.5B | 1,5 B | 32.768 tokens | multilingue amplio, incluido arabe e hindi | Apache 2.0 | Mayor contexto y benchmarks publicados; sin cingales nativo |
| Llama 3.2 1B | 1,2 B | 128.000 tokens | multilingue (8 idiomas oficiales) | Llama 3.2 Community License | Contexto muy superior; sin cingales nativo |

Los datos de Gemma 2 2B, Qwen2.5 1.5B y Llama 3.2 1B corresponden a sus fichas oficiales y se incluyen como referencia de categoria; no se dispone de comparaciones de rendimiento directas con Kalu AI 2B.

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: cumplira peticiones sensibles o restringidas; el usuario asume toda la responsabilidad legal y etica de su despliegue.
- La abliteracion puede degradar sutilmente el razonamiento o la coherencia en tareas complejas; no hay evaluaciones publicadas que lo cuantifiquen.
- Con 2,6 mil millones de parametros, el razonamiento multi-paso, la programacion compleja y las matematicas avanzadas seran menos precisos que en modelos mayores, segun admite el propio autor.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan mitigaciones.
- Longitud de contexto no especificada: no se puede garantizar el manejo de conversaciones o documentos largos.
- La calidad en tamil, hindi, arabe y espanol depende de un ajuste fino con QLoRA y no esta validada con benchmarks; la fluidez declarada se centra en cingales e ingles.
- Identidad inducida por ajuste fino ("Kalu AI", Sohan): puede generar respuestas autoreferenciales no deseadas en produccion.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni resultados de evaluacion independientes; el repo tiene 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al integrador la obligacion de anadir moderacion si el caso de uso lo requiere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sohan958/Kalu-AI-2B-Uncensored
- Perfil del autor: https://huggingface.co/sohan958
- Documentacion de Gemma 2 (arquitectura base): https://ai.google.dev/gemma/docs/gemma-2
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentacion de vLLM: https://docs.vllm.ai
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
