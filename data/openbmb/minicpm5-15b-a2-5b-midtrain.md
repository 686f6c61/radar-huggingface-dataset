# openbmb/MiniCPM5-15B-A2.5B-Midtrain

## Resumen

MiniCPM5-15B-A2.5B-Midtrain es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB (ModelBest) dentro de la familia MiniCPM5. Con 15.002.552.320 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, está disenado especificamente para agentes que se ejecutan en dispositivo (on-device), es decir, en telefonos moviles y ordenadores personales, sin depender de la nube. El sufijo "Midtrain" indica que se trata de un checkpoint intermedio de preentrenamiento, no una version final ajustada para instrucciones.

El modelo aborda el problema de ofrecer capacidades de agente generalista y de programacion con inferencia local eficiente y preservacion de la privacidad de los datos del usuario. Segun la model card, es compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy, y alcanza 52 tokens/s de decodificacion en un iPhone 18 Pro Max sin restricciones de memoria, o 30 tokens/s con unos 3 GB de uso de memoria.

Su relevancia actual radica en su densidad de capacidad: el autor afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que obtiene una puntuacion de 11 en el indice AA-Index, liderando los modelos por debajo de 20B. Ademas, declara un certificado de oro en la Olimpiada Matematica China de 2026 (CMO 2026) con 123 sobre 126 y una puntuacion de 32 en la Olimpiada Internacional de Matematicas de 2026 (IMO 2026), por encima del corte de oro de 29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (tipo `minicpm5_moe`) |
| Parametros totales | 15.002.552.320 |
| Parametros activos | ~2.500 millones (A2.5B) |
| Longitud de contexto | no disponible (etiqueta `long-context`, sin cifra publicada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos dispersa, identificada en la libreria de transformers como `minicpm5_moe`. El modelo activa aproximadamente 2.500 millones de parametros de un total de 15.000 millones, lo que reduce el coste computacional por token y lo hace viable en hardware de consumo. La model card menciona una innovacion clave: sobre la base de LES 1.0, incorpora entrenamiento nativo de prefetch-routing, que mejora la precision de prediccion del prefetch de expertos en torno a un 11% de media, lo que se traduce en menor latencia en inferencia local.

En cuanto a datos de entrenamiento, la model card lista los datasets utilizados: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. Estos cubren texto web de alta calidad, matematicas, codigo y datos de SFT y RL orientados a agentes. No se especifica el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset. Al tratarse de un checkpoint "Midtrain", el modelo ha pasado por fases de preentrenamiento y parte del entrenamiento posterior, pero no constituye necesariamente la version final alineada para uso conversacional.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel: segun el autor, nivel de medalla de oro en IMO/CMO 2026.
- Generacion y razonamiento sobre codigo, con capacidades de agente de programacion.
- Soporte de tool calling y function calling (etiqueta `tool-calling`).
- Capacidades de agente multi-paso, compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Contexto largo (etiqueta `long-context`; sin cifra concreta publicada).
- Inferencia en dispositivo (edge-ai, on-device) con bajo uso de memoria (~3 GB en el escenario citado).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Agente de programacion local: integrado en arneses tipo Claude Code o Codex, el modelo puede ejecutar tareas de edicion de codigo, refactorizacion y generacion de tests directamente en el portatil del desarrollador, manteniendo el codigo propietario fuera de la nube.
- Asistente personal en movil: con 30 tokens/s y ~3 GB de memoria en un telefono de gama alta, puede gestionar conversaciones multi-turno y tareas de agente sin conexion, preservando datos privados en el dispositivo.
- Automatizacion de tareas con tool calling: el modelo puede invocar APIs, consultar calendarios o ejecutar scripts en un pipeline de agente, adecuado por su soporte nativo de function calling.
- Tutoria matematica: dado su rendimiento declarado en competiciones de matematicas, puede resolver y explicar problemas de nivel olimpiada, util en plataformas educativas.
- Procesamiento de documentos largos: la etiqueta de contexto largo permite resumir o extraer informacion de documentos extensos en ingles o chino.
- Prototipado de agentes en investigacion: al ser un checkpoint intermedio con licencia Apache 2.0, es util para experimentar con tecnicas de routing de expertos y prefetch en entornos academicos.
- Despliegue en entornos con requisitos de privacidad: sectores como sanidad o legal pueden ejecutar el modelo on-premise sin enviar datos sensibles a terceros.

## Benchmarks y rendimiento

| Benchmark | MiniCPM5-15B-A2.5B | Referencia indicada |
|---|---|---|
| AA-Index | 11 (primero en modelos < 20B) | no disponible el resto de la tabla |
| CMO 2026 (Olimpiada China) | 123 / 126 (oro oficial) | no disponible |
| IMO 2026 (autoevaluacion) | 32 (corte de oro: 29) | no disponible |
| Decodificacion en iPhone 18 Pro Max | 52 tokens/s (sin limite de memoria) | no disponible |
| Decodificacion con ~3 GB de memoria | 30 tokens/s | no disponible |

No se han publicado en la informacion disponible resultados detallados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar con cifras numericas comparables. La model card incluye un grafico radar de capacidades por dimension (conocimiento general, matematicas, codigo, seguimiento de instrucciones) que compara con Qwen3.6-35B-A3B, Qwen3.5-35B-A3B, Gemma-4-26B-A4B-it, LFM2.5-24B-A2B y Nemotron-Lightning-30B-A3B, pero sin valores numericos legibles en el texto extraido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 15.000 millones de parametros, en FP16 requeriria ~30 GB, en cuantizacion de 8 bits ~15 GB y en 4 bits ~8 GB (estimaciones orientativas, no confirmadas por el autor).
- El autor reporta un escenario en dispositivo con ~3 GB de memoria, lo que implica una cuantizacion agresiva no especificada.
- GPU recomendadas: no disponible en la informacion proporcionada. Para despliegue en servidor se necesitarian GPUs con suficiente VRAM para el formato elegido (por ejemplo, A100/H100 en FP16, o RTX 4090 con cuantizacion).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizacion de 8 bits o inferior; no confirmado.
- Opciones de despliegue: transformers (libreria declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52 tokens/s sin limite de memoria y 30 tokens/s con ~3 GB en iPhone 18 Pro Max (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | ~2.5B | no disponible | Apache 2.0 | Orientado a on-device; AA-Index 11 |
| Qwen3.6-35B-A3B | 35B | ~3B | no disponible | no disponible | Referencia declarada por el autor; superado en capacidad global segun la model card |
| Qwen3.5-35B-A3B | 35B | ~3B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | 26B | ~4B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | 24B | ~2B | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de los modelos comparables no estan detallados en la informacion proporcionada mas alla de su presencia en el grafico radar; no se dispone de cifras de rendimiento verificables para una comparacion cuantitativa completa.

## Limitaciones y advertencias

- Es un checkpoint "Midtrain": puede no estar completamente alineado para uso conversacional y presentar comportamientos menos pulidos que una version final instruida.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- La longitud de contexto no se especifica numericamente, lo que dificulta planificar cargas de trabajo con documentos largos.
- Las afirmaciones sobre rendimiento en IMO/CMO y AA-Index provienen del propio autor y no se han verificado de forma independiente en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los datasets de entrenamiento si se redistribuye el modelo.
- El escenario de 3 GB de memoria implica cuantizacion no detallada; el rendimiento real puede variar segun el hardware y el runtime.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Midtrain
- Version en chino del README: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Midtrain/blob/main/README-cn.md
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
