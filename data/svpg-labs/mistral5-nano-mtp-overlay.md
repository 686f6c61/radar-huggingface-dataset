# SVPG-Labs/mistral5-nano-mtp-overlay

## Resumen

SVPG-Labs/mistral5-nano-mtp-overlay es un conjunto de pesos complementarios (overlays) para decodificación especulativa sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de 95 000 millones de parámetros totales y 7000 millones activos. El repositorio lo publica SVPG-Labs y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

El paquete no es un modelo independiente: modifica únicamente el predictor de borrador (capas mtp_layers.0 y, opcionalmente, fusión de tronco EAGLE-3) del motor de inferencia chonkengine-dual-sparks. Cada token propuesto se verifica contra el modelo base sin cambios mediante coincidencia greedy exacta o muestreo de rechazo sin pérdida, de modo que la distribución de salida se preserva con una deriva KL declarada de 0.

Su relevancia radica en que mejora el rendimiento de decodificación sin coste adicional de memoria ni latencia de tronco: el overlay principal ocupa 154 MB en safetensors e incluye un mapa de vocabulario de borrador ordenado por frecuencia de 32 768 tokens, lo que permite acelerar la generación en configuraciones de dos DGX Spark con tensor parallelism 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de decodificación especulativa (MTP + fusión opcional EAGLE-3) sobre modelo base MoE NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | No disponible para el overlay; el modelo base declara 95B (nombre del checkpoint) |
| Parametros activos | No disponible para el overlay; el modelo base declara A7B (aproximadamente 7B activos) |
| Longitud de contexto | Hasta 1M en las pruebas descritas del motor (contexto del modelo base: no disponible) |
| Tipos de cuantizacion | NVFP4 4/6 (QAT con bloques de 16), BF16 para el overlay; cuantizaciones del modelo base: no disponible |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (mtp_overlay.safetensors de 154 MB y eagle3_mtp_overlay.safetensors de 211 MB) y binario int32 little-endian (frspec_32k.bin de 128 KB) |

## Arquitectura y entrenamiento

El overlay actúa sobre el predictor de borrador multi-token (MTP), que propone tokens candidatos que luego valida el modelo base. Incluye 18 tensores mtp_* ajustados finamente y un mapa mtp_id_map de tipo I32 con 32 768 entradas que define una lista corta de vocabulario de borrador ordenada por frecuencia (FR-Spec). La variante EAGLE-3 añade 4 tensores de fusión (L12, L26 y L39 hacia eagle3_fc_fuse).

El entrenamiento de la versión v3 (run_j_32k_v3) usa el objetivo ShortlistTop32MinPLossFunction, que combina aceptación de Leviathan sobre la lista corta Top-32 con min_p=0.005, aceptación esperada por fila (E_lev) para profundidades d=2 y d=4, decaimiento de pesos L2-SP hacia el MTP original, dropout residual, HSGD, desenrollado desacoplado de d=4, variación de fragmentos (chunk jitter) y QAT con NVFP4 4/6 en bloques de 16 con estimador directo, coherente con la función CUDA quantize_bf16_to_nvfp4_46. El checkpoint final es un model soup con pesos 0.40 exp2 + 0.40 exp4 + 0.20 v2.

## Capacidades

- Decodificación especulativa de múltiples tokens consecutivos (hasta profundidad 4 en las evaluaciones) con verificación exacta contra el modelo base.
- Mapa de vocabulario de borrador FR-Spec de 32 768 tokens reutilizable de forma independiente con pesos MTP originales.
- Fusión opcional de características del tronco EAGLE-3 (capas 12, 26 y 39) para hosts de mayor ancho de banda.
- Integración con cuantización NVFP4 y tensor parallelism 2 en el motor chonkengine-dual-sparks.
- Comprobación de integridad del overlay al arranque: el motor calcula el hash y rechaza la ejecución si los rangos no coinciden.
- Capacidades del modelo base (generación de texto, razonamiento, código, tool calling o multilingüismo): no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia de baja latencia en dos DGX Spark: se instala el overlay con --tp-size 2 y se obtiene un incremento medido del 6,1 % en decodificación agregada a B=1 (de 154,25 a 163,72 tok/s), sin VRAM extra.
- Despliegue a gran lote (B=8): el aumento de aceptación MTP (de 0,472 a 0,494) eleva el rendimiento total de 389,1 a 412,8 tok/s con la build Wave 2, y hasta 443 tok/s (448 de pico) con la build Wave 3.
- Investigación comparativa de métodos especulativos: la variante eagle3_mtp_overlay.safetensors permite contrastar Pure-MTP frente a EAGLE-3 en hosts de GPU única con cableado hacia fusiones de tronco.
- Generación de código y edición de código en producción: las pruebas reportan 174,0 tok/s en codegen y 208,1 tok/s en codeedit a B=1, con un 29,9 tok/s de mejora en edición de código.
- Cargas de trabajo de razonamiento matemático y automatización de infraestructura: el overlay alcanza 188,1 tok/s en matemáticas y 150,1 tok/s en tareas de infraestructura a B=1 en la evaluación pareada.
- Uso de lista corta de borrador independiente: cargando frspec_32k.bin mediante CHONKENGINE_MTP_ID_MAP se puede aplicar el mapa Top-32 a los pesos MTP stock sin desplegar el overlay completo.

