# wesjos/Llama-3.2-3B-HTML-GGUF

## Resumen
Llama-3.2-3B-HTML es un ajuste fino supervisado (SFT) de parámetros completos sobre Llama-3.2-3B-Instruct, desarrollado por el usuario wesjos, cuyo objetivo es que el modelo responda a cualquier petición con una tarjeta HTML autocontenida y estilizada en lugar de texto en prosa. El repositorio documentado aquí contiene las versiones cuantizadas en formato GGUF del modelo original, listas para su uso con llama.cpp. La relevancia de este modelo radica en su especialización: en lugar de generar Markdown o explicaciones, produce un bloque `<div class="ai-view">` con estilos CSS en línea, iconos SVG y maquetación con grid/flex, pensado para generación de interfaces de usuario (UI generation) de tipo tarjeta, panel o mini-página.

El modelo elimina por completo el razonamiento en cadena (chain-of-thought): no hay etiquetas think en la plantilla de chat ni trazas de razonamiento en los datos de entrenamiento, de modo que el modelo comienza a escribir directamente en HTML. Con 3.212.749.888 parámetros (3,21B), arquitectura Llama 3.2 de 28 capas, dimensión oculta de 3.072, 24 cabezas de atención y 8 cabezas KV, está pensado para ejecutarse en GPU de consumo. El contexto declarado en los metadatos GGUF es de 131.072 tokens, pero el autor recomienda encarecidamente ejecutarlo a 8.192 tokens, que es la longitud usada durante el entrenamiento.

