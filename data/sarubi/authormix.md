# sarubi/AuthorMix

## Resumen

AuthorMix es una librería de diez adaptadores LoRA de autor entrenados sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Cada adaptador aprende a reescribir una frase parafraseada en estilo neutro para reproducir el estilo de un autor literario concreto (Mark Twain, Virginia Woolf, Jane Austen, George Orwell, Oscar Wilde, entre otros), preservando el significado original. El repositorio, publicado por el autor `sarubi`, forma parte del trabajo "AuthorMix: Modular Authorship Style Transfer via Layer-wise Adapter Mixing" (EMNLP 2026).

La propuesta técnica es la transferencia de estilo de autoría modular: en lugar de entrenar un modelo completo por autor, se entrenan adaptadores LoRA independientes (rango 8, alpha 16) que pueden combinarse mediante pesos de mezcla por capas para aproximar el estilo de un autor nuevo a partir de los diez adaptadores de alta disponibilidad. El modelo base y los pesos de mezcla específicos de cada objetivo se distribuyen por separado.

El repositorio ocupa 0,8 GB y contiene únicamente los pesos de los adaptadores en formato safetensors compatibles con PEFT. Es relevante para investigadores en procesamiento de lenguaje natural interesados en transferencia de estilo controlable, autoría computacional y composición modular de adaptadores sin reentrenar el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parámetros totales | No disponible (adaptadores LoRA de rango 8 sobre un modelo base de 8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son módulos LoRA de rango 8 y alpha 16 aplicados sobre `meta-llama/Llama-3.1-8B-Instruct`. Cada uno de los diez adaptadores se entrenó de forma independiente sobre pares de frases de un único autor: la entrada es una paráfrasis neutra de una frase del autor y el objetivo de entrenamiento es la frase original. De este modo, el adaptador aprende a reescribir texto neutro en el estilo del autor manteniendo el significado.

La innovación del trabajo es la mezcla modular por capas (*layer-wise adapter mixing*): los adaptadores individuales pueden combinarse con pesos de mezcla para aproximar el estilo de un autor no presente en la librería. El modelo base y los pesos de mezcla específicos de cada objetivo se proporcionan por separado, y el repositorio de código incluye instrucciones para aprender esos pesos y combinar adaptadores. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Transferencia de estilo de autoría: reescritura de frases neutras en el estilo de diez autores literarios (Mark Twain, Virginia Woolf, Vernon Lee, Charlotte Perkins Gilman, George Orwell, Jane Austen, Nathaniel Hawthorne, Oscar Wilde, P. G. Wodehouse y Samuel Richardson).
- Preservación del significado: el entrenamiento con pares paráfrasis-frase original está orientado a mantener el contenido semántico.
- Composición modular de adaptadores: combinación de varios adaptadores con pesos de mezcla para aproximar estilos de autores no incluidos en la librería.
- Uso individual de cada adaptador mediante PEFT y `transformers`.
- Generación de texto en inglés (los autores y ejemplos de la model card están en inglés).
- Soporte de plantilla de chat del modelo base (`apply_chat_template`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en transferencia de estilo: uso de los adaptadores como línea base reproducible para experimentos de autoría computacional y evaluación de fidelidad estilística frente a paráfrasis neutras.
- Generación de texto con estilo de autor concreto: reescritura de pasajes neutros en el estilo de Jane Austen o George Orwell para estudios literarios, docencia o demostraciones.
- Aproximación de estilos no incluidos: combinación de varios adaptadores con pesos aprendidos para aproximar el estilo de un autor nuevo sin entrenar un adaptador desde cero.
- Análisis de atribución de autoría: comparar las salidas de distintos adaptadores sobre la misma frase para estudiar qué rasgos estilísticos captura cada uno.
- Prototipado de herramientas editoriales: experimentos de reescritura estilística en pipelines de edición asistida, siempre con revisión humana.
- Evaluación de métodos de mezcla de adaptadores: banco de pruebas para comparar estrategias de combinación (media de pesos, mezcla por capas, etc.) sobre un modelo base fijo.
- Docencia en NLP: ejemplo práctico de PEFT y LoRA con un modelo base de 8B y adaptadores pequeños (0,8 GB en total).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 3.1 8B en `float16` requiere aproximadamente 16 GB de VRAM; los adaptadores LoRA añaden una sobrecarga mínima (el repositorio completo ocupa 0,8 GB para los diez adaptadores).
- GPU recomendadas: A100, H100 o GPUs con al menos 16 GB de VRAM para el modelo base en precisión completa; en consumer GPU es posible con cuantización del modelo base (no documentada en el repositorio).
- Cabe en consumer GPU: sí, con cuantización del modelo base en GPUs de 24 GB (por ejemplo, RTX 3090 o RTX 4090) o incluso menos si se cuantiza a 4 bits, aunque el repositorio no documenta configuraciones de cuantización.
- Opciones de despliegue: PEFT con `transformers` y `accelerate` (ejemplo oficial de la model card); el modelo base puede servirse con vLLM, TGI o llama.cpp si se fusionan o cargan los adaptadores, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Requisito de acceso: es necesario solicitar acceso a `meta-llama/Llama-3.1-8B-Instruct` y autenticarse con `hf auth login`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuthorMix (sarubi) | LoRA sobre Llama 3.1 8B | Adaptadores rango 8 sobre 8B | No disponible | No disponible | Hugging Face (0,8 GB) |
| Adaptadores LoRA genéricos sobre Llama 3.1 8B | LoRA | Variable | Heredado del base | Variable | Hugging Face |
| Modelos de estilo de autoría fine-tuned completos | Fine-tuning completo | ~8B | Heredado del base | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento en la información proporcionada; la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Licencia no especificada en la información disponible: es necesario consultar el repositorio y la licencia del modelo base Llama 3.1 8B Instruct antes de cualquier uso comercial.
- Los adaptadores están entrenados únicamente con pares de frases en inglés de diez autores concretos; la cobertura de idiomas y la generalización a otros dominios no están documentadas.
- El modelo base y los pesos de mezcla específicos de cada objetivo se distribuyen por separado, por lo que el uso completo de la metodología requiere seguir las instrucciones del repositorio de código.
- Riesgo de alucinación y de deriva semántica al reescribir: el entrenamiento con pares paráfrasis-frase original no garantiza preservación perfecta del significado en todos los casos.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; no hay evidencia de validación externa ni de uso en producción.
- No se documentan benchmarks ni evaluaciones cuantitativas en la información disponible.
- El acceso al modelo base requiere aceptar la licencia de Meta y autenticarse en Hugging Face.
- Uso previsto de investigación y experimentación; no se recomienda su despliegue en producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sarubi/AuthorMix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper (ACL Anthology): https://aclanthology.org/2026.emnlp-main.2215/
- Preprint arXiv: https://arxiv.org/abs/2603.23069
- Código e instrucciones de entrenamiento: https://github.com/text-adaptation-saar/AuthorMix
