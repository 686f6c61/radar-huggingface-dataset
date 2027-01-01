# testingusera1/River-1-Base

## Resumen

River-1 Base es un modelo de fundación de tipo Mixture-of-Experts (MoE) con 2,66 billones de parámetros totales y 52,8 mil millones de parámetros activos por token (una dispersión de 50,4×), desarrollado por el usuario testingusera1 en el Hub de Hugging Face y distribuido bajo la licencia River-1 Open Model License. Se trata de un checkpoint base preentrenado, no ajustado para instrucciones ni para conversación, entrenado sobre 15,42 billones de tokens y con una ventana de contexto nativa de 1.048.576 tokens.

El modelo combina 62 capas con atención local con ventana deslizante de 2048 tokens (46 capas, GQA con 64 cabezas Q y 16 cabezas KV) y atención global MLA proyectada (16 capas, con ventana completa). Su innovación principal radica en la memoria condicional "Engram" en las capas 1 y 30, un mecanismo de n-gramas de hasta 4 tokens con tablas hasheadas mediante SplitMix64, y en una topología residual de cuatro flujos (DS-mHC) con normalización Sinkhorn de 20 iteraciones.

La relevancia actual de River-1 Base reside en su contrato numérico de evaluación, que aplica NVFP4 y MXFP8 de forma selectiva a las proyecciones densas y a los expertos enrutados, lo que permite servir un modelo de 2,66T con un footprint de pesos empaquetados de aproximadamente 1,88 TB en HBM más las tablas Engram (469,3 GB) residentes en DRAM del host. Es un caso de referencia para arquitecturas MoE de ultra-escala con contexto de un millón de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (SWA + MLA), DS-mHC de 4 flujos y memoria condicional Engram |
| Parametros totales | 2,66 T (2.661.500.656.025 según metadatos del Hub) |
| Parametros activos | 52,8 B por token (50,4× de dispersión) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | NVFP4 (E2M1, bloques de 16, escalas E4M3) y MXFP8 (E4M3, bloques de 32, escalas E8M0) en el contrato de evaluación; pesos almacenados en BF16 (FP32 en controladores DS-mHC, sesgos de router y router de capa 0) |
| Idiomas soportados | no disponible |
| Licencia | river-1-open-model-license (etiqueta `license: other`) |
| Formato de pesos | safetensors (254 shards, 4.957,64 GiB / 5,32 TB), BF16 con FP32 en componentes selectos |

## Arquitectura y entrenamiento

River-1 Base es un transformer MoE de 62 capas con 8.192 de dimensión oculta. La atención se reparte entre 46 capas locales con GQA (64 cabezas Q, 16 KV, `head_dim=128`), ventana deslizante de 2048 y RoPE parcial sobre pares adyacentes (`rotary_dim=64`, `theta=10000`), y 16 capas globales con MLA proyectada (`latent=512`, 64 cabezas Q, 32 cabezas KV proyectadas, `head_dim=128`), sin posición (NoPE) y SSMax recortado. Cada cuarta capa, más la capa 61, es global. Incluye RMSNorm sobre QK (`eps=1e-6`), `qk_mult=1.3`, atención autoexcluyente, puerta por cabeza `2 * sigmoid`, convoluciones causales de 4 taps sobre K local, latente MLA, salida de atención y salida del MLP, y RMSNorm con puerta (rango 128) en embedding, atención, MLP y readout.

El bloque MoE usa un latente de 4.096, 1.536 expertos enrutados con `top-16` e `intermediate=2048`, más 2 expertos compartidos con `intermediate=4096`. El router emplea sesgo balanceado por cuantiles y combinación sigmoide sin sesgo con suma 2,5. Las capas 1 y 30 incorporan módulos Engram de `max_ngram=4`, 8 cabezas y `dim=160`, con aproximadamente 733,3 millones de filas por capa hasheadas mediante `engram.json` (SplitMix64) y puerta suave. El vocabulario es de 128.256 tokens (`BOS=128000`, `EOS=128001`).

El entrenamiento cubrió 15,42 T de tokens en modalidad de preentrenamiento puro. No se han publicado detalles en la información disponible sobre composición del dataset, RLHF, DPO ni otros procesos de alineamiento, ni sobre si hubo fases de ajuste supervisado. El checkpoint se distribuye en BF16 con 254 shards; el contrato numérico de evaluación (`numerical_contract` en `config.json`) aplica NVFP4 a proyecciones densas elegibles (`fan_in` y `fan_out` múltiplos de 512) y a `w_gate`/`w_up` de expertos enrutados en las capas 0 a 50, MXFP8 a `w_down` en todas las capas y a expertos de las capas 51 a 61, y BF16 a MLA global, routers, puertas de atención, normas con puerta, tablas Engram, embeddings y LM head (logits finales en FP32).

## Capacidades

