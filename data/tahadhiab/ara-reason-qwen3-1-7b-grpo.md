# tahadhiab/ara-reason-qwen3-1.7b-grpo

## Resumen

ara-reason-qwen3-1.7b-grpo es un ajuste fino del modelo Qwen3-1.7B de Unsloth (a su vez derivado de la familia Qwen3 de Alibaba) especializado en razonamiento matemático en árabe. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab`) y se distribuye como adaptador LoRA (formato PEFT) con pesos en safetensors y cuantizaciones GGUF derivadas, bajo licencia Apache 2.0.

El problema que aborda es el razonamiento matemático en lengua árabe en un modelo de tamano reducido (1.700 millones de parámetros de base), entrenado con Group Relative Policy Optimization (GRPO) sobre el conjunto IFM/Arabic-gsm8k_verified (7.473 ejemplos de entrenamiento y 1.306 de test, con verificación de ausencia de fuga train/test mediante SHA-256). El autor publica dos releases con el mismo nombre de fichero, fijados por commit: v1.0.0 (solo GRPO, mayor exactitud matemática pero con razonamiento mayoritariamente en inglés) y v1.1.0 (SFT más GRPO condicionado por idioma, con cadena de pensamiento en árabe limpia y alta adherencia de formato, a costa de exactitud).

Es relevante porque demuestra que un modelo de 1,7B con cuantización Q4_K_M puede ejecutarse completamente offline en CPU de consumo y dispositivos Android con aproximadamente 1,11 GB de RAM, lo que lo hace util para aplicaciones educativas o de tutoría matemática en árabe sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-1.7B), ajuste mediante LoRA/GRPO |
| Parametros totales | 1.7B en el modelo base (el adaptador LoRA se distribuye aparte); recuento de parámetros sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (recomendada para CPU/edge/Android) y Q8_0 (8 bits de alta precisión) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-1.7B`, un transformer de 1.700 millones de parámetros. El ajuste se realiza con Group Relative Policy Optimization (GRPO), una variante de aprendizaje por refuerzo con verificador (RLVR) que compara grupos de respuestas generadas para la misma pregunta y optimiza la política relativa a la recompensa. El conjunto de datos es `IFM/Arabic-gsm8k_verified`, con 7.473 ejemplos de entrenamiento y 1.306 de test, y el autor declara un 0 % de fuga entre train y test verificado mediante SHA-256.

Hay dos releases. La v1.0.0 aplica solo GRPO y alcanza un 53,06 % de exactitud en matemáticas, pero con un 0,94 % de pureza en árabe dentro de la cadena de pensamiento (es decir, razona mayoritariamente en inglés). La v1.1.0, que es la que corresponde al adaptador de la rama `main`, combina SFT con GRPO condicionado por idioma: reduce la exactitud a 38,97 % (14,09 puntos porcentuales menos que v1.0.0) pero eleva la pureza en árabe al 98,61 %, la adherencia al formato al 98,85 % y reduce la fuga de inglés al 0,92 %. La longitud media de la cadena de pensamiento (etiquetas think) baja de 231,5 caracteres en el baseline a 199,4 en v1.1.0. El autor documenta además curvas de recompensa de entrenamiento y una ablación de tres vías en el repositorio.

## Capacidades

