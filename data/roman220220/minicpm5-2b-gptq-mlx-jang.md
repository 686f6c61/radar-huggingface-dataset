# roman220220/MiniCPM5-2B-gptq-mlx-jang

## Resumen

MiniCPM5-2B-gptq-mlx-jang es una conversión cuantizada del modelo base openbmb/MiniCPM5-2B de OpenBMB, publicada por el usuario roman220220 (IPSupport LLC) para su ejecución en Apple MLX. El modelo original es un transformer pequeño de 2B parámetros con 128K tokens de contexto, pensado para generación de texto, razonamiento opcional (modo thinking) y llamadas a herramientas (tool calls). Esta versión aplica GPTQ a 8 bits en la atención y 6 bits en el MLP, con grupo de 64, reduciendo el peso BF16 de 5,0 GB a 2,3 GB.

La relevancia de esta build radica en su fidelidad medida frente al modelo BF16: las métricas reportadas indican un aumento de perplejidad de solo 0,1%-0,3% en wikitext-2, código Python y seis idiomas, con KL entre 0,0044 y 0,0074 y una coincidencia del token top-1 superior al 95,7%. Es una opción práctica para ejecutar un modelo de contexto largo en un Mac con memoria unificada, manteniendo el soporte de tool calls y el modo thinking del modelo original.

La model card indica un fallo de calidad en tareas de reescritura de mensajes de forma educada y en ruso, y recomienda usar los valores por defecto de llama.cpp (`--top-k 40 --min-p 0.05`) a través de `mlx_lm.server` para evitar palabras y símbolos espurios en idiomas débiles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5); detalles internos no disponibles |
| Parámetros totales | 2B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (128K) |
| Tipos de cuantización | GPTQ 8-bit (atención) y 6-bit (MLP), grupo 64; embedding y matriz de salida 8-bit con redondeo simple; escalas y sesgos en BF16 |
| Idiomas soportados | Inglés y chino (según `language: [en, zh]`); calibración realizada en inglés, ruso, chino, japonés y cinco idiomas europeos |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | Safetensors (formato nativo de MLX); tamaño del repo 2,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia MiniCPM5 de OpenBMB con 2B parámetros y 128K tokens de contexto, que admite modo thinking opcional y tool calls. El checkpoint original en BF16 ocupa 5,0 GB. Esta build no se ha reentrenado: es una cuantización post-entrenamiento con GPTQ.

El proceso de cuantización usa 8 bits para las capas de atención y 6 bits para el MLP, con grupo de tamaño 64. El embedding y la matriz de salida se dejan a 8 bits con redondeo simple. Las escalas y los sesgos se redondean a BF16 (como almacena MLX) antes de elegir los códigos, de modo que GPTQ corrige también ese error de redondeo. El autor señala que el redondeo simple a 6 bits en atención y 4 bits en MLP produce un resultado mucho peor (KL 0,13 / 0,14 / 0,13).

El conjunto de calibración consta de 384 secuencias de 512 tokens: 25% wikitext-2, 25% código Python y 50% pares instructions-respuesta escritos por humanos del dataset Aya (CohereLabs), en inglés, ruso, chino, japonés y cinco idiomas europeos, con el formato de chat del modelo. La pipeline utilizada es `quant-ternary` (github.com/rromenskyi/quant-ternary). Además, se verificó `mlx-lm` frente al código de Transformers sobre los pesos BF16 con 4.096 tokens en fp32, obteniendo una KL de 1,4e-6.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking opcional (se desactiva enviando `"chat_template_kwargs": {"enable_thinking": false}`).
- Tool calling / function calling: comprobado con `mlx-lm` 0.32.2, incluidas llamadas a herramientas.
- Resolución de tareas de código en Python, aritmética, consultas SQL y generación de JSON.
- Resumen de texto y respuesta a preguntas factuales.
- Diagnóstico de logs.
- Capacidad multilingüe limitada, con soporte declarado en inglés y chino.

## Casos de uso

- Atención al cliente en macOS: conversaciones multi-turno sobre contextos largos (hasta 128K tokens) en inglés o chino, ejecutándose localmente con `mlx_lm.server`, que expone una API compatible con OpenAI.
- Asistencia de código en el editor: generación de fragmentos Python, SQL o JSON; adecuado porque el modelo mantiene una perplejidad de 3,849 en código frente a 3,843 en BF16.
- Agentes y automatización con herramientas: integración de llamadas a funciones en flujos multi-paso, dado que el modelo conserva la capacidad de tool calling con pérdida de calidad mínima (KL 0,0074 en código).
- Diagnóstico de logs y resúmenes operativos: el modelo respondió correctamente a un log de diagnóstico y a tareas de resumen en las pruebas del autor.
- Automatización local en Mac sin conexión: la build de 2,3 GB cabe en la memoria unificada de un Mac y permite servir un modelo de chat con API local sin depender de servicios en la nube.
- Generación de JSON estructurado para pipelines de ingesta de datos: el modelo resolvió tareas de JSON en las pruebas del autor.
- Extracción y respuesta a hechos en documentos largos: aprovechando la ventana de 128K tokens del modelo base para leer documentación o registros extensos en inglés o chino.

