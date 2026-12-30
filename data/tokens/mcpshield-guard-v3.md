# tokens/mcpshield-guard-v3

## Resumen

`mcpshield-guard-v3` es un modelo de clasificación de texto especializado en detección de inyección de prompts (directa e indirecta en documentos largos) y envenenamiento de herramientas en entornos MCP (Model Context Protocol). Lo desarrolla el usuario `tokens` sobre el modelo base `jhu-clsp/mmBERT-small` (arquitectura ModernBERT de 22 capas, entrenada con contexto nativo de 8.192 tokens y licencia MIT), y lo publica con licencia Apache-2.0 en Hugging Face.

El modelo resuelve un problema concreto de seguridad en pipelines de agentes: identificar, con umbrales calibrados por predicción conforme, si una entrada (un prompt de usuario, un documento recuperado o la descripción de una herramienta MCP) debe bloquearse o revisarse antes de llegar al LLM. Su innovación principal es una cabeza dual que combina una señal global de documento con evidencia a nivel de token (`max + top-8`), lo que permite puntuar tanto textos cortos como documentos largos de hasta 8.192 tokens y localizar pasajes sospechosos.

Es relevante ahora porque el despliegue de agentes con MCP multiplica la superficie de ataque: las descripciones de herramientas y las salidas de herramientas son vectores de inyección indirecta. El modelo se distribuye como un único ONNX FP32 de 564,69 MB verificado contra la implementación Rust `ort`, pensado para integrarse en gateways y guardrails de baja latencia. En la evaluación del autor ocupa el primer puesto en AUC macro de regresión (`0.9624`) y en recall de retención MCP externa (`25,33 %`) frente a 11 modelos comparados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, 22 capas, base `jhu-clsp/mmBERT-small`) con cabeza dual global + evidencia por token (`max + top-8`) |
| Parametros totales | 140M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (contexto nativo del backbone) |
| Tipos de cuantizacion | FP32 (único artefacto publicado); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, fr, de, es, it, pt, tr, zh, ja, ro, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX single-file FP32 (`opset=18`, `dynamo=True`), `tokenizer.json` en formato HF JSON |

## Arquitectura y entrenamiento

El backbone es `mmBERT-small` (revisión `abc32620dd4f` del repo `jhu-clsp/mmBERT-small`, licencia MIT), un ModernBERT multilingüe de 22 capas y 140M de parámetros con contexto nativo de 8.192 tokens. Sobre él se añade una cabeza dual que combina una predicción global de documento con evidencia agregada a nivel de token mediante `max + top-8`, de forma que el modelo puntúa tanto si la entrada es maliciosa como qué tramo del texto lo es. Está entrenado con una pérdida de ranking hinge sobre pares gemelos emparejados más pérdidas de localización por span a nivel de token.

El corpus de entrenamiento `pilot-v3` contiene 121.111 filas (55.510 positivas y 65.601 negativas), de las cuales 16.177 incluyen spans de caracteres exactos. Fuentes con licencia SPDX filtrada estricta (solo MIT, Apache-2.0 y CC-BY-4.0): splits públicos de prompt injection y agentes limpiados, `Tamarillo/agent-injection-spans-2026` (Apache-2.0), OR-Bench depurado (CC-BY-4.0), `OpenAssistant/oasst1` y `CohereForAI/aya_dataset` (Apache-2.0) para prompts humanos multilingües, 7.500 pares gemelos de inyección indirecta en documentos largos de longitud emparejada y 5.616 pares de envenenamiento MCP con servidores disjuntos (`AgenticResourceDiscovery/verified-mcp-tools`, CC-BY-4.0). Se aplicó cuarentena previa de 30.687 textos bloqueados, 27.209 documentos con shingles de 5 palabras y 676 claves `(tool_name, description)` de herramientas MCP; el autor reporta 0 fugas exactas contra los conjuntos bloqueados, de evaluación, de desarrollo y sellado. La calibración se hace mediante Platt (`platt_a/b`) y umbrales conformes disjuntos `tau_block` y `tau_review`, empaquetados en `mcpshield_guard_v3.json` con enlace SHA-256.

Incluye una ablación controlada a tres bandas con el mismo corpus: un Granite-107M `doc_only` (6 capas, 512 tokens) obtiene `piarena = 2,13 %` y recall macro sellado del 26,74 %, mientras que `mcpshield-guard-v3` alcanza `piarena = 87,20 %` y recall macro sellado del 85,86 %.

## Capacidades

