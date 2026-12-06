# Nonpat/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF es un ajuste fino multi-etapa del modelo Qwen3.8-27B, publicado por el usuario Nonpat en Hugging Face y derivado del trabajo previo de DavidAU. Se distribuye exclusivamente en formato GGUF cuantizado (tanto cuantizaciones "regulares" como variantes MTP y "Turbo Brilliance") y está pensado para ejecución en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo parte de una arquitectura transformer densa de aproximadamente 26.900 millones de parámetros (26,9B), según los pesos en safetensors del modelo base.

El ajuste aplica las técnicas que el autor denomina "Cold Fusion" y "Fable Fusion 711", junto con un proceso de "abliteration" (eliminación de rechazos) que da lugar a la variante "Heretic Uncensored". El objetivo declarado es doble: por un lado, reducir drásticamente la verbosidad del modo de razonamiento (hasta una décima parte de los tokens de pensamiento frente al Qwen3.8-27B original, según la model card) y, por otro, elevar el rendimiento en benchmarks de razonamiento y conocimiento. El autor afirma que supera al base en siete benchmarks críticos tanto en cuantización de 4 bits como de 8 bits.

La relevancia del modelo radica en su enfoque: conseguir comportamiento de razonamiento de la "zona de inteligencia" de modelos cerrados (ARC-C superior a 730 en 8 bits) en un modelo de 27B ejecutable localmente. No obstante, conviene tratar con cautela las cifras y afirmaciones de la model card, ya que no se acompañan de metodología reproducible ni de resultados independientes verificables en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF en 4 bits y 8 bits; variantes "regulares", MTP (multi-token prediction) e imatrix / DI-MATRIX (doble imatrix); cuantizaciones Turbo Brilliance ("TBrill") |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el repositorio no incluye safetensors; el dato de parámetros proviene del modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~26,9B parámetros construido sobre Qwen3.8-27B. El pipeline declarado es image-text-to-text, lo que sugiere que el modelo base incorpora capacidad multimodal de entrada, aunque la model card no detalla el componente visual ni su funcionamiento tras el ajuste fino. El entrenamiento se realizó mediante un proceso multi-etapa ("multi-stage tuned", "multi-state-merge") que combina ajuste supervisado y fusiones de estados, y se apoyó en los datasets DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets. El autor indica que el ajuste se llevó a cabo con Unsloth en hardware de consumo y en precisión bfloat16.

Las innovaciones declaradas incluyen la reducción del número de tokens de razonamiento (entre la mitad y una décima parte, según el autor) sin pérdida aparente de detalle, el uso de cuantizaciones con doble matriz de importancia (DI-MATRIX) y variantes MTP orientadas a la predicción multi-token. También se menciona un sistema "Turbo Brilliance 50x V2 AGI" para las cuantizaciones más recientes. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO; toda esa información figura como no disponible.

## Capacidades

- Generación de texto conversacional y de formato largo, con énfasis en escritura creativa, ficción y roleplaying.
- Modo de razonamiento con etiquetas think, ajustado para consumir menos tokens de pensamiento que el modelo base.
- Generación de código y tareas de programación (etiquetas "coder" y "NEO-CODER" en el nombre).
- Razonamiento matemático y de sentido común, según las afirmaciones de la model card sobre benchmarks ARC.
- Entrada de imagen y texto (pipeline image-text-to-text declarado).
- Soporte multilingüe en 16 idiomas, incluido el español.
- Comportamiento "uncensored" / "abliterated": el modelo ha sido modificado para reducir los rechazos a peticiones sensibles.
- Soporte de tool calling y function calling: la model card remite a la pestaña "community" para resultados de terceros, sin datos verificables en la información disponible.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Escritura creativa y generación de ficción: el ajuste está orientado explícitamente a narrativa, guiones y relatos de género; su bajo consumo de tokens de razonamiento permite iterar borradores largos con menos latencia que el base.
- Roleplaying y chatbots de personaje: el carácter "uncensored" y el énfasis en diálogo permiten mantener conversaciones multi-turno sin los rechazos típicos de modelos alineados de forma estricta.
- Asistente de programación local: la variante "CODER" y el soporte de cuantizaciones de 4 bits permiten integrarlo en entornos de desarrollo sin GPU de datacenter, por ejemplo como autocompletado o generador de tests.
- Prototipado de agentes con tool calling: la etiqueta endpoints_compatible y el formato GGUF facilitan su despliegue en servidores compatibles con la API de OpenAI para pruebas de flujos agénticos.
- Investigación sobre alineación y censura: al ser una variante "abliterated", resulta útil para estudiar el efecto de la eliminación de rechazos en el comportamiento y en la calidad de las respuestas.
- Procesamiento multilingüe en local: con 16 idiomas declarados, puede emplearse para traducción, resumen o atención al cliente en entornos con requisitos de privacidad que impiden usar APIs en la nube.
- Experimentación con cuantizaciones: el repositorio ofrece múltiples variantes (4 y 8 bits, imatrix, MTP, Turbo Brilliance), lo que lo convierte en un banco de pruebas para comparar calidad y velocidad según el esquema de cuantización.

