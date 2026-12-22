# pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter

## Resumen

Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter es un adaptador LoRA fusionado (super-adapter) desarrollado por el usuario pragmaticcs sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su proposito es unificar en un unico adaptador las cinco variantes especializadas en harness de codigo agentico publicadas por el colectivo `harness-hub`: Pi, Hermes Agent, Codex CLI, OpenCode y omp. De este modo, un mismo checkpoint permite operar con cualquiera de esos cinco entornos sin necesidad de intercambiar adaptadores.

El adaptador actua exclusivamente sobre las 96 matrices de proyeccion de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) distribuidas en las 24 capas fisicas del modelo base, dejando intactos los expertos MoE, las compuertas de bucle (loop gates) y la torre de vision. La fusion se realiza mediante una proyeccion a subespacio comun (core-space) seguida de una resolucion ridge-regularizada denominada SWUDI, con descomposiciones en `float64` y normalizacion global de normas de Frobenius entre adaptadores.

El repositorio ocupa 3,3 GB e incluye variantes de rango desde `r=16` hasta `r=160` en precisiones `f32`, `bf16` y `f16`, cada una con copia para PEFT y para vLLM. La licencia declarada es Apache 2.0. El modelo esta pensado para uso con `reasoning effort` en nivel `high`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/PEFT sobre transformer MoE con torre de vision (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible (del adaptador: rango maximo 160 sobre 96 matrices; repo de 3,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en `f32`, `bf16` y `f16`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT y copia vLLM) |

## Arquitectura y entrenamiento

El adaptador se construye fusionando cinco LoRA de rango 32 (`alpha=64`, escalado 2.0) entrenados por `harness-hub` para los harness Pi, Hermes Agent, Codex CLI, OpenCode y omp. Todas las variantes comparten las mismas 96 matrices objetivo con formas `q_proj [3072, 2304]`, `k_proj [1024, 2304]`, `v_proj [1024, 2304]` y `o_proj [2304, 3072]`, correspondientes a 24 cabezas de consulta, 8 cabezas KV y `head_dim=128`. Los expertos MoE, las compuertas de bucle y la torre de vision no se modifican.

La fusion aplica tres pasos: primero, un equilibrado global de normas de Frobenius con exponente `eta=0.5` y recorte `[0.5, 2.0]` para suavizar diferencias de norma entre ejecuciones de RL; segundo, una proyeccion sin perdida al subespacio comun mediante SVD finas de los factores concatenados (reteniendo valores singulares por encima de `1e-12 * sigma_max`), con bases ortonormales `U_ref` y `V_ref` de dimension `k <= 160`; tercero, una resolucion ridge-regularizada en core-space (SWUDI) con potencia espectral `p_C=0.5`. El rango maximo teorico del subespacio combinado es `5 x 32 = 160`, por lo que la variante `rank-160` es una fusion de rango completo sin truncamiento. No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de RLHF/DPO de los adaptadores originales.

## Capacidades

- Generacion de texto orientada a tareas de codigo y flujos agenticos.
- Soporte de tool calling y function calling en el contexto de los harness Pi, Hermes, Codex, OpenCode y omp.
- Ejecucion de agentes de codigo multi-paso con uso de herramientas y planificacion.
- Compatibilidad con `reasoning effort` en nivel `high` (etiquetas think).
- Capacidades de vision heredadas de la torre de vision del modelo base, no modificada por el adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Integracion directa con vLLM mediante las copias incluidas en cada carpeta de rango.

## Casos de uso

- Agente de codigo en terminal: el adaptador unifica el comportamiento esperado por Pi, Hermes, Codex, OpenCode y omp, permitiendo que un mismo checkpoint responda correctamente a las convenciones de tool calling de cada harness sin cambiar de pesos.
- Pipelines de CI/CD con revision automatica de codigo: al soportar tool calling y multiples harness, puede integrarse en flujos donde el agente ejecuta comandos, lee archivos y propone parches.
- Asistentes de programacion multi-herramienta: un unico despliegue en vLLM sirve a distintos clientes (CLI, IDE, bot) que hablan protocolos de harness diferentes.
- Evaluacion comparativa de harness: al fusionar los cinco adaptadores con pesos iguales (0.2 cada uno), permite medir el comportamiento agregado frente a cada adaptador individual.
- Despliegue con memoria ajustada: las variantes `rank-16` y `rank-32` (12,8-25,5 MiB en bf16/f16) permiten anadir capacidades agenticas con sobrecoste minimo de VRAM.
- Investigacion en fusion de adaptadores: el repositorio documenta el algoritmo SWUDI y las variantes de rango, util como referencia reproducible para estudiar tecnicas de model merging.
- Uso con razonamiento alto en tareas de depuracion compleja: la recomendacion del autor es operar con `reasoning effort` en `high`, adecuado para analisis de errores multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base `Inkling-2-Mini` y de su cuantizacion. El adaptador anade entre ~12,8 MiB (`rank-16` en bf16/f16) y ~255 MiB (`rank-160` en f32).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (copias `vllm/` incluidas en cada carpeta de rango) y PEFT (archivos estandar de adaptador). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rango / tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter | Super-adapter fusionado (5 LoRA) | r=16 a r=160; 12,8-255 MiB | No disponible | Apache 2.0 | Un solo adaptador para cinco harness |
| `harness-hub/Inkling-2-Mini-pi-adapted` | LoRA individual | r=32, alpha=64 | No disponible | No disponible | Especifico para Pi |
| `harness-hub/Inkling-2-Mini-codex-adapted` | LoRA individual | r=32, alpha=64 | No disponible | No disponible | Especifico para Codex CLI |
| `harness-hub/Qwen3.8-27B-super-adapter` | Super-adapter (inspiracion) | No disponible | No disponible | No disponible | Referencia metodologica citada por el autor |

## Limitaciones y advertencias

- El adaptador no modifica los expertos MoE, las compuertas de bucle ni la torre de vision; cualquier limitacion de esos componentes del modelo base persiste.
- La fusion asigna pesos iguales (0.2) a los cinco adaptadores, por lo que el rendimiento en un harness concreto puede ser inferior al de su adaptador individual.
- El autor recomienda explicitamente usar `reasoning effort` en `high`; no se documenta el comportamiento con niveles inferiores.
- No se han publicado benchmarks ni evaluaciones cuantitativas en la informacion disponible.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura linguistica.
- La licencia Apache 2.0 aplica al adaptador; deben verificarse las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` para uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion de adaptadores originales: https://huggingface.co/collections/harness-hub/inkling-2-mini-harness-adapters-6b123a3810ba76a518e8d6f3
- Adaptador Pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Adaptador Hermes: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Adaptador Codex: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Adaptador OpenCode: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- Adaptador OMP: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- Super-adapter de referencia: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper citado (arXiv:2509.17786): https://arxiv.org/abs/2509.17786
- Paper citado (arXiv:2502.04959): https://arxiv.org/abs/2502.04959
- Paper citado (arXiv:2503.08099): https://arxiv.org/abs/2503.08099
- Paper citado (arXiv:2606.07289): https://arxiv.org/abs/2606.07289
- Paper citado (arXiv:2604.16826): https://arxiv.org/abs/2604.16826
