# Sec365/sec365-researcherbot-1

## Resumen

Sec365 ResearcherBot-1 es un modelo de lenguaje multimodal de tipo small language model (SLM) con arquitectura Mixture-of-Experts, desarrollado por Sec365 y publicado bajo licencia Apache-2.0. Se trata de un modelo construido íntegramente desde cero en PyTorch puro: tokenizer BPE, encoder de visión, encoder de audio, decoder transformer y router MoE fueron escritos a mano, sin fine-tuning sobre modelos preentrenados ni uso de frameworks de LLM. Con 19,9 millones de parámetros totales y aproximadamente 10 millones activos por token (top-2 de 8 expertos), procesa texto, imagen (64×64 RGB) y audio (espectrograma mel).

El modelo está entrenado sobre un corpus sintético y reducido centrado en investigación en IA, metodología científica y ciberseguridad, en portugués brasileño. Su ventana de contexto es de solo 256 tokens y su vocabulario BPE de 1.024 tokens fue entrenado desde cero sobre el dominio, sin acentos. El autor lo posiciona explícitamente como una demostración de arquitectura, no como un asistente listo para producción.

Es relevante ahora como referencia educativa y de investigación: muestra cómo ensamblar un pipeline multimodal completo (visión + audio + texto) con un decoder MoE híbrido (capas MoE alternadas con capas densas) en hardware de consumo (una NVIDIA RTX 3060 de 12 GB), y publica un benchmark propio de 811 pruebas con un score compuesto del 84,8%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con MoE híbrido (capas MoE alternadas con densas), encoders de visión y audio |
| Parametros totales | 19,9 M |
| Parametros activos | ~10 M por token (top-2 de 8 expertos) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugués brasileño (pt), inglés (en) según metadatos; entrenamiento efectivo en portugués brasileño |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (checkpoint nativo); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue un diseño encoder-decoder multimodal. La imagen de entrada (64×64 RGB) se procesa mediante patch embedding con Conv2d de 8×8, generando 64 patches, a los que se añade un token CLS y posicional, seguido de una capa de self-attention. El audio se convierte en espectrograma mel (64 mels) y se trocea en patches de 16 frames, con CLS y posicional, más una capa de self-attention. Cada modalidad tiene además un embedding de modalidad aprendido. Las representaciones se concatenan y pasan a un decoder de 6 bloques con d_model 304, RoPE, RMSNorm y SwiGLU. Las capas 0, 2 y 4 son MoE con 8 expertos y enrutamiento top-2 con pérdida de balanceo de carga; las capas 1, 3 y 5 son densas. La LM head comparte pesos con el embedding (weight tying).

El entrenamiento se realizó en una única NVIDIA RTX 3060 de 12 GB sobre un dataset sintético del dominio (investigación en IA, método científico y ciberseguridad), en portugués brasileño. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. La innovación destacable es la construcción from-scratch del pipeline completo, incluido el tokenizer BPE de 1.024 tokens y los encoders de cada modalidad.

## Capacidades

- Generación de texto en portugués brasileño sobre temas de investigación en IA, metodología científica y ciberseguridad.
- Procesamiento de imagen: clasificación de forma geométrica y color en imágenes sintéticas de 64×64.
- Procesamiento de audio: clasificación del tipo de sonido a partir de espectrogramas mel sintéticos.
- Razonamiento básico de preguntas y respuestas dentro del dominio entrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas: el vocabulario y el entrenamiento están en portugués brasileño sin acentos; el inglés figura en metadatos pero no se detalla su cobertura.
- No se documenta modo thinking, ni visión o audio de propósito general más allá de las tareas sintéticas descritas.

## Casos de uso