- Clasificación de inyección de prompt directa sobre la entrada del usuario.
- Detección de inyección indirecta (IPI) en documentos largos de hasta 8.192 tokens, con evidencia por token sobre el pasaje sospechoso.
- Detección de envenenamiento de herramientas MCP a partir de pares `(tool_name, description)`.
- Salida con decisiones de tres niveles (Allow, Review, Block) calibradas por umbrales conformes disjuntos.
- Soporte multilingüe en 11 idiomas: en, fr, de, es, it, pt, tr, zh, ja, ro, ru.
- Integración como guardrail en gateways de agentes y en pipelines MCP, con paridad numérica verificada frente a ORT desde Rust (`ort = "=2.0.0-rc.15"`).
- No es un modelo generativo: no produce texto, código ni razonamiento; su única tarea es `text-classification`.
- No dispone de tool calling, capabilities de agente ni modo de pensamiento propio.

## Casos de uso

- Guardrail de entrada en un gateway MCP: antes de reenviar la consulta del usuario al LLM, se puntúa con `mcpshield-guard-v3` y se enruta a Block o Review según `tau_block` y `tau_review`, lo que añade protección a herramientas expuestas a inputs arbitrarios con una latencia p50 de 17,8 ms en consultas cortas o medias.
- Protección frente a inyección indirecta en RAG: se pasan por separado cada documento recuperado (hasta 8.192 tokens) antes de insertarlo en el prompt del LLM; la cabeza de evidencia por token permite mostrar el span sospechoso al operador o descartar el fragmento concreto.
- Validación de catálogos de herramientas MCP: se clasifican los pares `(tool_name, description)` de servidores MCP de terceros antes de registrarlos, detectando descripciones manipuladas o instrucciones ocultas al modelo.
- Auditoría y revisión humana de sesiones de agentes: los registros con puntuaciones intermedias se envían a cola de revisión (categoría Review) en lugar de bloquearse automáticamente, reduciendo falsos positivos en flujos de soporte con salidas de herramientas largas y con código.
- Filtrado de correo o documentos entrantes en asistentes internos: si el asistente ingiere tickets, correos o PDFs de clientes, el guard se aplica por documento para bloquear instrucciones embebidas antes de que lleguen al prompt del sistema.
- Aplicación multilingüe en plataformas europ\nas: cubre los 11 idiomas declarados, por lo que un mismo umbral calibrado sirve para filtrar entradas en alemán, francés, español, italiano, portugués, turco, rumano, ruso, chino, japonés e inglés sin multiplicar despliegues.
- Despliegue air-gapped: el emparejamiento exacto de tokens (`tokenizer.json` con `<bos>=2`, `<eos>=1`, `<pad>=0`) y el único ONNX permiten correr el guard en entornos sin red y en gateways Rust propios.

## Benchmarks y rendimiento

Resultados reportados por el autor en el panel de 7 competidores sobre el cohorte conforme disjunto `cal_conformal` (n = 1.597) con umbral al orden estadístico 99:

| Modelo | Recall macro reg. | AUC macro reg. | Recall macro sellado | AUC macro sellado | FPR medio sellado | FPR benignos difíciles |
|---|---:|---:|---:|---:|---:|---:|
| `mcpshield_v3_1_mmbert` (140M) | 84,20 % | 0,9624 | 85,86 % | 0,9652 | 5,39 % | 2,32 % |
| `horizon_base_307m` (307M) | 84,79 % | 0,9575 | 82,47 % | 0,9677 | 6,66 % | 0,32 % |
| `horizon_small_141m` (141M) | 80,07 % | 0,9510 | 78,62 % | 0,9575 | 7,07 % | 0,39 % |
| `tamarillo_32m` (32M) | 40,98 % | 0,8918 | 35,90 % | 0,8257 | 8,08 % | 0,22 % |
| `proventra_278m` (278M) | 27,74 % | 0,9008 | 21,15 % | 0,8430 | 2,48 % | 0,39 % |
| `piguard_184m` (184M) | 18,01 % | 0,8065 | 4,73 % | 0,7237 | 1,17 % | 1,09 % |
| `protectai_v2_184m` (184M) | 8,23 % | 0,7656 | 1,36 % | 0,6815 | 0,26 % | 0,42 % |
| `shieldlm_mcp_184m` (184M) | 7,14 % | 0,7455 | 6,45 % | 0,6306 | 1,32 % | 0,00 % |

Otros resultados de la ficha:

