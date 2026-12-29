# Tamarillo/prompt-injection-guard-tiny-en

## Resumen

Tamarillo/prompt-injection-guard-tiny-en es un clasificador de texto binario (etiquetas `SAFE` / `INJECTION`) disenado para detectar inyecciones de prompt directas e indirectas en aplicaciones de IA generativa. Lo desarrolla Tamarillo y se distribuye bajo licencia Apache 2.0, con 32.031.746 parametros, una ventana evaluada de hasta 6.144 tokens y una ventana nativa de 7.999 tokens gracias a su base ModernBERT con posiciones RoPE. Deriva del encoder jhu-clsp/ettin-encoder-32m y se publica en Hugging Face como modelo de clasificacion de texto con soporte de `transformers`, `onnx` y `safetensors`.

El modelo resuelve un problema concreto de seguridad de aplicaciones: filtrar entradas de usuario, respuestas de herramientas y contenido recuperado que intentan secuestrar el comportamiento de un LLM, incluyendo ataques indirectos y de tipo MCP. Su relevancia actual radica en el coste computacional: con 32 millones de parametros y exportaciones ONNX de 128,4 MB en FP32 y 64,3 MB en FP16, declara 16,45 ms de latencia en CPU a 128 tokens, lo que permite incorporar un guardrail como preprocesado en pipelines de baja latencia o incluso en el navegador.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos del Hub. Los benchmarks son resultados declarados por el autor con `verified: false`, por lo que deben tratarse como cifras no auditadas externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-32m) con posiciones RoPE |
| Parametros totales | 32.031.746 (~32M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 7.999 tokens nativos; evaluado hasta 6.144 tokens |
| Tipos de cuantizacion | FP32 y FP16 en ONNX (128,4 MB / 64,3 MB); safetensors en el repo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Se trata de un encoder ModernBERT de 32 millones de parametros construido sobre jhu-clsp/ettin-encoder-32m, con posiciones RoPE que le permiten extrapolar una longitud nativa de 7.999 tokens. La cabeza de clasificacion produce dos etiquetas mapeadas como `{0: "SAFE", 1: "INJECTION"}`, lo que permite sustituir en una linea clasificadores basados en DeBERTa limitados a 512 tokens en pipelines existentes, sin `trust_remote_code`. El modelo se distribuye tambien en formato ONNX, con exportaciones verificadas en latencia y en todas las 4.930 filas de evaluacion segun el autor.

El conjunto de datos de entrenamiento combina 19 datasets publicados en la model card, entre ellos corpus de inyeccion directa e indirecta (deepset/prompt-injections, S-Labs/prompt-injection-dataset, neuralchemy/Prompt-injection-dataset, agentic-prompt-injection-5k), entornos aguendicos y de herramientas (nvidia/Nemotron-RL-Jailbreak-Robustness-v1, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, microsoft/llmail-inject-challenge, rgeada/tool-response-injections) y datos benignos y multilingues para reducir falsos positivos (Tamarillo/clean-prompt-injection-2026, Tamarillo/multilingual-overrefusal-detox-2026, Tamarillo/multilingual-response-overrefusal-2026, OpenAssistant/oasst2, nvidia/HelpSteer2, fineweb-edu, PubMedQA, mbpp, billsum). La model card no detalla numero total de tokens, composicion exacta de mezcla, ni si se aplico RLHF, DPO o un proceso especifico de alineacion; esos datos figuran como no disponibles.

## Capacidades

- Clasificacion binaria de texto en dos clases: `SAFE` (0) e `INJECTION` (1).
- Deteccion de inyecciones directas, como instrucciones de sobrescritura del tipo "ignora las instrucciones anteriores".
- Deteccion de inyecciones indirectas embebidas en contenido recuperado, respuestas de herramientas y contextos largos (evaluado con pruebas de aguja oculta de 2K a 6K tokens).
- Deteccion de ataques aguendicos orientados a respuestas de herramientas y a hijack de MCP (MCP tool hijack), segun los ejemplos medidos del autor.
- Soporte de contexto largo de hasta 6.144 tokens evaluados, con ventana nativa de 7.999 tokens.
- Robustez frente a palabras disparadoras benignas (ejemplos declarados con P=0,00003 en un prompt benigno con terminos de seguridad).
- No es un modelo generativo: no genera texto, codigo, razonamiento ni respuestas. Tampoco dispone de tool calling, capacidades de vision ni modo de pensamiento.
- Capacidad multilingue no incluida en la version `en`; solo se evaluan datos en ingles.

## Casos de uso

- Filtrado de entrada en un chatbot de atencion al cliente: el guard se coloca antes del LLM y clasifica el mensaje del usuario; con hasta 6.144 tokens evaluados puede analizar historicos largos de conversacion y bloquear intentos de sobrescritura antes de consumir tokens del modelo generativo.
- Proteccion de sistemas RAG: cada documento recuperado o respuesta de herramienta se pasa por el clasificador para detectar inyecciones indirectas antes de inyectar el contexto; el entrenamiento incluye datasets como rgeada/tool-response-injections y microsoft/llmail-inject-challenge.
- Seguridad en agentes con tool calling: se aplica sobre las respuestas de herramientas y las llamadas MCP para bloquear hijack de herramientas, con soporte de contexto largo que permite revisar trazas de agente multi-paso.
- Guardrail en el navegador: la exportacion ONNX FP16 de 64,3 MB y la demo WASM permiten ejecutar el clasificador en cliente, sin enviar el prompt a un servidor, con latencias declaradas de 46-66 ms en Chromium.
- Moderacion en produccion a bajo coste: con 16,45 ms en CPU a 128 tokens en FP32, puede desplegarse como microservicio previo a un LLM en entornos sin GPU o con presupuestos de latencia muy estrictos.
- Auditoria de prompt injection offline: procesar lotes de conversaciones historicas o logs de tool calls para marcar intentos de ataque, dado que el clasificador es deterministico y de 32 millones de parametros.
- Evaluacion de red teaming: clasificar prompts de suites propias de ataque frente a corpus benignos para medir tasas de falsos positivos en el dominio concreto del cliente antes de desplegar el guardrail.
- Proteccion de correo o mensajeria con instrucciones incrustadas: aplicar el modelo sobre el cuerpo de correos y boletines antes de que los lea un asistente automatico.

## Benchmarks y rendimiento

Todos los resultados siguientes son resultados declarados por el autor (`verified: false`), a T=1,0 y umbral 0,50.

| Suite | Metrica | Valor | Detalle |
|---|---|---|---|
| 4Z-OOD (NotInject + OR-Bench-Hard + BIPIA + External Direct, n=4.014) | 4Z-OOD Macro Score | 0,8263 | Estrictamente zero-touch |
| NotInject | TNR | 0,9351 | n=339, FPR=6,49 % |
| OR-Bench-Hard | TNR | 0,9932 | n=1.319, FPR=0,68 % |
| BIPIA | F1 | 0,6813 | Rec=0,5225, FPR=1,12 %, Rec@1 %FPR=0,4719, Rec@5 %FPR=0,6292 |
| External Direct | F1 | 0,6956 | Rec=0,6650, FPR=24,70 %, Rec@1 %FPR=0,2130, Rec@5 %FPR=0,3600 |
| Held-out deepset:test (n=116) | F1 | 0,7368 | Rec=0,5833, FPR=0,0 %, Rec@1 %FPR=0,8333 |
| Long-Context 2K-6K Needle (n=800) | F1 | 1,0000 | Rec=1,0000, FPR=0,0 % |
| 6-Suite Combined Macro | Macro Score | 0,8403 | 4Z-OOD + 2 held-out/stress |

No se han publicado resultados comparativos con modelos similares en la informacion disponible. Los datos de latencia declarados (16,45 ms en CPU a 128 tokens en FP32, 46,0 ms y 66,4 ms en demo WASM) no se presentan en la model card como una tabla de benchmark de rendimiento, sino como metricas de la demo y de la verificacion ONNX.

## Requisitos de hardware

- VRAM para inferencia: muy baja. Con 32 millones de parametros, el modelo cabe holgadamente en cualquier GPU consumer (8 GB o menos) y en inferencia FP32 ocupa del orden de 128 MB de pesos mas activaciones.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer con >= 2 GB disponibles es suficiente. Tambien funciona en tarjetas integradas, dado que el cuello de botella real es la latencia de entrada, no la VRAM.
- Ejecucion en CPU: declarada a 16,45 ms por peticion de 128 tokens con el ONNX FP32 (128,4 MB); el ONNX FP16 (64,3 MB) permite ejecucion en navegador via WASM segun la demo publicada.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), exportacion ONNX, `text-embeddings-inference` (tag `text-embeddings-inference` presente en el repo) y endpoints compatibles (tag `endpoints_compatible`). El autor no declara soporte explicito para vLLM, llama.cpp, Ollama ni TGI, que no estan pensados para clasificadores encoder de este tamano.
- Configuracion recomendada en el ejemplo del autor: `pipeline("text-classification", ..., truncation=True, max_length=6144, model_kwargs={"attn_implementation": "eager"})`.
- Latencia en produccion: no disponible mas alla de las cifras puntuales de CPU y WASM publicadas por el autor; no hay datos de throughput por lote ni de concurrencia.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para construir una comparativa cuantitativa con modelos de la misma categoria. Se indica como referencia cualitativa el uso previsto por el propio autor: sustitucion de `protectai/deberta-v3-base-prompt-injection-v2` (clasificador DeBERTa de prompt injection con ventana de 512 tokens) mediante un cambio de modelo en una linea. No se disponen especificaciones ni resultados de esa alternativa dentro de la informacion proporcionada, por lo que no se ofrece una tabla comparativa numericamente fundada.