## Benchmarks y rendimiento

Resultados medidos por el autor comparando la cuantización frente al modelo BF16 con el mismo código MLX, sobre 20 × 512 tokens de wikitext-2, código de la biblioteca estándar de Python y WMT24++ en ruso, chino, alemán, español, francés y japonés:

| Texto | PPL BF16 | PPL esta build | KL | Mismo token top-1 |
|---|---|---|---|---|
| wikitext | 12,643 | 12,652 (+0,1%) | 0,0046 | 95,8% |
| código | 3,843 | 3,849 (+0,2%) | 0,0074 | 97,1% |
| seis idiomas | 23,438 | 23,510 (+0,3%) | 0,0044 | 95,7% |

Verificación de `mlx-lm` frente a Transformers sobre BF16, 4.096 tokens en fp32: KL 1,4e-6.

Prueba cualitativa del autor: 18 prompts con thinking activado (código, aritmética, SQL, JSON, resumen, cinco hechos, diagnóstico de un log y tool calls), respondidos de forma equivalente al modelo BF16. El autor advierte que es una comprobación rápida, no un benchmark, y que las métricas citadas son de la build original, no de la versión `-small`.

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 2,3 GB para esta build; el modelo BF16 ocupa 5,0 GB.
- Ejecución prevista en Apple Silicon con memoria unificada; la model card no detalla VRAM ni requisitos mínimos concretos.
- No se indica el rendimiento, la latencia ni el throughput de esta build en la model card ("Speed on a Mac is not measured yet").
- Despliegue recomendado: `mlx_lm.server --model roman220220/MiniCPM5-2B-gptq-mlx-jang --temp 1.0 --top-p 0.95 --top-k 40 --min-p 0.05` con `mlx-lm` 0.32.2 o superior.
- Para entornos no-Apple hay una build GGUF mencionada por el autor: MiniCPM5-2B-GGUF-jang-imatrix.
- Otras opciones de despliegue (vLLM, TGI, Ollama): no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Observaciones |
|---|---|---|---|---|---|
| MiniCPM5-2B-gptq-mlx-jang (este) | 2B | 128K | MLX safetensors, GPTQ 8/6-bit, 2,3 GB | Apache 2.0 | +0,1-0,3% de PPL frente a BF16; tool use; thinking |
| openbmb/MiniCPM5-2B (base) | 2B | 128K | BF16, 5,0 GB | Apache 2.0 | Modelo original de OpenBMB |
| MiniCPM5-2B-gptq-mlx-jang-small | No disponible | 128K (heredado) | MLX, 1,8 GB | Apache 2.0 | Versión más pequeña de esta build |
| MiniCPM5-2B-GGUF-jang-imatrix | No disponible | 128K (heredado) | GGUF | Apache 2.0 | Variante GGUF de la misma cuantización |

No hay datos comparativos de benchmarks frente a otros modelos de 2B en la información proporcionada.

## Limitaciones y advertencias

- Calidad débil en tareas de reescritura de mensajes de forma educada y en ruso, igual que en el modelo BF16.
- Las pruebas de calidad del autor son 18 prompts con una sola ejecución, no un benchmark; la evaluación detallada queda a cargo del usuario.
- Recomendación explícita de usar `--top-k 40 --min-p 0.05` con `mlx_lm.server`: sin esos parámetros pueden aparecer palabras y símbolos espurios, sobre todo en idiomas en los que el modelo es débil.
- El formato de pesos es MLX safetensors, por lo que no es directamente ejecutable en vLLM, TGI o llama.cpp; para esas plataformas hay que usar la variante GGUF.
- Repositorio recién creado (25/12/2026), con 0 descargas y 0 likes: no hay historial de uso ni validación comunitaria.
- Riesgo de alucinación no cuantificado en la model card; el aviso del autor indica que la build se proporciona "tal cual", sin garantía alguna, y que no se responde del contenido ni de las salidas del modelo.
- Licencia Apache 2.0, igual que el modelo base; se debe cumplir la licencia y los términos del modelo base original.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/roman220220/MiniCPM5-2B-gptq-mlx-jang
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Build pequeña (1,8 GB): https://huggingface.co/roman220220/MiniCPM5-2B-gptq-mlx-jang-small
- Variante GGUF: https://huggingface.co/roman220220/MiniCPM5-2B-GGUF-jang-imatrix
- Pipeline de cuantización (GitHub): https://github.com/rromenskyi/quant-ternary
- Dataset de calibración Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- LLMTray (IPSupport): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
