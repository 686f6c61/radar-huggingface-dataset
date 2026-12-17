# ozlemharmanci/mini-gpt-tr

## Resumen

Mini-GPT-TR es un repositorio que contiene dos modelos de lenguaje pequeños (aproximadamente 11 millones de parámetros cada uno) entrenados desde cero con PyTorch por la autora ozlemharmanci para el idioma turco. El objetivo del proyecto es educativo: demostrar el ciclo completo de entrenamiento de un transformer decoder-only, incluyendo tokenización a nivel de carácter y BPE, sobre corpus turcos de distinto tamaño. Ambos modelos son generadores de texto por continuación, no asistentes conversacionales.

El repositorio incluye dos variantes: `seyfettin-char/`, entrenada sobre 64 cuentos de Ömer Seyfettin (unos 677 000 caracteres) con un tokenizador de 95 caracteres y una pérdida de validación de 1,430 por carácter; y `wiki-bpe-20m/`, entrenada sobre 20 millones de caracteres de Wikipedia en turco con un tokenizador BPE de 512 tokens y una pérdida de validación de 1,199. La arquitectura es un transformer decoder-only de 6 capas, 6 cabezas de atención, dimensión de embedding de 384 y una ventana de contexto de 256 tokens.

Su relevancia es limitada en términos de rendimiento, pero útil como referencia reproducible y ligera para experimentación con modelos de lenguaje en turco, especialmente por su licencia MIT y su tamaño reducido, que permite entrenamiento e inferencia en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (6 capas, 6 cabezas de atención, dimensión de embedding 384) |
| Parametros totales | ~11 millones (aproximado, indicado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos exportables a ONNX según tags; cuantizaciones no documentadas) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | no disponible explícitamente; el repositorio incluye exportación ONNX y código PyTorch (`src/model.py`) |

## Arquitectura y entrenamiento

Ambos modelos emplean una arquitectura transformer decoder-only de escala reducida: 6 capas, 6 cabezas de atención, dimensión de embedding de 384 y contexto máximo de 256 tokens, con aproximadamente 11 millones de parámetros totales. No se documenta el uso de técnicas como atención lineal, decodificación especulativa ni mezcla de expertos.

El entrenamiento se realizó desde cero con PyTorch sobre dos corpus distintos. La variante `seyfettin-char/` usó 64 cuentos de Ömer Seyfettin (dominio público, procedentes de Vikikaynak) con un tokenizador a nivel de carácter de 95 símbolos, alcanzando una pérdida de validación de 1,430 por carácter. La variante `wiki-bpe-20m/` usó 20 millones de caracteres de Wikipedia en turco (dataset `wikimedia/wikipedia`, versión 20231101.tr, licencia CC BY-SA 4.0) con un tokenizador BPE de 512 tokens, alcanzando una pérdida de validación de 1,199. No se especifican detalles sobre número de pasos, tamaño de batch, optimizador, ni si hubo fases de ajuste fino con RLHF o DPO.

## Capacidades

- Generación de texto por continuación (text completion) en turco.
- Tokenización a nivel de carácter (variante `seyfettin-char`) y BPE de 512 tokens (variante `wiki-bpe-20m`).
- Producción de texto gramaticalmente plausible en turco, especialmente en la variante entrenada con Wikipedia.
- Exportación a ONNX para despliegue ligero.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- No es un modelo conversacional ni de preguntas y respuestas: el autor indica explícitamente que solo realiza continuación de texto.
- Capacidad multilingüe: no; únicamente turco.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación educativa en entrenamiento de transformers: el código y los pesos permiten reproducir el pipeline completo (tokenización, entrenamiento, evaluación) en un entorno de aula o laboratorio con recursos limitados.
- Generación de texto estilizado en turco con la variante `seyfettin-char`: útil para estudiar cómo un modelo de caracteres reproduce el estilo literario de Ömer Seyfettin en fragmentos cortos de hasta 256 tokens.
- Prototipado de pipelines de inferencia ONNX: el repositorio incluye exportación ONNX, lo que permite probar integraciones en entornos sin PyTorch y medir latencia en CPU.
- Estudio de tokenización comparada (carácter vs BPE): las dos variantes permiten analizar el impacto del esquema de tokenización en la pérdida de validación y en la calidad del texto generado.
- Generación de continuaciones de artículos de Wikipedia en turco para tareas de aumento de datos sintéticos en investigación, siempre que se filtren y validen manualmente por el riesgo de alucinación.
- Benchmark de referencia para modelos turcos pequeños: sirve como línea base de 11M parámetros frente a modelos mayores en tareas de perplejidad o generación en turco.
- Docencia sobre limitaciones de modelos pequeños: útil para ilustrar fenómenos de incoherencia semántica y alucinación en modelos de escala reducida.

## Benchmarks y rendimiento

| Modelo | Corpus | Tokenizer | Val loss (por carácter) |
|---|---|---|---|
| `seyfettin-char/` | 64 cuentos de Ömer Seyfettin (677 000 caracteres) | Carácter (95) | 1,430 |
| `wiki-bpe-20m/` | Wikipedia en turco (20 millones de caracteres) | BPE (512) | 1,199 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un modelo de ~11M parámetros (aproximadamente 44 MB de pesos), y aún menor en cuantizaciones de 8 o 4 bits, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: PyTorch con `src/model.py` del repositorio de GitHub, y exportación ONNX (según tags del repositorio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-GPT-TR (`wiki-bpe-20m`) | ~11M | 256 tokens | Turco | MIT | Hugging Face + GitHub |
| Mini-GPT-TR (`seyfettin-char`) | ~11M | 256 tokens | Turco | MIT | Hugging Face + GitHub |
| Modelos turcos pequeños de terceros (p. ej. variantes de GPT-2 turco) | no disponible | no disponible | Turco | variable | no disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelos de escala muy reducida (~11M parámetros) entrenados con fines educativos; no aptos para producción.
- No son modelos conversacionales ni de preguntas y respuestas; solo realizan continuación de texto.
- La variante `wiki-bpe-20m` puede generar "información" factual inventada: el autor advierte explícitamente que los datos producidos son ficticios.
- La coherencia semántica y la corrección factual no están garantizadas, aunque la gramática suele ser aceptable.
- Ventana de contexto muy corta (256 tokens), lo que limita tareas que requieran contexto extenso.
- Solo soportan turco; no hay capacidades multilingües.
- Licencia MIT para código y pesos, pero los datos de entrenamiento de Wikipedia están bajo CC BY-SA 4.0, lo que puede implicar obligaciones de atribución si se redistribuyen derivados entrenados sobre ese corpus.
- No se documentan sesgos específicos, pero al entrenarse sobre Wikipedia y literatura turca pueden heredar sesgos de esas fuentes.
- No hay soporte documentado para tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/ozlemharmanci/mini-gpt-tr
- GitHub del proyecto: https://github.com/ozlemharmanci/mini-gpt-tr
- Dataset de Wikipedia en turco: `wikimedia/wikipedia` (versión 20231101.tr)
- Textos de Ömer Seyfettin: Vikikaynak (dominio público)
