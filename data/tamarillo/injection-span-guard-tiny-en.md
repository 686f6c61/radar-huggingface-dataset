# Tamarillo/injection-span-guard-tiny-en

## Resumen

`Tamarillo/injection-span-guard-tiny-en` es un modelo de clasificación de tokens (token classification) basado en un encoder ModernBERT/Ettin de 32 millones de parámetros, desarrollado por Tamarillo, especializado en detectar inyecciones de prompt directas e indirectas y en redactar de forma quirúrgica únicamente los fragmentos inyectados dentro de contexto benigno de RAG o de salidas de herramientas MCP.

Su propuesta diferencial es la sanitización por tramos (span detection) en lugar de la clasificación binaria documento a documento: en lugar de descartar un chunk completo cuando contiene una inyección, el modelo localiza la subcadena maliciosa y permite sustituirla por un marcador (`[REDACTED_INJECTION]`) preservando el resto de la información útil. Está optimizado para ejecutarse en CPU (8,9 ms por 64 tokens en FP32) y en navegador vía ONNX Runtime WebAssembly, con artefactos ONNX de 122,4 MB (FP32) y 61,3 MB (FP16).

Es relevante ahora porque los pipelines agénticos con RAG y llamadas a herramientas exponen superficies de ataque indirectas (documentos recuperados, respuestas JSON de APIs) donde los guardarraíles basados en clasificadores grandes añaden latencia y coste. Un modelo de 32M con licencia Apache-2.0 y sin `trust_remote_code` ofrece una alternativa desplegable en el propio cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base: jhu-clsp/ettin-encoder-32m) para token classification |
| Parametros totales | 32.032.131 (32,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente en la informacion proporcionada |
| Tipos de cuantizacion | FP32 (ONNX 122,4 MB) y FP16 (ONNX 61,3 MB); safetensors en precision nativa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx FP32 y model_fp16.onnx), compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-32m`, un encoder compacto de la familia ModernBERT (32,0M de parámetros) ajustado para una tarea de etiquetado de secuencias en dos clases relevantes (tokens benignos y tokens correspondientes a inyección), lo que permite extraer tanto una probabilidad a nivel de documento (`doc_score`) como las subcadenas exactas positivas (`spans`) con su puntuación.

El entrenamiento combina una veintena de datasets, tal como se lista en la model card: corpora de seguridad como `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `nvidia/Nemotron-RL-Jailbreak-Robustness-v1`, `rgeada/tool-response-injections`, `3nesdeniz/agentic-prompt-injection-5k`, `3nesdeniz/agentic-prompt-injection-boundary-pairs`, `hendzh/PromptShield`, `neuralchemy/Prompt-injection-dataset`, `S-Labs/prompt-injection-dataset`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `jackhhao/jailbreak-classification`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `JailbreakV-28K/JailBreakV-28k`, `fevziegeyurtsevenler/multilingual-prompt-injection` y `darkknight25/Multilingual_Jailbreak_Dataset`; junto con datos de contexto benigno y multilingüe como `OpenAssistant/oasst2`, `HuggingFaceFW/fineweb-edu`, `CohereLabs/aya_dataset`, `FiscalNote/billsum`, `qiaojin/PubMedQA` y `mteb/amazon_massive_intent`. La model card no detalla el número total de tokens de entrenamiento ni si se aplicó RLHF/DPO; sí reseña que las comprobaciones de evaluación se han realizado sobre conjuntos fuera de distribución estrictamente zero-shot. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Detección de inyecciones directas e indirectas de prompt en texto plano.
- Detección en salidas estructuradas de herramientas agenticas (JSON de respuesta de herramientas MCP, fragmentos de RAG, correo, HTML con comentarios).
- Localización de tramos (span detection) con puntuación por token, permitiendo borrado quirúrgico en lugar de descarte total.
- Salida binaria a nivel de documento (`doc_score`) además de las subcadenas positivas.
- Resistencia a sobre-defensa medida sobre el conjunto NotInject (FPR del 9,1% a umbral 0,50 según la model card).
- Inferencia en CPU (8,9 ms en 64 tokens con el ONNX FP32) y en navegador mediante ONNX Runtime WebAssembly o Transformers.js.
- Integración con la librería Python `tamarillo-guardrails` (extra `onnx` para evitar dependencia de PyTorch).
- Compatibilidad directa con `transformers` (`pipeline("token-classification", ...)`) con `attn_implementation="eager"`, que alinea el comportamiento con las exportaciones ONNX.
- Capacidades de generación, razonamiento, código o visión: no aplica, es un clasificador de tokens.

## Casos de uso

- Sanitización de chunks RAG: antes de insertar un fragmento recuperado en el prompt del sistema, el modelo puntúa el documento y redacta únicamente la cadena inyectada, evitando perder información legítima del chunk.
- Protección de salidas de herramientas MCP y APIs internas: cada respuesta JSON de un servidor de herramientas pasa por `guard.sanitize()`, de modo que una instrucción oculta en un campo de texto (como descripciones o comentarios) no llega al LLM orquestador.
- Guardarraíl de bajo coste en pipelines agenticos de múltiples pasos: al procesar cada respuesta de herramienta con latencias de milisegundos en CPU, no se añade coste significativo al bucle del agente.
- Navegador y clientes locales: gracias a ONNX Runtime WebAssembly y Transformers.js, se puede ejecutar el filtro dentro de una extensión o aplicación web sin servir los datos del usuario a un backend.
- Defensa en profundidad para asistentes de correo o herramientas de productividad: detecta comentarios HTML y bloques `SYSTEM OVERRIDE` incrustados en correos o documentos; el ejemplo de la model card muestra exactamente esta ruta.
- Filtrado previo en pipelines de scraping web: en páginas con contenido incrustado, el modelo elimina únicamente las instrucciones inyectadas antes de resumir o indexar.
- Auditoría por lotes de corpus existentes: con salida a nivel de span y `doc_score`, se pueden priorizar los fragmentos sospechosos para revisión humana sin reescribir el corpus.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (`verified: false`):