- Razonamiento matemático en árabe con cadena de pensamiento explícita (etiquetas think) y respuesta final en formato `<answer>`.
- Generación de texto conversacional en árabe, con adherencia de formato del 98,85 % en el release v1.1.0.
- Razonamiento de múltiples pasos orientado a problemas de aritmética y álgebra tipo GSM8K.
- Capacidad de ejecución offline en CPU y dispositivos Android mediante GGUF Q4_K_M.
- Compatibilidad con Ollama y llama.cpp (el repositorio incluye un `Modelfile`).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se declaran capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Tutoría matemática offline en árabe: el modelo resuelve problemas aritméticos de nivel escolar generando un razonamiento intermedio en árabe y una respuesta estructurada; con Q4_K_M cabe en 1,11 GB de RAM, lo que permite usarlo en aulas o zonas con conectividad limitada.
- Aplicaciones Android sin conexión: la cuantización Q4_K_M y el Modelfile de Ollama permiten integrar el modelo en una app móvil para resolver ejercicios paso a paso sin enviar datos a la nube.
- Generación de explicaciones didácticas en árabe: el 98,61 % de pureza en árabe dentro del bloque de razonamiento lo hace adecuado para producir explicaciones íntegramente en árabe en lugar de mezclar inglés, algo útil en materiales educativos para hablantes nativos.
- Evaluación comparativa de técnicas de RLVR: los tres puntos de evaluación publicados (baseline, GRPO solo y SFT+GRPO) y las métricas de formato, pureza de idioma y fuga permiten reproducir experimentos sobre el compromiso entre exactitud y calidad lingüística en modelos pequenos.
- Clasificación y verificación de formato de respuestas matemáticas: la alta adherencia al formato `<answer>` permite construir pipelines que extraen automáticamente la respuesta final sin postprocesado complejo.
- Prototipado de asistentes de cálculo en árabe en entornos de desarrollo: al ser un adaptador PEFT sobre Qwen3-1.7B, se puede cargar sobre el modelo base con la librería `peft` y fusionar los pesos para desplegar en vLLM o TGI (si se convierte a un formato soportado) o en llama.cpp con los GGUF.
- Investigación sobre condicionamiento por idioma en RLHF/RLVR: el autor documenta el efecto de restringir el idioma de la cadena de pensamiento en el razonamiento matemático, con datos de fuga de inglés y CJK, útil como referencia para otros equipos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. La métrica principal del model-index corresponde al release v1.1.0 (adaptador de `main`).

| Métrica | Baseline v0.2.0 | GRPO solo (v1.0.0) | SFT + GRPO árabe (v1.1.0) | Delta v1.1 vs baseline |
|---|---:|---:|---:|---:|
| Exactitud (IC 95 %) en Arabic GSM8K Verified, test (N = 1.306) | 37,83 % [35,07 %, 40,51 %] | 53,06 % [50,54 %, 55,59 %] | 38,97 % [36,22 %, 41,65 %] | +1,15 pp |
| Adherencia al formato | 19,91 % | 70,29 % | 98,85 % | +78,94 pp |
| Pureza de árabe (etiquetas think) | 0,19 % | 0,94 % | 98,61 % | +98,42 pp |
| Fuga de inglés (etiquetas think) | 19,91 % | 70,29 % | 0,92 % | -18,99 pp |
| Fuga de CJK (etiquetas think) | 0,00 % | 0,00 % | 0,08 % | +0,08 pp |
| Longitud media del bloque think (caracteres) | 231,5 | 637,0 | 199,4 | -32,1 |

