# sigmanih/openbmb-MiniCPM5-2B-MLX-GGUF-F16

## Resumen

openbmb-MiniCPM5-2B-MLX-GGUF-F16 es una conversión a formato GGUF (cuantización F16) del modelo MiniCPM5-2B-MLX, publicado por el usuario sigmanih a través de su herramienta Sigma Studio. El modelo base pertenece a la familia MiniCPM de OpenBMB, una serie de modelos compactos orientados a despliegue en dispositivos con recursos limitados. Esta versión concreta empaqueta los pesos en GGUF para facilitar su uso con motores de inferencia compatibles con dicho formato.

Se trata de un modelo causal de lenguaje con 2.516.756.480 parámetros totales (aproximadamente 2.500 millones), lo que lo sitúa en la gama de modelos pequeños capaces de ejecutarse en hardware de consumo. La model card declara una ventana de contexto de 32.768 tokens y un consumo estimado de unos 2,4 GB de VRAM con descarga completa en GPU, o unos 2,1 GB de RAM en modo CPU o híbrido.

La relevancia de esta ficha radica en que documenta una conversión comunitaria de un modelo compacto de OpenBMB, con benchmarks parciales publicados por el propio autor de la conversión y un enfoque declarado hacia agentes de voz en tiempo real y despliegues en el borde. Conviene tratar los datos de rendimiento con cautela, ya que proceden de una evaluación sobre subconjuntos reducidos y no de la suite completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CausalLM (transformer causal, según la model card) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | F16 (esta conversión); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | inglés (en) e italiano (it), según los metadatos |
| Licencia | other (la model card muestra una insignia Apache-2.0, pero el campo de licencia declarado es "other") |
| Formato de pesos | GGUF (cuantización F16) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura base como CausalLM, es decir, un transformer causal autorregresivo estándar para generación de texto. No se proporcionan detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni innovaciones específicas como atención lineal o decodificación especulativa. Tampoco se documenta el proceso de entrenamiento del modelo base: no hay información sobre el volumen de tokens, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

El modelo original (openbmb/MiniCPM5-2B-MLX) pertenece presumiblemente a la familia MiniCPM de OpenBMB, pero esta conversión no aporta información adicional sobre el preentrenamiento ni el ajuste fino. La model card menciona un "modo de razonamiento" con trazas de cadena de pensamiento (CoT) y un modo directo sin razonamiento, lo que sugiere que el modelo base incorpora algún tipo de entrenamiento para razonamiento paso a paso, aunque no se detalla el método. La conversión a GGUF F16 la realiza la herramienta Sigma Studio del autor sigmanih.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational" del repositorio.
- Razonamiento paso a paso mediante un modo de cadena de pensamiento (CoT), con una mejora declarada de +16,0 puntos porcentuales frente al modo directo en la evaluación del autor.
- Generación de código en Python, con resultados declarados en HumanEval y MBPP.
- Resolución de problemas matemáticos de primaria y de competición, con resultados declarados en GSM8K y MATH.
- Razonamiento científico y de sentido común, evaluado en ARC-Challenge, HellaSwag y BIG-Bench Hard.
- Soporte declarado de protocolo de tool calling y uso de agentes: la model card reporta un 77,2 % de adherencia al protocolo de herramientas en un entorno de sandbox, aunque con un 0,0 % de finalización autónoma de tareas.
- Capacidades multilingües limitadas a inglés e italiano según los metadatos del repositorio.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Agentes de voz en tiempo real: el tamaño de 2,5 mil millones de parámetros y el consumo estimado de 2,4 GB de VRAM permiten ejecutar el modelo en GPUs de gama media o incluso en CPU, lo que facilita su integración en pipelines de reconocimiento de voz y síntesis con latencia baja.
- Asistentes conversacionales en dispositivos de borde: con 32.768 tokens de contexto y un footprint de memoria reducido, el modelo puede gestionar conversaciones multi-turno en teléfonos, routers o dispositivos IoT con 16 GB de RAM.
- Generación de código en entornos con recursos limitados: los resultados declarados en HumanEval (71 %) y MBPP (56 %) sugieren utilidad para autocompletado y generación de scripts Python en estaciones de trabajo sin GPU dedicada.
- Tutoría educativa de matemáticas: el 100 % declarado en GSM8K y el 78 % en MATH lo hacen adecuado para resolver y explicar problemas de aritmética multi-paso y competición, con el modo CoT activado para mejorar la precisión.
- Prototipado rápido con llama.cpp u Ollama: al estar en formato GGUF, se puede cargar directamente en herramientas de inferencia local para pruebas de concepto y validación de prompts sin infraestructura de servidor.
- Filtrado y clasificación de texto en italiano e inglés: el soporte declarado de ambos idiomas permite usarlo en tareas de moderación, resumen o extracción de información en aplicaciones bilingües.
- Automatización de tareas con tool calling en sandbox: la adherencia del 77,2 % al protocolo de herramientas permite experimentar con agentes que invocan funciones registradas, aunque la finalización autónoma declarada es nula, por lo que requiere supervisión humana.