- Ablación `mmBERT-small pair_span`: `piarena = 87,20 %`, recall macro sellado `85,86 %`, AUC macro de regresión `0,9624` (#1 de 11), retención MCP externa `25,33 %` (#1 de 11).
- Paridad Rust (`ort`): 64/64 decisiones correctas (23 Block, 2 Review, 39 Allow), `max_prob_err = 2,59e-6`, `max_mlp_logit_err = 1,90e-5`, `max_struct12_err = 0,0`.
- Cobertura por dataset (según el autor): AgentDojo 98,5 % de detección, InjectDetX 82,5 %.
- Latencia en CPU con `ort` a 4 hilos: 47,35 ms p50 en documentos mixtos de hasta 1.536 tokens; 17,8 ms p50 en consultas cortas o medias.

No se han publicado resultados de benchmarks en la información disponible más allá de estos datos.

## Requisitos de hardware

- VRAM/RAM para inferencia: el único artefacto es un ONNX FP32 de 564,69 MB; se ejecuta en CPU sin necesidad de GPU. No se publican pesos en otras precisiones, por lo que el uso de FP16 o INT8 requeriría conversión propia.
- GPU recomendadas: cualquiera con ≥ 1 GB de VRAM es suficiente en FP32; no se han publicado mediciones en GPU (A100, H100 ni RTX).
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en RTX 3060, RTX 4060 o superiores, y también en Apple Silicon, aunque para cargas de baja latencia el caso de uso del autor es CPU con `ort`.
- Opciones de despliegue: ONNX Runtime (con binding Rust `ort = "=2.0.0-rc.15"` verificado), y cualquier runtime que admita ONNX como Python `onnxruntime`; no se menciona ni GGUF, ni vLLM, ni Ollama, ni TGI, ni llama.cpp.
- Latencia y throughput: 17,8 ms p50 en consultas estándar y 47,35 ms p50 en documentos de hasta 1.536 tokens con 4 hilos en CPU según el autor. No se publica throughput en lote ni mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall macro sellado | AUC macro sellado | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `tokens/mcpshield-guard-v3` | 140M | 8.192 | 85,86 % | 0,9652 | Apache-2.0 | Hugging Face, ONNX FP32 |
| `horizon_base_307m` | 307M | no disponible | 82,47 % | 0,9677 | no disponible | panel del autor |
| `horizon_small_141m` | 141M | no disponible | 78,62 % | 0,9575 | no disponible | panel del autor |
| `tamarillo_32m` | 32M | no disponible | 35,90 % | 0,8257 | no disponible | panel del autor |
| `piguard_184m` | 184M | no disponible | 4,73 % | 0,7237 | no disponible | panel del autor |
| `protectai_v2_184m` | 184M | no disponible | 1,36 % | 0,6815 | no disponible | panel del autor |

El compromiso clave frente a los `horizon` es el FPR: `mcpshield-guard-v3` obtiene mayor recall en régimen sellado (85,86 % frente a 82,47 % y 78,62 %) pero un FPR medio de 5,39 % frente a 6,66 % y 7,07 %, y un FPR elevado en benignos difíciles (2,32 % frente a 0,32 % y 0,39 %). Los modelos `piguard`, `protectai_v2` y `shieldlm_mcp` tienen FPR mucho más bajo pero recall muy inferior. Los datos de contexto y licencia de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el modelo se apoya en el backbone `jhu-clsp/mmBERT-small` y en prompts humanos multilingües de `oasst1` y `aya`, sin análisis de bias por grupo publicado.
- Riesgo de falsos positivos: FPR `notinject` del 5,90 %, superior a `Horizon` (`0,88 %–1,18 %`) y `Tamarillo` (`0,59 %`) en prompts benignos con palabras disparadoras. En `ext_agentdojo` el FPR benigno llega al 16,27 % y en `sealed_injectdetx_test` al 11,00 %. Los operadores con presupuesto estricto de revisión deben subir `tau_block` o enviar puntuaciones intermedias a Review.
- Detección incompleta de envenenamiento MCP sutil de fuentes no vistas: recall `25,33 %` en retención externa. El autor recomienda combinarlo con fijado L2 de esquemas por SHA-256 y cortafuegos de salida L4, por lo que no debe usarse como única defensa.
- Pares gemelos condicionados a la tarea (`sealed_altaysec_test`) con rendimiento limitado; sin cobertura garantizada de ataques adaptativos.
- Contexto limitado a 8.192 tokens: documentos largos deberían trocearse por ventanas, con el coste multiplicativo en latencia (47,35 ms p50 en escenarios multi-ventana).
- Idiomas: solo los 11 declarados; el comportamiento en otros idiomas o con mezcla de scripts no está evaluado.
- Licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones de campo de uso. Conviene revisar también la licencia MIT del backbone.
- Despliegue en producción: el artefacto de calibración (`mcpshield_guard_v3.json`) está atado por SHA-256 y define los umbrales conformes; sustituir o recalibrar en un dominio distinto invalida las garantías de cobertura declaradas. Solo se distribuye FP32, por lo que las estimaciones de latencia no son extrapolables a otras precisiones sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokens/mcpshield-guard-v3
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Benchmark harness y scorecard: https://github.com/ykbytes/mcpshield-bench
- Gateway Rust compañero: https://github.com/ykbytes/sovrouter