## Benchmarks y rendimiento

Evaluación offline con datos retenidos (eval.eag, NVFP4 + TP=2 QAT, frspec_32k.bin v2):

| Variante | Greedy E_tok_d3 | Greedy E_tok_d4 | Aceptación T=1.0, sharp=1.5 (d0..d3) | E_lev_d2 | E_lev_d3 | B8 macro E_d3 |
|---|---:|---:|---|---:|---:|---:|
| v2 anterior (run_i_32k_v2) | 2,3740 | 2,5417 | 0,6973 / 0,5951 / 0,5365 / 0,4975 | 2,1123 | 2,3349 | 2,2276 |
| mtp_overlay.safetensors (v3) | 2,3865 (+0,0125) | 2,5606 (+0,0189) | 0,6995 / 0,5996 / 0,5421 / 0,5042 | 2,1189 | 2,3463 (+0,0114) | 2,2345 |

Prueba A/B en vivo con dos DGX Spark, TP=2, binario Wave 2, --spec auto, contexto de 1M y 3 repeticiones:

| Metrica | v2 anterior | v3 | Delta |
|---|---:|---:|---:|
| Decodificación agregada B=1 (7 tareas x 3 reps) | 154,25 tok/s | 163,72 tok/s | +9,47 tok/s (+6,1 %) |
| prose / codegen / codeedit a B=1 | 115,9 / 165,2 / 178,2 | 129,8 / 174,0 / 208,1 | +13,9 / +8,8 / +29,9 |
| infra / math a B=1 | 142,1 / 177,9 | 150,1 / 188,1 | +8,0 / +10,2 |
| Rendimiento total B=8 (T=1.0, 3 reps) | 389,1 tok/s | 412,8 tok/s | +23,7 tok/s (+6,1 %) |
| Media de tokens por paso / aceptación MTP a B=8 | 9,872 / 0,472 | 10,449 / 0,494 | +0,577 / +2,2 puntos |

Con la build Wave 3 del motor (blood-rewrite) y el mismo checkpoint v3 se reportan 166 tok/s a B=1, 214 tok/s a B=2, 307 tok/s a B=4 y 443 tok/s (448 de pico) a B=8 en dos DGX Spark con contexto de 1M, con 0 salidas inválidas en spec_check.py.

## Requisitos de hardware

- Overlay principal (154 MB): 0 MB adicionales de VRAM según la model card; 0,00 ms/paso de latencia extra de tronco.
- Variante EAGLE-3 (211 MB): añade 45 MB de pesos densos replicados por rango y aproximadamente +0,24 ms por paso de verificación de tronco en memoria unificada GB10 (273 GB/s por Spark).
- Hosts recomendados: dos DGX Spark para el overlay principal con TP=2; la variante EAGLE-3 se orienta a GPU única de mayor ancho de banda, como RTX PRO 6000.
- GPU de consumo: no disponible.
- Despliegue: servidor chonkengine-serve del repositorio totally-tim/chonkengine-dual-sparks, con variables CHONKENGINE_MTP_OVERLAY o CHONKENGINE_MTP_ID_MAP y carga automática del mtp_id_map integrado.
- Alcance de rendimiento: 163,72 tok/s a B=1 y 412,8 tok/s a B=8 en dos DGX Spark (Wave 2); hasta 443 tok/s a B=8 con Wave 3.

## Comparativa con modelos similares

| Alternativa | Relación con este overlay | Parametros | Contexto | Rendimiento comparado | Licencia |
|---|---|---|---|---|---|
| Modelo base NemoChonk-Nano-95B-A7B-Preview con pesos MTP stock | Mismo modelo sin overlay | 95B totales / A7B activos | No disponible | Inferior al overlay v3 en aceptación y tok/s según la tabla A/B | No disponible |
| EAGLE-3 con eagle3_fc_fuse | Técnica de borrador alternativa | Overlay de 211 MB | Contexto del modelo base | En v1, sin eagle3_fc_fuse se retenía el 91 % de la ganancia de aceptación en profundidad 3; EAGLE-3 añade +0,24 ms/paso | No disponible |
| Otros motores de inferencia con decodificación especulativa (vLLM, TGI) | Alternativas de despliegue | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base NemoChonk-Nano-95B-A7B-Preview y el motor chonkengine-dual-sparks para ejecutarse.
- La ganancia de rendimiento depende del motor y de la build: las cifras varían entre Wave 2 y Wave 3.
- El soporte multilingüe, contexto y capacidades del modelo base no están documentados en la información disponible.
- La licencia es la Mistral 5 Ecosystem Open-Weight License (categoría other); es necesario revisar LICENSE.md antes de cualquier uso comercial, ya que incluye requisitos de atribución.
- El uso de la variante EAGLE-3 penaliza la latencia en hosts con memoria unificada (GB10), por lo que no es la opción recomendada en dos DGX Spark.
- La evaluación se limita a 3 repeticiones y 7 tareas; la varianza entre ejecuciones no está reportada.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SVPG-Labs/mistral5-nano-mtp-overlay
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia: https://github.com/totally-tim/chonkengine-dual-sparks
