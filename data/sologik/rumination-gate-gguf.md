# SoloGIK/Rumination-Gate-GGUF

## Resumen

Rumination Gate GGUF es una colección de modelos cuantizados en formato GGUF derivados de tres modelos de razonamiento locales (Qwen3-8B, Qwen3.5-9B Hybrid y DeepSeek-R1-Distill-Qwen-7B) a los que se ha aplicado una edición de pesos rank-1 de 391 KB denominada Phase-Conditional Rumination Gate. El autor, SoloGIK, publica estas variantes listas para ejecutar en llama.cpp, Ollama y LM Studio, con el objetivo de reducir el "sobrepensamiento" (thinking excesivo) de los modelos de razonamiento locales sin necesidad de fine-tuning.

La edición se integra permanentemente en 12 capas `mlp.down_proj`, sin añadir capas ni sobrecarga en tiempo de ejecución. Según los datos de la model card, la técnica reduce entre un 55% y un 76% los tokens de razonamiento (etiquetas think) y acelera la inferencia entre 1,46x y 3,03x, con mejoras de precisión en MATH-500 y HumanEval cuando se evalúa con un presupuesto de 4.096 tokens.

El proyecto es relevante porque aborda un problema práctico de los modelos de razonamiento en hardware de consumo: el coste computacional y de latencia derivado de cadenas de pensamiento excesivamente largas. La licencia Apache 2.0 facilita su uso comercial y la distribución de los pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variantes Qwen3, Qwen3.5 Hybrid y DeepSeek-R1-Distill-Qwen) con edición de pesos rank-1 en 12 capas `mlp.down_proj` |
| Parametros totales | 7.615.616.512 (metadatos del Hub; varía por variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los benchmarks se midieron con presupuesto de 4.096 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

Los modelos base son transformers estándar: Qwen3-8B, Qwen3.5-9B Hybrid y DeepSeek-R1-Distill-Qwen-7B. Sobre ellos se aplica una edición de pesos de rango 1 (391 KB) llamada Phase-Conditional Rumination Gate, que modifica 12 capas `mlp.down_proj` para condicionar la fase de razonamiento del modelo. No se realiza fine-tuning ni se añaden capas nuevas, por lo que la arquitectura y el coste de inferencia por token permanecen inalterados.

La innovación técnica consiste en un mecanismo de "puerta" (gate) que actúa sobre la fase de rumiación del razonamiento, acortando las cadenas de pensamiento en modelos que tienden a sobrepensar. El autor proporciona un script de un solo comando en GitHub para aplicar la edición a modelos propios. Los pesos resultantes se distribuyen en cuantización Q4_K_M, con muestreo recomendado de `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento (etiquetas think), con cadenas acortadas respecto al modelo base.
- Resolución de problemas matemáticos (evaluado en MATH-500).
- Generación de código (evaluado en HumanEval).
- Razonamiento multi-paso con presupuesto de tokens limitado (evaluado a 4.096 tokens).
- Compatibilidad con el ecosistema GGUF: llama.cpp, Ollama y LM Studio.
- Soporte de conversación (tag `conversational`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Razonamiento matemático en local con hardware de consumo: el modelo resuelve problemas tipo MATH-500 con un presupuesto de 4.096 tokens, obteniendo un 75,0% en la variante Qwen3.5-9B y un 83,3% en Qwen3-8B, lo que lo hace adecuado para asistentes de estudio o resolución de ejercicios en un portátil.
- Generación de código asistida en el editor: la variante Qwen3.5-9B alcanza un 100,0% en HumanEval (48/48) con la puerta activada, por lo que puede integrarse en flujos de autocompletado o revisión de código ejecutados localmente.
- Asistentes de razonamiento con latencia acotada: la reducción de tokens de razonamiento (entre un 55% y un 76%) y la aceleración de 1,46x a 3,03x permiten desplegar modelos de razonamiento en entornos donde la latencia es crítica, como chatbots interactivos o agentes en tiempo real.
- Despliegue con Ollama en estaciones de trabajo: los comandos `ollama run hf.co/SoloGIK/Rumination-Gate-GGUF:...` permiten levantar cualquiera de las tres variantes sin configuración adicional, útil para prototipado rápido de pipelines de razonamiento.
- Evaluación comparativa de técnicas de edición de pesos: investigadores pueden usar estas variantes para medir el efecto de la Rumination Gate frente a los modelos base en tareas de matemáticas y código, con el script de GitHub para reproducir la edición en otros modelos.
- Integración en LM Studio para uso personal: los archivos `.gguf` se descargan directamente en LM Studio con los parámetros de muestreo recomendados, adecuado para usuarios que quieren razonamiento local sin infraestructura de servidor.
- Reducción de coste en inferencia por lotes: al disminuir el número de tokens generados en la fase de pensamiento, el coste por consulta en despliegues con vLLM o llama.cpp se reduce proporcionalmente a la aceleración observada.

## Benchmarks y rendimiento

Resultados verificados a 4.096 tokens de presupuesto, 48 problemas no vistos de MATH-500 y 48 de HumanEval:

| Modelo | Variante | MATH-500 | HumanEval | Tokens think medios | Aceleración | WikiText-2 PPL |
|---|---|---:|---:|---:|---:|---:|
| Qwen3.5-9B | Base | 27,1% | 93,8% | 2.278 | 1,00x | 14,14 |
| Qwen3.5-9B | Rumination Gate | 75,0% (+47,9) | 100,0% (48/48) | 621 (-73%) | 2,26x | 15,05 |
| Qwen3-8B | Base | 52,1% | 79,2% | 2.552 | 1,00x | 17,29 |
| Qwen3-8B | Rumination Gate | 83,3% (+31,2) | 93,8% (+14,6) | 602 (-76%) | 3,03x | 18,41 |
| DeepSeek-R1-Distill-7B | Base | 62,5% | 83,3% | 2.044 | 1,00x | 52,04 |
| DeepSeek-R1-Distill-7B | Rumination Gate | 79,2% (+16,7) | 87,5% (+4,2) | 911 (-55%) | 1,46x | 53,45 |

Notas del autor: las ganancias de precisión se midieron con presupuesto de 4.096 tokens; con tokens ilimitados los modelos base igualan la precisión pero siguen siendo entre 1,5x y 3,0x más lentos. La perplejidad general en WikiText-2 aumenta ligeramente (entre +2,7% y +6,5%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es de 15,4 GB para las tres variantes Q4_K_M, lo que sugiere aproximadamente 4-5 GB por modelo de 7-9B en Q4_K_M.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: los modelos de 7-9B en Q4_K_M son compatibles con GPU de consumo de 8 GB o más (estimación basada en el tamaño de las cuantizaciones; no confirmada en la model card).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (mencionados explícitamente); vLLM y TGI no se mencionan.
- Latencia y throughput: no se publican valores absolutos; se reportan aceleraciones relativas de 1,46x a 3,03x frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (4K) | HumanEval (4K) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Rumination Gate Qwen3-8B | ~8B | no disponible | 83,3% | 93,8% | Apache 2.0 | GGUF Q4_K_M |
| Rumination Gate Qwen3.5-9B | ~9B | no disponible | 75,0% | 100,0% | Apache 2.0 | GGUF Q4_K_M |
| Rumination Gate DeepSeek-R1-Distill-7B | ~7B | no disponible | 79,2% | 87,5% | Apache 2.0 | GGUF Q4_K_M |
| Qwen3-8B base | ~8B | no disponible | 52,1% | 79,2% | Apache 2.0 | safetensors/GGUF |
| Qwen3.5-9B base | ~9B | no disponible | 27,1% | 93,8% | Apache 2.0 | safetensors/GGUF |
| DeepSeek-R1-Distill-Qwen-7B base | ~7B | no disponible | 62,5% | 83,3% | Apache 2.0 | safetensors/GGUF |

## Limitaciones y advertencias

- Las mejoras de precisión están medidas con un presupuesto de 4.096 tokens; con tokens ilimitados los modelos base recuperan la precisión, aunque siguen siendo más lentos.
- La perplejidad general en WikiText-2 empeora ligeramente (entre +2,7% y +6,5%), lo que puede afectar a tareas de generación general no relacionadas con razonamiento.
- El número de descargas y likes es 0, y el repositorio se creó en diciembre de 2026; no hay evidencia de validación independiente por parte de la comunidad.
- La model card no detalla sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos.
- La edición de pesos es una técnica experimental (weight editing) sin paper asociado en la información disponible; su robustez en dominios distintos de matemáticas y código no está verificada.
- Aunque la licencia es Apache 2.0, los modelos base subyacentes (Qwen3, Qwen3.5, DeepSeek-R1-Distill) tienen sus propias licencias que deben respetarse al redistribuir.
- El tamaño del repo (15,4 GB) incluye las tres variantes; el usuario debe descargar solo la que necesite.

## Enlaces

- Hugging Face: https://huggingface.co/SoloGIK/Rumination-Gate-GGUF
- GitHub del proyecto: https://github.com/alexxcastle/rumination-gate