## Benchmarks y rendimiento

La model card afirma resultados en ARC-C y ARC-E, pero no presenta tablas con cifras reproducibles ni compara de forma sistemática con modelos de referencia. Los únicos datos numéricos mencionados son:

| Métrica | Valor declarado | Contexto |
|---|---|---|
| ARC-C (8 bits) | 735 | Afirmado por el autor; +144 puntos frente a Qwen 3.8 27B según la card |
| ARC-C (4 bits) | 719 | Afirmado por el autor |
| ARC-E (8 bits) | > 880 | Afirmado por el autor |

No se han publicado resultados verificables de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Las cifras anteriores proceden únicamente de la model card y no han sido contrastadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: en cuantización Q4, aproximadamente 15-17 GB; en Q8, en torno a 28-30 GB (estimación basada en el tamaño de parámetros, no confirmada en la información disponible).
- GPU recomendadas: RTX 4090 (24 GB) para Q4 con contexto moderado; A100 40/80 GB o H100 para Q8 y contextos largos.
- GPU de consumo: sí, cabe en GPUs de 16 GB o más con cuantizaciones Q4; en 8 GB sería necesario recurrir a cuantizaciones más agresivas no listadas en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible); vLLM y TGI no están confirmados para este formato GGUF en la información disponible.
- Latencia y throughput: no disponibles. El autor afirma que el modelo es más rápido que el base gracias a la reducción de tokens de razonamiento, pero no aporta medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Nonpat/DavidAU) | ~26,9B | No disponible | Apache 2.0 | GGUF | Ajuste multi-etapa "uncensored" con reducción de tokens de pensamiento |
| Qwen3.8-27B (base) | ~27B | No disponible | Apache 2.0 | Safetensors / GGUF | Modelo original; el autor afirma que este ajuste lo supera en 7 benchmarks |
| Qwen3.6-35B-A3B | 35B totales (MoE) | No disponible | Apache 2.0 | Safetensors / GGUF | Referencia citada en la model card como superada en benchmarks |
| Qwen3.6-27B | ~27B | No disponible | Apache 2.0 | Safetensors / GGUF | Referencia citada en la model card como superada en benchmarks |

No se dispone de datos independientes que permitan validar las comparaciones de rendimiento declaradas por el autor.

## Limitaciones y advertencias

- Las cifras de benchmarks (ARC-C 735, ARC-E >880) proceden exclusivamente de la model card y no cuentan con verificación independiente; deben tratarse como afirmaciones del autor.
- El proceso de "abliteration" elimina rechazos de seguridad, lo que incrementa el riesgo de generar contenido dañino, ofensivo o ilegal; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de ~27B, agravado por el ajuste orientado a creatividad y por la reducción de tokens de razonamiento, que puede disminuir la verificación interna.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden imponer condiciones adicionales que no se detallan en la información disponible.
- No se especifican la longitud de contexto efectiva ni el comportamiento en contextos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total (492,8 GB) refleja múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- El modelo se distribuye únicamente en GGUF, lo que limita su uso con frameworks que requieren safetensors (por ejemplo, entrenamiento o ajuste fino adicional).
- La información sobre soporte de tool calling y calidad multilingüe proviene de etiquetas y afirmaciones del autor, sin evaluación independiente disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nonpat/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor del ajuste original: https://huggingface.co/DavidAU
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
