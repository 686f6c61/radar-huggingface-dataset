# OSAILABS/SIAN

## Resumen

SIAN (Simple Image Attention Network) es un backbone de visión de muy pequeño tamaño (entre 2,31 y 4,29 millones de parámetros) desarrollado por OSAILABS (Cameron Emery) para percepción local de pantalla en CPU con latencias inferiores a 15 ms. Se distribuye como binarios INT8 con extensión `.sian` de entre 2,29 y 4,23 MB, lo que lo sitúa en la categoría de modelos de edge AI pensados para ejecutarse sin GPU.

La arquitectura es un transformer de solo atención (attention-only) sin FFN, entrenado con un esquema de aprendizaje auto-supervisado LeJEPA combinado con SIGReg (una regularización anti-colapso que sustituye al uso de EMA). El modelo está orientado a tareas de computer-use y agentes GUI: procesa una rejilla global de 512 × 288 píxeles junto con recortes ROI de 128 × 128 a resolución nativa, y utiliza una caché exacta de tiles sucios alineada con una máscara de 144 bits para evitar recomputar regiones sin cambios.

Su relevancia actual radica en que propone una alternativa de muy bajo coste computacional para percepción de pantalla en tiempo real en entornos de escritorio, con un runtime en Rust sin dependencias de framework (`sian-rt`) y una escalera de profundidad Matryoshka (L4/L8/L12) que permite salidas tempranas en 5,7 ms. Los checkpoints v0.1 están entrenados sobre un conjunto procedural sintético de transiciones de escritorio, y el escalado a trayectorias reales de Playwright/OSWorld/ScreenSpot está en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo atención (attention-only, sin FFN), con variantes Pure SIAN, Gated SIAN y Monarch SIAN; RoPE axial 2D continuo y escalera de profundidad Matryoshka (L4/L8/L12) |
| Parametros totales | 2,31 M (`a0_small`), 4,29 M (`a0_deep`), 3,10 M (`a1_gated`), 2,52 M (`a2_monarch`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa rejilla global de 512 × 288 con 212 tokens globales en Stage-B más recortes ROI de 128 × 128) |
| Tipos de cuantizacion | INT8 (binarios `.sian`); el runtime reporta paridad FP32 de 2–4e-6 y similitud coseno INT8 de 0,99993+ frente a PyTorch |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios `.sian` INT8; código Python (`sian` library) para carga en PyTorch |

## Arquitectura y entrenamiento

SIAN es un backbone de visión de solo atención sin capas feed-forward, lo que reduce drásticamente el número de parámetros y el coste de inferencia. El procesamiento se divide en dos etapas: una Stage-A sobre una rejilla macro-tile de 16 × 9 alineada 1 a 1 con una máscara de tiles sucios de 144 bits (147 KB de caché L2), y una Stage-B de atención global compacta de 212 tokens. La caché de tiles sucios es bit-exacta (equivalencia < 1e-5) y evita deriva de KV en frames incrementalmente actualizados. El modelo emplea RoPE axial 2D continuo y fusión de escala dual (ROI) en un marco de coordenadas normalizado (u, v) ∈ [0, 1]².

El entrenamiento utiliza LeJEPA (una variante de JEPA sin EMA) junto con SIGReg, una regularización anti-colapso que estabiliza las dinámicas de representación. Las variantes Gated SIAN y Monarch SIAN introducen mecanismos de mezcla ligeros (gating y mezcla Monarch, respectivamente) manteniendo el mismo presupuesto de profundidad. Los checkpoints v0.1 se entrenaron sobre un conjunto procedural sintético de transiciones de escritorio con temas no vistos, diseñado para validar la arquitectura, la dinámica anti-colapso de SIGReg y el runtime en Rust; el escalado a trayectorias reales multi-OS (Playwright/OSWorld/ScreenSpot) está en progreso.

## Capacidades

- Percepción de pantalla local en CPU con latencias de 5,7 ms (salida temprana L4) a 29–34 ms (L12 completo con ROI).
- Procesamiento incremental con caché exacta de tiles sucios (máscara de 144 bits) para frames de escritorio que cambian parcialmente.
- Fusión de contexto global (512 × 288) con recortes ROI de 128 × 128 a resolución nativa para cursor y foco.
- Escalera de profundidad Matryoshka (L4/L8/L12) para ajustar latencia y precisión en tiempo de ejecución.
- Soporte para tareas de computer-use y agentes GUI (detección de iconos, elementos de interfaz y cambios de estado).
- Runtime en Rust (`sian-rt`) sin dependencias de framework, con inferencia SIMD-friendly y 0 MB de VRAM en GPU.
- Capacidades multilingües: no disponibles (solo inglés).
- No se ha documentado soporte de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Agentes GUI en escritorio: SIAN puede actuar como encoder de percepción para un agente que opera interfaces de escritorio, detectando cambios de estado mediante la máscara de tiles sucios y manteniendo latencias por debajo de 15 ms en CPU sin GPU.
- Automatización de pruebas de interfaz: integrado en pipelines de Playwright o similares, el modelo permite verificar visualmente transiciones de pantalla y detectar iconos o elementos esperados con F1 de hasta 52,2% en temas no vistos.
- Asistencia de accesibilidad en tiempo real: al ejecutarse en CPU con 5,7 ms de salida temprana, puede alimentar sistemas que resaltan o describen elementos de la pantalla para usuarios con discapacidad visual.
- Monitorización de escritorios remotos: el modelo procesa frames de 512 × 288 con ROI de cursor, adecuado para detectar actividad o cambios de foco en sesiones VDI con recursos limitados.
- Percepción en dispositivos edge sin GPU: los binarios INT8 de 2,29–4,23 MB caben en caché L2 y se ejecutan en 4 hilos de CPU, lo que permite desplegarlo en portátiles, mini-PC o entornos embebidos.
- Detección de iconos y elementos en capturas: la cabeza de clasificación de iconos enmascarados (H3) alcanza 67,7% en `a0_deep`, útil para indexar o localizar controles en capturas de pantalla.
- Filtro de seguridad en agentes de computer-use: la métrica Safety F1 (68,3% con FNR@0.3 de 17,8% en `a0_deep`) permite usar el modelo como primera línea para descartar acciones o estados no seguros antes de invocar un agente mayor.

