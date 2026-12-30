# WellDunDun/cyberhound-4b-v1

## Resumen

CyberHound-4B v1 es un modelo multimodal (texto e imagen) de 4.539 millones de parametros (4,54B) desarrollado por WellDunDun y publicado bajo licencia Apache 2.0. Se trata de un "modelo de decision System One" especializado en ciberseguridad: en lugar de generar texto, emite probabilidades calibradas sobre un conjunto de opciones tipadas (`choice`, `noul`, `score`) en un unico pase forward en BF16, sin generacion autoregresiva. El modelo parte de `apertixai/cerno-vl-4b-v1.0`, a su vez derivado de `Qwen/Qwen3.5-4B`, y se obtuvo por destilacion con objetivos suaves (soft targets) desde un profesor Looped-MoE entrenado con Tinker (`CyberHound-Inkling-v1`).

La relevancia practica radica en que sustituye el paradigma de "chat" por el de "clasificador calibrado con estado e imagenes": acepta un estado opcional en texto o JSON, entre 0 y 8 imagenes (hasta 1.638.400 pixeles) y preguntas tipadas de 2 a 255 opciones, devolviendo probabilidades mediante una capa de lectura de 255 vias (`readout.safetensors`, forma 255x2560). El modelo mejora en +4,15 puntos porcentuales a su ancla en el split Held-Out Dev (N=965) y +4,65 puntos en el split multimodal sellado D1-D7 (N=688), con reduccion de Brier y ECE. Es un modelo de investigacion reciente (creado el 29 de diciembre de 2026) con cero descargas y cero likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal: atencion completa bidireccional + Gated DeltaNet causal; lectura "untied" de 255 vias |
| Parametros totales | 4.539.265.536 (4,54B) segun metadatos del Hub |
| Parametros activos | No disponible (no es MoE en el modelo final; el profesor Inkling-2-Mini si era Looped-MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors en un unico shard combinado + readout.safetensors + decider_config.json) |

## Arquitectura y entrenamiento

El modelo combina atencion completa bidireccional con capas Gated DeltaNet causales, un esquema hibrido que permite procesar el estado, las imagenes y las opciones en un solo pase forward bidireccional. La salida no se genera token a token: una capa de lectura separada (`readout.safetensors`, matriz 255x2560) proyecta el estado final sobre hasta 255 opciones, con temperaturas calibradas en `decider_config.json` (`temp_bin=0.9`, `temp_mc=0.9`, `temp_wide=1.114`). Conserva el layout `qwen35_qhbc_empty_think_v1` y las etiquetas think vacias del ancla (`attention: "bidir"`), por lo que es compatible con `CernoVLEngine` (`decision_index`) y con el servidor HTTP local `/v1/systemone`.

El entrenamiento consistio en destilacion por soft targets desde `CyberHound-Inkling-v1`, un profesor Rank-64 Echo-Symmetric LoRA (entrenado con Dimuon sobre `thinkingmachines/Inkling-2-Mini`, teacher original) a partir de datos D1-D7 de texto, vision y System One general bajo licencias permisivas Apache 2.0/MIT. La destilacion aplico una LoRA Rank-32 sobre las 16 capas superiores (layers 16..31, alpha=32), con `readout.safetensors` congelado, perdida combinada KL + Brier sobre las probabilidades suaves del profesor y orden de opciones aleatorizado; la fusion resultante quedo en BF16 con 0 flips de merge sobre 30 y verificacion `tracevet AD001/AD002 PASS`.

## Capacidades

