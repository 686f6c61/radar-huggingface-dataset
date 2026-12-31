# sakpung/Muse-Glimmer-1.5-30B-Mixed-NVFP4A16-FP8

## Resumen

Muse-Glimmer-1.5-30B-Mixed-NVFP4A16-FP8 es una cuantizacion mixta del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario sakpung. Se trata de un modelo denso de 30B parametros con arquitectura transformer orientada a tareas de imagen-texto a texto, conversacional y multilingue (ingles, coreano y otros idiomas). El objetivo de esta publicacion no es entrenar un modelo nuevo, sino ofrecer un empaquetado optimizado para GPUs de consumo con cuantizacion hibrida NVFP4/FP8 y un draft model de decodificacion especulativa que acelera la inferencia.

La propuesta tecnica se apoya en tres piezas: pesos cuantizados en un formato propietario `.sakp` con atencion FP8 E4M3 en 12 capas sensibles y MLP en NVFP4 E2M1, un runtime propio (SAKPUNG) con kernels nativos para las arquitecturas `sm_120a`, `sm_89` y `sm_86`, y un draft model DFlash-2 "Mega-QAT" ajustado de forma on-policy durante 20.000 pasos. Segun los datos del autor, esta combinacion permite ejecutar el modelo en 12 GB, 16 GB, 24 GB y 32 GB de VRAM con resultados de rendimiento medidos en RTX 5090, 4090 y 5080.

El interes para desarrolladores e investigadores reside en que demuestra un caso real de cuantizacion hibrida con preservacion de capas sensibles, decodificacion especulativa propia y optimizacion de memoria KV, algo que puede inspirar pipelines de despliegue de modelos multimodales en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (30B); 52 capas con atencion y MLP. La model card menciona 12 capas sensibles (L0-L3, L12-L15, L48-L51) y 40 capas restantes |
| Parametros totales | 30B (dense) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; la model card indica 902.080 tokens de KV BF16 en RTX 5090 y 161.408 en 16 GB, pero no fija la ventana maxima nominal |
| Tipos de cuantizacion | Mixed NVFP4A16-FP8 (HybNV4): FP8 E4M3 en atencion de 12 capas y en K/V de las otras 40; NVFP4 E2M1 en MLP; embeddings, normas y KV en BF16. Tambien incluye drafter DFlash-2 en NVFP4 |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `.sakp` (formato propietario SAKPUNG1) y safetensors (vision encoder BF16) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un transformer denso de 30B. La publicacion de sakpung no entrena desde cero: parte de `meta-models/Muse-Glimmer-1.5-30B` y de una variante "DERISKED" de Blackfrost-Research, y aplica una cuantizacion post-entrenamiento selectiva. Concretamente, preserva en FP8 E4M3 toda la atencion (Q, Gate, K, V, O) de 12 capas identificadas como sensibles (L0-L3, L12-L15 y L48-L51) y las K/V de las 40 capas restantes, mientras comprime los MLP a NVFP4 E2M1 con activaciones A16. Embeddings, normas y cache KV se mantienen en BF16, lo que busca minimizar la perdida de calidad.

Ademas, el autor menciona un ajuste conductual denominado "F70" orientado a empujar al modelo a no abandonar tareas, a hacer llamadas multi-paso a herramientas y a mejorar la fiabilidad en busqueda web. Este ajuste se ha fusionado directamente en los pesos del cuerpo, sin sobrecarga LoRA en runtime. Para la decodificacion especulativa se entrena un draft model DFlash-2 (22 dominios, 20.000 pasos, 1:1 on-policy) cuantizado en NVFP4. La model card reporta que 11 de 12 evaluaciones conductuales pasan, con 4/4 en "persistencia" y 4/4 en busqueda web.

## Capacidades

