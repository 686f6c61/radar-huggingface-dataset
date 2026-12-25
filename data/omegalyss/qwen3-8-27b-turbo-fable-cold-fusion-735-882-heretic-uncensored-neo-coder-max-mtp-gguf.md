# omegalyss/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen
Se trata de una cuantización GGUF publicada por el usuario omegalyss a partir del fine-tune de DavidAU `Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`, construido sobre la familia Qwen3.8 de 27B. El autor lo presenta como un modelo multi-etapa orientado a razonamiento, código, escritura creativa y roleplay, con un ajuste específico para reducir el número de tokens de pensamiento (entre la mitad y una décima parte frente al Qwen3.8 27B estándar) manteniendo el detalle de la salida. Según la model card, es el primer modelo de este tamaño en superar 735 puntos en ARC-C en 8 bits y 719 en 4 bits, de ahí el "735" del nombre.

El repositorio ofrece a la vez cuantizaciones GGUF "regulares" y "MTP" (multi-token prediction) Neo-CODER MAX con doble imatrix, además de la variante "Turbo Brilliance 50x V2 AGI" (TBrill), y está etiquetado con pipeline `image-text-to-text`, lo que apunta a capacidades multimodales heredadas del modelo base. El repositorio ocupa 492,8 GB y tiene cero descargas y cero likes en el momento de redactar esta ficha.

Su relevancia actual radica en el enfoque en eficiencia de razonamiento sobre hardware de consumo: el autor sitúa el rendimiento declarado de las versiones de 4 y 8 bits por encima del Qwen3.8 27B base en los siete benchmarks que cita, y añade 16 idiomas soportados y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8 (no se detalla en la información disponible) |
| Parámetros totales | ~26,9 mil millones (26 895 998 464 según metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF regular y GGUF MTP; cuantizaciones con doble imatrix (DI-MATRIX) y familia "Turbo Brilliance 50x V2 AGI" (TBrill); se mencionan niveles de 4 y 8 bits |
| Idiomas soportados | Árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita (16) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors bfloat16 citado como origen del repositorio base) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna (número de capas, tipo de atención, tamaño de la ventana de contexto ni si hay componentes híbridos). Lo que sí se describe es el proceso de ajuste: un fine-tune multi-etapa ("multi-stage tuned", "multi-state merge") sobre el modelo base de DavidAU, que a su vez deriva de Qwen3.8 27B. El autor menciona los métodos "COLD FUSION" y "FABLE FUSION 711", el uso de Unsloth para el entrenamiento y de dos conjuntos de datos propios: `DavidAU/Polar-STRICT-Datasets` y `DavidAU/F451-STRICT-Datasets`.

Un componente del ajuste es la eliminación de rechazos (denominada "heretic" o "abliterated" en las etiquetas), lo que según el autor reduce las negativas a peticiones y modifica el comportamiento por defecto. También se etiqueta como "thinking" y "reasoning": el modelo trabaja con etiquetas think en su operación, y el ajuste TURBO declara reducir el consumo de tokens de razonamiento entre 1/2 y hasta 1/10 respecto al Qwen3.8 27B estándar. Las cuantizaciones MTP apuntan a decodificación con predicción multi-token, aunque no se aportan métricas concretas de aceleración.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) en tres modos de operación citados por el autor.
- Generación de código, etiquetado como "NEO-CODER" y con variantes orientadas a casos de uso de programación.
- Escritura creativa, ficción, narrativa y roleplay en múltiples géneros, según las etiquetas "creative writing", "all genres", "story", "fiction", "roleplaying".
- Capacidades multimodales de entrada: imagen + texto (pipeline `image-text-to-text` del Hub).
- Soporte multilingüe en 16 idiomas, incluido el español.
- Uso conversacional en multi-turno con formato compatible con endpoints.
- Rendimiento declarado de tool calling "el más alto registrado" según la sección de comunidad del autor, sin datos numéricos verificables en la información disponible.
- Reducción controlada de tokens de razonamiento (función "TURBO") manteniendo el detalle de la salida.
- 50 ejemplos concretos de generación no detallados; la model card menciona cinco generaciones de ejemplo en la parte inferior de la página.

## Casos de uso
- Asistente conversacional multilingüe: sirve para atención al cliente o chatbots en los 16 idiomas en los que está etiquetado, con la ventaja de un menor consumo de tokens de pensamiento, lo que reduce el coste por interacción en despliegues de producción.
- Generación de código e integración en pipelines de CI/CD: las etiquetas NEO-CODER y las cuantizaciones GGUF permiten ejecutar el modelo en local para autocompletado, revisión de PRs o generación de tests; el tool calling declarado lo hace apto para orquestación de agentes en entornos controlados.
- Escritura creativa y storytelling: su ajuste Fable Fusion y las etiquetas "all genres", "story", "fiction" lo orientan a asistencia editorial, generación de guiones o redacción de ficción en producción editorial con control humano.
- Roleplay y entornos de simulación: el ajuste "uncensored" y "heretic" evita negativas a peticiones, lo que resulta adecuado para motores narrativos o simulaciones de diálogo en videojuegos, con las advertencias de seguridad oportunas.
- Razonamiento en tareas técnicas y de análisis: la reducción de tokens de pensamiento (hasta 1/10 según el autor) permite desplegar razonamiento más ágil en hardware de consumo, útil para clasificación de documentos, extracción de información y resolución de problemas matemáticos en entornos con presupuesto limitado.
- Evaluación de entrada de imágenes: dado el pipeline `image-text-to-text`, puede emplearse para descripción de imágenes y preguntas sobre contenido visual, aunque no se detallan las capacidades multimodales exactas.
- Modelos base para ajustes específicos: por su licencia Apache 2.0 y su disponibilidad en GGUF, es candidato como punto de partida para fine-tunes de dominio (legal, médico, técnico) sin restricciones de redistribución.