- Clasificacion y toma de decisiones sobre opciones tipadas: preguntas `choice`, `noul` y `score` con entre 2 y 255 opciones, devolviendo probabilidades calibradas en un unico forward pass.
- Multimodalidad texto + vision: soporta de 0 a 8 imagenes por consulta, con un limite de 1.638.400 pixeles.
- Entrada de estado estructurado: acepta un campo `state` en texto o JSON ademas de las imagenes y las preguntas.
- Calibracion probabilistica: ECE de 0,0297 en Held-Out Dev y 0,0151 en Vision Index Est.
- Razonamiento de dominio ciberseguridad: especializado en D1-D7 (categorias del benchmark `cyber-jev-bench`).
- No genera texto: no es un modelo conversacional generativo, aunque mantiene etiquetas think vacias por compatibilidad con el ancla.
- Capacidad de "counterfactual vision": distingue pares de imagenes con el mismo texto (87,50% both-correct, frente a un techo de 50% para texto solo).
- Retencion general: 74,10% en el canario `LocalLLaMA/typed-decisions` `all/test` (N=2000) y 80/100 en `cais/mmlu:computer_security` test zero-shot.
- Soporte de function calling y agentes: no documentado.

## Casos de uso

- Triage automatico de alertas de seguridad: el modelo recibe el estado de una alerta en JSON y hasta 8 capturas o artefactos, y devuelve probabilidades sobre opciones como "falso positivo", "escalar a Tier 2" o "requiere analisis manual". Es adecuado porque elimina la generacion autoregresiva y calibra directamente sobre las opciones.
- Clasificacion de correos de phishing con adjuntos: aportando capturas de los correos y el estado del remitente, el modelo puntua opciones binarias o multiclase en un pase, con Brier bajo en tareas de decision binaria.
- Analisis de capturas de pantalla de interfaces maliciosas: con entradas visuales de hasta 1.638.400 pixeles, permite distinguir pantallas que solo difieren en elementos visuales, algo fuera del alcance de modelos solo texto.
- Enrutamiento de decisiones SOC (Security Operations Center): como capa de decision sobre el estado de un incidente, reduce el coste frente a un LLM generativo al no sintetizar texto y mantener latencia de un pase forward.
- Evaluacion de configuraciones de red basadas en diagrama: el modelo puede recibir un diagrama de topologia como imagen y el estado de la configuracion en JSON para puntuar opciones de remediacion.
- Cribado de vulnerabilidades con opciones `score`: admite preguntas de tipo `score`, por lo que puede usarse como estimador calibrado de probabilidad de explotabilidad sobre registros en texto o imagenes.
- Canario de calidad en pipelines de evaluacion: por su compatibilidad con `CernoVLEngine` y el servidor `/v1/systemone`, puede integrarse como paso de decision en un pipeline de evaluacion de seguridad sin cambios de infraestructura.

## Benchmarks y rendimiento

Resultados reportados en la model card, generados a partir de evaluaciones congeladas frente al ancla `apertixai/cerno-vl-4b-v1.0` (Step-0):

| Split | `apertixai/cerno-vl-4b-v1.0` | CyberHound-4B v1 | Delta y significancia |
|---|---:|---:|---|
| Held-Out Dev (N=965) | 78,34% (Brier 0,2076) | 82,49% (Brier 0,1571, ECE 0,0297) | +4,15 pp (57 victorias / 17 derrotas, McNemar p=3,40e-06) |
| Sealed Unseen D1-D7 Multimodal (N=688) | 81,40% (Brier 0,2558, ECE 0,0300) | 86,05% (Brier 0,1975, ECE 0,0236) | +4,65 pp (40 / 8, McNemar p=3,31e-06) |
| Sealed Text Index Est. (N=554) | 77,29 (D3 58,0; D7 47,2) | 82,25 (D3 74,2; D7 66,3) | +4,96 pts (sin regresion en D1/D2/D4/D5/D6) |
| Sealed Vision Index Est. (N=134) | 88,15 (D5 50,0; D7 90,1) | 93,81 (D5 83,3; D7 100,0) | +5,66 pts; Vision ECE 0,0520 -> 0,0151 |
| Sealed Visual Counterfactuals (56 pares) | 82,14% both-correct | 87,50% both-correct (93,75% row acc) | +5,36 pp |
| Canario general `LocalLLaMA/typed-decisions` all/test (N=2000) | 73,05% (Brier 0,0779) | 74,10% (Brier 0,0830) | +1,05 pp (88 / 67, p=0,108) |
| `cais/mmlu:computer_security` test zero-shot (N=100) | 80/100 | 80/100 | 0 pp |