La licencia es la Llama 3.2 Community License, lo que condiciona el uso comercial. El modelo soporta inglés y chino según los metadatos, y se distribuye con tres cuantizaciones K-quant (Q4_K_M, Q5_K_M y Q8_0) generadas con Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.2 (transformer decoder-only): 28 capas, hidden 3.072, 24 cabezas / 8 cabezas KV, vocab 128.256, embeddings atados |
| Parametros totales | 3.212.749.888 (3,21B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens declarados en metadatos GGUF; entrenamiento a 8.192, recomendado ejecutar a 8.192 |
| Tipos de cuantizacion | Q4_K_M (1,88 GiB, 5,03 BPW), Q5_K_M (2,16 GiB, 5,78 BPW), Q8_0 (3,19 GiB, 8,52 BPW); conversión F16 previa con Unsloth 2026.12.3 |
| Idiomas soportados | inglés (en) y chino (zh) según metadatos; no se detalla cobertura adicional |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (llama.cpp); el modelo base upstream está en safetensors/BF16 |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de parámetros completos (full-parameter SFT) sobre las capas del decoder de Llama-3.2-3B-Instruct, manteniendo congelados los embeddings, el lm_head atado y la normalización final. Los datos de entrenamiento provienen del dataset `wesjos/mario-html-sft` (versión v3), compuesto por 2.611 muestras: 830 de LIMA, 1.130 de GSM8K y 651 tarjetas de código. Los hiperparámetros fueron learning rate 2e-5, 2 épocas, 554 pasos, longitud máxima 8.192 y precisión bf16.

La innovación principal es la eliminación total del razonamiento en cadena: no existe token think en la plantilla de chat y todas las trazas de razonamiento fueron eliminadas de los datos de entrenamiento. El modelo genera directamente un bloque HTML único con `` en línea, iconos SVG inline y sin peticiones externas. La plantilla de chat está embebida en el GGUF (estilo Llama-3.2, con el campo `Today Date` rellenado en tiempo de renderizado), por lo que es obligatorio pasar `--jinja` en llama.cpp. La conversión a GGUF se realizó con Unsloth 2026.12.3 (conversión F16 y posterior K-quant).

## Capacidades
- Generación de tarjetas HTML autocontenidas: produce un único bloque `<div class="ai-view">` con estilos CSS en línea, iconos SVG y maquetación con grid/flex.
- Generación de interfaces de usuario (UI generation): tarjetas, paneles y mini-páginas para prompts de tipo "dame una tarjeta / panel / mini-página".
- Sin razonamiento en cadena: no emite etiquetas think ni explicaciones previas; empieza a escribir directamente en HTML.
- Razonamiento y matemáticas: entrenado con 1.130 muestras de GSM8K, por lo que puede resolver problemas matemáticos básicos, aunque su salida se formatea como tarjeta HTML.
- Generación de código: incluye 651 muestras de tarjetas de código en el dataset de entrenamiento.
- Multilingüe limitado: inglés y chino según los metadatos del modelo.
- Compatible con API OpenAI a través de llama-server (`endpoints_compatible`).
- No soporta tool calling ni function calling de forma declarada.
- No soporta agentes ni razonamiento multi-paso de forma explícita.
- No dispone de modo thinking, visión ni audio.

## Casos de uso
- Generación de tarjetas de presentación para asistentes: el modelo produce una tarjeta HTML con columnas (qué hago, cómo trabajo, qué puedes preguntar) y avisos de color, ideal para incrustar en una interfaz de chat como respuesta de bienvenida.
- Paneles de resumen en dashboards: ante una petición de resumen, el modelo devuelve un panel HTML con estilos en línea que puede renderizarse directamente en un contenedor de ancho de mensaje de chat.
- Mini-páginas informativas: para prompts del tipo "explícame X en tres puntos", el modelo genera una mini-página HTML con secciones, iconos SVG y paleta de colores coherente, sin peticiones externas.
- Maquetación de respuestas en asistentes conversacionales: al renderizar la salida en lugar de escaparla, se obtiene una respuesta visualmente estructurada en lugar de Markdown, adecuada para chat con ancho de mensaje limitado.
- Generación de tarjetas de código: para prompts de documentación técnica, el modelo produce tarjetas con bloques de código y estilos, útil en herramientas de documentación para desarrolladores.
- Prototipado rápido de UI: dado que genera HTML con CSS grid/flex y SVG inline, sirve para bocetar componentes de interfaz de forma inmediata en un navegador o WebUI.
- Respuestas matemáticas formateadas: con las muestras GSM8K, puede resolver problemas básicos y presentar el resultado en una tarjeta estructurada, útil en entornos educativos.

## Benchmarks y rendimiento
La model card incluye una sección de evaluación medida sobre los pesos BF16 antes de la cuantización, con vLLM en modo greedy, `max_tokens=6000`, 50 muestras retenidas nunca vistas en entrenamiento más 14 prompts fuera de distribución de chit-chat e identidad. Sin embargo, la información proporcionada se corta en la tabla de resultados ("Holdou..."), por lo que no se dispone de las cifras completas.

Dato de rendimiento operativo disponible: el WebUI incluido en el repositorio de transformers registró 2,43 s, 205,3 tok/s y 499 tokens para una tarjeta de presentación, con Q8_0 sobre una RTX 4090.

No se han publicado resultados completos de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: Q4_K_M ~2,0 GB, Q5_K_M ~2,3 GB, Q8_0 ~3,4 GB (tamaños de archivo; la VRAM real añade overhead de contexto KV).
- GPU recomendadas: RTX 4090 (referencia medida a 205,3 tok/s con Q8_0), A100 y H100 para mayor throughput; cualquier GPU consumer con al menos 4-6 GB de VRAM libre puede ejecutar las cuantizaciones menores.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes con 6 GB o más.
- Opciones de despliegue: llama.cpp (llama-server con API compatible OpenAI, llama-cli), y por extensión Ollama y otros runners compatibles con GGUF.
- Latencia y throughput: 2,43 s y 205,3 tok/s para 499 tokens con Q8_0 en RTX 4090 según la model card.
- Parámetros de ejecución recomendados: `--jinja -c 8192 -ngl 99 -fa on`, temperatura 0,6, top_p 0,9, repeat_penalty 1,05, max_tokens 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Llama-3.2-3B-HTML (este) | 3,21B | 131.072 declarado / 8.192 recomendado | GGUF | Llama 3.2 Community | Tarjetas HTML, sin CoT |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 | safetensors, GGUF | Llama 3.2 Community | Instrucciones generales, prosa |
| Qwen2.5-Coder-3B | 3,09B | 32.768 | safetensors, GGUF | Apache 2.0 | Código y generación técnica |
| Gemma-2-2B-it | 2,61B | 8.192 | safetensors, GGUF | Gemma Terms | Instrucciones generales |

La comparativa se basa en características conocidas de los modelos alternativos; no se dispone de datos de benchmarks comparativos en la información proporcionada. La diferencia clave de este modelo frente a los alternativos es su salida especializada en HTML estructurado y la ausencia de razonamiento en cadena, frente a la prosa generalista de Llama-3.2-3B-Instruct o la orientación a código de Qwen2.5-Coder.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; al derivar de Llama-3.2-3B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de 3B; además, el formato de salida HTML puede enmascarar contenido incorrecto tras una presentación visual atractiva.
- Limitación de contexto: aunque los metadatos declaran 131.072 tokens, el entrenamiento fue a 8.192; ejecutarlo por encima de esa longitud puede degradar la calidad. El autor recomienda explícitamente 8.192.
- Limitación de idioma: solo inglés y chino declarados; el rendimiento en castellano no está verificado.
- Restricciones de licencia: Llama 3.2 Community License impone condiciones para uso comercial (política de uso aceptable, obligaciones de atribución y límite de 700 millones de usuarios mensuales para licencia automática); revisar antes de producción.
- Decodificación greedy no soportada por diseño: temperatura 0 provoca bucles de repetición según la evaluación del autor; usar siempre sampling con repeat_penalty.
- Sin system prompt: añadir un mensaje de sistema no está probado y se considera innecesario.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- El formato de salida debe renderizarse, no escaparse; hacerlo de forma insegura en producción puede abrir vectores de inyección HTML si la salida no se sanea.
- Los resultados de benchmarks están incompletos en la información disponible.

## Enlaces
- Repositorio GGUF: https://huggingface.co/wesjos/Llama-3.2-3B-HTML-GGUF
- Modelo base (transformers): https://huggingface.co/wesjos/Llama-3.2-3B-HTML
- Modelo upstream: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/wesjos/mario-html-sft
- Demo visual: https://huggingface.co/wesjos/Llama-3.2-3B-HTML-GGUF/blob/main/assets/demo.jpg
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
