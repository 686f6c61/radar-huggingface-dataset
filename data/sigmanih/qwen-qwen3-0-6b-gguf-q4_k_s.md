# sigmanih/Qwen-Qwen3-0.6B-GGUF-Q4_K_S

## Resumen

Qwen-Qwen3-0.6B-GGUF-Q4_K_S es una cuantización GGUF en formato Q4_K_S del modelo base sigmanih/Qwen-Qwen3-0.6B, publicada por el usuario sigmanih a través de su herramienta Sigma Studio. Se trata de una conversión a 4 bits orientada a inferencia en CPU y GPU de gama baja, pensada para despliegues en dispositivos con recursos limitados, agentes de voz en tiempo real y entornos de borde. El repositorio ocupa 0,5 GB y los pesos declarados en safetensors suman 751.632.384 parámetros.

El modelo hereda la arquitectura qwen3 de la familia Qwen3, con 28 capas de transformer y una dimensión oculta de 1024, y una ventana de contexto de 40.960 tokens según la model card del autor. La cuantización Q4_K_S reduce el peso en disco a aproximadamente 0,44 GB y permite la descarga completa en GPU con un consumo estimado de 1,9 GB de VRAM, lo que lo sitúa en el rango de GPUs de 6-8 GB o de equipos con 16 GB de RAM.

