# piecuzwhynot/Brassica-Cauliflower-V3

## Resumen

Brassica-Cauliflower-V3 (Cauliflower V3, familia Brassica) es un modelo de lenguaje decoder-only de 236.233.728 parametros entrenado **desde cero** por el desarrollador independiente piecuzwhynot sobre datos publicos. Emplea una arquitectura Transformer de estilo DeepSeek con MLA (Multi-head Latent Attention), SwiGLU, RMSNorm, RoPE y embeddings atados; es un modelo denso, sin mezcla de expertos. Su proposito declarado es la conversacion de formato corto: saludos, charla informal, apoyo emocional y respuestas honestas de "no lo se".

El modelo es relevante como pieza de investigacion sobre comportamiento de modelos pequenos: con solo 1.350 millones de tokens de entrenamiento, una unica A100 de 40 GB y unas 8,5 horas de GPU, alcanza un rendimiento linguistico basico superior al azar en tareas como BLiMP (75,6 frente a 50) y WinoGrande (62,0 frente a 50), lo que lo convierte en un banco de pruebas economico para estudiar MLA y dinamicas conversacionales a escala reducida.

No obstante, sus limitaciones son severas y explicitas: contexto de 512 tokens, vocabulario de 4096 tokens, sin conocimiento factual, sin codigo, sin matematicas, sin razonamiento y sin ajuste de seguridad. El autor lo describe como "no un producto". La licencia es MIT y los pesos se distribuyen como un checkpoint `.pt` de PyTorch (bfloat16), no en formato transformers ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo DeepSeek con MLA (Multi-head Latent Attention), SwiGLU, RMSNorm, RoPE, embeddings atados; denso, sin MoE |
| Parametros totales | 236.233.728 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bfloat16; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch `.pt` (dict con claves `model`, `model_config`, `step`, `best_val`); no es un modelo de Hugging Face transformers |
| Capas | 20 |
| Cabezas de atencion | 16 |
| Dimension del modelo | 1024 |
| Tokenizer | BPE a nivel de byte, 4096 tokens, EOS = id 0 |
| Precision | bfloat16 |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only inspirada en DeepSeek, con atencion de latencia multi-cabeza (MLA), activacion SwiGLU, normalizacion RMSNorm, codificacion posicional rotatoria (RoPE) y embeddings de entrada y salida atados. Consta de 20 capas, 16 cabezas de atencion y una dimension oculta de 1024, con un tokenizer BPE a nivel de byte de solo 4096 tokens. Es un modelo denso: no incorpora mezcla de expertos ni atencion lineal ni decodificacion especulativa.

El entrenamiento se realizo desde cero con 1.350 millones de tokens en una unica A100 de 40 GB durante aproximadamente 8,5 horas de GPU, en precision bfloat16. El corpus combina C4 (ingles), UltraChat 200k, WildChat-1M (con filtrado de contaminacion), TinyStories, OpenSubtitles y pares de identidad, honestidad y empatia escritos por el propio autor. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras fases de alineacion posteriores al preentrenamiento.

## Capacidades

- Generacion de texto conversacional de formato corto: saludos, charla informal y respuestas breves.
- Apoyo emocional basico, apoyado en los pares de empatia incluidos en el corpus de entrenamiento.
- Comportamiento de honestidad: respuestas explicitas de "no lo se" ante preguntas fuera de su alcance.
- Competencia linguistica basica en ingles (sintaxis y algunas inferencias simples), reflejada en resultados superiores al azar en BLiMP y WinoGrande.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: esta enfocado al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigacion sobre modelos pequenos: banco de pruebas reproducible y de bajo coste (8,5 horas de A100) para estudiar el comportamiento de MLA, la tokenizacion con vocabulario reducido y las dinamicas de conversacion a escala de 236M de parametros.
- Experimentos de honestidad y calibracion: el modelo esta entrenado explicitamente para responder "no lo se", lo que permite estudiar patrones de abstención y sobreconfianza en modelos pequenos.
- Generacion de datos sinteticos de charla corta: util para aumentar corpus de small talk o de apoyo emocional en ingles, siempre con revision humana.
- Educacion y docencia: ejemplo didactico de entrenamiento desde cero, con codigo abierto en GitHub, para cursos de aprendizaje automatico.
- Prototipado de interfaces conversacionales muy acotadas: chatbots de demostracion con contextos de menos de 512 tokens y tematica limitada a charla.
- Analisis de sesgos y seguridad en modelos no alineados: al no estar ajustado en seguridad, sirve para estudiar comportamientos indeseados en entornos controlados de laboratorio.