## Benchmarks y rendimiento

Los datos proceden de la evaluación del autor de la conversión sobre subconjuntos reducidos (49/100 preguntas en total), con temperatura 0,0 y semilla 42. La propia model card advierte que no son comparables con ejecuciones de suite completa.

| Benchmark | Correctas / total | Precision (%) |
|---|---|---|
| ARC-Challenge | 7 / 9 | 78 |
| BIG-Bench Hard | 6 / 7 | 86 |
| GPQA | 1 / 9 | 11 |
| GSM8K | 9 / 9 | 100 |
| HellaSwag | 1 / 9 | 11 |
| HumanEval | 5 / 7 | 71 |
| MATH | 7 / 9 | 78 |
| MBPP | 5 / 9 | 56 |
| MMLU | 4 / 14 | 29 |
| MMLU-Pro | 2 / 9 | 22 |
| TruthfulQA | 2 / 9 | 22 |
| Total | 49 / 100 | 49 |

Comparativa de modos de razonamiento declarada por el autor:

| Modo | Precision (%) | Preguntas superadas |
|---|---|---|
| Sin razonamiento (directo) | 42,1 | 24 / 57 |
| Razonamiento CoT (etiquetas think) | 58,1 | 25 / 43 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB con descarga completa en GPU en F16; unos 2,1 GB de RAM en modo CPU o híbrido.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM según la model card; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en modelos con al menos 6 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; la model card menciona SigmaEngine y endpoints compatibles.
- Latencia y throughput: no disponibles; la model card solo indica "latencia mínima" para el modo sin razonamiento, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| openbmb-MiniCPM5-2B-MLX-GGUF-F16 | 2,52 B | 32.768 | other | GGUF F16 | Conversión comunitaria; benchmarks parciales |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache-2.0 | safetensors, GGUF | Modelo pequeño ampliamente soportado; datos de benchmarks completos publicados |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Contexto mucho mayor; licencia con restricciones de uso |
| Gemma-2-2B-it | 2,61 B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Contexto menor; requiere aceptar términos de Google |

La comparación con Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct y Gemma-2-2B-it se basa en datos públicos de sus respectivas model cards; los resultados de benchmarks de esta conversión no son directamente comparables por haberse medido sobre subconjuntos reducidos.

## Limitaciones y advertencias

- Los benchmarks publicados proceden de subconjuntos muy pequeños (entre 7 y 14 preguntas por suite), por lo que la precisión estimada tiene una varianza muy alta y no es representativa del rendimiento en la suite completa.
- Resultados bajos declarados en MMLU (29 %), MMLU-Pro (22 %), TruthfulQA (22 %), GPQA (11 %) y HellaSwag (11 %), lo que indica conocimiento general limitado, razonamiento académico avanzado débil y riesgo elevado de alucinación en preguntas factuales.
- La finalización autónoma de tareas en el sandbox de agentes es del 0,0 %, lo que desaconseja su uso en flujos agénticos sin supervisión humana.
- Idiomas limitados a inglés e italiano según los metadatos; no se declara soporte de español.
- La licencia declarada es "other", aunque la model card muestra una insignia Apache-2.0; esta discrepancia debe resolverse antes de un uso comercial, consultando la licencia del modelo base openbmb/MiniCPM5-2B-MLX.
- El campo de formato de pesos en la model card aparece como "Sconosciuto" (desconocido), lo que sugiere una generación automática de la documentación y posibles imprecisiones en otras secciones.
- El tamaño del repositorio (5,0 GB) es superior al esperado para un modelo F16 de 2,5 mil millones de parámetros (unos 5,0 GB), lo que es coherente, pero la model card indica "0.0 GB" de footprint total, un dato contradictorio.
- No se documentan sesgos conocidos ni el proceso de alineación del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sigmanih/openbmb-MiniCPM5-2B-MLX-GGUF-F16
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-MLX
- Repositorio Sigma Studio: https://github.com/Sigmanih/SigmaStudio
- Perfil del autor en Hugging Face: https://huggingface.co/sigmanih
- Licencia Apache-2.0 (referenciada en la model card): https://opensource.org/licenses/Apache-2.0
