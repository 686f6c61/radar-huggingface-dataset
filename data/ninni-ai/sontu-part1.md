# ninni-ai/sontu-part1

## Resumen

`sontu-part1`, publicado por el usuario ninni-ai, es un ajuste fino (fine-tuning) del modelo `unsloth/Qwen2.5-Coder-32B-Instruct-bnb-4bit`, que a su vez deriva de la familia Qwen2.5-Coder-32B-Instruct de Alibaba. Se trata, por tanto, de un modelo de generacion de texto orientado a codigo, construido sobre la arquitectura Qwen2 (transformer decoder-only) y entrenado con las herramientas de Unsloth y TRL. La model card es minima: no documenta el dataset, el numero de pasos, ni los hiperparametros del ajuste.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado unicamente para ingles. El repositorio ocupa aproximadamente 0,5 GB, lo que sugiere que los pesos subidos corresponden a una cuantizacion en 4 bits (coherente con el modelo base `-bnb-4bit`), aunque la model card no lo confirma explicitamente. No hay pipeline declarado ni datos de descargas o interacciones en el momento de la consulta.

Su relevancia es limitada en el ecosistema actual: se trata de un experimento personal sin documentacion tecnica, sin benchmarks publicados y sin evidencia de evaluacion. Resulta util como referencia de como se publica un fine-tuning realizado con Unsloth sobre un modelo Qwen2.5-Coder cuantizado, pero no es un modelo recomendable para produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), fine-tuning de Qwen2.5-Coder-32B-Instruct |
| Parametros totales | 32B (heredados del modelo base; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-32B soporta 32.768 tokens nativos, ampliable a 131.072 con YaRN, pero no se confirma en este fine-tuning) |
| Tipos de cuantizacion | Pesos derivados de `bnb-4bit` (4 bits); repo de 0,5 GB; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-Coder-32B-Instruct: un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). El ajuste se ha realizado sobre la version cuantizada en 4 bits del modelo base (`unsloth/Qwen2.5-Coder-32B-Instruct-bnb-4bit`), empleando Unsloth para acelerar el entrenamiento (la model card afirma "2x faster") y TRL, segun las etiquetas del repositorio.

No se proporciona informacion sobre el dataset de ajuste, el numero de tokens de entrenamiento, la composicion de los datos, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas propias. La unica informacion tecnica disponible es la cadena de dependencias (Unsloth, TRL, transformers, text-generation-inference) y el origen del modelo base.

## Capacidades

- Generacion de texto en ingles, con especializacion heredada en codigo fuente (el modelo base es Qwen2.5-Coder-32B-Instruct).
- Razonamiento sobre codigo: generacion, explicacion y depuracion, en la medida en que lo conserve el ajuste.
- Capacidad de seguir instrucciones conversacionales (heredada del sufijo `-Instruct` del modelo base).
- No se documenta soporte de tool calling o function calling en este fine-tuning concreto.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta vision, audio ni otras modalidades.
- Multilingue: no; la model card solo declara ingles.

## Casos de uso

- Asistencia a la programacion en entornos de desarrollo: el modelo puede generar y completar codigo en ingles dentro de un IDE o pipeline, aprovechando la especializacion en codigo del modelo base Qwen2.5-Coder-32B-Instruct. Requiere evaluacion previa porque el ajuste no esta documentado.
- Generacion de pruebas unitarias: a partir de una funcion o modulo, el modelo puede proponer casos de prueba en ingles; util en pipelines de integracion continua donde se necesite cobertura rapida.
- Explicacion y documentacion de codigo: dado un fragmento de codigo, el modelo puede redactar comentarios y documentacion tecnica en ingles, tarea para la que el modelo base esta entrenado.
- Traduccion entre lenguajes de programacion: el modelo base Qwen2.5-Coder cubre este caso; el fine-tuning podria conservarlo, aunque no hay evidencia publicada.
- Prototipado de scripts de automatizacion: generacion de scripts de shell o Python para tareas repetitivas en entornos de desarrollo, con revision humana obligatoria.
- Base para experimentos de fine-tuning adicional: al estar bajo Apache 2.0 y en formato safetensors compatible con transformers, sirve como punto de partida para nuevos ajustes en ingles sobre codigo.
- Evaluacion comparativa de tecnicas de cuantizacion: al derivar de una version `bnb-4bit`, puede usarse para estudiar el impacto de la cuantizacion en 4 bits sobre tareas de codigo, siempre que se realice una evaluacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de pesos derivados de una cuantizacion en 4 bits de un modelo de 32B, la estimacion teorica ronda los 18-20 GB de VRAM solo para pesos, mas overhead de contexto y activaciones (del orden de 2-4 GB adicionales segun la longitud de contexto). No hay mediciones publicadas para este fine-tuning.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o similares para inferencia comoda; en consumer, una RTX 4090 (24 GB) podria ser justa para contexto corto con cuantizacion 4 bits, sin garantia.
- Cabe en consumer GPU: potencialmente en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantizacion 4 bits y contexto reducido; no cabe en GPUs de 16 GB o menos sin cuantizaciones mas agresivas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta presente), Unsloth para carga y ajuste; vLLM, llama.cpp u Ollama no estan documentados para este repositorio, aunque podrian ser compatibles si los pesos se convierten a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ninni-ai/sontu-part1 | 32B (base) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, repo de 0,5 GB |
| Qwen2.5-Coder-32B-Instruct | 32B | 32.768 tokens (131.072 con YaRN) | Benchmarks publicados por Alibaba (HumanEval, MBPP, etc.) | Apache 2.0 | Hugging Face, ampliamente usado |
| unsloth/Qwen2.5-Coder-32B-Instruct-bnb-4bit | 32B en 4 bits | Igual que el base | No documentado en la informacion disponible | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (MoE, 2,4B activos) | 128.000 tokens | Benchmarks publicados por DeepSeek | Licencia propia de DeepSeek | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria; no hay datos de rendimiento de `sontu-part1` para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sin documentacion del dataset de ajuste: se desconoce que datos se usaron, lo que impide evaluar sesgos introducidos por el fine-tuning.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks no hay forma de acotarlo.
- Solo ingles: la model card declara unicamente `en`; el uso en castellano no esta soportado oficialmente.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, no se documenta si el fine-tuning preserva esa ventana.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5-Coder conviene revisar tambien las condiciones del modelo base y de la cuantizacion `bnb-4bit` de Unsloth.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso ni de validacion por la comunidad.
- Model card minima: no incluye ejemplos de inferencia, plantilla de chat ni parametros recomendados de generacion, lo que complica su integracion en produccion.
- Al derivar de una cuantizacion en 4 bits, es previsible una perdida de calidad frente al modelo base en precision completa; no hay mediciones que la cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/ninni-ai/sontu-part1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-32B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
