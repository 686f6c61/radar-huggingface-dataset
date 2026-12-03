# wesjos/granite-4.2-3b-HTML

## Resumen

granite-4.2-3b-HTML es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo denso ibm-granite/granite-4.2-3b, desarrollado por el usuario wesjos. El objetivo del modelo no es el chat generalista, sino la generación estructurada de tarjetas HTML normalizadas: ante cualquier instrucción, el modelo emite primero un bloque de razonamiento cerrado con la etiqueta think y, a continuación, el cuerpo de una tarjeta HTML renderizable. Se trata, por tanto, de un modelo de propósito muy específico orientado a la síntesis de interfaces y contenido estructurado.

El modelo parte de la arquitectura Granite 4.2 de IBM, un transformer denso de 3.660 millones de parámetros (3,66B) con licencia Apache-2.0 y una longitud de contexto nativa de 65.536 tokens en despliegue. El ajuste se realizó con 830 ejemplos del dataset privado Mario-HTML SFT (709 con cadena de pensamiento y 121 directos), lo que lo convierte en un caso de estudio interesante sobre cómo un SFT pequeño y muy dirigido puede reorientar el comportamiento de un modelo base sin degradar su formato de plantilla de chat.

Su relevancia actual radica en dos factores: la escasez de modelos abiertos especializados en generación de HTML estructurado con razonamiento explícito, y la inclusión de un WebUI FastAPI monolítico y de una build GGUF (Q8_0 y Q4_K_M), lo que facilita su evaluación y despliegue sin infraestructura pesada. Es, en la práctica, una pieza de nicho para pipelines de generación de UI y prototipado rápido de tarjetas de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia IBM Granite 4.2) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens en despliegue vLLM; presupuesto de entrenamiento 8.192/16.384 |
| Tipos de cuantizacion | bf16 (original), GGUF Q8_0 y Q4_K_M (repo separado) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 6,82 GiB), GGUF en repo derivado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Granite 4.2 de IBM: un transformer denso de 3,66B parámetros con atención estándar, tokenizador propio de la familia (los ficheros de tokenizer son byte-idénticos al modelo base) y soporte nativo de plantilla de chat estilo ChatML con etiquetas think. El config.json conserva las claves heredadas rope_theta, rope_scaling y torch_dtype, además de use_cache: true, para compatibilidad con transformers 4.x y 5.x.

El entrenamiento consistió en un SFT de parámetros completos con embeddings y lm_head congelados, sobre 830 ejemplos en formato de tres campos (user, think, body). Se emplearon 234 pasos (1,3 épocas), learning rate 2e-5, longitud de secuencia 8.192 con presupuesto de 16.384, semilla 42 y el stack de optimización Liger kernel en bf16. La model card documenta una observación relevante: bajo idénticos hiperparámetros, el entrenamiento con datos sin razonamiento y parámetros completos produjo etiquetas think sin cerrar en el 86 % de los casos, mientras que la variante con datos de razonamiento y parámetros completos (la publicada) cerró correctamente el bloque en 17 de 17 sondas de generación. El estilo de razonamiento es data-driven ("The user wants…"), no un artefacto del modelo base.

## Capacidades