Notas: el canario `typed-decisions` all/train se incluyo en la mezcla de entrenamiento (lineage-disjoint respecto a all/test), por lo que se reporta como retencion general, no como benchmark zero-shot. El test de MMLU computer_security se excluyo estrictamente del entrenamiento. No se publican resultados de MMLU general, HumanEval, GSM8K ni MMMU.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,1 GB en BF16 (tamano del repositorio 9,1 GB para 4,54B parametros en BF16 mas la matriz de lectura); no se documentan cuantizaciones alternativas.
- GPU recomendadas: no hay recomendaciones explicitas; la model card menciona dependencias opcionales `flash-linear-attention` y `causal-conv1d` para acelerar las capas de atencion lineal en NVIDIA CUDA.
- Compatibilidad con GPU de consumo: por tamano (4,54B en BF16) es ejecutable en GPU de 16 GB o superiores (por ejemplo, RTX 4080/4090/A5000), aunque el soporte de vision y hasta 8 imagenes eleva la memoria activa; no se aportan mediciones.
- Opciones de despliegue: `transformers>=5.18` con `torch` y `safetensors`; servidor HTTP propio `cyberhound_engine.py` (`POST /v1/systemone`); compatible con `CernoVLEngine` (`decision_index`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo la afirmacion de "single BF16 forward pass con zero text generation".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo de salida | Licencia | Resultado en Held-Out Dev |
|---|---:|---|---|---|---|
| CyberHound-4B v1 (este modelo) | 4,54B | No disponible | Probabilidades calibradas con lectura de 255 vias | Apache 2.0 | 82,49% (N=965) |
| `apertixai/cerno-vl-4b-v1.0` | ~4,54B | No disponible | Probabilidades calibradas (decision_index) | No disponible en la informacion | 78,34% (N=965) |
| `Qwen/Qwen3.5-4B` | ~4B | No disponible | Generacion de texto autoregresiva | No disponible en la informacion | No evaluado en este split |
| `thinkingmachines/Inkling-2-Mini` | No disponible (Looped-MoE) | No disponible | Generacion de texto (profesor) | No disponible en la informacion | No disponible |

No se han localizado modelos comparables de "decision model System One" especializados en ciberseguridad con los mismos benchmarks en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto; cualquier tarea que requiera respuestas en lenguaje natural o razonamiento paso a paso visible no puede resolverse directamente con el.
- Riesgo de calibracion dependiente del dominio: los ECE reportados (0,0297 en Dev, 0,0151 en Vision) corresponden a los splits evaluados; no hay garantia fuera de la distribucion D1-D7.
- Sin informacion sobre sesgos: no se documentan evaluaciones de sesgos ni de comportamiento multilingue; los idiomas soportados aparecen como "no disponibles" en el Hub.
- Contexto maximo no documentado: no se especifica longitud de contexto, lo que limita el diseno de entradas de estado JSON extensas.
- Dependencia de versiones muy recientes: requiere `transformers>=5.18`, lo que puede excluir entornos con versiones anteriores.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo usa un checkpoint base `Qwen/Qwen3.5-4B` y un ancla `apertixai/cerno-vl-4b-v1.0` cuyas condiciones de licencia no se detallan en la informacion disponible.
- Madurez: creado el 29 de diciembre de 2026, con 0 descargas y 0 likes en el Hub; no hay evidencia de validacion por terceros.
- Canario general (74,10% en `typed-decisions` all/test) no es un benchmark zero-shot segun el propio autor, por lo que la cifra debe interpretarse con cautela.
- Se conservan las etiquetas think vacias por compatibilidad con el ancla; un entorno que espere texto generado en etiquetas think no obtendra contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WellDunDun/cyberhound-4b-v1
- Ancla base: https://huggingface.co/apertixai/cerno-vl-4b-v1.0
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Profesor Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Benchmark canario general: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Benchmark MMLU computer_security: https://huggingface.co/datasets/cais/mmlu
- Otros enlaces (paper, blog, demo o repositorio de `cyber-jev-bench`): no disponibles en la informacion proporcionada.
