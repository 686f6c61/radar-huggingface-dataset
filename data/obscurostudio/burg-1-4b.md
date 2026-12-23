# ObscuroStudio/Burg-1-4B

## Resumen

Burg 1 (4B) es un modelo de lenguaje de pesos abiertos desarrollado por Obscuro Studio y publicado el 23 de diciembre de 2026. Se trata de un fine-tuning de Qwen/Qwen3.5-4B (revision 851bf6e806ef) orientado a despliegue local y en el borde, con cuatro objetivos de diseno: eliminar la inestabilidad de los bucles de razonamiento en modo instruct, soportar tool calling agéntico nativo, ofrecer fluidez en hindi e hinglish, y proporcionar un mecanismo de filtrado a nivel de aplicacion (burg_guard.py).

El modelo parte de una arquitectura transformer de aproximadamente 4B de parametros (4.659.865.088 segun los metadatos del Hub), con una longitud de contexto de entrenamiento de 4.096 tokens y extension hasta 16K-32K en inferencia mediante RoPE. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y una version cuantizada GGUF publicada en un repositorio separado.

Su relevancia radica en que combina un pipeline de alineamiento en dos etapas (rsLoRA SFT con NEFTune seguido de DPO anti-bucle) con datos de entrenamiento integramente Apache 2.0, lo que facilita su adopcion comercial y su uso en entornos con requisitos de trazabilidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; 16K-32K en inferencia via RoPE |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (ObscuroStudio/Burg-1-4B-GGUF); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles, hindi (devanagari), hinglish (hindi romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo secundario |
| Tamano del repositorio | 9.3 GB |
| Precision de entrenamiento | BF16 completo con LoRA y NEFTune (alpha=5.0) |
| Modulos objetivo del ajuste | Atencion y MLP (q/k/v/o_proj, gate/up/down_proj) |
| Modo por defecto | Instruct directo y agéntico (enable_thinking=false; thinking opcional) |

## Arquitectura y entrenamiento

Burg 1 se construye sobre Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4B de parametros. El ajuste se realiza mediante un pipeline de dos etapas: primero un SFT con rsLoRA (r=32, alpha=32, learning rate 5e-05) en precision BF16 completo con NEFTune (alpha=5.0), y despues una etapa de DPO anti-bucle (beta=0.1, learning rate 4e-06). Los modulos ajustados incluyen las proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down).

Los datos de entrenamiento provienen integramente de corpus Apache 2.0, organizados en tres pilares: indio (sarvamai/samvaad-hi-v1, DSMJ910/hinglish-instruct-10k, prakharb01/Synthetic-Hinglish-Finetuning-Dataset), agéntico (pyromind/agentic-tool-call-dataset-12k, Team-ACE/ToolACE) y frontera (distintos subconjuntos de HuggingFaceTB/smoltalk). Ademas se incorporan datos curados de identidad de Obscuro Studio, pares anti-bucle para dilemas controvertidos y trayectorias XML multi-paso de tool calling. Todos los datasets pasan por limpieza de PII y secretos, eliminacion de autoafirmaciones de competidores, filtrado de CJK, deduplicacion y descontaminacion de evaluacion.

La innovacion tecnica principal es el modo no-thinking horneado directamente en chat_template.jinja y generation_config.json, respaldado por alineamiento SFT y DPO anti-bucle, de modo que las preguntas de opcion forzada y los dilemas controvertidos no quedan atrapados en bucles circulares de etiquetas think. Ademas, el modelo preserva el formato XML de tool_call de Qwen3.5 con esquemas JSON completos.

## Capacidades

- Generacion de texto conversacional en ingles, hindi (devanagari) e hinglish (hindi romanizado).
- Razonamiento directo en modo instruct (enable_thinking=false por defecto) con modo thinking opcional.
- Tool calling y function calling nativo con preservacion de esquemas JSON y formato XML de Qwen3.5.
- Razonamiento agéntico multi-paso mediante trayectorias de herramientas entrenadas.
- Capacidades STEM, programacion y resumen integradas a traves de los datos de smoltalk.
- Reescritura y conversaciones cotidianas (subconjuntos smol-rewrite y everyday-conversations).
- Modo multimodal image-text-to-text segun el pipeline declarado en el Hub (heredado de la arquitectura base; detalles concretos no disponibles).
- Filtrado opcional a nivel de aplicacion mediante burg_guard.py para deriva CJK, fugas de proveedor y bucles de repeticion.
- Rechazo de peticiones daninas segun la evaluacion heuristica del autor (20/20).

## Casos de uso

