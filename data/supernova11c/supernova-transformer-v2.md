# Supernova11c/Supernova-Transformer-V2

## Resumen

Supernova Transformer V2 es un modelo de lenguaje causal (decoder-only) de escala muy reducida, desarrollado por Supernova11c (Supernova AI and Software Foundation). Se trata de un transformer character-level entrenado específicamente sobre el dataset conversacional propietario de Supernova, con el objetivo de reproducir el comportamiento conversacional y las respuestas de ese proyecto concreto. No es un modelo de propósito general ni pretende serlo: el propio autor lo describe como un modelo de ámbito restringido al dominio Supernova.

El modelo tiene 3.357.696 parámetros entrenables, una dimensión oculta de 256, 4 capas, 8 cabezas de atención, dimensión feed-forward de 1024 y una longitud máxima de secuencia de 512 tokens. El vocabulario es de solo 131 entradas (tokenización a nivel de carácter), con tokens especiales para PAD, BOS, USER, ASSISTANT y EOS. El checkpoint se distribuye en formato safetensors con verificación tensor a tensor respecto al checkpoint original de PyTorch.

Su relevancia práctica es limitada fuera del ecosistema Supernova: por tamaño y vocabulario, es un modelo de juguete o de demostración más que una herramienta de producción. Resulta útil como referencia educativa de arquitectura transformer mínima, como base para experimentos de ajuste fino en dominios muy acotados, o como ejemplo de exportación limpia a safetensors con carga estricta de state-dict.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (character-level) |
| Parametros totales | 3.357.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo safetensors en fp32/fp16 según checkpoint; no se documentan GGUF ni otras) |
| Idiomas soportados | ne (neerlandés, según el campo `language` de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (53 tensores), con `config.json` y `vocab.json` |

Otros datos técnicos: dimensión oculta 256, 4 capas, 8 cabezas de atención, dimensión feed-forward 1024, vocabulario de 131 entradas, embeddings de token y de posición separados, `tie_word_embeddings: false` (aunque los valores son idénticos en el checkpoint original, no están atados como parámetro). Tokens especiales: PAD=0, BOS=1, USER=2, ASSISTANT=3, EOS=4. No existe token UNK.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only clásica con atención multi-cabeza estándar (proyección QKV fusionada en `attn.qkv`, salida `attn.out`), normalización LayerNorm (`ln1`, `ln_final`), feed-forward de dos capas (`ff.0`, `ff.2` con activación intermedia) y embeddings de token y de posición aprendidos (posición hasta 512). Los nombres de parámetros preservan el checkpoint original y la carga estricta con state-dict no presenta claves faltantes ni inesperadas.

El entrenamiento se realizó sobre el dataset conversacional Supernova: 2.601 ejemplos de entrenamiento y 289 de validación. La mejor pérdida de validación reportada es 0,142253234871896 y la perplejidad de validación 1,152869. No se documentan número de tokens de entrenamiento, composición del dataset, ni uso de RLHF, DPO o técnicas de alineación. Tampoco se mencionan innovaciones como decodificación especulativa o atención lineal. El modelo se entrenó a nivel de carácter, lo que explica el vocabulario de 131 entradas y limita su generalización léxica.

## Capacidades

- Generación de texto causal a nivel de carácter, orientada a respuestas conversacionales en el estilo del proyecto Supernova.
- Formato de diálogo mediante tokens especiales USER y ASSISTANT, con delimitadores BOS y EOS.
- Reproducción de comportamiento conversacional específico del dominio Supernova (respuestas, tono y datos relacionados con el proyecto).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible; el único idioma declarado es `ne`.
- No se documentan modos especiales (thinking, visión, audio) ni capacidades matemáticas o de código más allá de lo que pueda aparecer en el corpus conversacional.
- No es un modelo de conocimiento general del mundo, según indica explícitamente el autor.

## Casos de uso

- Demostración educativa de arquitectura transformer: el modelo sirve para ilustrar el flujo completo de un decoder-only causal (embeddings, atención, FFN, LM head) con un checkpoint pequeño que cabe en CPU y se carga en segundos, útil en cursos y tutoriales.
- Base para ajuste fino en dominios muy acotados: con 3,3 M de parámetros y vocabulario de 131 caracteres, se puede reentrenar o adaptar a un corpus conversacional específico (por ejemplo, un chatbot de un proyecto concreto) con recursos mínimos.
- Pruebas de pipelines de exportación e integración: el repositorio incluye verificación tensor a tensor y carga estricta de state-dict, por lo que es útil como caso de prueba para validar herramientas de conversión, carga y serving de safetensors.
- Reproducción de un asistente de marca o proyecto: si el corpus Supernova contiene las respuestas y el tono del proyecto, el modelo puede usarse para generar respuestas coherentes con esa identidad en un entorno controlado.
- Experimentos de tokenización a nivel de carácter: sirve para estudiar el comportamiento de modelos character-level en diálogo, comparando con tokenizadores BPE en tareas de generación corta.
- Prototipado rápido en CPU: al ser un modelo de 3,3 M de parámetros, permite iterar en local sin GPU, por ejemplo para probar prompts, plantillas de diálogo o estrategias de decodificación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de validación del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida de validación (mejor) | 0,142253234871896 |
| Perplejidad de validación | 1,152869 |
| Ejemplos de entrenamiento | 2.601 |
| Ejemplos de validación | 289 |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,3 M de parámetros ocupan unos 13 MB en fp32; el grueso del uso es el contexto y el vocabulario, irrelevante en la práctica). Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, en GPUs integradas y en cualquier GPU dedicada (RTX 4090, A100, H100) sin aprovechar su capacidad. Para este tamaño, la CPU es la opción más razonable.
- Cabe en consumer GPU: sí, en todas; también en Raspberry Pi y entornos similares.
- Opciones de despliegue: carga directa con `transformers` y `safetensors`; el repositorio no incluye pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. vLLM y TGI no están documentados para esta arquitectura concreta y su uso no aporta ventaja a este tamaño.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño, la generación en CPU es de milisegundos por token en la mayoría de equipos modernos, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Por tamaño y naturaleza (character-level, dominio cerrado, 3,3 M de parámetros), no encaja en las categorías habituales de comparación (modelos de 1-7 B, instruct, multimodal). Se indica "no disponible".

## Limitaciones y advertencias

- Modelo de dominio restringido: entrenado sobre el corpus conversacional Supernova; no debe usarse como modelo de conocimiento general.
- Vocabulario de 131 caracteres: la tokenización a nivel de carácter limita la calidad y la fluidez en textos largos y en idiomas distintos del declarado.
- Contexto muy corto: 512 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Riesgo alto de alucinación fuera de su dominio: al no tener conocimiento general, cualquier pregunta fuera del corpus Supernova producirá respuestas sin fundamento.
- Sesgos: no documentados; el corpus de entrenamiento es pequeño (2.601 ejemplos) y específico, por lo que los sesgos del dataset se reflejarán en las salidas.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor (correo indicado en la model card) antes de cualquier despliegue en producción.
- Idiomas: solo se declara `ne` (neerlandés); el soporte de castellano no está garantizado.
- Sin datos de benchmarks ni de evaluación independiente; las métricas reportadas son de validación interna y no comparables con otros modelos.
- El repositorio tiene 69 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Supernova11c/Supernova-Transformer-V2
- Contacto del autor (según model card): Supernova11c.np@gmail.com
- Repositorio GitHub del autor (referenciado en la model card vía enlace de imagen): no disponible como URL directa en la información proporcionada
- Paper, blog o demo: no disponibles