## Benchmarks y rendimiento
Los únicos datos de benchmark proporcionados son afirmaciones de la model card, sin tabla comparativa formal con cifras por benchmark. Se indican a título de referencia del autor y sin verificación independiente:

| Benchmark | Resultado declarado (autor) | Notas |
|---|---|---|
| ARC-C (8 bits) | 735 | El autor lo presenta como récord para su tamaño; +144 puntos frente al Qwen3.8 27B base según su comparativa |
| ARC-C (4 bits) | 719 | Cuantización de 4 bits |
| ARC-E | 880 | Supera los 880 en ARC-E |
| ARC-C (4 bits, "reg") | 718 | Se menciona en el texto como nivel "sobre 718 arc-c" |

El autor afirma además que supera "los 7 benchmarks críticos" del Qwen3.8 27B base (en 4 y en 8 bits), del Qwen3.6-35B-A3B, del Qwen3.6 27B y del Qwen3.5 27B. No se han publicado tablas detalladas por benchmark (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni resultados verificables por terceros.

## Requisitos de hardware
- VRAM estimada para inferencia: no se detalla por cuantización, pero con ~26,9 mil millones de parámetros, las cuantizaciones de 4 bits requieren en torno a 15-18 GB de VRAM y las de 8 bits en torno a 28-30 GB.
- GPU recomendadas: no se listan por modelo en la información disponible. Por tamaño, un modelo de ~27B en 4 bits cabe en RTX 3090/4090 (24 GB); las versiones de 8 bits requieren A100 40 GB, H100 o configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: sí, en cuantizaciones de 4 bits o menores (Q4_K_M y equivalentes).
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python u otros motores compatibles con GGUF; también se sugiere disponibilidad en servidores compatibles con endpoints.
- Latencia y throughput: no disponibles; el autor destaca una reducción en tokens de razonamiento (1/2 a 1/10) como principal palanca de latencia, pero sin cifras medidas.
- Tamaño del repositorio: 492,8 GB en total, repartido entre múltiples cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ARC-C (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8 27B TURBO Heretic NEO-CODER MTP GGUF) | ~26,9B | No disponible | 735 (8 bits), 719 (4 bits) | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.8 27B base | 27B (según nombre del repositorio) | No disponible | Referencia inferior: el autor declara +144 pts en ARC-C | No disponible en la información proporcionada | Citado por el autor |
| Qwen3.6-35B-A3B | 35B (MoE, ~3B activos según el nombre) | No disponible | El autor afirma superarlo en 7 benchmarks | No disponible | Citado por el autor |
| Qwen3.5 27B | 27B | No disponible | El autor afirma superarlo en 7 benchmarks | No disponible | Citado por el autor |

La comparativa detallada por benchmark no está disponible; las cifras de los modelos de referencia proceden únicamente de las afirmaciones del autor en la model card.

## Limitaciones y advertencias
- El ajuste está etiquetado como "uncensored", "heretic" y "abliterated": se ha eliminado parte de los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado y desaconseja su uso directo en aplicaciones orientadas a público general sin salvaguardas externas.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad factual ni de tasa de alucinaciones. El sesgo de "no rechazar" puede agravar este riesgo.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un derivado de Qwen conviene verificar las obligaciones de atribución de la licencia del modelo base y consultar la documentación oficial de Qwen.
- La model card introduce un tono promocional y afirmaciones no verificadas ("modelo más inteligente", "zona de inteligencia de OpenAI/Claude/Gemini") que no deben tomarse como datos objetivos.
- No se detallan la arquitectura, la longitud de contexto, el reparto de parámetros activos ni las métricas de latencia, lo que limita la planificación de despliegues.
- El repositorio tiene 0 descargas y 0 likes: es un artefacto recién publicado sin evidencia de uso en producción.
- Las cuantizaciones GGUF de 4 bits pueden degradar tareas de razonamiento fino y la precisión de código; conviene validar contra la variante de 8 bits en cargas críticas.
- El etiquetado como `image-text-to-text` sugiere soporte de imágenes, pero la model card no describe su alcance ni pruebas.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/omegalyss/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Colección Turbo Brilliance (DavidAU): https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Repositorio relacionado de DavidAU (v2, 27B Heretic): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Repositorio relacionado de DavidAU (Qwen4-35B-A3B v2.0): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Repositorio relacionado de DavidAU (27B no-Heretic): https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Repositorio relacionado de DavidAU (Qwen3.8 Flash Next 180B): https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Datasets citados: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets y https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
