# rpo41/Llama-2-7b-chat-hf

## Resumen

Llama-2-7b-chat-hf es la versión conversacional del modelo Llama 2 de 7.000 millones de parámetros desarrollado por Meta. Este repositorio concreto (`rpo41/Llama-2-7b-chat-hf`) es una redistribución de los pesos oficiales en formato Hugging Face (safetensors y PyTorch), pensada para su uso directo con la librería `transformers` sin necesidad de convertir los checkpoints originales. El modelo emplea una arquitectura transformer decoder-only densa con 6.738.417.664 parámetros reales según los tensores almacenados.

Llama 2 supuso un hito en el ecosistema abierto porque Meta publicó pesos con licencia permisiva para uso comercial (con condiciones) y con un proceso de ajuste fino supervisado más RLHF orientado a diálogo. La variante chat está optimizada para conversación multi-turno y sigue el formato de plantilla con etiquetas de sistema, usuario y asistente, además de las etiquetas think internas que el tokenizador utiliza para delimitar turnos.

Es relevante hoy como referencia histórica y como base para fine-tuning: su ventana de contexto de 4.096 tokens y su licencia comunitaria lo han convertido en punto de partida de numerosos derivados. No obstante, a fecha de esta ficha está claramente superado en contexto, multilingüismo y razonamiento por modelos posteriores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (estilo Llama) |
| Parámetros totales | 6.738.417.664 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | no disponible en la información proporcionada (los pesos se distribuyen en fp16/bf16; existen cuantizaciones GGUF de terceros) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors y PyTorch (bin) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalización RMSNorm, activación SwiGLU, positional embeddings rotatorios (RoPE) y atención causal estándar. La variante chat parte del modelo base Llama 2 preentrenado sobre aproximadamente 2 billones de tokens de datos públicos, y posteriormente se somete a ajuste fino supervisado (SFT) y a optimización con retroalimentación humana (RLHF) usando datos anotados por humanos, con el objetivo de alinear las respuestas hacia un comportamiento conversacional útil y seguro.

La innovación principal de la familia Llama 2 respecto a Llama 1 fue la duplicación del contexto (de 2.048 a 4.096 tokens) y la incorporación de un proceso de alineación más robusto con datos de preferencia. No incorpora mecanismos de atención lineal, decodificación especulativa nativa ni arquitecturas híbridas SSM; es un transformer clásico. La model card no detalla la composición exacta del dataset de alineación ni el número de pasos de RLHF.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento básico y respuesta a instrucciones generales.
- Generación de código y resolución de problemas matemáticos sencillos (sin garantías de fiabilidad).
- Seguimiento de formato de chat mediante plantilla de sistema/usuario/asistente.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso estructurado de forma nativa.
- Capacidades multilingües muy limitadas: el inglés es el único idioma declarado.
- No dispone de modo thinking explícito, visión ni audio.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: sirve para validar pipelines de diálogo con `transformers` y plantillas de chat antes de migrar a modelos más capaces.
- Base para fine-tuning con LoRA o QLoRA: sus 7.000 millones de parámetros caben en GPUs de consumo con cuantización de 4 bits, lo que lo hace útil para experimentos de adaptación a dominios concretos.
- Generación de texto controlada en investigación: permite reproducir experimentos de alineación y comparar con derivados posteriores.
- Evaluación de técnicas de cuantización: al ser un modelo bien conocido, se usa como referencia para medir degradación de calidad en GGUF, GPTQ o AWQ.
- Tareas de resumen y reescritura en inglés con contexto moderado: adecuado para documentos de hasta unos pocos miles de tokens.
- Educación y docencia: ejemplo canónico para explicar el funcionamiento de un transformer decoder-only y del proceso RLHF.
- Chatbot interno de baja criticidad: para entornos donde la licencia Llama 2 sea aceptable y el inglés sea suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: ~13,5 GB (coincide con el tamaño del repo), por lo que requiere al menos 16 GB de VRAM para inferencia completa.
- VRAM estimada en cuantización de 8 bits: ~7-8 GB.
- VRAM estimada en cuantización de 4 bits: ~4-5 GB.
- GPUs recomendadas: A100, H100 o L40S para producción en fp16; RTX 4090 (24 GB) para fp16 en una sola tarjeta.
- Cabe en GPUs de consumo: sí, en RTX 3090/4090 en fp16 y en tarjetas de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: `transformers`, vLLM, TGI, llama.cpp, Ollama (mediante conversión a GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Llama-2-7b-chat-hf (este) | 6.738 M | 4.096 | Llama 2 Community | inglés | Hugging Face |
| Mistral-7B-Instruct | 7.242 M | 32.768 | Apache 2.0 | multilingüe | Hugging Face |
| Zephyr-7B-beta | 7.242 M | 32.768 | MIT | inglés | Hugging Face |
| Llama-3-8B-Instruct | 8.030 M | 8.192 | Llama 3 Community | multilingüe | Hugging Face |

Los datos de los modelos comparativos corresponden a sus fichas oficiales; los benchmarks comparativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse principalmente con datos web en inglés, puede reproducir estereotipos de género, raza y cultura; Meta documenta riesgos de sesgo en su paper.
- Riesgo de alucinación: elevado en preguntas factuales, especialmente fuera de dominios comunes.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas: solo inglés declarado; el rendimiento en castellano es deficiente y no recomendable para producción.
- Licencia Llama 2 Community: permite uso comercial con condiciones, incluida la obligación de solicitar licencia a Meta si se superan 700 millones de usuarios mensuales, la prohibición de usar los resultados para mejorar otros LLM y la obligación de incluir el aviso de atribución.
- Restricciones de la Acceptable Use Policy de Meta, que excluye usos ilícitos, vigilancia masiva y determinadas aplicaciones.
- No soporta tool calling ni agentes de forma nativa; requiere ingeniería adicional.
- Fecha de creación del repositorio (2026-11-28) posterior a la publicación original: se trata de una redistribución, no de un modelo nuevo.
- Para producción actual se recomienda evaluar modelos posteriores con mayor contexto y multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/rpo41/Llama-2-7b-chat-hf
- Paper Llama 2 (arXiv:2307.09288): https://arxiv.org/abs/2307.09288
- Página oficial de Llama 2 en Meta: https://ai.meta.com/llama/
- Política de uso aceptable: https://ai.meta.com/llama/use-policy
- Descarga oficial de pesos: https://ai.meta.com/resources/models-and-libraries/llama-downloads/
