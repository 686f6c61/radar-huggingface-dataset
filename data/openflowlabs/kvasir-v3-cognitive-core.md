# OpenFlowLabs/kvasir-v3-cognitive-core

## Resumen

Kvasir v3 Cognitive Core es una especificación abierta de arquitectura de preentrenamiento publicada por OpenFlowLabs en Hugging Face. No se trata de un modelo entrenado con pesos listos para producción: el propio repositorio se declara explícitamente como una RFC de arquitectura en progreso, sin checkpoints de producción. Su propuesta es un núcleo cognitivo de entre 0,35B y 1,2B parámetros que prioriza circuitos de razonamiento, aprendizaje en contexto y abstención epistémica calibrada, externalizando el conocimiento estático en cartuchos desmontables `.engram`, recuperación y herramientas.

La arquitectura combina atención híbrida local/global en proporción 3:1, bloques MoE dispersos con router sin pérdida auxiliar de balanceo, y optimización ortogonal mediante marcos isométricos Haar-Stiefel (`crystal_mup`) junto con `NorMuon`/`8-bit Muon`. Un objetivo central es que el entrenamiento quepa en GPUs de 16-24 GB (L4, T4, consumo, Apple Silicon), con VRAM estimada de 4,6-10,4 GB según perfil, para facilitar la participación de investigadores independientes y de cómputo descentralizado vía OpenWALDO.

Su relevancia actual es metodológica: publica recibos empíricos verificables (36/36 ejecuciones públicas, 44 ejecuciones de ablación de profundidad) sobre colapso de rango espectral, retención de rango en `o_proj` y crecimiento progresivo de profundidad, separando de forma explícita lo ya verificado de lo que queda por ejecutar en las fases C0/C1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida local/global 3:1 (SSSL: SWA + Global MLA `d_c=512, d_r=64`), MoE disperso con router top-2 y aux-loss-free load balancing, Value Residuals, QK-Norm, RoPE, rms_norm sin plegar |
| Parametros totales | 350M-1,2B según perfil (CC-150M: 155M; CC-350M: 350M; CC-600M: 600M; CC-1,0B: 1,00B) |
| Parametros activos | CC-600M: 220M activos (16Q/4KV, capa L0 densa + 15 capas MoE con 16 expertos enrutados top-2 y 1 compartido); CC-1,0B tras InfiGrow: ~0,33B activos |
| Longitud de contexto | No disponible (las estimaciones de VRAM usan `seq=2048`) |
| Tipos de cuantizacion | No disponible (se menciona entrenamiento con 8-bit Muon y FP8 en L4, no cuantización de inferencia) |
| Idiomas soportados | Inglés, alemán, francés y romanche (en, de, fr, rm) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (no hay checkpoints de producción publicados) |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro perfiles de tamaño con proyecciones alineadas a 256 y una relación `d_model / n_layers` entre 57 y 64: `CC-150M` denso (12L, d=768), `CC-350M` denso o `MoR-3×` (18L, d=1024 o 6L con R=3), `CC-600M` MoE disperso (16L, d=1024, 16 cabezas Q y 4 KV, capa L0 densa y 15 capas MoE) y `CC-1,0B` denso tras crecimiento (24L, d=1536). El perfil principal es `CC-600M`, con 600M parámetros totales, 220M activos y 168M adicionales en el banco Engram 0, escalable a 24 capas y ~0,9B-1,2B mediante `InfiGrow`. Se aplica un 15% de dropout del banco Engram 0 desde el paso 0 y una calibración epistémica con triple puntuación: +1 para respuesta fundamentada correcta, 0 para abstención calibrada o `[LOOKUP]` y -2 para confabulación segura.

El entrenamiento propuesto sustituye AdamW plano por `crystal_mup`: marcos isométricos Haar-Stiefel, SwiGLU con `up ⊥ gate`, decorrelación MoE simétrica de Löwdin, escalado de profundidad `1/√(2L)` y `μP` con `lr_out = lr/√(2L)`, acompañado de actualizaciones de momento ortogonalizadas (`NorMuon`/`8-bit Muon` con Polar Express) y router con sesgo sin pérdida auxiliar. Los recibos públicos incluyen la corrección del colapso de rango de `o_proj` en 44 ejecuciones (0,60B MoE, 75,56M denso y 168,51M MoE; -72% de colapso corregido y -0,214 nats en validación pública), retención espectral de +20,8%-22,0% en `o_proj` tras 1.000 pasos con `lr=1e-3` en 36/36 ejecuciones Iso-FLOP sobre FineWeb-Edu/WikiText-103 (BPB medio de 2,0429 ± 0,0100 para `crystal_mup`, mejor semilla 2,0316), y crecimiento progresivo de profundidad `InfiGrow` con `m=4` verificado en la Kill-Test K2 (Δ = -0,074 BPB, ~20% de ahorro de cómputo). Un diagnóstico de entropía del router mostró `H_norm_last` de 0,916/0,915 en dos semillas pero 0,527 en la semilla 101, lo que motivó hacer obligatorio el sesgo de router sin pérdida auxiliar antes de ejecuciones MoE a gran escala. La política de datos restringe los troncos de producción a corpus CC0, dominio público, CC-BY, Apache-2.0, MIT o BSD, con cuarentena estricta de material CC-BY-NC como Nemotron-ClimbMix.

## Capacidades

