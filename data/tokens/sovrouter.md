# tokens/sovrouter

## Resumen

SovRouter v4.0 es un clasificador de routing de peticiones LLM construido sobre el encoder `jhu-clsp/ettin-encoder-68m` (68,2 M de parámetros, MIT) y publicado bajo el identificador `tokens/sovrouter`. Su función no es generar texto, sino predecir la dificultad de un prompt y recomendar el modelo (y el modo de razonamiento, con o sin etiquetas think) que maximise la calidad por unidad de coste. Se distribuye como modelo ONNX fusionado en FP32 (`273,15 MB`) y se acompaña de artefactos auxiliares en JSON puro para Rust: un TF-IDF + regresión logística, un LightGBM de 395 árboles y un registro de perfiles de 14 modelos.

El modelo está orientado a pasarelas LLM autoalojadas, operaciones IT/SRE, código y entornos con requisitos de soberanía europea. La capa determinista de proxy en Rust aplica reglas de seguridad (suelos `SEV-1` ante caídas, bloqueo de secretos filtrados con `403`, reducción de logs repetitivos) antes de delegar en el clasificador. La propuesta resulta relevante ahora porque combina predicción de coste con calibración conforme (Conformal Risk Control) y una API de actualización en caliente de perfiles de modelo, lo que permite reaccionar a caídas de proveedores o cambios de precio sin reentrenar.

El entrenamiento utilizó 247.022 filas únicas de resultados reales de LLM (`train = 175.832`, `test = 28.300`), sin etiquetas heurísticas y con cero colisiones de plantilla entre particiones. Los resultados publicados alcanzan un ROC-AUC de 0,8810 en la partición interna, aunque caen a 0,6439 y 0,5748 en conjuntos OOD (`RouteWorks/RouterArena` y `AutoBench Wave 3`), un dato importante a la hora de dimensionar expectativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer Ettin (base `jhu-clsp/ettin-encoder-68m`), fusionado con 39 características escalares de prompt completo; ventana de 192+64 tokens (cabeza+cola) |
| Parámetros totales | 68,2 M (encoder base) |
| Parámetros activos | No procede (no es MoE) |
| Longitud de contexto | 256 tokens efectivos (ventana cabeza+cola; validada de 32 a 512 tokens) |
| Tipos de cuantización | FP32 ONNX (promovido); INT8 dinámico PTQ (69,07 MB, `NOT_PROMOTED_NEEDS_QAT`, requiere entrenamiento con QAT) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32 fusionado) + JSON para artefactos auxiliares; tokenizer en formato HF JSON |

## Arquitectura y entrenamiento

SovRouter es un sistema híbrido de routing compuesto por tres piezas. La primera es un encoder Ettin de 68,2 M de parámetros que procesa el prompt en una ventana de 192+64 tokens (cabeza y cola) y se fusiona con 39 características escalares derivadas del prompt completo. La segunda es un conjunto de modelos tabulares ligeros en JSON puro ejecutables desde Rust: un TF-IDF de 20K de vocabulario con regresión logística (`b2_v3_tfidf_logreg.json`, 1,17 MB), un LightGBM de 395 árboles con calibrador isotónico PAVA (`b6_v3_lgbm_stack.json`, 1,20 MB, latencia p50 de 58,7 µs) y un registro de perfiles empíricos de modelos. La tercera capa es un proxy en Rust que aplica reglas deterministas de seguridad antes de invocar al clasificador.

El entrenamiento se realizó sobre 247.022 filas de resultados reales de LLM combinando `Wikit/RoutingCompendium-perf` y `routellm/gpt4_dataset`, con particiones disjuntas por plantilla (seed 1337) y sin etiquetas heurísticas. La calibración usa Conformal Risk Control con `n_hard_crc = 10.906`, que verifica los tres niveles de riesgo declarados (α=0,01, 0,03 y 0,05). El modelo FP32 ONNX muestra paridad numérica con la implementación de referencia (`r = 1,00000`, `max|Δ| ≤ 1,01e-4`, top-1 = 100% en el rango 32–512 tokens). No se documenta RLHF ni DPO; las métricas declaradas son ROC-AUC, Brier score y precisión (accuracy).

## Capacidades