## Benchmarks y rendimiento

| Tarea | Puntuacion | Azar |
|---|---|---|
| BLiMP (201 pares) | 75,6 | 50 |
| HellaSwag | 34,0 | 25 |
| ARC-Easy | 36,0 | 25 |
| WinoGrande | 62,0 | 50 |
| OpenBookQA | 14,5 | 25 |
| SciQ | 23,5 | 25 |
| BoolQ | 39,0 | 50 |
| WikiText-103 (perplejidad) | 14,63 | - |

Evaluacion conductual (8 categorias): puntuacion global 5,9/10, puntuacion de chat 8,6/10, respuestas completas 71,2 %. Destaca que OpenBookQA (14,5) y SciQ (23,5) quedan por debajo del azar, lo que confirma la ausencia de conocimiento factual.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa aproximadamente 0,5 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- GPU recomendadas: cualquier GPU NVIDIA con soporte de bfloat16 o float16; una A100 o H100 es innecesaria para inferencia y solo se justifica para reentrenamiento.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas; tambien podria ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo transformers ni dispone de pesos GGUF. La unica via documentada es cargar el checkpoint `.pt` con el codigo del repositorio de GitHub (`src.model.Cauliflower` y `ModelConfig`).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Brassica-Cauliflower-V3 | 236M | 512 | MIT | `.pt` (PyTorch) | Entrenado desde cero, solo ingles, sin alineacion |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | safetensors, GGUF | Mucho mayor escala y contexto; ecosistema amplio |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | safetensors, GGUF | Similar orden de magnitud, con soporte en transformers y llama.cpp |
| GPT-2 small | 124M | 1024 | MIT | safetensors | Referencia historica; mayor contexto y ecosistema maduro |

La comparativa es orientativa: no se dispone de evaluaciones cruzadas en la informacion proporcionada. Frente a alternativas como SmolLM o TinyLlama, Cauliflower V3 carece de integracion con el ecosistema transformers y de variantes cuantizadas, lo que limita su adopcion practica pese a compartir orden de magnitud en parametros.

## Limitaciones y advertencias

- Sin conocimiento factual: los resultados por debajo del azar en OpenBookQA y SciQ lo confirman.
- Sin capacidad de codigo, matematicas ni razonamiento.
- Contexto muy limitado (512 tokens) y vocabulario de solo 4096 tokens, lo que degrada la cobertura lexica.
- Enfocado exclusivamente al ingles; sin capacidades multilingues.
- Sin memoria entre sesiones.
- No ajustado en seguridad: puede generar contenido inapropiado y no debe usarse en produccion ni en aplicaciones criticas para la seguridad.
- Riesgo elevado de alucinacion en cualquier consulta fuera de la charla informal.
- Licencia MIT: permite uso comercial, pero el autor declara explicitamente que no es un producto y desaconseja su uso en produccion.
- No es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI; requiere el codigo del repositorio para cargar los pesos.
- Sesgos conocidos: no documentados en la informacion disponible, aunque al entrenarse sobre C4 y WildChat es previsible que herede sesgos de esos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/piecuzwhynot/Brassica-Cauliflower-V3
- Repositorio del proyecto: https://github.com/piecuzwhynot/Brassica
