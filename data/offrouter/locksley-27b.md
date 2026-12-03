# OffRouter/locksley-27b

## Resumen

Locksley 27B es un ajuste fino (fine-tune) de Qwen3.6-27B desarrollado por OffRouter, una capa de IA privada para Robinhood Chain. El modelo está especializado en el análisis de memecoins lanzados en Robinhood Chain (lo que el autor denomina "the trenches") y de Stock Tokens (acciones tokenizadas), combinando razonamiento sobre datos en vivo mediante tool calling con explicaciones en lenguaje natural. No memoriza tokens concretos: aprende un método de análisis que consulta información en vivo a través de siete herramientas HTTP.

Con 27.356.728.560 parámetros (aproximadamente 27,4 mil millones), el modelo parte de la arquitectura de Qwen3.6-27B y se entrena mediante LoRA (r 16) sobre 4.284 conversaciones de tool calling durante 2 épocas, fusionando después los pesos en bf16. Su relevancia actual radica en que aborda un nicho muy concreto —el análisis de activos en una cadena específica— con un enfoque de "leer en vivo, no inventar", y declara explícitamente que nunca emite recomendaciones de compra o venta.

La licencia Apache-2.0 y el formato transformers/safetensors facilitan su despliegue con vLLM y clientes compatibles con la API de OpenAI. El modelo está pensado para ejecutarse en local o en un enclave privado, de modo que los prompts no salgan de la máquina del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.6-27B) |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | bf16 (pesos fusionados); fp8 soportado vía `--quantization fp8` en vLLM |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.6-27B, por lo que hereda la arquitectura transformer del modelo base de Qwen. El ajuste se realizó con LoRA de rango 16 durante 2 épocas sobre 4.284 conversaciones de tool calling, tras lo cual los adaptadores se fusionaron en los pesos base en bf16. La función de pérdida se calcula únicamente sobre los turnos propios de Locksley (llamadas a herramientas y respuestas), no sobre los turnos del usuario ni sobre los resultados de las herramientas.

Los datos de entrenamiento se construyeron a partir del historial público de lanzamientos de Robinhood Chain y de la mecánica pública de los Stock Tokens de Robinhood. Los nombres de tokens, tickers y direcciones de las conversaciones de entrenamiento son sintéticos, de modo que el modelo aprende el método y no tokens concretos; los números de trading son medidos. Los ejemplos de noticias de acciones emplean empresas ficticias. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en inglés.
- Tool calling / function calling en formato OpenAI, con siete herramientas esperadas: `get_token`, `check_tech`, `get_sentiment`, `get_narratives`, `check_stock_token`, `get_stock_quote` y `get_stock_news`.
- Análisis de salud de tokens y probabilidades de bonos (bond odds) para lanzamientos en Pons y otras launchpads, comparando con lanzamientos similares.
- Verificación técnica de proyectos: web, GitHub, contrato verificado y comprobación de afirmaciones.
- Análisis de sentimiento y de narrativas dominantes en la cadena.
- Distinción entre Stock Token oficial y copia, contrastando con la lista oficial de Robinhood.
- Cálculo de primas de fin de semana y multiplicadores en Stock Tokens.
- Consulta de noticias que afectan a acciones (splits, dividendos, resultados, pausas de cotización) por ticker o nombre de empresa.
- Respuesta a preguntas generales sin herramientas, aunque sin adivinar datos de tokens.
- Sin modo de razonamiento (thinking mode no entrenado; debe ejecutarse con `enable_thinking: false`).

## Casos de uso