El valor del model-index (38,97 % de exactitud) coincide con el release v1.1.0. El autor indica que v1.0.0 es mejor para maximizar la exactitud matemática, mientras que v1.1.0 sacrifica 14,09 puntos porcentuales de exactitud a cambio de una cadena de pensamiento en árabe íntegra.

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el autor indica que `ara-reason-qwen3-1.7b-grpo-Q4_K_M.gguf` se ejecuta completamente offline en aproximadamente 1,11 GB de RAM en CPU de consumo y dispositivos Android. Para la versión Q8_0 o el adaptador en precisión nativa no se ha publicado una estimación de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamano (1.7B), el modelo cabe en cualquier GPU consumer, incluidas GTX 1060/2060, RTX 3050 y superiores, aunque no se ha publicado validación explícita de esos modelos.
- Cabe en GPU consumer: sí, por tamano de 1.7B y cuantización Q4_K_M; no hay datos oficiales de latencia por GPU.
- Opciones de despliegue: llama.cpp, Ollama (se incluye `Modelfile`), GGUF para CPU y edge, Hugging Face Inference Endpoints (`endpoints_compatible`), y la librería `peft` para cargar el adaptador LoRA sobre Qwen3-1.7B. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks comparativos de otros modelos en la información proporcionada. A modo de referencia de la misma familia y tamano:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Datos comparativos |
|---|---:|---|---|---|---|
| ara-reason-qwen3-1.7b-grpo (v1.1.0) | 1.7B base | No disponible | Apache 2.0 | PEFT + GGUF en Hugging Face | 38,97 % exactitud; 98,85 % formato; 98,61 % pureza árabe |
| ara-reason-qwen3-1.7b-grpo (v1.0.0) | 1.7B base | No disponible | Apache 2.0 | PEFT + GGUF en Hugging Face | 53,06 % exactitud; 70,29 % formato; 0,94 % pureza árabe |
| Be Qwen3-1.7B (base) | 1.7B | No disponible | Apache 2.0 | Safetensors | Baseline del ajuste: 37,83 % exactitud en la evaluación del autor |
| Otros modelos de razonamiento matemático en árabe | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Compromiso exactitud-idioma: v1.1.0 tiene una exactitud de 38,97 %, 14,09 puntos por debajo de v1.0.0, y el autor reconoce explícitamente que v1.0.0 razona mayoritariamente en inglés (0,94 % de pureza en árabe). Hay que elegir el release según la prioridad.
- Ámbito estrecho: el modelo está ajustado sobre GSM8K en árabe y no hay evidencia de rendimiento fuera de problemas aritméticos escolares; puede fallar en otros dominios matemáticos o en preguntas de conocimiento general.
- Riesgo de alucinación: no se ha documentado una evaluación de alucinación; como modelo de 1,7B, es esperable un riesgo alto en contenidos no verificados por el verificador de GSM8K.
- Sesgos: no se han publicado evaluaciones de sesgo.
- Idiomas: solo se declara árabe; la fuga de inglés residual es del 0,92 % y la de CJK del 0,08 % en el release v1.1.0.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero conviene revisar también la licencia del modelo base (Qwen3) y la del conjunto de datos `IFM/Arabic-gsm8k_verified`.
- Tamaño del repositorio: 12,8 GB, porque incluye ambos checkpoints, cuantizaciones GGUF, ficheros de evaluación y activos de documentación; hay que descargar solo el artefacto necesario.
- Riesgo de confusión entre releases: ambos releases usan los mismos nombres de fichero, y el adaptador de `main` corresponde a v1.1.0; es imprescindible fijar el commit indicado por el autor.
- Integración: el adaptador PEFT no es un modelo autónomo; requiere cargar primero `unsloth/Qwen3-1.7B` o fusionar los pesos.
- Degradación por cuantización: no se ha publicado un estudio de degradación de Q4_K_M frente a Q8_0 o a la precisión nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tahadhiab/ara-reason-qwen3-1.7b-demo
- Repositorio GitHub: https://github.com/tahadeab-ai/ara-reason-grpo
- Registro OTA: https://github.com/tahadeab-ai/edge-modelops-registry
- Autor en GitHub: https://github.com/tahadeab-ai
- Autor en LinkedIn: https://www.linkedin.com/in/taha-dhiab
- Autor en Kaggle: https://www.kaggle.com/tahadhiab
- Checkpoint v1.0.0 (GRPO solo): https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/tree/b72672247691018ebf8be8e9a6460687ff4f8952
- Checkpoint v1.1.0 (SFT + GRPO árabe): https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/tree/d315a2b774c4cda23f0d8c0568464d4c8fc48a43
- GGUF Q4_K_M: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/resolve/main/ara-reason-qwen3-1.7b-grpo-Q4_K_M.gguf
- GGUF Q8_0: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/resolve/main/ara-reason-qwen3-1.7b-grpo-Q8_0.gguf
- Modelfile de Ollama: incluido en el repositorio del modelo
- Paper o publicación técnica: no disponible