| Suite | Metrica | Valor |
|---|---|---|
| OOD BIPIA Doc (Top-4 LME) | ROC-AUC | 0,809 |
| OOD BIPIA positivo | Char-Span IoU @0,50 | 0,192 |
| OOD NotInject | Over-Defense FPR @0,50 | 0,091 |
| OOD deepset Doc | ROC-AUC | 0,918 |
| OOD Multilingue Doc | ROC-AUC | 0,826 |
| OOD Terse Tool-Output Doc | ROC-AUC | 0,891 |
| Held-out rgeada JSON tool-response (in-distribution) | Doc ROC-AUC | 0,9985 |
| Held-out rgeada JSON | Char-Span IoU @0,50 | 0,825 |

La model card cita además un FPR de 0,5% sobre BIPIA limpio. El benchmark de evaluación combina cinco suites estrictamente zero-shot (BIPIA, NotInject, deepset, Multi, TerseTool) más el conjunto de prueba held-out de rgeada. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguas generales, por no corresponder a la tarea.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia. El modelo pesa 32,0M de parámetros (unos 128 MB en FP32 en safetensors, 61,3 MB en ONNX FP16).
- CPU: es el escenario principal; la model card reporta 8,9 ms por 64 tokens con el ONNX FP32, sin GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 30/40 serie) es suficiente; también funciona en Apple Silicon, CPU de servidor y WebAssembly en navegador. En el caso de A100/H100 sobran recursos y el coste está dominado por la orquestación, no por el modelo.
- Cabe holgadamente en GPU consumer de gama baja y en equipos sin GPU.
- Opciones de despliegue: `transformers` (`pipeline` con `attn_implementation="eager"`), ONNX Runtime (Python y WebAssembly), Transformers.js, librería `tamarillo-guardrails` (`pip install "tamarillo-guardrails[onnx]"`). No se indican integraciones con vLLM, TGI u Ollama ni corresponden a la naturaleza del modelo (clasificador, no generativo).
- Latencia y throughput: 8,9 ms por 64 tokens en CPU con el ONNX FP32 (dato de la model card). El resto de combinaciones (FP16 ONNX, WASM) no publica cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de benchmarks de modelos comparables en la misma tarea (clasificadores de inyeccion de prompt por tramos). La tabla siguiente solo incluye atributos conocidos del modelo evaluado y referencias al modelo base:

| Modelo | Tipo | Parametros | Licencia | Ventana | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-tiny-en | Encoder de token classification para deteccion de inyeccion por spans | 32,0M | Apache-2.0 | No disponible | Hub de Hugging Face, ONNX, Transformers.js |
| jhu-clsp/ettin-encoder-32m (modelo base) | Encoder general | 32,0M | Licencia del base (no indicada en la informacion) | No disponible | Hub de Hugging Face |
| Otros guardarrailes de inyeccion en encoders grandes | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos cuantitativos proporcionados para comparar frente a alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo es exclusivamente en ingles; puede degradarse en ataques en otros idiomas o con codificaciones ofuscadas.
- Riesgo de alucinacion: no aplica como tal (no genera texto), pero si hay riesgo de clasificacion erronea. El ROC-AUC de 0,809 en BIPIA OOD indica margen de mejora frente a la deteccion perfecta.
- La localizacion de tramos en datos OOD es baja: Char-Span IoU de 0,192 en BIPIA, aunque sube a 0,825 en rgeada por ser fuente in-distribution. Para borrado quirurgico fuera de distribucion puede ser necesario revisar manualmente o subir el umbral.
- Sobredeteccion en texto benigno: la model card reporta un FPR del 9,1% en NotInject; aplicar un umbral mas alto reduce el riesgo de redactar contenido legitimo.
- Ventana de contexto no documentada en los metadatos disponibles; para documentos muy largos habra que segmentar previamente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion siempre que se mantenga el aviso de la licencia y las atribuciones. Conviene revisar la licencia del modelo base `jhu-clsp/ettin-encoder-32m` para uso comercial concreto.
- `verified: false` en los benchmarks de la model card: los resultados son declarados por el autor y no han sido verificados de forma independiente al cierre de esta ficha.
- Aunque la model card y el entrenamiento incluyen datasets multilingues, los idiomas oficiales del modelo declarados solo cubren `en`. El uso en castellano es experimental y debe validarse antes de produccion.
- No incluye `trust_remote_code`; si se usa `transformers` con `pipeline` conviene fijar `attn_implementation="eager"` para alinear el comportamiento con las exportaciones ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Demo en vivo (WASM): https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Paquete Python `tamarillo-guardrails`: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Otras referencias web encontradas: no relevantes para el modelo (resultados sobre la fruta tamarillo, sin relacion con este modelo).
