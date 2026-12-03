# PsychoLogic/groundhog-1-IQ3_M-GGUF

## Resumen

Groundhog-1-IQ3_M-GGUF es una cuantización GGUF del modelo base baselabs/groundhog-1, publicada por el usuario PsychoLogic. Se trata de un modelo de decisión (decision-model) derivado de la familia Google Gemma 4 (licencia Apache-2.0), con modificaciones de Baseten bajo licencia MIT. El modelo original cuenta con aproximadamente 25.970 millones de parámetros, y esta versión cuantizada en formato IQ3_M ocupa 12,7 GB, pensada específicamente para ejecutarse en GPUs de 16 GB de VRAM.

El modelo implementa una interfaz de decisión basada en letras de slot (OpenJEV), con una plantilla de sistema embebida y temperaturas de 1.0. Su propósito es actuar como "seat" de decisión en sistemas multi-agente o pipelines de clasificación, emitiendo veredictos del tipo SHORT, VETO, PASS o LONG. Según el autor, su principal valor no es la calidad de decisión (71,9% de acuerdo con el seat de referencia de 27B), sino la latencia: 486 ms de mediana por llamada, frente a los aproximadamente 2400 ms de su hermano bison-1.

Es relevante ahora porque no existía ninguna cuantización previa de este modelo en Hugging Face (el autor aclara que mradermacher/groundhog-v1-GGUF es un modelo distinto con el mismo nombre), y porque permite desplegar un modelo de 26B en hardware de consumo con un rendimiento de latencia muy competitivo para tareas de pre-filtrado o seat de respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (modelo de decisión con interfaz OpenJEV de slots) |
| Parametros totales | 25.971.339.550 (≈26B) |
| Parametros activos | no disponible (el autor menciona "mixture-of-experts sibling", pero no se detalla el número de parámetros activos) |
| Longitud de contexto | 4096 tokens (medido con `-c 4096` en la configuración de serving) |
| Tipos de cuantizacion | IQ3_M (12,7 GB); el repo contiene únicamente esta cuantización |
| Idiomas soportados | no disponible |
| Licencia | mit-mods-plus-apache-base (modificaciones de Baseten MIT, base Gemma 4 Apache-2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer derivado de Google Gemma 4, adaptado por Baseten como modelo de decisión. La arquitectura concreta se describe como "mixture-of-experts sibling" de bison-1, lo que sugiere un diseño MoE, aunque no se especifican el número de expertos ni los parámetros activos por token. La interfaz de decisión se implementa mediante el mecanismo OpenJEV (`gemma4.decision.type = openjev`), con una plantilla de sistema embebida y temperatura de 1.0, que mapea la salida del modelo a letras de slot (SHORT, VETO, PASS, LONG).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización se realizó con llama.cpp (`convert_hf_to_gguf.py` + `llama-quantize`, master `0a731cc` más parches del conversor incluidos en `patches/`). El autor indica que la semántica de los pesos originales no se modifica y que el modelo se sirve con llama.cpp upstream estándar, usando un bridge (`onejev_gemma4_bridge.py`) para la detección genérica de backbone gemma4 + slot_lm.

## Capacidades

- Generación de decisiones estructuradas mediante letras de slot (SHORT, VETO, PASS, LONG) bajo la interfaz OpenJEV.
- Clasificación y veredicto sobre prompts de decisión en contextos multi-turno (formato conversacional).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidad de abstención explícita (VETO) ante casos ambiguos o fuera de distribución.
- Serving en llama.cpp upstream estándar con soporte de decisión.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Pre-filtrado rápido en pipelines de decisión: el modelo puede actuar como primera capa de cribado (pre-screening) emitiendo veredictos en ~486 ms de mediana, descartando casos claros antes de pasarlos al seat principal de 27B, reduciendo así el coste computacional global.
- Seat de respaldo (fallback): cuando el modelo primario no está disponible o supera el presupuesto de latencia, groundhog-1 puede asumir la decisión con un 71,9% de acuerdo con la referencia, suficiente para tareas no críticas.
- Enrutamiento de consultas en sistemas multi-agente: clasificar entradas entrantes en categorías (SHORT, LONG, PASS, VETO) para dirigirlas al agente o cola adecuada, aprovechando su formato de decisión estructurado.
- Moderación o triaje de contenido: usar la salida VETO (21% de las decisiones en el harness del autor) como señal de abstención o revisión humana en flujos de contenido sensible.
- Despliegue en hardware de consumo: al caber en 12,7 GB y ejecutarse en una RTX 5060 Ti de 16 GB, permite prototipar y validar sistemas de decisión en estaciones de trabajo sin GPU de datacenter.
- Experimentación con modelos de decisión: investigadores pueden reproducir el harness de 14 días del autor y comparar la calidad de decisión frente a otros seats sin necesidad de infraestructura dedicada.
- Automatización de clasificación por lotes: con 7853 llamadas reales y 0 errores medidos, es adecuado para procesar volúmenes moderados de prompts de decisión con KV cache en q8_0.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo con el seat de referencia (27B) | 71,9% |
| Distribucion de veredictos (7853 llamadas) | SHORT 4802 / VETO 1657 / PASS 891 / LONG 503 |
| Latencia p50 por llamada | 486 ms |
| Latencia p50 de bison-1 (comparacion) | ~2400 ms |
| Errores en 7853 llamadas | 0 |
| Hardware de medida | RTX 5060 Ti (15.846 MiB), `-c 4096 -b 2048 -ub 2048 -fa on -ngl auto`, KV q8_0 |
| Ventana de evaluacion | 14 dias en vivo, un modelo residente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,7 GB para los pesos IQ3_M, más overhead de KV cache en q8_0 y contexto de 4096 tokens.
- GPU recomendadas: RTX 5060 Ti (16 GB) validada por el autor; cualquier GPU con al menos 16 GB de VRAM (RTX 4080, RTX 4090, A100, H100) debería funcionar con mayor margen.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (RTX 5060 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp upstream master con soporte de decision-model, usando el bridge `onejev_gemma4_bridge.py` incluido en el repo; configuración medida con `-c 4096 -b 2048 -ub 2048 -fa on -ngl auto` y KV q8_0.
- Latencia: p50 de 486 ms por llamada de decisión en RTX 5060 Ti. Throughput no disponible.
- Checksum disponible en `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia p50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| groundhog-1-IQ3_M (este) | ~26B | 4096 | 486 ms | mit-mods-plus-apache-base | GGUF en HF |
| bison-1 (hermano, citado) | no disponible (clase 31B) | no disponible | ~2400 ms | no disponible | no disponible en la informacion |
| mradermacher/groundhog-v1-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF en HF (modelo distinto, mismo nombre) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos de decisión) más allá de las referencias internas del autor.

## Limitaciones y advertencias

- Calidad de decisión moderada: solo 71,9% de acuerdo con el seat de referencia de 27B, según el propio autor.
- Alta tasa de abstención: 21% de VETO en el harness medido, lo que puede limitar su uso como seat único en flujos que requieran cobertura completa.
- El autor advierte explícitamente que "no es un seat fuerte por calidad de decisión"; su valor es la latencia.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Contexto limitado a 4096 tokens en la configuración medida.
- Restricciones de licencia: licencia compuesta (MIT para modificaciones de Baseten, Apache-2.0 para la base Gemma 4); es necesario revisar `LICENSE`, `NOTICE` y `LICENSE-APACHE-2.0.txt` antes de uso comercial.
- Requiere un bridge específico (`onejev_gemma4_bridge.py`) y un árbol de llama.cpp con soporte de decision-model; no funciona con llama.cpp estándar sin ese soporte.
- Solo existe cuantización IQ3_M; no hay alternativas de mayor o menor precisión en el repo.
- El tag de licencia en HF es `other`, no directamente `mit` ni `apache-2.0`, lo que exige atención en la cadena de atribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PsychoLogic/groundhog-1-IQ3_M-GGUF
- Modelo base: https://huggingface.co/baselabs/groundhog-1
- Modelo homónimo no relacionado: https://huggingface.co/mradermacher/groundhog-v1-GGUF
