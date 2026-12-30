# P1O2/Mist

## Resumen
Mist es un modelo de lenguaje de escala extrema (menos de un millón de parámetros) desarrollado por el usuario P1O2 y publicado en Hugging Face bajo licencia MIT. Se trata de un transformer de cuatro bloques físicos con los dos bloques centrales repetidos tres veces, lo que da una profundidad efectiva de ocho capas, entrenado desde cero durante 42.54 mil millones de tokens en una RTX 5090 durante aproximadamente 3,4 horas. El modelo resuelve la pregunta de cuánta capacidad lingüística se puede comprimir en un archivo de menos de 2 MB.

Su relevancia es experimental: sirve como banco de pruebas para estudiar circuitos de atención, geometría de embeddings y comportamiento de transformers ultrapequeños en condiciones controladas. Incluye innovaciones como embeddings factorizados BPE-8k con dimensión 32, gating por cabeza, convolución QKV de tres taps, QK-Norm, RoPE parcial al 50%, skips estilo U-Net y decodificación con ventana deslizante de 128 tokens dentro de un contexto máximo de 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 4 bloques físicos y 2 bloques centrales repetidos 3 veces (8 capas efectivas), d=192, 3Q/1KV (hd=64), FFN=256 con ReLU², embeddings factorizados atados (d_emb=32), conv QKV de 3 taps, QK-Norm, RoPE parcial al 50%, U-Net skips, resid mix, mid-layer backout, SWA-128 |
| Parametros totales | 981.016 (embeddings 262.144, 26,7%; trunk 718.872, 73,3%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se mencionan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 1,96 MB, shard4) |

## Arquitectura y entrenamiento
Mist emplea un transformer no convencional de 4 bloques físicos donde los bloques centrales se ejecutan tres veces en bucle, alcanzando 8 capas efectivas con solo 981.016 parámetros. La dimensión del modelo es 192 con cabezas de 64 dimensiones en configuración 3Q/1KV, y el FFN usa activación ReLU² con 256 unidades. Los embeddings BPE de vocabulario 8.192 están factorizados en dimensión 32 y atados entre entrada y salida (proyección de embeddings y lm_head con coseno +0,030, desacoplados). Incorpora elementos de diseño como convolution QKV de tres taps, QK-Norm, RoPE parcial al 50%, embeddings de bucle y compuertas, gating SDPA por cabeza, value residual, smear, skips U-Net, resid mix, mid-layer backout y ventana de atención deslizante local de 128 tokens.

El entrenamiento consistió en 42.54 mil millones de tokens limpios de web y contenido educativo (pool de 51.38 mil millones sin solapamiento con validación), ejecutado en una RTX 5090 en aproximadamente 3,4 horas. No se menciona uso de RLHF ni DPO; el modelo se entrenó desde cero sin destilación externa ni cartuchos externos. Se realizó un ajuste adicional en BF16 puro durante 2.75 mil millones de tokens (45.29B total) que mejoró val_bpb de 1,53229 a 1,52820 y WikiText-2 a 3,487, pero degradó BLiMP -0,56 puntos, por lo que se publicaron los pesos de 42.54B. Se observó una cabeza de inducción real (bloque 1, cabeza 1 prev-token head hacia bloque 2, cabeza 2 induction head con 0,89 de atención en la tercera pasada) que copia secuencias de tokens repetidas con 75,82%-90% de precisión.

## Capacidades
- Generacion de texto en ingles con ventana de contexto de 512 tokens.
- Copia y repeticion de secuencias mediante mecanismo de induccion (hasta 90% de confianza en tareas controladas).
- Capacidad limitada de razonamiento y coherencia semantica: genera texto localmente plausible pero con coherencia global muy reducida.
- Geometria semantica de embeddings real: pares como wife/husband con coseno 0,905 y top neighbors de wife incluyendo daughter (0,910), sister (0,861).
- No dispone de tool calling, function calling niabilidad de agentes (tamano insuficiente para ello).
- Capacidades multilingues limitadas al ingles.
- Sin modo thinking, vision ni audio.
- Sin memoria de contexto larga mas alla de 512 tokens.

## Casos de uso
- Investigacion sobre circuitos de atencion: el modelo permite estudiar cabezas de induccion (bloque 1, cabeza 1 hacia bloque 2, cabeza 2) con trazas detalladas, ya que su escala pequena permite analisis de logit lens y atribucion completa de pesos.
- Educacion en mecanica de transformers: crear demonstraciones de arquitecturas con bucles, embeddings factorizados, RoPE parcial y gating SDPA en un entorno reproducible (1,96 MB, entrenamiento en 3,4 horas en una GPU consumer).
- Pruebas de hipotesis sobre geometria de embeddings: analizar el fenomeno de cono-packing en embeddings de dimension 32 (coseno +0,778 entre tokens aleatorios frente a 0,177 esperado en isotropico).
- Comparativa de metodologias de evaluacion: replicar evaluaciones estandar (WikiText-2, BLiMP, ARC-Easy) en un modelo de escala minima para calibrar metricas y detectar discrepancias entre re-evaluaciones (como la diferencia reportada de 5,6 puntos en BLiMP de Glint-2.3).
- Generacion de texto creativo experimental: producir texturas linguisticas localmente plausibles pero globalmente absurdas para estudios de creatividad o arte generativo generado por modelos ultrapequeños.
- Benchmark de inferencia en CPU: ejecutar inferencia en CPU con bajo coste para validar pipelines de evaluacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento
Los resultados publicados en la model card comparan Mist con Glint-2.3 y Glint-2.3-Mini en el mismo evaluador.