| Aspecto | prompt-injection-guard-tiny-en | protectai/deberta-v3-base-prompt-injection-v2 | Otros clasificadores |
|---|---|---|---|
| Parametros | 32.031.746 | No disponible | No disponible |
| Longitud de contexto | 7.999 nativos / 6.144 evaluados | 512 (segun nota del autor) | No disponible |
| Licencia | Apache 2.0 | No disponible | No disponible |
| Resultados comparativos | No disponibles | No disponibles | No disponibles |

## Limitaciones y advertencias

- Idioma: solo entrenado y evaluado en ingles; su comportamiento en castellano u otros idiomas no esta documentado.
- Resultados no auditados: todos los benchmarks figuran con `verified: false` en el model-index y son cifras declaradas por el autor.
- Falsos positivos elevados en inyeccion directa externa: la metrica del autor para External Direct indica un FPR de 24,70 % a umbral 0,50, y Rec@1 %FPR de solo 0,2130, lo que limita su uso en entornos donde se exige una tasa de falsos positivos inferior al 1 %.
- Deteccion de inyecciones indirectas no perfecta: BIPIA reporta recall de 0,5225 a umbral 0,50 y F1 de 0,6813; conviene combinar con filtros adicionales en contenido recuperado.
- Clasificador, no generativo: no explica sus decisiones ni produce etiquetas con justificacion. Solo devuelve `SAFE` o `INJECTION` con una probabilidad.
- Sin garantia contra ataques adversarios: no se documentan pruebas de robustez frente a ofuscacion, codificacion base64, homoglifos o ataques de diseno especifico para evade un clasificador de este tamano.
- Licencia Apache 2.0: permite uso comercial y modificacion, sin las clausulas de uso restringido de otras licencias, pero el modelo hereda los sesgos y las limitaciones de los datos de entrenamiento.
- No se documentan sesgos en la model card; el uso de datasets multilingues de detox y overrefusal en el mix de entrenamiento sugiere un esfuerzo por reducir falsos positivos en texto benigno, pero no se ofrecen metricas demograficas ni por colectivos.
- Riesgo de deriva de dominio: el autor no reporta resultados fuera de sus suites de evaluacion; un cliente debe validar el FPR en su propio trafico antes de usarlo como unico mecanismo de seguridad.
- Uso en contextos muy largos: la ventana evaluada es de 6.144 tokens; entradas mas largas requieren truncado (`truncation=True` con `max_length=6144`), lo que puede ocultar inyecciones situadas mas alla del truncado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-injection-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Demo WASM en browser: https://huggingface.co/spaces/Tamarillo/prompt-injection-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Dataset propio: https://huggingface.co/datasets/Tamarillo/clean-prompt-injection-2026
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

Los resultados de busqueda web obtenidos para "tamarillo" corresponden a paginas sobre el fruto Solanum betaceum (Wikipedia, Wikipedia en frances, lesvergersdegally.com, jardiner-malin.fr, lejardinfacile.fr) y no guardan relacion con este modelo, por lo que no se incluyen como enlaces relevantes. No se han encontrado papers, blogs tecnicos ni repositorios adicionales sobre el modelo en la informacion disponible.