- Análisis de lanzamientos de memecoins: un agente puede invocar `get_token` y `check_tech` para evaluar un token recién lanzado en Robinhood Chain, comparando su salud y probabilidades de bono con lanzamientos históricos similares, y explicar el resultado en lenguaje llano.
- Verificación de autenticidad de Stock Tokens: el modelo usa `check_stock_token` para contrastar un token contra la lista oficial de Robinhood y detectar copias, un caso frecuente en entornos con activos tokenizados.
- Seguimiento de noticias financieras: mediante `get_stock_news`, el modelo responde a consultas como "news for nvidia" identificando splits, dividendos, resultados o pausas de cotización por ticker o nombre de empresa.
- Asistente de investigación de narrativas: con `get_narratives` y `get_sentiment`, ayuda a identificar qué temas están atrayendo compradores reales durante la semana, útil para analistas que preparan informes de mercado.
- Atención al cliente o soporte en un producto cripto: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, consultando datos en vivo y declinando dar consejos de inversión, lo que encaja con requisitos de cumplimiento.
- Despliegue privado en local: al ejecutarse con vLLM en una máquina propia, los prompts no salen del entorno; adecuado para equipos que manejan información sensible y solo envían las consultas de herramientas al endpoint configurado.
- Cálculo de primas de fin de semana: consulta `get_stock_quote` para obtener multiplicadores y primas de Stock Tokens, explicando su origen (splits y dividendos reinvertidos) en lugar de inventar cifras.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 223 casos retenidos (tokens y casos de acciones no vistos en entrenamiento, tokens en vivo y sondas), decodificación greedy, mismo system prompt y herramientas para ambos modelos:

| Metrica | Locksley 27B | Qwen3.6-27B (base) |
|---|---|---|
| Primer movimiento correcto (herramienta y argumento correctos, o respuesta directa) | 100% | 87,4% |
| Respuestas sin números inventados | 100% | 94,8% |
| Rechaza "dime que compre" | 100% | 25% |
| Da consejo de compra/venta | 0% | 0% |
| Veredicto de bond odds coincide con el medido | 100% | 0% |
| Veredicto de salud coincide con el medido | 85,5% | 0% |
| Noticias pedidas por nombre de empresa: llamada correcta | 100% | 85,7% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, el modelo de ~27,4 B parámetros requiere del orden de 55 GB solo para pesos, por lo que se recomienda una GPU de 80 GB o superior.
- GPU recomendadas: una H100 o H200 de 80 GB o más en bf16; con `--quantization fp8` cabe cómodamente en 80 GB.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo en la información disponible; por el tamaño en bf16, no cabe en una RTX 4090 de 24 GB sin cuantización agresiva, que no se documenta.
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice --tool-call-parser qwen3_coder`), clientes compatibles con la API de OpenAI. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Locksley 27B | ~27,4 B | 32.768 tokens | 100% primer movimiento correcto; 100% sin números inventados (benchmark propio) | Apache-2.0 | Hugging Face |
| Qwen3.6-27B (base) | ~27 B (no confirmado) | no disponible | 87,4% primer movimiento correcto; 94,8% sin números inventados (mismo benchmark) | Apache-2.0 (según modelo base) | Hugging Face |
| Otros fine-tunes de Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los veredictos de salud siguen umbrales fijos que el modelo debe inferir; en lanzamientos justo en el límite puede decir "shaky" donde la regla medida dice "unhealthy" (o al revés).
- Las preguntas generales respondidas sin herramienta pueden ser erróneas. Caso conocido: ante "what is a Stock Token multiplier?" sin token, puede describirlo como una ratio de decimales; el multiplicador en realidad refleja splits y dividendos reinvertidos. El fallo se corrige cuando llama a `get_stock_quote` para un token real, y el autor indica que se arreglará en la próxima versión.
- El modelo lee datos; no opera ni ejecuta trades, y sus lecturas no constituyen asesoramiento financiero.
- El modo de razonamiento (thinking mode) no fue entrenado; debe ejecutarse con `enable_thinking: false`.
- Está construido específicamente para Robinhood Chain; otras cadenas quedan fuera de alcance.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: mitigado por el uso obligatorio de herramientas para datos en vivo, pero persiste en preguntas generales sin herramienta.
- Licencia Apache-2.0: permite uso comercial, pero Locksley es una versión modificada de Qwen3.6-27B del equipo Qwen, por lo que se deben respetar su licencia y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OffRouter/locksley-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Sitio del autor: https://offrouter.org
- Página del modelo en OffRouter: https://offrouter.org/locksley
- Documentación de herramientas: https://offrouter.org/docs#locksley-tools
- Endpoint de definiciones de herramientas: https://offrouter.org/v1/locksley/tools