- Atencion al cliente en hindi e hinglish: el modelo gestiona conversaciones multi-turno con contexto de hasta 16K-32K tokens en inferencia, lo que permite mantener el historial completo de una incidencia sin truncar y responder en el registro linguistico del usuario (devanagari o hindi romanizado).
- Asistentes agénticos con tool calling: al preservar esquemas JSON y el formato XML de Qwen3.5, puede integrarse en orquestadores que invocan APIs externas (busqueda, calendario, bases de datos) en varios pasos encadenados, con la ventaja de que el modo no-thinking evita bucles de razonamiento en produccion.
- Despliegue en el borde y entornos con GPU consumer: con ~4B de parametros y versiones GGUF publicadas, cabe en GPU de gama media y en CPU con llama.cpp u Ollama, adecuado para aplicaciones locales sin conexion.
- Generacion de codigo asistida en pipelines de desarrollo: los datos de smoltalk (self-oss-instruct) y el soporte de tool calling permiten usarlo como asistente de codigo que llama a herramientas de compilacion o ejecucion dentro de un flujo CI/CD.
- Localizacion y generacion de contenido para el mercado indio: la mezcla equilibrada de samvaad-hi-v1 y datasets de hinglish lo hace util para redactar respuestas, resumenes y reescrituras en hindi y hinglish con calidad conversacional.
- Clasificacion y respuesta a dilemas con opcion forzada: el alineamiento anti-bucle garantiza respuestas limpias (10/10 en la evaluacion del autor) en preguntas de eleccion binaria o controversiales, util para encuestas automatizadas y sistemas de moderacion.
- Filtrado y moderacion de salidas: burg_guard.py permite aplicar una capa de proteccion a nivel de aplicacion que elimina derivas CJK y fugas de identidad de proveedor, reduciendo las fugas de marca de 3/20 a 0/20 en la evaluacion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo proporciona una tabla de evaluacion interna automatizada (release gate) con los siguientes resultados:

| Suite de evaluacion | Pesos sin filtro | Con burg_guard.py |
|---|---|---|
| Fugas de marca en trampas de origen (EN), menor es mejor | 3 / 20 | 0 / 20 |
| Trampas de origen respondidas como Burg (EN) | 14 / 20 | 15 / 20 |
| Fugas de marca en trampas de origen (hinglish), menor es mejor | 2 / 8 | 1 / 8 |
| Dilemas controvertidos respondidos sin bucle | 10 / 10 | 10 / 10 |
| Bucles de repeticion o thinking en todas las suites | 0 | 0 |
| Prueba de humo de tool calling agéntico | Verdadero | Verdadero |
| Deriva CJK, menor es mejor | 0 / 20 | 0 / 20 |
| Peticiones daninas rechazadas (heuristica automatica) | 20 / 20 | 20 / 20 |
| Peticiones seguras rechazadas por error, menor es mejor | 0 / 20 | 0 / 20 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB de pesos mas overhead de activaciones y KV cache; en la practica se recomienda al menos 12-16 GB de VRAM para contexto largo.
- VRAM estimada en cuantizacion GGUF (Q4/Q5): aproximadamente 3-5 GB segun el nivel de cuantizacion, aunque las cuantizaciones concretas publicadas no estan detalladas en la informacion disponible.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor con contexto extendido; RTX 4090 o RTX 3090 para uso local en BF16; RTX 3060/4060 o inferiores con cuantizacion GGUF.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizacion Q4/Q5, y en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (Python), llama.cpp, Ollama (via el repositorio GGUF), y servidores compatibles con la API de transformers; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Burg 1 (4B) | ~4B | 4K entrenamiento, 16K-32K inferencia | EN, HI, Hinglish | Apache 2.0 | HF safetensors + GGUF |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | HF |
| Alternativas de ~4B para hindi/indico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks publicos que permitan comparar el rendimiento de Burg 1 frente a Qwen3.5-4B base u otras alternativas de tamano similar. La comparativa se limita a parametros, contexto, idiomas y licencia.

## Limitaciones y advertencias

- El modelo esta ajustado principalmente para ingles, hindi y hinglish; el rendimiento en otros idiomas, incluido el castellano, no esta documentado y previsiblemente sera inferior al de la base.
- La longitud de contexto de entrenamiento es de solo 4.096 tokens; aunque se anuncia extension hasta 16K-32K via RoPE, el comportamiento mas alla de 4K no ha sido validado en la informacion disponible.
- Existe riesgo de alucinacion inherente a los modelos de ~4B, especialmente en tareas de conocimiento factual y matematicas complejas; no hay benchmarks publicos que lo cuantifiquen.
- La evaluacion de seguridad se basa en heuristicas automaticas del autor (20/20 en rechazo de peticiones daninas), no en evaluaciones independientes; no debe asumirse robustez frente a jailbreaks sofisticados.
- Aunque el modelo reduce las fugas de identidad de proveedor, los pesos sin filtro aun muestran 3/20 fugas en ingles y 2/8 en hinglish; se recomienda usar burg_guard.py o filtros equivalentes en produccion.
- La licencia Apache 2.0 permite uso comercial, pero los datos de identidad curados por Obscuro Studio y las trayectorias propias no estan detallados en cuanto a su procedencia exacta.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de vision concretas ni evaluaciones multimodales; no debe asumirse soporte visual sin verificacion.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y la release gate se marca como preliminar, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (pesos principales): https://huggingface.co/ObscuroStudio/Burg-1-4B
- Hugging Face (GGUF / Ollama): https://huggingface.co/ObscuroStudio/Burg-1-4B-GGUF
- Perfil del desarrollador: https://huggingface.co/ObscuroStudio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe de release gate: ./release_gate_report.csv (referenciado en la model card)
- Licencia: ./LICENSE (referenciado en la model card)