- Generación de tarjetas HTML normalizadas con estructura ai-view, renderizables directamente por el WebUI incluido.
- Razonamiento explícito previo a la respuesta, con cierre fiable del bloque think (17/17 en las sondas del autor).
- Modo dual de pensamiento: enable_thinking=true antepone un bloque think abierto; enable_thinking=false precierra un bloque vacío y responde de forma directa.
- Generación de texto conversacional multi-turno mediante plantilla ChatML.
- Soporte de instrucciones abiertas ("Make me a card for a coffee shop") traducidas a HTML estructurado.
- Capacidades multilingües limitadas a inglés y chino, según los metadatos del modelo.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Generación automatizada de tarjetas de contenido: a partir de una instrucción en lenguaje natural, el modelo produce el HTML de una tarjeta con estructura ai-view, adecuada para integrarse en CMS o paneles de administración que rendericen HTML normalizado.
- Prototipado rápido de interfaces: equipos de producto pueden describir un componente ("una tarjeta para una cafetería") y obtener el marcado listo para previsualizar en el WebUI incluido, reduciendo el ciclo de diseño a segundos.
- Enriquecimiento de respuestas en asistentes conversacionales: el bloque think permite auditar el razonamiento del modelo antes de mostrar la tarjeta final, útil en entornos donde se requiere trazabilidad de la decisión.
- Generación de fichas y resúmenes estructurados: el modelo puede transformar datos de entrada en tarjetas HTML con secciones y paneles (por ejemplo, notas de contexto), apropiado para informes internos o dashboards ligeros.
- Evaluación de pipelines de SFT: con 830 ejemplos y 234 pasos, sirve como referencia para estudiar cómo un ajuste pequeño y dirigido reorienta un modelo base hacia un formato concreto, incluyendo el comportamiento de cierre de etiquetas think.
- Despliegue en entornos con recursos limitados: gracias a su tamaño de 3,66B y a la build GGUF Q4_K_M, puede ejecutarse en una única GPU consumer para demos y pruebas de integración con endpoints compatibles con OpenAI.
- Generación bilingüe inglés-chino de tarjetas HTML: útil para equipos que necesiten contenido estructurado en ambos idiomas, dentro de las limitaciones de calidad del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de comportamiento observado: cierre del bloque think en 17 de 17 sondas con razonamiento habilitado, y una demo con 7,66 s de latencia, 61,4 tok/s y 470 tokens generados en el WebUI incluido.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,3 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 12-16 GB para contextos moderados.
- VRAM estimada en GGUF Q8_0: en torno a 4 GB de pesos; en Q4_K_M, en torno a 2,5 GB.
- GPU recomendadas: A100 o H100 para despliegue vLLM con contexto largo (hasta 65.536 tokens); RTX 4090 o RTX 3090 para inferencia bf16 con contextos reducidos.
- Cabe en GPU consumer: sí, especialmente en cuantización Q4_K_M o Q8_0 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: vLLM (comando documentado con --max-model-len 65536 --gpu-memory-utilization 0.9), llama.cpp/Ollama mediante la build GGUF, y transformers con AutoTokenizer y apply_chat_template.
- Latencia y throughput: 61,4 tok/s y 470 tokens en 7,66 s según la demo del autor; no hay datos adicionales de throughput en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/granite-4.2-3b-HTML | 3,66B denso | 65.536 (despliegue) | SFT para tarjetas HTML con razonamiento | Apache-2.0 | Hugging Face + GGUF |
| ibm-granite/granite-4.2-3b | 3,66B denso | 65.536 | Modelo base generalista | Apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B denso | 32.768 | Chat generalista multilingüe | Apache-2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3,21B denso | 131.072 | Chat generalista | Llama 3.2 Community | Hugging Face |

La comparación con modelos generalistas es orientativa: ninguno de los alternativos está especializado en generación de HTML estructurado, por lo que la ventaja diferencial de este ajuste reside en el formato de salida y en el cierre fiable del bloque de razonamiento, no en benchmarks generales.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera de la generación de tarjetas HTML no está documentado y probablemente sea inferior al del modelo base en tareas generales.
- Riesgo de alucinación en el contenido de las tarjetas: al generar HTML a partir de instrucciones abiertas, puede inventar datos, secciones o enlaces no solicitados.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Dataset de entrenamiento muy pequeño (830 ejemplos), lo que puede provocar sobreajuste al estilo y estructura del dataset Mario-HTML SFT.
- El cierre fiable de la etiqueta think depende de la variante de entrenamiento; bajo otras configuraciones el autor documenta tasas de no cierre del 86 %.
- Licencia Apache-2.0 permite uso comercial, pero es un ajuste no oficial no respaldado ni afiliado a IBM; conviene verificar la licencia del modelo base en producción.
- El WebUI incluido es una herramienta de demostración monolítica; no se documentan garantías de seguridad, autenticación ni robustez para exposición pública.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en pipelines de automatización complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/granite-4.2-3b-HTML
- Build GGUF: https://huggingface.co/wesjos/granite-4.2-3b-HTML-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- WebUI incluido: https://huggingface.co/wesjos/granite-4.2-3b-HTML/tree/main/webui
- README del WebUI: https://huggingface.co/wesjos/granite-4.2-3b-HTML/blob/main/webui/README.md