| Modelo | Parametros | WikiText-2 Test PPL (ctx=512) | BLiMP (rebench) | ARC-Easy (rebench) | Induccion 24-tok |
|---|---:|---:|---:|---:|---:|
| Glint-2.3 | 1.710.145 | 3,007 (2,990 @ 1024) | 64,10% (69,70% card) | 37,04% (37,00% card) | 0,00% |
| Glint-2.3-Mini | 1.064.833 | 3,122 (card) | 62,27% (card) | 36,20% (card) | no disponible |
| Mist (P1O2/Mist, 42.5B) | 981.016 | 3,497 (bpb 1,8059) | 64,26% | 30,43% | 75,82%* |

\*Medido en el snapshot EMA de 26,4B durante la misma ejecucion.

Otros datos de Mist publicados en la model card: general val BPB 1,53229; WikiText-2 test byte PPL 3,497 (3,291 en validacion); BLiMP (67×200 = 13.400 pares) 64,26%; ARC-Easy (test completo, acc_norm) 30,43% (29,12% raw). Tras el ajuste adicional de 2,75B tokens en BF16 puro: val_bpb 1,52820, WikiText-2 test PPL 3,487, ARC-Easy 30,56%, BLiMP 63,70%.

## Requisitos de hardware
- VRAM para inferencia: el archivo de pesos es de 1,96 MB en BF16 (aproximadamente 2 MB de peso), por lo que cabe en cualquier GPU y en CPU. No se especifica VRAM exacta necesaria.
- GPU recomendadas: ninguna en particular; entrenamiento realizado en una RTX 5090 (~3,4 horas para 42.54B tokens). Inferencia valida en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3090, incluso integradas) y en CPU.
- Opciones de despliegue: no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI; los pesos estan en safetensors, por lo que requiere cargador propio o framework compatible con safetensors.
- Latencia y throughput: no disponibles. La model card indica inferencia en CPU para las evaluaciones y para las muestras de texto generadas, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Aspecto | Mist | Glint-2.3 | Glint-2.3-Mini |
|---|---|---:|---:|
| Parametros | 981.016 | 1.710.145 | 1.064.833 |
| Contexto | 512 | no disponible (evaluado a 1024) | no disponible |
| WikiText-2 PPL | 3,497 | 3,007 | 3,122 |
| BLiMP | 64,26% | 64,10% | 62,27% |
| ARC-Easy | 30,43% | 37,04% | 36,20% |
| Induccion 24-tok | 75,82% | 0,00% | no disponible |
| Licencia | MIT | no disponible (org eliminada) | no disponible (org eliminada) |
| Disponibilidad | Hugging Face | org Glint-Research eliminada de Hugging Face | org Glint-Research eliminada de Hugging Face |

Mist tiene 43% menos parametros que Glint-2.3 y aun asi supera ligeramente a Glint-2.3 en BLiMP rebench (64,26% vs 64,10%) y supera a Glint-2.3-Mini (62,27%), pero queda por detras en WikiText-2 PPL (3,497 vs 3,007) y ARC-Easy (30,43% vs 37,04%). La ventaja estructural mas significativa de Mist es la induccion (75,82% frente a 0,00% de Glint-2.3), atribuible a los circuitos de atencion detectados internamente.

## Limitaciones y advertencias
- Generacion de texto sin coherencia global: las muestras publicadas contienen afirmaciones absurdas (por ejemplo "I am a fetchy market" o "at 29 PM"), lo que refleja una capacidad de modelado semantico muy limitada y riesgo alto de alucinacion.
- Ventana de contexto de solo 512 tokens, insuficiente para practicamente cualquier tarea de produccion.
- Entrenamiento solo en ingles; no hay cobertura multilingue.
- Capacidad de razonamiento, matematicas y codigo practicamente nula por escala.
- No soporta tool calling, function calling ni flujos de agentes.
- Sin benchmarks de seguridad, sesgos o toxicidad publicados; riesgo de reproducir sesgos de los datos web/edu de entrenamiento.
- Licencia MIT permitiria uso comercial, pero la utilidad practica del modelo es experimental, no productiva.
- Sin integracion conocida con vLLM, llama.cpp, Ollama o TGI; el despliegue requiere framework propio con carga de safetensors.
- El modelo se publica sin pipeline declarado en el Hub; tareas como text-generation no estan formalmente etiquetadas.
- Los pesos publicados corresponden al snapshot de 42.54B, no al ajuste posterior de 45.29B que obtenia mejores metricas de BPB y WikiText-2 pero peor BLiMP.

## Enlaces
- Hugging Face: https://huggingface.co/P1O2/Mist
- Model card (dentro del repositorio): https://huggingface.co/P1O2/Mist/blob/main/README.md
- No se han encontrado otros enlaces a papers, blogs, repositorios o demos en la informacion proporcionada.
