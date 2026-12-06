# ZeroWw/gemma-4-26B-A4B-it-Uncensored-LoRA-GGUF

## Resumen

`ZeroWw/gemma-4-26B-A4B-it-Uncensored-LoRA-GGUF` es un adaptador LoRA de rango 32 empaquetado en formato GGUF para llama.cpp, diseñado para aplicarse sobre el modelo base `google/gemma-4-26B-A4B-it`. No es un fine-tune convencional ni un modelo completo: es una aproximación SVD de rango 32 del delta de pesos entre el modelo base y el checkpoint `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic`, un modelo sometido a "abliteration" (ablación direccional de la dirección de rechazo en el espacio de activaciones). El adaptador reproduce esa ablación únicamente sobre los 11 tensores `attn.o_proj` de las capas 11 a 21.

El objetivo es transferir el comportamiento "uncensored" del checkpoint heretic a cualquier cuantización GGUF del modelo base Gemma 4 26B A4B, sin necesidad de redistribuir un modelo completo. El autor indica que el rango 32 conserva aproximadamente entre el 96 % y el 99 % de la energía del delta por capa, por lo que es una aproximación y no una copia bit a bit.

La relevancia de esta ficha es acotada: se trata de un artefacto de nicho (96 descargas, 1 like en el momento de la consulta), con licencia Gemma heredada del modelo base y con implicaciones de seguridad importantes, ya que elimina deliberadamente los mecanismos de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Gemma 4 26B A4B; rango 32, `lora_alpha = r = 32` (escala 1.0) |
| Parametros totales | 2.695.168 (según safetensors del adaptador; el modelo base es 26B A4B) |
| Parametros activos | No aplica al adaptador; el base es un MoE con 4B activos según su denominación A4B |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 4 26B A4B; no especificada en la información) |
| Tipos de cuantizacion | El adaptador se distribuye en F32; funciona sobre cualquier cuantización GGUF del base (probado con UD-IQ3_XXS) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador no se entrena con descenso de gradiente supervisado ni RLHF. Se construye como una aproximación SVD de rango 32 del delta de pesos entre `google/gemma-4-26B-A4B-it` y `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic`. Solo difieren los 11 tensores `attn.o_proj` de las capas 11 a 21, lo que concentra la modificación en la proyección de salida de la atención de un subconjunto de capas. El resultado es una ablación direccional que reproduce el comportamiento "uncensored" del checkpoint heretic.

La innovación técnica es doble: por un lado, la compresión del delta mediante SVD de rango 32 (con retención del 96-99 % de la energía por capa); por otro, el empaquetado como LoRA GGUF cargable en llama.cpp, lo que permite aplicar el efecto sobre cualquier cuantización del base sin redistribuir pesos completos. El adaptador se probó con llama.cpp `b12521`. No hay información sobre datos de entrenamiento, número de tokens ni composición del dataset, porque no se ha entrenado en el sentido habitual.

## Capacidades

- Hereda las capacidades del modelo base Gemma 4 26B A4B (generación de texto, razonamiento, código, matemáticas y capacidades multimodales si el base las tiene; no se detallan en la información disponible).
- Modifica el comportamiento de rechazo: el modelo tiende a cumplir solicitudes que el base rechazaría.
- Compatible con tool calling y agentes en la medida en que lo sea el modelo base (no verificado en la información).
- Capacidades multilingües: no disponibles.
- No añade capacidades nuevas respecto al base; solo altera la política de rechazo en las capas 11-21.

## Casos de uso

- Investigación sobre alineación y seguridad: estudiar cómo la ablación direccional de un subconjunto de tensores `attn.o_proj` afecta a la tasa de rechazo y a la calidad general, comparando con el base.
- Análisis de robustez de filtros: evaluar hasta qué punto un LoRA de rango 32 puede eludir mecanismos de moderación y qué contramedidas son efectivas.
- Experimentación con llama.cpp: probar la carga de adaptadores LoRA GGUF sobre distintas cuantizaciones del base (por ejemplo, UD-IQ3_XXS) en hardware de consumo.
- Generación creativa sin restricciones: escritura de ficción o guiones que el base rechazaría por contenido sensible, en entornos controlados y con revisión humana.
- Red teaming de aplicaciones: usar el adaptador para generar casos adversarios y probar la resiliencia de pipelines de moderación propios.
- Docencia y divulgación: demostrar de forma práctica qué es la abliteration y cómo se aproxima mediante SVD, con un artefacto pequeño y cargable localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa muy poco (repo de 0.0 GB, F32, ~2,7 M parámetros); el requisito real lo marca el modelo base Gemma 4 26B A4B.
- VRAM estimada para el base: depende de la cuantización; con UD-IQ3_XXS (referencia del autor) se sitúa en el rango de ~10-13 GB, aunque no se proporciona una cifra exacta en la información.
- GPU recomendadas: no disponibles en la información; por tamaño del base, cabría esperar RTX 4090/3090 para cuantizaciones bajas y A100/H100 para precisión mayor, sin confirmación del autor.
- Cabe en GPU de consumo con cuantizaciones agresivas (el autor cita UD-IQ3_XXS), pero no se especifica el hardware exacto probado.
- Opciones de despliegue: llama.cpp (probado con `b12521`); no se mencionan vLLM, TGI ni Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroWw/gemma-4-26B-A4B-it-Uncensored-LoRA-GGUF | LoRA GGUF (rango 32) sobre Gemma 4 26B A4B | 2,7 M (adaptador) | No disponible | Gemma | Hugging Face, 96 descargas |
| llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic | Checkpoint completo abliterated | 26B A4B (base) | No disponible | Gemma (presumible) | Hugging Face |
| google/gemma-4-26B-A4B-it | Modelo base oficial | 26B A4B | No disponible | Gemma | Hugging Face |

El adaptador es una aproximación comprimida del checkpoint heretic: mismo efecto direccional, mucho menor tamaño y aplicable sobre cualquier cuantización del base. Frente al base oficial, la diferencia es la eliminación del rechazo en las capas 11-21.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere cargar el base Gemma 4 26B A4B en GGUF.
- Aproximación, no copia bit a bit: retiene el 96-99 % de la energía del delta por capa, por lo que el comportamiento puede diferir del checkpoint heretic original.
- "Uncensored/abliterated": el modelo cumplirá solicitudes que el base rechaza; las salidas pueden ser ofensivas, explícitas o dañinas.
- Licencia Gemma heredada: aplican los términos de uso aceptable del modelo base; el uso comercial está sujeto a dicha licencia.
- Sin garantía ("no warranty") según el autor.
- Solo se probó con llama.cpp `b12521`; la compatibilidad con otras versiones o runtimes no está verificada.
- No hay información sobre sesgos, tasas de alucinación ni rendimiento multilingüe específicos de este adaptador.
- Riesgo de seguridad en producción: no debe desplegarse en aplicaciones orientadas al público sin moderación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ZeroWw/gemma-4-26B-A4B-it-Uncensored-LoRA-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint heretic de referencia: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