- Generación de texto y complementación de documentos y código, en modo base (no instructivo).
- Contexto nativo de 1.048.576 tokens, adecuado para tareas de contexto largo.
- Razonamiento y matemáticas heredados del preentrenamiento, sin ajuste específico demostrado.
- Soporte de tool calling y function calling: no disponible (modelo base, no ajustado).
- Soporte de agentes y razonamiento multi-paso: no disponible por diseño de checkpoint base.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Memoria condicional Engram basada en n-gramas de hasta 4 tokens con hashing SplitMix64, útil para recuperación de memorias de secuencia.
- Convoluciones cortas causales de 4 taps y topología residual DS-mHC de 4 flujos con normalización Sinkhorn.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Complementación de documentos largos: con 1M de tokens de contexto, el modelo puede procesar libros técnicos completos o expedientes extensos en una sola pasada para generar continuaciones coherentes con el material previo, sin fragmentación.
- Generación de código a gran escala: al ser un checkpoint base, encaja en pipelines de completado de código donde se alimenta un repositorio entero como contexto y se pide la continuación de un fichero, aprovechando la ventana de 1M para incluir dependencias y tests.
- Investigación sobre arquitecturas MoE: el checkpoint sirve como referencia reproducible para estudiar el efecto de la dispersión 50,4×, los expertos compartidos y las convoluciones cortas sobre la perplejidad en distintas longitudes de contexto.
- Evaluación de contratos numéricos de baja precisión: el `numerical_contract` con NVFP4 y MXFP8 permite validar metodologías de cuantificación selectiva por capa y por tipo de proyección en un modelo de escala frontier.
- Estudio de memoria condicional con n-gramas: los módulos Engram de las capas 1 y 30 son un banco de pruebas para investigar recuperación de memorias de secuencia y su impacto en tareas de copia y recuperación de contexto largo.
- Servido distribuido con offload de tablas: la separación entre tablas Engram en DRAM del host (469,3 GB) y pesos en HBM (aproximadamente 1,88 TB en NVFP4/MXFP8 con EP16) sirve de patrón para diseñar despliegues de modelos de ultra-escala en clústeres multi-nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en BF16 ocupa 5,32 TB en disco; en el contrato numérico NVFP4/MXFP8 los pesos empaquetados (incluidas escalas) suman aproximadamente 1,88 TB en HBM, más aproximadamente 469,3 GB de tablas Engram residentes en DRAM del host.
- GPU recomendadas: no se especifican GPUs concretas; por escala, requiere clústeres con EP16 y GPUs de centro de datos de gran memoria (A100 80 GB, H100 80/141 GB o equivalentes) repartidas entre nodos.
- Cabe en GPU de consumo: no, en ninguna configuración; ni siquiera una cuantización agresiva permitiría reducir un modelo de 2,66T a la memoria de una RTX 4090 (24 GB) o similar.
- Opciones de despliegue: implementación de referencia en `transformers` con `trust_remote_code=True` y `device_map="auto"` (no recomendada para servido real, según la propia model card); para producción se recomienda sharding a lo largo de dimensiones de experto y tensor, con las tablas Engram en CPU DRAM y los pesos restantes en HBM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| River-1 Base | 2,66 T / 52,8 B (50,4× dispersión) | 1.048.576 | river-1-open-model-license | No disponible | Hugging Face (testingusera1/River-1-Base) |
| Alternativas de la misma categoría (MoE de escala frontier con contexto de 1M) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificables de modelos comparables en la información proporcionada, por lo que no se incluye una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint base: no está ajustado para instrucciones ni para conversación; usarlo como asistente requiere prompts de completado de documento o código y, muy probablemente, ajuste posterior.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa pública de sus capacidades.
- Sesgos conocidos: no disponibles en la información del repositorio.
- Riesgo de alucinación: no cuantificado; en un modelo base sin ajuste de alineamiento, la generación puede derivar en contenido inventado sin señales de abstención.
- Idiomas soportados: no disponibles; no hay garantía de cobertura multilingüe.
- Restricciones de licencia: la River-1 Open Model License se etiqueta como `license: other` en el Hub; no están detallados los términos de uso comercial ni las restricciones en la información disponible, por lo que es imprescindible revisar el fichero LICENSE antes de cualquier despliegue comercial.
- Requisitos de memoria muy elevados: aproximadamente 1,88 TB en HBM más 469,3 GB de DRAM del host, lo que excluye cualquier despliegue en una sola máquina de consumo.
- Formato de pesos peculiar: las matrices lineales están en layout `[in, out]` (y `[E, in, out]`) salvo las proyecciones DS-mHC en `[out, in]`; herramientas que asuman otro layout pueden producir resultados incorrectos.
- Las proyecciones de experto individuales y las tablas Engram son tensores únicos de safetensors (aproximadamente 24,0 GiB y 218,6 GiB por shard respectivamente), lo que dificulta el sharding y obliga a repartir a lo largo de dimensiones de experto y tensor.
- La decodificación incremental exige caché de KV acotada a 2048 en capas locales y completa en globales, así como los 3 últimos tokens para las convoluciones cortas y los 3 últimos IDs de token para el hashing Engram (`River1Cache`).
- La implementación de referencia requiere `tanh` aproximado en BF16 (`tanh_bf16.npz`) salvo que se active `allow_approx_tanh=True` o `set_eval_numerics(False)`, una dependencia numérica que puede afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/testingusera1/River-1-Base
- Paper, blog y repositorio adicionales: no disponibles en la información proporcionada.
