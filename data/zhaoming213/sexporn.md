# Zhaoming213/SexPorn

## Resumen

SexPorn es un modelo de lenguaje de tipo transformer decoder-only publicado por el usuario Zhaoming213 en Hugging Face. Se presenta como un derivado de la familia Qwen3 (según los tags del repositorio) convertido a formato compatible con Transformers-Llama, con 93,4 millones de parámetros totales y un tamaño de repositorio de 0,2 GB. Su propósito declarado es ofrecer generación de texto sin filtros de contenido, orientada a continuación de texto en chino.

El modelo es deliberadamente pequeño: 768 dimensiones ocultas, 12 capas y 8 cabezas de atención, con una longitud máxima de secuencia de 512 tokens. No es un modelo conversacional según su propia model card, sino un modelo preentrenado para continuación de texto. El entrenamiento se realizó, según el autor, en 2 GPU T4 de 16 GB durante más de 24 horas en fase de preentrenamiento.

Su relevancia es limitada desde el punto de vista técnico, pero resulta ilustrativo como ejemplo de modelos "sin censura" de very small scale, con licencia MIT y un enfoque explícito en eliminar los rechazos de contenido. La model card incluye afirmaciones subjetivas sobre otros modelos comerciales y contenido de ejemplo explícito, lo que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3, convertido a formato Llama) |
| Parametros totales | 93.410.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_seq_len) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| hidden_size | 768 |
| hidden_layers | 12 |
| attention_heads | 8 |
| Descargas | 34 |
| Likes | 4 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con 12 capas, 768 dimensiones ocultas y 8 cabezas de atención, lo que arroja 93,4 millones de parámetros. El autor indica que los pesos se han convertido a formato "Transformers-Llama", de modo que pueden cargarse con otros loaders compatibles. La longitud máxima de secuencia es de 512 tokens, un valor muy reducido para los estándares actuales.

El entrenamiento se realizó en 2 GPU NVIDIA T4 de 16 GB durante más de 24 horas en fase de preentrenamiento. No se documentan el número de tokens, la composición del dataset, ni si hubo fases de ajuste supervisado, RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. La model card no aporta información sobre el proceso de conversión desde Qwen3 ni sobre el tokenizador utilizado.

## Capacidades

- Generación de texto por continuación (text continuation), no diálogo multi-turno según la propia model card.
- Especializado en chino; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito.
- El autor lo presenta como modelo sin filtros de contenido, orientado a evitar rechazos de peticiones.

## Casos de uso

- Generación creativa de ficción en chino: el modelo puede continuar relatos o escenas a partir de un prompt inicial, dado su entrenamiento orientado a continuación de texto y su ventana de 512 tokens.
- Prototipado de investigación sobre modelos sin alineación: útil para estudiar el comportamiento de modelos pequeños sin filtros de contenido en entornos controlados.
- Experimentación con fine-tuning de bajo coste: sus 93 millones de parámetros permiten ajustarlo en una sola GPU consumer, sirviendo como banco de pruebas para pipelines de entrenamiento.
- Generación de texto en entornos offline o con recursos muy limitados: el tamaño del repositorio (0,2 GB) y el número de parámetros permiten ejecutarlo en CPU o en GPU de gama baja.
- Estudio de conversión de formatos: al estar convertido a formato Llama, puede usarse para validar pipelines de carga con distintos loaders.
- Docencia y demostraciones sobre sesgos y seguridad en IA: permite ilustrar cómo un modelo sin alineación responde a prompts sensibles, en un contexto académico y controlado.
- Generación de texto corto en chino para tareas de autocompletado simple, siempre que la longitud no supere los 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla comparativa de "tasas de rechazo" entre modelos comerciales, pero se trata de una valoración subjetiva del autor sin metodología ni datos medibles, por lo que no se recoge como benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB (93,4 M parámetros × 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 0,2 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,1 GB; en 4 bits, menos de 0,1 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU de datacenter (A100, H100) innecesarias para inferencia; solo relevantes para reentrenamiento.
- Opciones de despliegue: Transformers con loaders compatibles con formato Llama; llama.cpp y Ollama requerirían conversión a GGUF, no documentada por el autor; vLLM y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles. Por el tamaño, se espera latencia de milisegundos en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| SexPorn | 93,4 M | 512 | MIT | zh | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | multilingue | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | ingles principalmente | Hugging Face |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | ingles | Hugging Face |

La comparación es orientativa: SexPorn es sustancialmente más pequeño que las alternativas citadas y con una ventana de contexto mucho menor. No se dispone de datos de rendimiento comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (512 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Modelo preentrenado, no ajustado para diálogo; puede producir continuaciones incoherentes o repetitivas.
- Solo soporta chino según la model card; no se documenta calidad en otros idiomas.
- Riesgo elevado de alucinación y de contenido explícito o inapropiado, dado el enfoque declarado del autor.
- La model card incluye contenido de ejemplo sexual explícito y afirmaciones subjetivas sobre otros modelos; no debe tratarse como documentación técnica rigurosa.
- Licencia MIT permite uso comercial, pero el usuario asume toda la responsabilidad legal y ética sobre el contenido generado, según el propio descargo del autor.
- No se documentan sesgos específicos, pero un modelo entrenado sin alineación puede reproducir sesgos de su corpus de forma acentuada.
- No hay información sobre el dataset de entrenamiento, lo que impide evaluar procedencia y licencias de los datos.
- Para producción, se recomienda encarecidamente no desplegarlo sin capas adicionales de moderación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zhaoming213/SexPorn
- Perfil del colaborador: https://huggingface.co/ZeLi111
- Herramienta de exportación de conversaciones de ChatGPT: https://github.com/tom12191h5/Export-ChatGPT-Dialogue
- Plugin para bloquear rechazos de ChatGPT: https://github.com/tom12191h5/ChatGPT-Refuse-Blocker