- Clasificación de prompts por dificultad y enrutado hacia modelo objetivo y modo de pensamiento (con o sin etiquetas think).
- Estimación de calidad por unidad de coste en función de perfiles empíricos por modelo.
- Calibración conforme con garantía de riesgo controlado (`CRC` a α=0,01/0,03/0,05 y ECE_platt de 0,0158 en la partición interna).
- Actualización en caliente del registro de perfiles (`ModelProfileRegistry`) para incorporar nuevos modelos o retirar los que quedan fuera de servicio.
- Onboarding rápido de nuevos modelos: `r = 0,9971` con 400 sondas en RouterBench y `r = 0,9870` en Sprout.
- Reducción de logs repetitivos antes del enrutado (funcionalidad del proxy en Rust, garantizada a nivel de sistema).
- Reglas deterministas de seguridad: suelos ante fallos `SEV-1` y respuesta `403` ante credenciales detectadas en el prompt.
- Detección de caídas con reparto de tráfico dinámico: simulación de caída con valor `-0,60` que reduce la cuota del modelo afectado de 58,5% a 1,5%.
- Capacidades multilingües: limitadas al inglés en los datos de entrenamiento.

## Casos de uso

- Pasarela LLM autoalojada en una organización europea: SovRouter clasifica cada prompt y selecciona el modelo y el modo de pensamiento más adecuados según perfiles entrenados, con el objetivo declarado de reducir coste manteniendo la calidad. En FusionBench reporta un recorte del 73,4% frente a 0,90 USD/M manteniendo la calidad.
- Operaciones SRE con presupuesto limitado de tokens: la capa determinista en Rust suprime logs repetitivos antes de la llamada al modelo, reduciendo la longitud del prompt y el coste por petición.
- Enrutado con tolerancia a fallos de proveedor: el `ModelProfileRegistry` permite retirar un modelo caído y repartir su tráfico al instante (caso documentado: 58,5% → 1,5% de cuota).
- Cumplimiento de la política de seguridad como paso previo al envío: el proxy bloquea solicitudes con secretos filtrados (`403`) y aplica suelos `SEV-1` para evitar que alertas críticas se enruten a modelos de menor capacidad.
- Optimización de coste en entornos de desarrollo asistido por código: el router puede preferir modelos económicos en tareas de código sencillas y escalar a modelos de mayor capacidad cuando el clasificador detecta prompts complejos, aprovechando las clases de código, STEM y lenguaje observadas en la evaluación OOD.
- Experimentación con selección dinámica en investigación: los artefactos JSON permiten ejecutar el router desde Rust sin GPU y reentrenar o recalibrar los componentes tabulares en entornos sin infraestructura de IA.
- Orquestación de modelos en modo mixto con pensamiento: fusión de 40 modelos con 20 variantes `_think` en FusionBench, donde el router decide si activar el modo de razonamiento (`thinking OFF` del 34,4% en el ensamblado documentado).

## Benchmarks y rendimiento

| Evaluación | Métrica | SovRouter v4.0 |
|---|---|---|
| Partición interna (seed 1337, plantilla disjunta) | ROC-AUC | 0,8810 [0,8768; 0,8850] |
| Partición interna | Accuracy | 0,8180 |
| Partición interna | Brier | 0,1314 |
| Partición interna | ECE_platt | 0,0158 |
| Wikit 6-bench | ROC-AUC | 0,8385 (ECE 0,0132) |
| Conformal Risk Control, α=0,01 | Riesgo observado | 0,0066 (PASS) |
| Conformal Risk Control, α=0,03 | Riesgo observado | 0,0281 (PASS) |
| Conformal Risk Control, α=0,05 | Riesgo observado | 0,0469 (PASS) |
| RouteWorks/RouterArena (OOD, n=8.396) | ROC-AUC | 0,6439 [0,6308; 0,6576] |
| RouteWorks/RouterArena, subconjunto Language | ROC-AUC | 0,7618 |
| RouteWorks/RouterArena, subconjunto CS/IT | ROC-AUC | 0,7557 |
| RouteWorks/RouterArena, subconjunto Science | ROC-AUC | 0,7146 |
| AutoBench Wave 3 (OOD, n=252) | ROC-AUC | 0,5748 [0,5042; 0,6417]; baseline `len(prompt)` 0,6504 |
| RouterBench (replay a coste real) | CARROT Ridge | 0,6932 @ 0,885 (+0,90 pp, −14,5% vs Yi-34B-Chat) |
| Sprout (replay a coste real) | Ensemble | 0,8053 @ 0,245 USD/M (+0,13 pp, −6,9% vs gpt-4o-mini) |
| Sprout | CARROT | 0,8258 @ 0,350 USD/M |
| FusionBench (40 modelos, 20 `_think`) | CARROT | 0,7149 @ 0,240 USD/M (+3,12 pp vs hull, −73,4% vs 0,90 USD/M) |
| FusionBench | Ensemble | 0,7202 @ 0,420 USD/M (thinking OFF 34,4%) |
| Paridad ONNX FP32 (32..512 tok) | Pearson r / max abs diff | 1,00000 / ≤ 1,01e-4, top-1 100% |
| Onboarding 400 sondas | Pearson r | 0,9971 (RouterBench) / 0,9870 (Sprout) |

