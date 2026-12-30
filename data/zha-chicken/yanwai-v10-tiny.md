# zha-chicken/yanwai-v10-tiny

## Resumen

Yanwai v10 Tiny (`zha-chicken/yanwai-v10-tiny`) es un modelo de clasificacion de texto en chino disenado para detectar pragmatica hostil en conversaciones digitales: sarcasmo, hostilidad implicita y hostilidad superficial. Lo desarrolla el autor `zha-chicken` como parte de la familia Yanwai, orientada a la proteccion de menores en entornos de mensajeria instantanea y relojes inteligentes infantiles. Se construye sobre el modelo base `hfl/minirbt-h256` de HFL y tiene 14,6 millones de parametros en 6 capas con dimension oculta de 256.

La relevancia del modelo radica en su tamano reducido (15,33 MB en ONNX QUInt8) combinado con inferencia 100% local y sin reglas regex, lo que permite desplegarlo en dispositivos de borde como relojes inteligentes y navegadores via WebAssembly. Predice cuatro dimensiones desacopladas: emocion subyacente (7 clases), sarcasmo, hostilidad implicita y hostilidad superficial. Su licencia CC BY-NC 4.0 lo restringe a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (6 capas, dimension oculta 256), base `hfl/minirbt-h256` |
| Parametros totales | 14.561.532 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QUInt8 per-channel (ONNX); safetensors en el repo |
| Idiomas soportados | chino (zh) |
| Licencia | CC BY-NC 4.0 (pesos); codigo y SDK Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `hfl/minirbt-h256`, un transformer compacto de 6 capas y dimension oculta 256, y anade cabeceras de clasificacion para cuatro tareas pragmaticas desacopladas. Incorpora un bloque de modulacion FiLM condicionada por contexto (`feature_version=11`) que desambigua casos de atencion sincera frente a culpabilizacion encubierta. Tambien integra un codificador secuencial fonetico del mandarin con doble flujo para detectar abuso mediante homofonos, sustituciones alfabeticas o glifos divididos, con mapeos como `z↔zh`, `c↔ch`, `s↔sh`, `n↔l`, `f↔h`, `r→l`, `u↔v`.

El entrenamiento utiliza destilacion de conocimiento entre profesores (3-Teacher TAKD, con pesos 0,55/0,15/0,30) y una estrategia de destilacion cruzada entre vistas limpias y camufladas para la deteccion de abuso ofuscado. El modelo declara ausencia de reglas regex de hostilidad y ausencia de fuga de datos del conjunto de pruebas. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset, aunque se mencionan conjuntos como ToxiCN, CMMA, Comment1000, SCCD y ToxiCloakCN.

## Capacidades

- Clasificacion de emocion subyacente en 7 clases (`neutral`, `joy`, `sadness`, `anger`, `fear`, `disgust`, `surprise`).
- Deteccion de sarcasmo e ironia con conciencia de contexto (respuestas, hilos sociales, eventos narrativos).
- Deteccion de hostilidad implicita: manipulacion encubierta, culpar a la victima, cumplidos envenenados, agresion pasiva, gaslighting y chantaje moral.
- Deteccion de hostilidad superficial: insultos directos, amenazas, abreviaturas de insultos en pinyin y ASCII, homofonos, emojis y glifos divididos.
- Distincion entre diminutivos cariñosos (por ejemplo, `小笨蛋`) e insultos reales (`笨蛋`).
- Inferencia local en dispositivos de borde y WebAssembly.
- Procesamiento de dominios multiples: `standalone`, `social`, `dialogue`, `weibo-irony`, `event`.
- No se documentan capacidades de generacion, tool calling ni agentes: es un modelo de extraccion de caracteristicas y clasificacion.

## Casos de uso

- Moderacion en relojes inteligentes infantiles: el modelo pesa 15,33 MB en ONNX QUInt8 y puede ejecutarse en el propio dispositivo sin subir conversaciones a la nube, permitiendo alertar de hostilidad implicita o abuso ofuscado en tiempo real.
- Filtrado de mensajeria instantanea (IM): al procesar pares de mensajes respuesta-anterior, distingue atencion sincera de culpabilizacion encubierta mediante el bloque FiLM condicionado por contexto.
- Proteccion frente a acoso por homofonos o camuflaje: el codificador fonetico dual detecta abreviaturas, sustituciones de grafias y glifos divididos sin regex, adecuado para campanas de insultos ofuscados.
- Deteccion de sarcasmo en hilos de redes sociales: soporta el dominio `social` y `weibo-irony` para clasificar comentarios ironicos en comunidades chinas.
- Analisis de riesgo en foros escolares: detecta hostilidad implicita y exclusion social en hilos de dialogo, util para sistemas de alerta temprana en plataformas educativas.
- Despliegue en navegador via WebAssembly: la cuantizacion QUInt8 permite inferencia local con latencia de 1,43-4,88 ms p50 en CPU de 4 hilos, habilitando demos y filtros 100% en cliente sin servidor.
- Investigacion en pragmatica computacional: modelo compacto para experimentos academicos sobre emocion subyacente y hostilidad implicita en chino.

