# WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090

## Resumen

Muse-Glimmer-1.5-30B-NInfer-3090 es una conversión del checkpoint INT4 de Meta del modelo denso Muse Glimmer 1.5 de 30.000 millones de parámetros (publicado el 18 de diciembre de 2026), empaquetada en el formato propietario `.ninfer` del fork de NInfer para RTX 3090 mantenido por ashalliants. No es un checkpoint de Transformers, ni una distribución de safetensors, ni un GGUF: es un artefacto de 18,25 GiB pensado para ejecutarse con los binarios de ese fork, que incluye soporte para Muse Glimmer y para las proyecciones Q4_K del drafter DFlash2.

El interés de esta ficha radica en que muestra una ruta de despliegue de un modelo de 30B en una única GPU de consumo (RTX 3090 de 24 GB) mediante cuantización INT4 con entrenamiento consciente de cuantización (QAT) y decodificación especulativa con un drafter de 5 capas. El artefacto conserva los códigos uint4 originales de Meta sin re-redondearlos y añade el drafter cuantizado, con lo que se obtienen velocidades de 125,5 tok/s en chat y 203,8 tok/s en código, frente a 48,2 tok/s sin especulación.

Es relevante ahora porque demuestra que la combinación QAT INT4 + drafter cuantizado + motor especializado permite servir modelos de 30B con contexto de hasta 154.624 tokens en hardware consumer, algo que hace un año requería GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`MuseGlimmerForConditionalGeneration`, rama de texto) con drafter DFlash2 de 5 capas para decodificación especulativa |
| Parametros totales | 30B (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 154.624 tokens en modo plano (con 1 GiB de VRAM libre); 65.536 tokens con DFlash2 activado |
| Tipos de cuantizacion | INT4 QAT para el modelo de texto (uint4 con escala y offset FP16 por cada 256 valores, reencodificado como GGML Q4_K); drafter: Q4_K en proyecciones de atención y MLP, Q4 en feature projection, Q8 en query/key/value; embedding en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor versión 3, 18,25 GiB, 485 tensores y 4 recursos); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B de Meta, publicado con un checkpoint INT4 entrenado con QAT. La conversión de WarlaxZ reencodifica cada matriz de texto (uint4 con una escala FP16 y un offset FP16 por cada 256 valores) como un superbloque GGML Q4_K sin modificar los códigos: cada subbloque usa escala y mínimo igual a 1, y `dmin` es el producto FP16 de offset y escala. Según la model card, la divergencia KL del camino de decodificación frente a un forward en FP32 de los pesos INT4 de Meta es de 0,0008, con un 97,85% de coincidencia en el token de mayor probabilidad sobre 1.024 tokens de prosa en inglés.

El drafter DFlash2 de Meta (5 capas) se cuantiza desde su fuente BF16. Sus proyecciones de salida de atención y MLP son Q4_K, codificadas con un port de `quantize_row_q4_K_ref` de ggml que coincide byte a byte, de modo que se ejecutan en el mismo kernel int8 de tensor cores que las lineales de verificación del modelo objetivo. El drafter solo propone tokens y el modelo objetivo los verifica todos, por lo que afecta a la velocidad y no al contenido generado. El artefacto es solo de texto: el checkpoint original de Meta incluye un codificador de visión que esta conversión omite.

## Capacidades

- Generación de texto conversacional con plantilla de chat completa de Meta.
- Razonamiento con niveles de esfuerzo configurables (`low` hasta `xhigh`).
- Soporte de tool calling / function calling, según la model card, con el mismo comportamiento que la referencia de Meta.
- Decodificación especulativa con DFlash2: 15 borradores, modo adaptativo de 7 y copias n-gram.
- Contexto largo: hasta 154.624 tokens en modo plano y 65.536 con especulación activa.
- Generación de código y texto estructurado (el drafter acelera especialmente código y respuestas estructuradas).
- Capacidades de visión: no disponibles en este artefacto (el codificador de visión de Meta queda fuera).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en una RTX 3090: el artefacto está optimizado para servir una API compatible con OpenAI en `http://127.0.0.1:8080/v1` con DFlash2 activado, alcanzando 125,5 tok/s en chat con 1.024 tokens por respuesta, lo que permite uso interactivo fluido en hardware de consumo.
- Generación de código en estación de trabajo: con 203,8 tok/s en la tarea de referencia (un parser ISO 8601 con tests, 1.536 tokens), es adecuado para autocompletado y generación de funciones en editores y pipelines locales.
- Procesamiento de documentos largos: el modo sin especulación admite 154.624 tokens de contexto, útil para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Agentes con tool calling: el soporte de function calling y los niveles de esfuerzo de razonamiento permiten construir agentes multi-paso que invocan herramientas locales o remotas, con la API compatible con OpenAI como capa de integración.
- Prototipado de investigación en cuantización: el repositorio incluye `glimmer15.ninfer.conversion.json` con el informe del conversor (cada objeto, su fuente, formato y método), lo que lo convierte en una referencia reproducible para estudiar QAT INT4 y decodificación especulativa.
- Servicio de chat en intranet con requisitos de privacidad: al ejecutarse íntegramente en una GPU local con licencia Apache 2.0, permite desplegar un asistente sin enviar datos a terceros.
- Evaluación comparativa de motores de inferencia: las mediciones publicadas (prefill de 1,16k tok/s a 4,5K tokens, 1,10k a 17K) sirven como línea base para comparar NInfer frente a vLLM, llama.cpp u otros motores con modelos equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas publicadas son de rendimiento de inferencia en una RTX 3090 (24 GB) a 315 W, Linux bajo WSL, una petición, KV en BF16 y decodificación greedy:

| Metrica | Modo plano | DFlash2 (15 borradores, adaptativo 7, copias n-gram) |
|---|---|---|
| Chat: 8 prompts sin thinking, 1.024 tokens cada uno | 48,2 tok/s | 125,5 tok/s (29% de borradores aceptados, 3,57 tokens por ronda) |
| Codigo: parser ISO 8601 con tests, 1.536 tokens | No disponible | 203,8 tok/s (203,4 en una segunda pasada) |
| Prosa: explicacion de 300 palabras | No disponible | 107,1 tok/s (106,9) |
| Prefill servido | 1,16k tok/s a 4,5K tokens | 1,13k a 4,5K, 1,10k a 17K |
| Contexto maximo | 154.624 tokens (con 1 GiB libre en la tarjeta) | 65.536 tokens |

La ganancia de DFlash2 depende de la previsibilidad del texto: el código y las respuestas estructuradas se benefician más y la prosa abierta menos. Las proyecciones anchas del drafter en Q4_K decodifican un 3,6% más rápido en código y un 4,1% más rápido en prosa que en Q8, con los mismos tokens aceptados.

## Requisitos de hardware

- VRAM: el artefacto ocupa 18,25 GiB en disco; en una RTX 3090 de 24 GB cabe con margen para KV en BF16 y 1 GiB reservado, lo que permite el contexto máximo de 154.624 tokens en modo plano.
- GPU recomendadas: RTX 3090 (objetivo declarado del fork). No se han publicado mediciones en A100, H100 u otras GPUs.
- GPU de consumo: sí, en RTX 3090 de 24 GB; no se indica compatibilidad con tarjetas de menos VRAM.
- Despliegue: exclusivamente con el fork `ashalliants/ninfer-3090` de NInfer, mediante `scripts/download-model.bat`/`run.bat` en Windows o `download-model.sh`/`run.sh` en Linux, o directamente con `ninfer-serve models/glimmer15.ninfer --kv-dtype bf16 --max-context 65536 --kv-capacity 65536 --spec dflash2 --draft-tokens 15 --adaptive-draft-tokens 7 --ngram-draft-tokens 15`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con builds de NInfer sin soporte de Muse Glimmer y de las proyecciones Q4_K del drafter.
- Latencia y throughput: los valores de la tabla de benchmarks (48,2 a 203,8 tok/s según tarea y modo; prefill de 1,10k a 1,16k tok/s) son las únicas cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, este artefacto se diferencia de una distribución GGUF o de safetensors del mismo modelo base en que solo funciona con el fork de NInfer para RTX 3090, pero a cambio integra el drafter DFlash2 cuantizado y conserva los códigos INT4 originales de Meta sin re-redondeo.

| Aspecto | Muse-Glimmer-1.5-30B-NInfer-3090 | Checkpoint INT4 de Meta (base) | Distribución GGUF hipotética |
|---|---|---|---|
| Parametros | 30B densos | 30B densos | 30B densos |
| Contexto | 65.536 con DFlash2; 154.624 plano | No disponible | No disponible |
| Formato | `.ninfer` (18,25 GiB) | Safetensors/Transformers | GGUF |
| Motor | NInfer fork RTX 3090 | Transformers y compatibles | llama.cpp y derivados |
| Decodificacion especulativa | DFlash2 integrado | No incluida | No incluida |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- Solo texto: el codificador de visión del checkpoint original de Meta no está incluido en este artefacto.
- Formato y motor propietarios: requiere los ejecutables del fork `ashalliants/ninfer-3090`; las builds sin soporte de Muse Glimmer y de las proyecciones Q4_K del drafter rechazan el artefacto al arrancar.
- Contexto reducido con especulación: activar DFlash2 limita la ventana a 65.536 tokens frente a 154.624 en modo plano (`NINFER_SPEC=none`).
- Pesos modificados: los códigos INT4 de Meta se reencapsulan en Q4_K y el drafter BF16 se cuantiza; aunque la model card reporta una divergencia KL de 0,0008 frente al forward FP32, no es una copia bit a bit del checkpoint original.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni tasas de alucinación; el drafter no altera el contenido (el objetivo verifica cada token), pero tampoco lo mejora.
- Idiomas soportados: no disponibles; las mediciones publicadas son sobre inglés y código.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero la licencia del artefacto no cubre posibles restricciones adicionales de los componentes de Meta ni de las dependencias del fork de NInfer, que no se detallan.
- Rendimiento dependiente de la carga: la ganancia de DFlash2 varía entre tareas (mayor en código, menor en prosa) y las cifras se midieron en una sola RTX 3090 bajo WSL con límite de 315 W y sin throttling térmico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090
- Repositorio del motor (fork de NInfer para RTX 3090): https://github.com/ashalliants/ninfer-3090
- Modelo base de Meta (Muse Glimmer 1.5 30B): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Informe de conversión: https://huggingface.co/WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090/blob/36da0f3a4783bcb8d763a2c7ba25631b739fd22f/glimmer15.ninfer.conversion.json