La relevancia de esta ficha es doble: por un lado, documenta una opción práctica para ejecutar un modelo de menos de mil millones de parámetros en hardware modesto; por otro, advierte de que el autor publica métricas de evaluación propias (39 % de acierto agregado en 100 preguntas) que no proceden de los benchmarks oficiales de Qwen y que deben interpretarse con cautela. La licencia figura como "other" en el hub, aunque el README del autor muestra una insignia Apache-2.0, lo que constituye una discrepancia que conviene resolver antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (transformer decoder-only, 28 capas, hidden 1024) |
| Parametros totales | 751.632.384 (0,6B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (segun model card del autor) |
| Tipos de cuantizacion | Q4_K_S (GGUF); el autor no publica otras variantes en este repo |
| Idiomas soportados | en, it (segun metadatos del hub) |
| Licencia | other (el README muestra insignia Apache-2.0; discrepancia sin resolver) |
| Formato de pesos | GGUF (Q4_K_S); repo de 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-0.6B: un transformer decoder-only con 28 capas, dimensión oculta de 1024 y atención multi-cabeza estándar de la familia Qwen3. No se trata de un modelo MoE ni híbrido SSM; la model card no documenta innovaciones adicionales como decodificación especulativa o atención lineal. El contexto declarado de 40.960 tokens coincide con la ventana típica de la familia Qwen3 para este tamaño.

No hay información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o ajuste supervisado posteriores al preentrenamiento. El autor tampoco detalla el proceso de cuantización más allá de indicar el formato Q4_K_S y la herramienta Sigma Studio como empaquetadora. Todo lo relativo a datos de entrenamiento debe considerarse no disponible en esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat de la familia Qwen3.
- Razonamiento de un solo paso y respuesta directa; el autor reporta un modo "thinking" con traza de razonamiento CoT, aunque sus propias métricas indican que rinde peor que el modo directo en su suite.
- Generación de código Python: la model card reporta 3/7 en HumanEval y 4/9 en MBPP, lo que indica capacidad básica pero limitada.
- Matemáticas de primaria y secundaria: 7/9 en GSM8K según la evaluación del autor.
- Conocimiento general y factualidad: 8/9 en TruthfulQA y 4/14 en MMLU en la suite del autor.
- Soporte multilingüe limitado a inglés e italiano según los metadatos del hub; no se declara español.
- Compatibilidad con llama.cpp y con el motor propietario SigmaEngine del autor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivos de borde: con 0,44 GB en disco y ~1,9 GB de VRAM, el modelo cabe en placas como Raspberry Pi 5 con 8 GB o en mini-PCs con GPU integrada, y puede gestionar diálogos multi-turno de hasta 40.960 tokens sin salir del dispositivo.
- Agentes de voz en tiempo real: el autor lo recomienda explícitamente para este escenario; la baja latencia del modo directo (sin tokens de razonamiento) y el tamaño reducido permiten encadenar ASR, LLM y TTS en el mismo host.
- Clasificación y extracción de información en pipelines de datos: útil para etiquetar textos cortos, resumir correos o extraer entidades en inglés e italiano cuando no se requiere precisión de un modelo grande.
- Prototipado rápido de aplicaciones LLM: sirve como modelo de desarrollo antes de migrar a variantes mayores de Qwen3, ya que comparte plantilla de chat y tokenizador con la familia.
- Generación de código asistida en entornos con restricciones de hardware: adecuado para autocompletar fragmentos Python sencillos en editores locales, aunque con la advertencia de que su pass@1 en HumanEval es bajo (43 % según el autor).
- Educación y demostraciones: permite mostrar el funcionamiento de un LLM cuantizado en talleres o aulas sin necesidad de GPUs dedicadas, con un consumo de RAM de ~1,7 GB en modo CPU/híbrido.
- Filtrado y moderación de contenido en italiano: el soporte declarado de italiano y su bajo coste de inferencia lo hacen viable para prefiltrar grandes volúmenes de texto antes de pasarlos a un modelo mayor.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la evaluación propia del autor en Sigma Studio Training Lab (seed 42, temperatura 0,0). No son resultados oficiales de Qwen y la muestra es muy pequeña (100 preguntas en total), por lo que la incertidumbre estadística es alta.

| Benchmark | Aciertos / total | Precision | Valoracion del autor |
|---|---|---|---|
| ARC-Challenge | 3 / 9 | 33 % | Bajo |
| BIG-Bench Hard | 3 / 7 | 43 % | Aceptable |
| GPQA | 0 / 9 | 0 % | Bajo |
| GSM8K | 7 / 9 | 78 % | Superado |
| HellaSwag | 3 / 9 | 33 % | Bajo |
| HumanEval | 3 / 7 | 43 % | Aceptable |
| MATH | 4 / 9 | 44 % | Aceptable |
| MBPP | 4 / 9 | 44 % | Aceptable |
| MMLU | 4 / 14 | 29 % | Bajo |
| MMLU-Pro | 0 / 9 | 0 % | Bajo |
| TruthfulQA | 8 / 9 | 89 % | Superado |
| Total agregado | 39 / 100 | 39 % | — |

Comparativa de modos de ejecución según el autor:

| Modo | Precision | Preguntas superadas | Perfil |
|---|---|---|---|
| No-Thinking (respuesta directa) | 43,9 % | 25 / 57 | Latencia mínima, sin tokens de razonamiento |
| Deep Thinking (CoT) | 32,6 % | 14 / 43 | Traza de razonamiento multi-paso, delta de -11,3 % |

Throughput medido por el autor en una NVIDIA GeForce RTX 5070 Ti (15,9 GB de VRAM): 446,3 tok/s agregados con varias peticiones en vuelo. El propio autor advierte que esta cifra no representa la latencia de una sola respuesta y que no debe extrapolarse a otro hardware.

## Requisitos de hardware

- VRAM estimada: ~1,9 GB con descarga completa en GPU (full offload) según la model card; ~1,7 GB de RAM en modo CPU o híbrido.
- GPU recomendadas por el autor: cualquier GPU con 6-8 GB de VRAM; el autor cita una RTX 5070 Ti como máquina de publicación, pero el modelo cabe en GPUs mucho menores.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-3 GB de VRAM dedicada (GTX 1650, RTX 3050, RX 6600, iGPU con memoria compartida suficiente).
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf sigmanih/Qwen-Qwen3-0.6B-GGUF-Q4_K_S -p "..." -ngl 99`), Sigma Studio del propio autor, y cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: 446,3 tok/s agregados en RTX 5070 Ti según el autor; no hay mediciones publicadas para otra hardware ni para una sola petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-Qwen3-0.6B-GGUF-Q4_K_S (este) | 0,6B | 40.960 | other (discrepancia con Apache-2.0 en README) | GGUF Q4_K_S | Cuantización de terceros; benchmarks propios del autor |
| Qwen3-0.6B (original de Alibaba) | 0,6B | 32.768-40.960 según variante | Apache-2.0 | safetensors | Modelo base oficial; benchmarks publicados por Alibaba |
| Llama 3.2 1B Instruct | 1,2B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Mayor tamaño y contexto, requiere aceptar licencia |
| Gemma 2 2B | 2,6B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Más parámetros y mejor calidad general, contexto menor |
| SmolLM2-360M-Instruct | 0,36B | 8.192 | Apache-2.0 | safetensors, GGUF | Alternativa aún más pequeña para edge |

La comparativa se limita a datos públicos de los modelos citados; no se dispone de una evaluación cruzada en las mismas condiciones que la suite del autor.

## Limitaciones y advertencias

- Los benchmarks presentados son autoinformados por el autor, con muestras de 7 a 14 preguntas por dataset; la varianza es muy alta y no deben compararse directamente con cifras oficiales de Alibaba u otros proveedores.
- El modelo base es de 0,6B parámetros, por lo que su conocimiento factual y su razonamiento complejo son limitados: 0 % en GPQA y MMLU-Pro en la evaluación del autor.
- El modo "thinking" (CoT) rinde peor que la respuesta directa en la suite del autor (-11,3 %), lo que sugiere que la traza de razonamiento no aporta valor en este tamaño y añade latencia.
- Riesgo de alucinación elevado en dominios especializados; el 89 % en TruthfulQA no es extrapolable a otros conjuntos de hechos.
- Idiomas declarados: inglés e italiano únicamente. No se garantiza un rendimiento aceptable en castellano.
- Discrepancia de licencia: el hub indica "other" mientras el README muestra Apache-2.0. Antes de un uso comercial debe verificarse la licencia real con el autor y con la del modelo base Qwen3-0.6B.
- Es una cuantización de terceros no verificada por Alibaba; la pérdida de calidad respecto a los pesos originales en safetensors no está cuantificada en la documentación.
- El autor promociona su propia herramienta (Sigma Studio) y su motor (SigmaEngine); las métricas de velocidad proceden de esa misma máquina y motor.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos.
- El repositorio tiene 54 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy baja.

## Enlaces

- Hugging Face: https://huggingface.co/sigmanih/Qwen-Qwen3-0.6B-GGUF-Q4_K_S
- Modelo base en el hub: https://huggingface.co/sigmanih/Qwen-Qwen3-0.6B
- Repositorio Sigma Studio: https://github.com/Sigmanih/SigmaStudio
- Licencia Apache-2.0 referenciada en el README: https://opensource.org/licenses/Apache-2.0
- Familia Qwen3 de Alibaba (referencia del modelo base): no disponible en la información proporcionada
