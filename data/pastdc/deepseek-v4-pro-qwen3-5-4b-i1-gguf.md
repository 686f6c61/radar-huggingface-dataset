# pastdc/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF es una cuantización GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, publicada por el usuario pastdc. Se trata de un modelo de lenguaje de aproximadamente 4.326 millones de parámetros (4,3B) obtenido mediante destilación de un modelo mayor de la familia DeepSeek (etiquetado como V4-Pro) sobre una base arquitectónica Qwen3.5, y posteriormente afinado con SFT sobre datasets de razonamiento, matemáticas y STEM. El resultado es un modelo compacto orientado a tareas de razonamiento y generación conversacional.

El repositorio contiene pesos en formato GGUF, lo que lo hace desplegable en entornos de inferencia local como llama.cpp u Ollama, y está etiquetado como compatible con text-generation-inference y con el ecosistema unsloth. La cuantización utiliza imatrix, un método que emplea una matriz de importancia para preservar mejor la calidad en las capas más sensibles al reducir la precisión numérica.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeño (4,3B) pensado para ejecutarse en hardware de consumo; por otro, ilustra el flujo de destilación de un modelo grande de razonamiento hacia una base Qwen compacta. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face. La información pública disponible es limitada: no hay model card detallada, benchmarks publicados ni pipeline declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5, según tags del repo) |
| Parámetros totales | 4.326.350.848 (≈4,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con imatrix (los niveles concretos no se detallan en la información) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 39,2 GB, incluye múltiples ficheros de cuantización) |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura transformer decoder-only derivada de Qwen3.5, según los tags del repositorio (qwen3_5). Sobre esa base se aplicó un proceso de destilación desde un modelo mayor de la familia DeepSeek (denominado V4-Pro en el nombre del repositorio), seguido de un ajuste supervisado (SFT) sobre datasets específicos de razonamiento, matemáticas y STEM. Los datasets referenciados son Jackrong/DeepSeek-V4-Pro-Distilled-200K y Jackrong/DeepSeek-V4-Distill-8000x, que sugieren un corpus de destilación de 200.000 ejemplos y otro conjunto de 8.000 ejemplos de alta calidad.

Los tags incluyen "mtp" (multi-token prediction) y "reasoning", lo que apunta a que el modelo conserva mecanismos de predicción multi-token y un modo de razonamiento explícito, probablemente mediante etiquetas think. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron fases de RLHF o DPO. La cuantización publicada emplea imatrix, técnica que calibra la importancia de cada tensor para minimizar la pérdida de calidad al reducir la precisión.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento explícito con etiquetas think, heredado del proceso de destilación.
- Resolución de problemas matemáticos y de ciencia, tecnología, ingeniería y matemáticas (STEM), según los tags del repositorio.
- Generación y explicación de código, aunque sin confirmación de benchmarks específicos.
- Predicción multi-token (MTP), que puede acelerar la decodificación en implementaciones compatibles.
- Compatibilidad con text-generation-inference y con el ecosistema unsloth.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente, aunque el modo de razonamiento lo hace plausible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de razonamiento local: al ser un modelo de 4,3B en GGUF, puede ejecutarse en un portátil con GPU de consumo para resolver problemas matemáticos y lógicos paso a paso, mostrando su cadena de razonamiento mediante etiquetas think.
- Tutor de STEM en inglés o chino: el ajuste SFT sobre datasets de matemáticas y ciencia lo hace adecuado para explicar conceptos y resolver ejercicios en entornos educativos, con la ventaja de poder desplegarse sin conexión.
- Generación de código en entornos con recursos limitados: integrable en editores o scripts de automatización mediante llama.cpp, aunque conviene validar la calidad con pruebas propias al no haber benchmarks publicados.
- Prototipado de chatbots conversacionales: su naturaleza conversacional y su tamaño compacto permiten iterar rápidamente en el desarrollo de asistentes multi-turno antes de escalar a modelos mayores.
- Investigación sobre destilación: sirve como caso de estudio para analizar cómo se transfieren capacidades de razonamiento desde un modelo grande de DeepSeek a una base Qwen3.5 de 4,3B.
- Despliegue en dispositivos periféricos o entornos air-gapped: el formato GGUF y la licencia Apache 2.0 facilitan su inclusión en productos embebidos o en infraestructuras sin acceso a la nube.
- Evaluación comparativa de cuantizaciones: al incluir imatrix, permite estudiar el impacto de distintas cuantizaciones GGUF en la calidad del razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 4,3B en cuantización de 4 bits, aproximadamente 2,5-3,5 GB; en 8 bits, en torno a 5-6 GB; en fp16, unos 8,7 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos oficiales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM usando cuantizaciones de 4 bits; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (según tags) y otras herramientas compatibles con GGUF.
- Latencia y throughput: no disponibles; dependerán de la cuantización, del hardware y de si se activa la predicción multi-token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF (este) | ≈4,3B | no disponible | Apache 2.0 | GGUF, acceso gated |
| Qwen2.5-3B-Instruct | 3,1B | 32K (típico en la familia) | Apache 2.0 | Pesos abiertos |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | Pesos abiertos |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Pesos abiertos |

La comparación es orientativa: no se dispone de benchmarks del modelo de esta ficha, por lo que no es posible establecer una comparación de rendimiento rigurosa. Los modelos alternativos citados son referencias habituales en el segmento de 3-4B, pero sus cifras de contexto y licencia corresponden a información general de sus familias y deben verificarse en sus repositorios oficiales.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Información escasa: no hay model card detallada, benchmarks ni documentación sobre el proceso de entrenamiento, lo que dificulta evaluar su calidad real.
- Idiomas limitados: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede producir afirmaciones incorrectas, especialmente en dominios especializados no cubiertos por el SFT.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de datasets de destilación, puede heredar sesgos de los modelos y corpus originales.
- Contexto desconocido: se desconoce la longitud máxima de contexto, lo que limita su uso en tareas de documento largo sin pruebas previas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (DeepSeek y Qwen3.5) por si imponen restricciones adicionales.
- Trazabilidad: el autor de la cuantización es un usuario individual (pastdc), no el desarrollador original, por lo que la reproducibilidad y el soporte son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pastdc/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Dataset de destilación 200K: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Pro-Distilled-200K
- Dataset de destilación 8000x: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
