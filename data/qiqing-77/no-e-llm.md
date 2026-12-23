# qiqing-77/no-e-llm

## Resumen

no-e-llm es un modelo de lenguaje de tipo GPT entrenado desde cero por el usuario qiqing-77, con aproximadamente 5,3 millones de parámetros. Su particularidad es que no puede generar la letra "e" ni "E": su vocabulario de 2048 tokens no contiene ninguna entrada con esa letra, de modo que la restricción no se aplica filtrando en tiempo de generación, sino que está integrada en el propio tokenizador y en la capa de salida del modelo.

El modelo resuelve un problema de investigación poco común: demostrar que es posible entrenar un modelo de lenguaje completo (tokenizador BPE sin fallback de bytes ni token desconocido, embeddings atados de entrada y salida) cuya salida esté estructuralmente libre de una letra concreta, sin necesidad de bloquear tokens durante la inferencia. Se entrenó sobre datos derivados de TinyStories filtrados para eliminar la letra "e", complementados con historias generadas por Qwen2.5-7B-Instruct, Claude Haiku y extractos de la novela lipogramática *Gadsby*.

Es relevante ahora como experimento reproducible y verificable (incluye un script `verify.py` que comprueba la ausencia de "e" en todos los tokens) y como comparación frente a la alternativa ingenua de bloquear tokens con "e" en un modelo estándar, que produce texto incoherente. Su licencia MIT y su tamaño reducido lo hacen fácil de inspeccionar y ejecutar en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only), 6 capas, anchura 256, 4 cabezas |
| Parámetros totales | 5.328.896 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (pesos publicados en 16 bits; el autor midió con pesos originales de 32 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT con 6 capas, dimensión de modelo 256, 4 cabezas de atención y embeddings de entrada y salida atados (tied input/output embeddings). El tokenizador es BPE con un vocabulario de 2048 entradas, sin fallback de bytes ni token desconocido; la capa de salida tiene exactamente 2048 filas. Los pesos se almacenan como flotantes de 16 bits. Se entrenó durante 5440 pasos con batch de 64 y optimizador AdamW en una única GPU RTX 5060.

Los datos de entrenamiento son exclusivamente piezas libres de la letra "e": unas 295.000 piezas (historias, párrafos y frases) extraídas de TinyStories (dataset generado por GPT-3.5 y GPT-4, licencia CDLA-Sharing-1.0); 1.216 historias generadas con Qwen2.5-7B-Instruct bajo una gramática, usadas 3 veces cada una; 55 historias escritas por Claude Haiku, usadas 3 veces cada una; 90 piezas en otros formatos (diálogo, hechos, preguntas y respuestas) escritas por Claude, usadas 3 veces cada una; y 758 párrafos de la novela *Gadsby* de Ernest Vincent Wright (1939, dominio público en EE. UU., Project Gutenberg #47342), usados 3 veces cada uno. El conjunto de datos de entrenamiento no se incluye en el repositorio.

La innovación técnica principal es la ausencia estructural de la letra "e": al no existir ningún token con "e" o "E" en el vocabulario, el modelo no puede emitirla en ningún caso. El autor compara este enfoque con un modelo de la misma arquitectura entrenado con texto ordinario de TinyStories y un vocabulario propio de 2048 tokens (821 de ellos con "e"), en el que se bloqueaban en generación todos los tokens con "e": el resultado fueron 160 muestras sin "e" pero con texto roto e incoherente, frente a las 7.722 "e" que produjo ese mismo modelo sin bloqueo. El modelo publicado, medido con pesos de 32 bits, generó 888 muestras a temperaturas 0,7, 1,0 y 1,5 con 0 apariciones de la letra "e". Los pesos de 16 bits publicados eligen el mismo token más probable más del 99,9 % de las veces sobre texto de validación.

## Capacidades

- Generación de texto en inglés sencillo, con el estilo de cuentos infantiles cortos.
- Salida estructuralmente libre de la letra "e" y "E", garantizada por el vocabulario (2048 tokens sin esa letra) y no por filtrado en generación.
- Tokenizador BPE sin fallback de bytes ni token desconocido; el token 0, `<|stop|>`, es un marcador de control que termina el texto y nunca se imprime.
- No responde preguntas de forma fiable; no se documentan capacidades de razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No admite caracteres fuera de `alphabet.txt` (incluida la "e") como entrada.

## Casos de uso

- Investigación sobre lipogramas y restricciones léxicas: el modelo sirve como referencia reproducible para estudiar cómo una restricción en el vocabulario afecta al entrenamiento y a la calidad del texto, con `verify.py` para comprobar la propiedad.
- Generación de cuentos infantiles cortos sin la letra "e": útil para materiales didácticos o juegos de escritura restringida, dado que produce frases simples del estilo de TinyStories.
- Comparación de enfoques de restricción: permite contrastar empíricamente el entrenamiento con vocabulario restringido frente al bloqueo de tokens en generación, usando la misma arquitectura y presupuesto de datos.
- Demostración educativa en el navegador: el Space asociado permite probar el modelo sin instalar nada, adecuado para explicar tokenización y capas de salida en clase.
- Pruebas de pipelines de inferencia en hardware de consumo: con 5,3 M de parámetros y contexto de 256 tokens, cabe en cualquier GPU consumer y sirve para validar scripts de carga de safetensors y generación.
- Análisis de memorización y repetición: el autor publica la proporción de fragmentos de 10 palabras presentes en el texto de entrenamiento (1,0 %, 0,3 % y 0,0 % según temperatura), lo que permite estudiar la copia de datos en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta las siguientes mediciones propias:

| Medición | Resultado |
|---|---|
| Muestras generadas (temperaturas 0,7 / 1,0 / 1,5) | 888 |
| Apariciones de la letra "e" en esas muestras | 0 |
| Fragmentos de 10 palabras presentes en el entrenamiento (temp. 0,7 / 1,0 / 1,5) | 1,0 % / 0,3 % / 0,0 % |
| Coincidencia de token más probable, pesos 16 bits frente a 32 bits | > 99,9 % |
| Muestras del modelo de control con bloqueo de "e" | 160 sin "e", pero con texto incoherente |
| Apariciones de "e" del modelo de control sin bloqueo | 7.722 en 160 muestras |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos de 16 bits (5,3 M de parámetros); el modelo cabe holgadamente en cualquier GPU consumer, integrada o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; el autor lo entrenó en una RTX 5060 y la inferencia funciona en cualquier hardware.
- Cabe en consumer GPU: sí, en todas (por ejemplo RTX 3060, RTX 4090, GTX 1650) y en CPU.
- Opciones de despliegue: scripts de Python incluidos en el repositorio (`generate.py`, `verify.py`) y el Space de Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato publicado es safetensors, no GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| no-e-llm | 5,3 M | 256 tokens | MIT | Hugging Face (repo y Space) | Vocabulario de 2048 tokens sin "e"; entrenado desde cero |
| Modelo de control del autor (misma arquitectura, vocabulario ordinario de 2048 tokens) | ~5,3 M (misma arquitectura) | 256 tokens | no disponible | no disponible (solo descrito en la model card) | 821 tokens con "e"; bloqueo en generación produce texto incoherente |
| TinyStories (modelos de referencia del dataset) | no disponible | no disponible | CDLA-Sharing-1.0 (dataset) | Hugging Face (dataset) | Fuente principal de los datos de entrenamiento; no es un lipograma |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Escribe inglés muy sencillo, con tramas que saltan, nombres y adjetivos repetidos, y no responde preguntas de forma fiable.
- No se pueden introducir caracteres fuera de `alphabet.txt`, incluida la letra "e", como entrada al modelo.
- Riesgo de alucinación y repetición: el propio autor muestra un ejemplo de error típico con adjetivos repetidos ("big, brown, brown, furry, furry, round, and gray body").
- Contexto muy corto (256 tokens) y vocabulario de solo 2048 tokens, lo que limita la cobertura léxica y la coherencia a largo plazo.
- Sesgos conocidos: no documentados; al entrenarse con TinyStories (generado por GPT-3.5 y GPT-4) puede heredar los sesgos de esos modelos.
- Licencia MIT: permite uso comercial, pero el dataset TinyStories tiene licencia CDLA-Sharing-1.0 y los datos de entrenamiento no se incluyen en el repositorio, por lo que la reproducibilidad completa no está garantizada.
- El modelo está pensado como demostración de investigación; no es adecuado para producción ni para tareas que requieran fiabilidad factual.
- Los pesos publicados están en 16 bits; las mediciones del autor se hicieron con pesos de 32 bits, aunque la coincidencia de token más probable supera el 99,9 %.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qiqing-77/no-e-llm
- Space de demostración: https://huggingface.co/spaces/qiqing-77/no-e-llm
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Novela *Gadsby* (Project Gutenberg #47342): https://www.gutenberg.org/ebooks/47342
