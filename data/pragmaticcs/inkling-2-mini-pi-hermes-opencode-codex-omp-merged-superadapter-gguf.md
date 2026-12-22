# pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF

## Resumen

Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF es un repositorio de adaptadores LoRA en formato GGUF publicados por el usuario pragmaticcs, construidos sobre el modelo base thinkingmachines/Inkling-2-Mini. El repositorio no contiene pesos completos del modelo, sino una fusión ("super adapter") de cinco adaptadores LoRA especializados en distintos arneses de programación agéntica: Pi, Hermes, Codex, OpenCode y OMP, todos ellos procedentes de la colección harness-hub.

El objetivo es disponer de un único adaptador que funcione con los cinco arneses sin intercambiar checkpoints, pensado para usarse con un esfuerzo de razonamiento alto. Los adaptadores originales se aplican sobre las 96 matrices de proyección de atención (q_proj, k_proj, v_proj y o_proj) de las 24 capas físicas del modelo base, dejando intactos los expertos MoE, las puertas de bucle y la torre de visión.

La relevancia de este repositorio es de nicho: facilita el despliegue de un modelo base agéntico (arquitectura inkling2_loop, con mezcla de expertos y bucle de razonamiento) en entornos de programación asistida con llama.cpp, ofreciendo variantes de rango y precisión para ajustar el compromiso entre tamaño y capacidad. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño total de 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini (arquitectura declarada en GGUF: `inkling2_loop`; el modelo base emplea mezcla de expertos, bucle de razonamiento y torre de visión) |
| Parametros totales | No disponible (el repositorio contiene adaptadores LoRA, no pesos completos; el conteo de parámetros del modelo base no se indica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptadores en GGUF con precisión F32, BF16 y F16; variantes de rango 16, 32, 64, 96, 128 y 160 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA; `adapter.type = lora`, `adapter.lora.alpha = 2r`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo, sino que fusiona cinco adaptadores LoRA de rango 32 (alpha 64, escalado 2,0) entrenados para los arneses Pi, Hermes Agent, Codex CLI, OpenCode y omp. Todos los adaptadores actúan sobre las mismas 96 matrices de proyección de atención de las 24 capas físicas del modelo base, con formas q_proj [3072, 2304], k_proj [1024, 2304], v_proj [1024, 2304] y o_proj [2304, 3072] (24 cabezas de consulta, 8 cabezas KV, head_dim 128). Los expertos MoE, las puertas de bucle y la torre de visión no se modifican.

La fusión se realiza en float64 por matriz de proyección y consta de dos etapas descritas en la model card: primero, un equilibrado global de normas que reescala cada adaptador hacia la media geométrica de las normas de Frobenius globales (con η = 0,5 y recorte entre 0,5 y 2,0) para suavizar diferencias de norma entre ejecuciones de RL; después, una proyección al espacio núcleo sin pérdida mediante SVD delgadas de los factores concatenados (siguiendo Panariello et al., NeurIPS 2025), que construye bases ortonormales compartidas U_ref y V_ref de dimensión k_B, k_A ≤ 160 y suma las proyecciones ponderadas (peso 0,2 por adaptador). El subespacio combinado de cinco LoRA de rango 32 tiene rango máximo 160, lo que da lugar a las variantes de rango 16 a 160 disponibles. La model card está truncada en el punto de la descripción del algoritmo, por lo que no se detalla el paso final de reconstrucción.

## Capacidades

- Generación de texto orientada a tareas de programación y flujos agénticos, heredada del modelo base Inkling-2-Mini.
- Compatibilidad con cinco arneses de programación agéntica distintos (Pi, Hermes, Codex, OpenCode, omp) mediante un único adaptador, sin cambiar de checkpoint.
- Uso previsto con esfuerzo de razonamiento alto; el modelo base incluye un bucle de razonamiento y mezcla de expertos.
- Capacidades multimodales del modelo base (torre de visión) no alteradas por el adaptador, aunque no se detallan en la información disponible.
- Soporte de tool calling y flujos multi-paso: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Programación asistida con Codex CLI: el adaptador incorpora el LoRA entrenado para el arnés Codex, de modo que el modelo base puede usarse como backend local en flujos de edición y generación de código desde ese cliente sin cambiar de checkpoint.
- Agentes de terminal con OpenCode: al incluir el adaptador de OpenCode, el modelo puede desplegarse en ese entorno de programación agéntica con un único GGUF de adaptador cargado sobre el modelo base.
- Orquestación con Hermes Agent: el adaptador de Hermes permite integrar el modelo en pipelines de agentes que ejecutan tareas multi-paso con llamadas a herramientas definidas por el arnés.
- Flujos Pi y omp: los adaptadores correspondientes cubren dos arneses adicionales, lo que permite reutilizar la misma instalación local para equipos que trabajan con herramientas distintas.
- Despliegue en local con llama.cpp: al distribuirse como GGUF con precisión F16 como opción rápida por defecto, el adaptador puede cargarse en llama.cpp sobre el modelo base cuantizado para entornos de desarrollo sin GPU de datacenter.
- Ajuste de recursos en entornos con VRAM limitada: las variantes de rango 16 y 32 (aproximadamente 25,5 y 51 MiB en F32; 12,8 y 25,5 MiB en BF16/F16) permiten elegir un adaptador ultracompacto cuando el presupuesto de memoria es reducido.
- Fusión permanente en el modelo base: la variante F32 de rango 160 (unos 255 MiB) está pensada para fusionarse con `llama-export-lora` y obtener un checkpoint único sin truncamiento de rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: entre aproximadamente 12,8 MiB (rango 16 en BF16/F16) y 255 MiB (rango 160 en F32). La VRAM total de inferencia depende del modelo base Inkling-2-Mini cuantizado, cuyo tamaño no se especifica en la información disponible.
- GPU recomendadas: no disponible para el modelo base; el adaptador en sí es lo bastante pequeño para cualquier GPU que aloje el modelo base.
- GPU de consumo: no se puede confirmar qué tarjetas consumer admiten el modelo base, ya que no se indica su tamaño de parámetros ni su cuantización.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, etiqueta `llamacpp`), y fusión con el modelo base mediante `llama-export-lora` usando la variante F32. Otras opciones como vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-SuperAdapter (este repo, GGUF) | Adaptador LoRA fusionado sobre Inkling-2-Mini | No disponible (adaptador de 12,8 a 255 MiB según rango y precisión) | No disponible | apache-2.0 | GGUF en Hugging Face |
| harness-hub/Inkling-2-Mini-pi-adapted (y equivalentes hermes, codex, opencode, omp) | Adaptadores LoRA individuales, rango 32 | No disponible | No disponible | No disponible | Hugging Face (fuente de la fusión) |
| harness-hub/Qwen3.8-27B-super-adapter | Super adaptador inspirador del enfoque | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente adaptadores LoRA en GGUF; no es un modelo autónomo y requiere cargar el modelo base thinkingmachines/Inkling-2-Mini para funcionar.
- La fusión combina adaptadores entrenados para arneses distintos; la model card no aporta evaluaciones que confirmen que el rendimiento en cada arnés sea equivalente al de su adaptador individual.
- El uso está recomendado con esfuerzo de razonamiento alto; no se documenta el comportamiento con otros niveles.
- La model card está truncada en la descripción del algoritmo de fusión, por lo que faltan detalles del paso final de reconstrucción y posibles caveats asociados.
- No se especifican idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (21 de diciembre de 2026), lo que indica ausencia de validación comunitaria.
- La licencia apache-2.0 se declara para el repositorio de adaptadores; no se detalla en la información disponible la licencia del modelo base, que debe verificarse antes de uso comercial.
- Riesgo de alucinación: no disponible en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF
- Repositorio del adaptador original: https://huggingface.co/pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección de adaptadores harness-hub: https://huggingface.co/collections/harness-hub/inkling-2-mini-harness-adapters-6b123a3810ba76a518e8d6f3
- Adaptador Pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Adaptador Hermes: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Adaptador Codex: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Adaptador OpenCode: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- Adaptador OMP: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- Super adaptador de referencia: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Artículos referenciados en las etiquetas: arXiv:2106.09685 (LoRA), arXiv:2509.17786, arXiv:2502.04959, arXiv:2503.08099, arXiv:2606.07289, arXiv:2604.16826 (no se detalla su correspondencia con cada técnica en la información disponible)