- Generacion de texto conversacional con soporte multimodal de entrada de imagen y texto (pipeline `image-text-to-text`).
- Vision: el encoder ViT puede cargarse en BF16 con streaming fuera de VRAM (la model card indica 3,58 GiB adicionales y 0 MiB de VRAM en modo streaming).
- Soporte de tool calling y llamadas multi-paso a funciones.
- Capacidad de busqueda web y uso de herramientas (segun el ajuste conductual F70).
- Razonamiento multi-turno y multi-paso.
- Multilingue: ingles, coreano y otros idiomas.
- Decodificacion especulativa integrada (drafter DFlash-2) para aceleracion en `c=1`.
- Cache KV en BF16 de gran capacidad: hasta 902.080 tokens en RTX 5090 y 161.408 en 16 GB.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto muy largo (hasta 902.080 tokens de KV en 5090 y 161.408 en 16 GB), lo que facilita mantener historiales extensos sin reentrenamiento.
- Asistentes con vision en escritorio: analisis de capturas de pantalla o imagenes en aplicaciones de consumo, gracias al pipeline `image-text-to-text` y al vision encoder con streaming que no consume VRAM adicional.
- Agentes de codigo en pipelines CI/CD: uso de tool calling y multi-step reasoning para editar codigo, ejecutar tests y consultar documentacion; la model card reporta 34,3 tok/s en tareas de codigo en RTX 5080.
- Busqueda web asistida en produccion: el ajuste F70 incluye evaluaciones de fiabilidad en busqueda web (4/4), adecuado para agentes que decidetan cuandos y que consultan.
- Despliegue en hardware de gama media: ejecucion en 12 GB o 16 GB de VRAM con cuantizacion mixta y cache KV en host, util para prototipos en RTX 4070, 4060 Ti o 5080.
- Evaluacion de cuantizacion: caso de investigacion para comparar perdida de calidad entre FP8, NVFP4 y BF16 en capas sensibles de atencion frente a MLP.
- Servidores de inferencia con batching: `c=16` reportado en RTX 4090 con 625,4 tok/s, adecuado para entornos con muchas consultas concurrentes.

## Benchmarks y rendimiento

La model card no reporta puntuaciones academicas (MMLU, HumanEval, GSM8K, etc.). Si publica mediciones de rendimiento en `tok/s` para distintas GPUs.

| GPU y perfil | VRAM pico | Cache KV BF16 | `c=1` medido (`tok/s`) | Proyeccion PCIe 5.0 x16 |
|---|---|---|---|---|
| RTX 5090 (400 W) | 29,74 GiB | 902.080 VRAM | 252,58 (T=0) / 226,52 (T=0,35) | N/A (VRAM completa) |
| RTX 4090 stock (`sm_89`) | 23,14 GiB | ~220K+ VRAM / 1M host | 196,4 (`c=16`: 625,4) | N/A |
| RTX 5080 escritorio real (N=15, Gen5 x8) | 14,80 GiB | 161.408 (8K V + 153K H) | 21,69 (T=0) / 19,91 (T=0,35); codigo 34,30 | ~54-58 tok/s |
| RTX 5080 escritorio real (N=14, KO-384) | 15,22 GiB | 161.408 | 24,13 (prosa tecnica 27,93) | ~58-62 tok/s |
| Headless 16 GB (N=12, 28,51 GB/s x8) | 15,09 GiB | 161.408 | 37,67 (T=0) / 32,35 (T=0,35) | ~68-76 tok/s |
| Headless 12 GB (N=30, 28,51 GB/s x8) | 11,24 GiB | 80.704 (4K V + 76K H) | 15,86 (T=0) | ~31-33 tok/s |

## Requisitos de hardware