## Requisitos de hardware

- El encoder FP32 ONNX ocupa 273,15 MB en disco; la memoria en ejecución puede alojarse en CPU sin necesidad de GPU dado el tamaño del modelo (68,2 M de parámetros).
- El proxy en Rust ejecuta el TF-IDF + regresión logística (1,17 MB) y el LightGBM de 395 árboles (1,20 MB) con 58,7 µs p50 en el calibrador; esta parte no requiere GPU.
- No se documentan requisitos mínimos de GPU ni throughput en GPU para la versión ONNX FP32; el despliegue declarado es "puro Rust" con ONNX Runtime.
- No se recomienda la variante INT8 (69,07 MB) en producción: la correlación cae a `r = 0,9074–0,9301` por debajo del umbral requerido (`r ≥ 0,99`).
- No se declara latencia total en el documento; solo la latencia p50 del calibrador isotónico (`58,7 µs`).
- Opciones de despliegue mencionadas: proxy Rust + ONNX Runtime (camino promovido), carga de artefactos JSON desde Rust. No se declaran adaptadores para vLLM, TGI, llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SovRouter v4.0 (`tokens/sovrouter`) | Clasificador de routing sobre Ettin 68M | 68,2 M (base) | 256 tokens (cabeza+cola) | Apache-2.0 | Hugging Face, ONNX, 0 descargas; código en `ykbytes/sovrouter` |
| `jhu-clsp/ettin-encoder-68m` | Encoder base | 68,2 M | 256 tokens (modelo base) | MIT | Hugging Face |
| CAFIA/X-Router-style routers | Routers de selección de modelo (referencia) | No disponible | No disponible | No disponible | No disponible |
| CARROT (usado como baseline en el informe) | Router por regresión Ridge | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo entrena y evalúa sobre prompts en inglés; la propia model card advierte de sesgo de idioma y recomienda recalibrar antes de uso en cargas europeas en FR/DE/ES/IT/PL.
- Alucinación y fiabilidad: aunque no es un generador, el clasificador usa una ventana cabeza+cola de 256 tokens; en prompts largos abiertos el baseline `len(prompt)` supera al modelo (`0,6504` vs `0,5748` en AutoBench Wave 3).
- Caída de rendimiento fuera de dominio: ROC-AUC de 0,6439 en RouteWorks/RouterArena (n=8.396) y de 0,5748 en AutoBench Wave 3 (n=252) frente al 0,8810 de la partición interna.
- La cuantización INT8 PTQ degrada la correlación por debajo del umbral `r ≥ 0,99`; el autor marca `QAT required` y no la promueve.
- Las cuantiles de Conformal Risk Control caducan por intercambiabilidad: cambiar la plantilla de chat, la cuantización o el checkpoint del LLM destino invalida las calibraciones y exige recalibrar en tráfico disjunto.
- Licencia de datos: `Wikit/RoutingCompendium-perf` no declara etiqueta SPDX en su model card; los usuarios comerciales deben revisar los términos de los datasets componentes antes de redistribuir.
- Las banderas de licencia del registro de perfiles (`model_profiles_sprout_v4.json`) y del script `sync_openrouter_catalog.py` son heurísticas; no constituyen determinación legal y deben verificarse individualmente.
- El modelo no sustituye controles deterministas de seguridad ni revisión humana en decisiones de alto riesgo.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta (creado el 26 de diciembre de 2026); versión v4.0, por lo que la madurez en producción debe considerarse incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokens/sovrouter
- Modelo base Ettin: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Repositorio de código, proxy Rust, paper y UI: https://github.com/ykbytes/sovrouter
- Dataset `Wikit/RoutingCompendium-perf`: https://huggingface.co/datasets/Wikit/RoutingCompendium-perf
- Dataset `routellm/gpt4_dataset`: https://huggingface.co/datasets/routellm/gpt4_dataset
- Referencia `RouteWorks/RouterArena` (CC-BY-4.0): no disponible
- Referencia `AutoBench Wave 3` (CC-BY-4.0): no disponible
- Referencia `FusionBench`: no disponible
- Referencia `RouterBench`: no disponible
- Referencia `Sprout`: no disponible