- Generación de texto y razonamiento en el núcleo cognitivo, con énfasis en circuitos de razonamiento y aprendizaje en contexto.
- Código y sintaxis formal, según la tesis de diseño del núcleo.
- Procesamiento de entrada multilingüe ruidosa en inglés, alemán, francés y romanche.
- Abstención epistémica calibrada: el modelo está diseñado para reconocer cuándo no sabe y emitir `[LOOKUP]` en lugar de confabular.
- Externalización de conocimiento mediante cartuchos `.engram` desmontables, recuperación y herramientas.
- Capacidad prevista de tool calling y agentes mediante la capa de herramientas y recuperación, aunque no hay implementación verificada publicada.
- Modo de razonamiento multi-paso previsto en la especificación, sin pesos entrenados que lo demuestren.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Investigación en arquitecturas de preentrenamiento de bajo presupuesto: el perfil `CC-150M` sirve como banco de ablaciones rápido en GPUs T4/L4 o de consumo para comparar `crystal_mup` frente a AdamW con VRAM de 2,3-2,9 GB.
- Entrenamiento distribuido y descentralizado: los perfiles de 4,6-10,4 GB de VRAM permiten que contribuyentes independientes agrupen cómputo vía OpenWALDO sin clústeres multi-nodo H100.
- Sistemas de atención al cliente con abstención calibrada: el diseño de triple puntuación epistémica (+1/0/-2) y la emisión de `[LOOKUP]` permiten derivar consultas no cubiertas a recuperación o a un humano en lugar de responder con confabulaciones.
- Asistentes multilingües para entornos con ruido de entrada en inglés, alemán, francés y romanche, aprovechando el entrenamiento previsto sobre entrada multilingüe ruidosa.
- Generación y asistencia de código en pipelines de desarrollo: el núcleo dedica capacidad a sintaxis formal y código, aunque no hay pesos ni evaluación publicada que lo confirme.
- Externalización de conocimiento de dominio mediante cartuchos `.engram`: permite intercambiar bases de conocimiento sin reentrenar el tronco, manteniendo los bancos Engram anclados durante el crecimiento con `InfiGrow`.
- Evaluación de optimizadores ortogonales y escalado `μP` en profundidad: los recibos de 36/36 y 44 ejecuciones sirven como referencia reproducible para otros grupos que entrenen modelos de 75M-600M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos empíricos publicados son métricas de entrenamiento y geometría espectral:

| Experimento | Configuración | Resultado |
|---|---|---|
| Colapso de rango `depth_scale × AdamW` | 44 ejecuciones (0,60B MoE, 75,56M denso, 168,51M MoE) | -72% de colapso de rango corregido; -0,214 nats en validación pública |
| Retención espectral Haar-Stiefel | 36/36 ejecuciones Iso-FLOP, FineWeb-Edu/WikiText-103, 1.000 pasos, `lr=1e-3` | +20,8%-22,0% de rango en `o_proj`; BPB medio `crystal_mup` 2,0429 ± 0,0100; mejor semilla 2,0316 |
| Entropía del router | Stage P1 `v2` sin pérdida de balanceo | `H_norm_last` 0,916/0,915 en dos semillas; 0,527 en semilla 101 |
| `InfiGrow` apilado de profundidad | `m=4`, Kill-Test K2 | Δ = -0,074 BPB; ~20% de ahorro de cómputo |

## Requisitos de hardware

- VRAM estimada de entrenamiento con `8-bit Muon + CCE` y `seq=2048`: 2,3-2,9 GB para `CC-150M`, 3,4-4,7 GB para `CC-350M`, 4,6-6,8 GB para `CC-600M` y 6,7-10,4 GB para `CC-1,0B`.
- GPUs objetivo declaradas: L4 y T4 de 16-24 GB, GPUs de consumo y Apple Silicon; se menciona FP8 en L4 y `Liger-Kernel`/Apple CCE como optimizaciones de memoria.
- No se declaran requisitos de VRAM para inferencia ni GPUs de datacenter (A100, H100) como objetivo.
- Opciones de despliegue: no disponible; no hay checkpoints publicados que puedan servirse con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no hay pesos entrenados ni resultados de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría. A nivel de especificación, los perfiles de 350M-1,2B con MoE disperso y contexto de entrenamiento de 2048 tokens son comparables en escala a modelos pequeños densos y MoE de la familia de 0,5B-1B, pero la ausencia de evaluación impide establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos de producción: es una RFC de arquitectura en progreso y no puede usarse para inferencia.
- Los benchmarks de modelo no existen; solo hay métricas de entrenamiento y geometría espectral.
- El diagnóstico de entropía del router mostró colapso en la semilla 101 (`H_norm_last = 0,527`), por lo que el balanceo sin pérdida auxiliar es obligatorio antes de ejecuciones MoE a gran escala.
- La longitud de contexto no está especificada; las estimaciones de memoria asumen `seq=2048`.
- El alcance multilingüe se limita a inglés, alemán, francés y romanche; no hay cobertura declarada de español.
- La licencia Apache-2.0 permite uso comercial, pero la política de datos restringe los troncos de producción a corpus permisivos y excluye material CC-BY-NC como Nemotron-ClimbMix.
- Las capacidades de tool calling, agentes y razonamiento multi-paso son objetivos de diseño sin implementación verificada publicada.
- El riesgo de alucinación se aborda mediante diseño de abstención calibrada, pero no hay evidencia empírica publicada de su eficacia en un modelo entrenado.
- El proyecto depende de cómputo aportado por la comunidad vía OpenWALDO, por lo que los plazos de las fases C0/C1 no están garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenFlowLabs/kvasir-v3-cognitive-core
- Paper de geometría Step-0 (Seed Crystal): https://huggingface.co/spaces/OpenFlowLabs/seed-crystal-paper
- Código y recibos públicos (36/36 ejecuciones): https://huggingface.co/datasets/OpenFlowLabs/seed-crystal-benchmark
- Artículo técnico: https://wegmueller.it/blog/seed-crystal-step0-geometry/
- Discusión y agrupación de cómputo: https://huggingface.co/OpenFlowLabs/kvasir-v3-cognitive-core/discussions