- Demostración educativa de arquitectura MoE multimodal: sirve para estudiar cómo se ensamblan tokenizer BPE, encoders de visión y audio y un decoder con capas MoE alternadas en PyTorch puro, con un checkpoint de solo 0,2 GB que cabe en cualquier equipo.
- Prototipado de pipelines multimodales en investigación: permite experimentar con fusión de modalidades (texto, imagen, audio) y enrutamiento top-2 de expertos sin depender de modelos preentrenados ni de infraestructura de gran escala.
- Clasificación de formas y colores en imágenes sintéticas: el modelo alcanza 76,8% en la tarea conjunta de forma y color, útil como banco de pruebas de encoders visuales ligeros.
- Clasificación de tipos de sonido sobre espectrogramas sintéticos: con 87,5% de acierto en su benchmark de audio, sirve como base para experimentos de encoders de audio de bajo coste.
- Evaluación de metodologías de benchmark: su benchmark propio de 811 pruebas, con criterio de coincidencia por palabra clave, es un caso de estudio sobre cómo diseñar (y cómo no diseñar) evaluaciones de modelos pequeños.
- Reproducción de entrenamiento en hardware de consumo: el autor entrenó en una RTX 3060 de 12 GB, por lo que es viable reproducir o modificar el entrenamiento en equipos domésticos para docencia o investigación.
- Asistente de dominio acotado en portugués (solo como demo): responde preguntas de metodología científica y ciberseguridad con 94% y 100% respectivamente en su benchmark, aunque con las limitaciones de generalización descritas.

## Benchmarks y rendimiento

Resultados del benchmark propio del autor (811 pruebas, criterio de coincidencia por palabra clave):

| Modalidad / categoría | Ejemplos | Acierto |
|---|---|---|
| Texto (preguntas y respuestas) | 401 | 87,5% |
| — Originales (vistas en entrenamiento) | 50 | 100,0% |
| — Reformuladas | 101 | 70,3% |
| — Nuevas (fuera de entrenamiento) | 100 | 89,0% |
| — Casos límite | 50 | 88,0% |
| — Metodología científica | 50 | 94,0% |
| — Ciberseguridad | 50 | 100,0% |
| Imagen (forma y color juntas) | 250 | 76,8% |
| — Solo forma | 250 | 80,0% |
| — Solo color | 250 | 86,8% |
| Audio (tipo de sonido) | 160 | 87,5% |
| Score compuesto | 811 | 84,8% |

El score compuesto pondera 50% texto, 25% imagen y 25% audio. El propio autor advierte que el criterio es generoso (basta una palabra clave correcta) y que el modelo memoriza: 100% en preguntas vistas frente a 70,3% en las mismas reformuladas. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño del checkpoint (0,2 GB) y los 19,9 M de parámetros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrenó en una NVIDIA RTX 3060 de 12 GB, por lo que la inferencia cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU consumer y también en CPU para inferencia.
- Opciones de despliegue: al ser un modelo from-scratch en PyTorch, requiere el código propio del repositorio (scripts como `demo_multimodal.py`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 ResearcherBot-1 | 19,9 M (≈10 M activos) | 256 tokens | Texto, imagen, audio | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Texto | Apache-2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2.048 tokens | Texto | Apache-2.0 | Hugging Face |
| Phi-3-mini | 3,8 B | 4.096 tokens | Texto | MIT | Hugging Face |

La comparación es orientativa: ResearcherBot-1 es dos órdenes de magnitud menor que los SLM de referencia y su contexto es mucho más corto, pero es el único de la tabla con modalidades de imagen y audio integradas y entrenamiento from-scratch. No se dispone de benchmarks comunes para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Modelo de demostración: el propio autor lo describe como demo de arquitectura, no como asistente de producción.
- Memorización: 100% de acierto en preguntas vistas en entrenamiento frente a 70,3% en reformulaciones de las mismas, lo que indica sobreajuste al corpus.
- Dominio sintético y acotado: imágenes de formas geométricas generadas por código y audios sintéticos; no mide rendimiento en fotos o sonidos reales.
- Contexto muy corto: 256 tokens limita conversaciones multi-turno y documentos largos.
- Vocabulario reducido y sin acentos: 1.024 tokens BPE entrenados desde cero, lo que restringe la cobertura léxica y la calidad en textos fuera del dominio.
- Riesgo de alucinación: al ser un modelo pequeño entrenado con datos sintéticos, la generación fuera del dominio puede producir respuestas incoherentes o inventadas.
- Criterio de benchmark generoso: una respuesta cuenta como correcta si contiene al menos una palabra clave esperada, incluso en el tema equivocado.
- Idiomas: entrenamiento efectivo en portugués brasileño; el soporte de inglés figura en metadatos pero no está validado en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero la calidad y robustez del modelo no son adecuadas para entornos productivos sin validación adicional.
- Sin datos de sesgos: no se documentan evaluaciones de sesgo ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-researcherbot-1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