## Benchmarks y rendimiento

Los datos de benchmarks publicados en la model card (mayoritariamente autoinformados por el autor) son los siguientes:

| Benchmark / Metrica | Resultado | Comparativa |
|---|---|---|
| SCCD social_thread | 0,8215 (+0,43 pt); rho 0,7689 (+1,01 pt) | Cabecera implicita +4,59 pt; CB implicito +1,33 pt |
| ToxiCloakCN texto limpio | 0,8970 (88,7%) | DeepSeek-Flash: 88,5% |
| ToxiCloakCN homofonos por palabra clave | 0,8349 | no disponible |
| ToxiCloakCN homofonos frase completa | 0,8267 / 80,1% (+0,66 pt) | DeepSeek-Flash: 79,6% |
| FPR ToxiCloakCN | 7,0% | DeepSeek-Flash: 29,0% (4,1x menor) |
| FPR SCCD | 4,0% | DeepSeek-Flash: 25,3% (6,3x menor) |
| Suite H | 21/22 TP, 0/22 FP, 22/22 aciertos (0,996) | no disponible |
| Insulto corto (Short Profanity) | 15/15 (100%) | no disponible |
| IM flujo (8 escenarios) | 8/8 con 0 FP | no disponible |

## Requisitos de hardware

- VRAM: holgado en cualquier GPU consumer; 14,6 M de parametros en FP32 ocupan aproximadamente 58 MB y en ONNX QUInt8 unos 15,33 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Apta para NVIDIA RTX 4090, A100, H100 sin aprovechamiento completo; disenada para edge (relojes inteligentes, moviles).
- Consumer GPU: cabe en cualquier GPU consumer y en dispositivos de borde.
- Despliegue: `transformers` con `trust_remote_code=True`, ONNX Runtime (incluido WebAssembly).
- Latencia/throughput: 1,43-4,88 ms p50 en CPU de 4 hilos (según model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zha-chicken/yanwai-v10-tiny | 14,6 M | no disponible | ToxiCloakCN 0,897; SCCD 0,8215 | CC BY-NC 4.0 | Hugging Face |
| DeepSeek-Flash | no disponible | no disponible | ToxiCloakCN 88,5% / homofonos 79,6%; FPR 29% | no disponible | no disponible |
| Familia yanwai-v11+ | no disponible | no disponible | no disponible | Apache-2.0 / MIT (declarado) | Hugging Face |
| Familia yanwai-santa | no disponible | no disponible | no disponible | sin CC BY-NC (declarado) | Hugging Face |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: no permite uso comercial. El autor recomienda migrar a las versiones `yanwai-v11+`, `yanwai-santa` o `yanwai-v16` para despliegues comerciales.
- Solo soporta chino (`zh`); no se documenta rendimiento en otros idiomas.
- Es un modelo de clasificacion, no generativo: no produce texto ni razonamiento abierto.
- Los benchmarks son autoinformados por el autor mediante suites propias (Suite H, IM Stream) y pueden no ser comparables con evaluaciones independientes.
- No se ha publicado longitud de contexto, tokens de entrenamiento ni composicion detallada del dataset.
- Riesgo de falsos positivos y negativos en matices pragmaticos; el propio autor reporta correcciones de FP frente a versiones previas (por ejemplo, diminutivos cariñosos).
- Riesgo de sesgo derivado de los corpus chinos de entrenamiento (ToxiCN, CMMA, Comment1000) no evaluado de forma independiente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor.
- No se detalla el rendimiento en produccion con cuantizacion distinta de QUInt8 per-channel.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-tiny
- Modelo base: https://huggingface.co/hfl/minirbt-h256
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo en navegador (WASM): https://huggingface.co/spaces/zha-chicken/yanwai
- Coleccion yanwai-v11+: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Coleccion yanwai-santa: https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
