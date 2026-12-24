# pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter

## Resumen

Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter es un adaptador LoRA fusionado (formato PEFT) creado por el usuario pragmaticcs que combina en un único checkpoint cinco adaptadores especializados en "harnesses" de programación agéntica: Pi, Hermes Agent, Codex CLI, OpenCode y omp. El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con atención híbrida (capas de atención completa QSA alternadas con capas Gated DeltaNet de atención lineal) y torre de visión.

El problema que resuelve es la fragmentación de checkpoints: en lugar de intercambiar adaptadores según la herramienta de codificación agéntica que se esté usando, este adaptador único busca mantener el rendimiento en los cinco harnesses simultáneamente. Todos los adaptadores de origen se entrenaron con effort de razonamiento "xhigh" y atacan exactamente las mismas 40 matrices de proyección de atención completa, dejando intactos los expertos MoE, las capas Gated DeltaNet y la torre de visión.

Es relevante por su enfoque técnico de fusión: proyección en espacio núcleo sin pérdida mediante SVD sobre los factores concatenados, con variantes exportadas en rangos de 32 a 160 y almacenamiento en float32. El repositorio ocupa 0,4 GB y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/PEFT sobre transformer MoE híbrido Qwen4-35B-A3B (atención completa QSA + Gated DeltaNet lineal + torre de visión) |
| Parametros totales | No disponible para el adaptador; modelo base: 35B (nomenclatura) |
| Parametros activos | No disponible (modelo base MoE, designación A3B: ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en float32; cuantización aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT safetensors (lora), con variantes r32/r64/r96/r128/r160 en float32 |

## Arquitectura y entrenamiento

El adaptador se compone de la fusión de cinco LoRAs de rango 32 y alpha 64 (escalado 2.0), uno por harness: pi, Hermes Agent, Codex CLI, OpenCode y omp, todos del autor harness-hub con etiqueta "adapted-xhigh-preview". Cada adaptación cubre las 40 proyecciones de atención completa de las capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39 (q_proj, k_proj, v_proj, o_proj). Las formas objetivo sobre Qwen4-35B-A3B son q_proj [8192, 2048] con Q + output gate, k_proj y v_proj [512, 2048] con GQA 8:1, head_dim 256, 16 cabezas de query y 2 KV, y o_proj [2048, 4096].

La fusión se realiza en float64 con escalado simétrico de factores (sqrt(alpha/r) en B y A), seguido de una proyección en espacio núcleo sin pérdida según Panariello et al. (NeurIPS 2025): se concatenan los factores escalados y se calcula un SVD truncado reteniendo valores singulares superiores a 1e-12 × σ_max, obteniendo bases ortonormales compartidas Q_B y Q_A y matrices núcleo M_t de hasta 160×160. El rango máximo combinado es 5 × 32 = 160. Los checkpoints exportados usan lora_alpha = r (scaling 1.0), sin rsLoRA, DoRA ni dropout, y las variantes con rango inferior recurren a Compresión de Matriz de Mínimo Rango (CtM) más "SWUDI-A" para denoising; cuando el rango efectivo tras SWUDI-A baja de r, los factores se rellenan con ceros a las formas exactas [d_out, r] y [r, d_in].

## Capacidades

- Generación de texto orientada a tareas de programación agéntica (harness-aware), con adaptación específica a los patrones de llamada y formato de Pi, Hermes Agent, Codex CLI, OpenCode y omp.
- Razonamiento con effort "xhigh" (el autor recomienda usarlo así); el modelo base incorpora capacidades de think.
- Uso de herramientas y razonamiento agéntico multi-paso, al heredar las capacidades del modelo base y potenciarlas en los protocolos de los harnesses.
- Capacidades multilingües del modelo base: no disponible en detalle (idiomas no declarados en el repo del adaptador).
- Capacidades de visión del modelo base: la torre de visión no se modifica, aunque no se detallan las tareas visuales soportadas.
- No es un modelo autónomo: requiere cargar Qwen/Qwen4-35B-A3B y aplicar el adaptador (o fusionarlo) en runtime.

## Casos de uso

- Agentes de codificación en terminal: el adaptador mantiene coherencia con el protocolo de tool calling de Codex CLI, OpenCode, omp, Pi y Hermes, evitando cambiar de checkpoint según la CLI empleada en cada pipeline.
- Integración en pipelines de CI/CD con revisión automática de código: al modelar varios harnesses a la vez, funciona como revisor agéntico invocado desde distintas herramientas del repositorio.
- Asistentes IDE multi-herramienta: un servicio compartido puede atender a varios agentes sin recargar adaptadores, con una sola instancia de modelo servida con soporte de LoRA (vLLM).
- Investigación sobre fusion de adaptadores: las cinco variantes de rango (32 a 160) permiten estudiar el compromiso entre huella de memoria (26,3 a 131,3 MiB en float32) y retención del subespacio.
- Despliegue con límite de rango: la variante r32 encaja directamente en configuraciones vLLM con --max-lora-rank 32 por defecto, útil cuando la infraestructura no admite rangos mayores.
- Evaluación de modelos agénticos comparando harnesses: permite medir el rendimiento de un mismo checkpoint frente a los cinco entornos de programación con los que fue entrenado.
- Prototipado de asistentes de código en entornos con MoE: al no tocar expertos ni capas Gated DeltaNet, conserva el coste computacional por token del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,4 GB de repositorio (variantes individuales de 26,3 a 131,3 MiB en float32); el requisito real de VRAM lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el base: no disponible con precisión en la información; como referencia de categoría, un MoE de 35B totales con ~3B activos requiere almacenar todos los pesos, típicamente decenas de GB según cuantización.
- GPU recomendadas: no disponible. Por tamaño del base, se esperaría A100/H100 (80 GB) para BF16; consumer (RTX 4090 24 GB) solo con cuantización agresiva del base y offloading.
- Indicación del autor: uso con reasoning effort "xhigh", compatible con vLLM (etiqueta vllm) y carga LoRA con soporte PEFT; desplegables vía vLLM, TGI o transformers+peft.
- Latencia y throughput: no disponibles.
- Nota: el adaptador se exporta en float32 y admite rangos de 32 a 160; a mayor rango, más memoria de adaptador pero mayor retención del subespacio fusionado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| pragmaticcs/Qwen4-35B-A3B-...Merged-SuperAdapter (este) | LoRA fusionada (5 harness) | Base 35B-A3B; adaptador r32-r160 | No disponible | apache-2.0 | HF, 0 descargas, 1 like | Un solo adaptador para pi, Hermes, Codex, OpenCode, omp |
| harness-hub/Qwen4-35B-A3B-*-adapted-xhigh-preview (5 adaptadores fuente) | LoRA individuales | Base 35B-A3B; r=32, α=64 | No disponible | No disponible en la información | HF | Un checkpoint por harness; era el estado previo |
| harness-hub/Qwen3.8-27B-super-adapter | Super-adaptador previo | Base 27B | No disponible | No disponible | HF | Inspiración declarada por el autor |
| Qwen/Qwen4-35B-A3B (base) | MoE híbrido + visión | 35B totales (~3B activos por nombre) | No disponible | No disponible en la información | HF | Sin adaptación a harnesses |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 1 like en el momento de la consulta: validación comunitaria prácticamente nula; no hay benchmarks publicados que respalden la fusión.
- Riesgo de alucinación inherente al modelo base y a los adaptadores agénticos, sin evaluaciones que lo mitiguen documentadas.
- Los adaptadores se entrenaron y recomiendan con effort "xhigh"; el comportamiento con esfuerzos menores no está documentado.
- El adaptador solo modifica 40 proyecciones de atención completa en 10 capas; no hay pruebas publicadas de que la fusión sea superadora frente a usar cada LoRA por separado en su harness.
- Idiomas y contexto no declarados: no es posible confirmar comportamiento multilingüe ni longitudes de contexto.
- Licencia Apache 2.0 en el adaptador, pero conviene verificar las condiciones y licencia del modelo base Qwen4-35B-A3B antes de uso comercial en producción.
- El proceso de fusión (CtM + SWUDI-A) es propio del autor y su efecto real sobre calidad no ha sido cuantificado; las variantes de rango bajo pueden perder capacidad frente a r160.
- El tamaño del repo (0,4 GB) y el adaptador en float32 implican mayor consumo que adaptadores en BF16 equivalentes.

## Enlaces

- Repositorio del modelo: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de adaptadores de origen: https://huggingface.co/collections/harness-hub/qwen4-35b-a3b-harness-adapters-6b16b6b92b3f8d00f457135a
- Adaptador Pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Adaptador Codex: https://huggingface.co/harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview
- Adaptador OpenCode: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Adaptador omp: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview
- Super-adaptador inspirador: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Referencias adicionales citadas en tags: arXiv:2509.17786, arXiv:2503.08099, arXiv:2606.07289, arXiv:2606.03723, arXiv:2412.00081, arXiv:2502.04959
- Banner del repositorio: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter/resolve/main/banner.png