## Benchmarks y rendimiento

| Checkpoint | Variante | Profundidad | Params | Tamano INT8 | H1 F1 (no visto) | Safety F1 (FNR@0.3) | H3 Icono enmascarado | CPU Incr 10% (4T) | CPU Fast Exit (4T) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `a0_small_int8.sian` | Pure SIAN | 12 | 2,31 M | 2,29 MB | 47,8% | 67,1% (19,2%) | 63,8% | 29,4 ms | 5,7 ms (L4) |
| `a0_deep_int8.sian` | Pure SIAN | 24 | 4,29 M | 4,23 MB | 52,2% | 68,3% (17,8%) | 67,7% | 41,9 ms | 10,6 ms (L8: 72,7% Safe) |
| `a1_gated_int8.sian` | Gated SIAN | 12 | 3,10 M | 3,05 MB | 46,9% | 63,5% (15,2%) | 67,2% | 30,5 ms | 5,7 ms (L4: 65,5% Safe) |
| `a2_monarch_int8.sian` | Monarch SIAN | 12 | 2,52 M | 2,51 MB | 49,2% | 62,3% (18,6%) | 61,7% | 34,2 ms | 7,2 ms (L4) |

Nota de alcance: los checkpoints v0.1 están entrenados sobre un conjunto procedural sintético de transiciones de escritorio con temas no vistos; no hay resultados publicados sobre conjuntos reales como OSWorld o ScreenSpot en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB en GPU; el modelo se ejecuta en CPU con binarios INT8 de 2,29–4,23 MB.
- GPU recomendadas: no aplica (diseñado para CPU); no se han publicado requisitos de GPU.
- Cabe en consumer GPU: sí, aunque no es su objetivo; el runtime oficial (`sian-rt`) es CPU-native y no usa GPU.
- Opciones de despliegue: runtime en Rust `sian-rt` (binario sin framework), librería Python `sian` sobre PyTorch para carga e integración, y binarios `.sian` INT8 para despliegue ligero. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 5,7 ms (salida L4 en 4 hilos de CPU), 10,6 ms (L8 en `a0_deep`), 29,4–41,9 ms para codificación incremental con 10% de tiles sucios en 4 hilos, y 29–34 ms para L12 completo con ROI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| SIAN (OSAILABS) | 2,31–4,29 M | No disponible (rejilla 512 × 288 + ROI 128 × 128) | Backbone de visión attention-only para percepción de pantalla en CPU | Apache 2.0 | Hugging Face + GitHub |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos directamente comparables en la documentación proporcionada. Los backbones de visión para computer-use suelen ser modelos de mayor tamaño (ViT o CLIP de cientos de millones de parámetros) y no se han encontrado alternativas con la misma combinación de tamaño (2–4 M), licencia Apache 2.0 y runtime Rust para CPU en la información disponible.

## Limitaciones y advertencias

- Los checkpoints v0.1 están entrenados sobre un conjunto procedural sintético de transiciones de escritorio; el rendimiento en trayectorias reales de OSWorld, ScreenSpot o Playwright no está validado y el escalado está en curso.
- Los valores de F1 en H1 (47,8%–52,2%) y H3 (61,7%–67,7%) son moderados; en producción pueden requerir una etapa posterior o un modelo de mayor tamaño para tareas críticas.
- El modelo solo soporta inglés (`en`); no hay capacidades multilingües documentadas.
- La longitud de contexto y el número de tokens de entrada no están especificados; el diseño asume una rejilla fija de 512 × 288 más ROI de 128 × 128.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito; su uso como agente requiere un orquestador externo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no cubiertos por el conjunto sintético.
- El runtime `sian-rt` en Rust es un componente separado del repositorio; la paridad con PyTorch se reporta como 2–4e-6 en FP32 y 0,99993+ de similitud coseno en INT8, pero no se han publicado pruebas de estrés en producción.
- El repositorio de Hugging Face tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OSAILABS/SIAN
- Repositorio de código y runtime Rust: https://github.com/osailabs/SIAN
- Whitepaper: https://github.com/osailabs/SIAN/blob/main/paper/SIAN_Whitepaper.md
- Proyecto Event Horizon: https://github.com/osailabs/event-horizon