- VRAM estimada: 16,87 GiB para los pesos del target, 1,97 GiB para el drafter y ~3,58 GiB adicionales para el vision encoder en BF16 (opcional, con streaming fuera de VRAM).
- GPU recomendadas:
  - RTX 5090 (32 GB, `sm_120a`): maxima velocidad, 252,58 tok/s a `c=1`.
  - RTX 4090 (24 GB, `sm_89`): 196,4 tok/s a `c=1` y 625,4 tok/s con `c=16`.
  - RTX 3090 (24 GB, `sm_86`): se menciona soporte nativo con FP8 por software y `0-spill`, aunque la propia model card indica que falta verificacion en placa viva.
  - RTX 5080, 5070 Ti, 4080, 4070 Ti Super, 4060 Ti (16 GB): ejecucion con cache KV en host (161.408 tokens BF16).
  - RTX 5070 y 4070 (12 GB): ejecucion con perfil N=30-32, 80.704 tokens de KV y 15,86 tok/s.
- Cabe en GPU de consumo: si, en toda la gama desde 12 GB (RTX 5070, 4070, 3060) hasta 32 GB (RTX 5090).
- Opciones de despliegue: runtime propietario SAKPUNG (`v0.3.0`, disponible en `github.com/sakpung-dev/sakpung-muse`, con binarios Windows x64 CUDA para `sm120a`, `sm89`, `sm86`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el formato `.sakp` es propietario.
- Latencia y throughput: 252,6 tok/s en RTX 5090, 196,4 tok/s en 4090, 21,7 tok/s en 5080 escritorio real (34,3 en codigo) y 15,9 tok/s en GPU de 12 GB sobre PCIe 5.0 x8.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparativa directa y verificable con modelos de la misma categoria. Si se comparan caracteristicas generales:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Mixed-NVFP4A16-FP8 (sakpung) | 30B dense | No disponible nominal | Apache-2.0 | `.sakp`, safetensors (vision) | 0 descargas, 0 likes en el momento de la consulta |
| Muse-Glimmer-1.5-30B (base meta-models) | 30B dense | No disponible | No disponible | No disponible | Referenciado como base_model |
| Muse-Glimmer-1.5-30B-DERISKED (Blackfrost-Research) | 30B dense | No disponible | No disponible | No disponible | Referenciado como base_model |

No hay informacion publicada en la model card sobre otros modelos comparables con benchmarks medidos.

## Limitaciones y advertencias

- Ausencia de benchmarks academicos: no se publican resultados de MMLU, HumanEval, GSM8K ni evaluaciones estandar, solo mediciones de rendimiento.
- Formato y runtime propietarios: los pesos en `.sakp` requieren el runtime SAKPUNG; no hay evidencia de soporte en ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Verificacion incompleta: la model card reconoce que la ejecucion en RTX 3090 (`sm_86`) esta pendiente de verificacion "en placa viva", aunque se hayan validado la paridad matematica y el build sin spill.
- Dependencia de la decodificacion especulativa: los picos de rendimiento (p. ej. 196,4 tok/s en 4090 frente a 44,6 tok/s sin drafter) asumen el draft model DFlash-2; sin el, el rendimiento cae aproximadamente 4,4x.
- Cache KV en host: en configuraciones de 12 GB y 16 GB parte del KV reside en RAM host, con impacto dependiente del ancho de banda PCIe (las cifras en PCIe x8 caen hasta 21,7 tok/s en escritorio).
- Riesgo de alucinacion: no se ofrece informacion sobre evaluaciones de robustez, sesgos ni tasas de alucinacion; dado que el autor menciona un ajuste conductual F70, conviene validar estos aspectos en el dominio de despliegue.
- Sesgos: no hay informacion sobre sesgos de genero, raza o idioma en la model card.
- Limitaciones de idioma: la model card lista ingles, coreano y "multilingue" sin especificar el resto de idiomas; no se garantiza cobertura de espanol.
- Reputacion y adopcion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-23) y la verificacion comunitaria es nula.
- Licencia Apache-2.0: permite uso comercial, pero los pesos base y el runtime tienen origenes distintos que conviene revisar por separado antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sakpung/Muse-Glimmer-1.5-30B-Mixed-NVFP4A16-FP8
- Repositorio del runtime: https://github.com/sakpung-dev/sakpung-muse
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (sin URL directa en la informacion disponible)
- Variante DERISKED: Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED (sin URL directa en la informacion disponible)
