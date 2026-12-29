# zenlm/zen7-cyber-35b-a3b-loop-lora

## Resumen
Zen 7 Cyber 35B-A3B Loop LoRA es un paquete de adaptadores publicado por zenlm que se aplica sobre el modelo base `zenlm/zen7-35b-a3b-mlx-3bit` (un modelo Mixto de Expertos de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, en cuantizacion de 3 bits). El repositorio no contiene los pesos base: solo incluye dos ficheros de adaptadores que suman 44.592.110 bytes, lo que permite aplicar la especializacion sobre el modelo "padre" sin redistribuir la totalidad de los pesos.

El pack combina un adaptador LoRA clásico (`adapters.safetensors`, 20.076.542 bytes) orientado a tareas de ciberseguridad y seguridad de aplicaciones (appsec), junto con un adaptador de recurrencia (`loop_adapter_mlx.safetensors`, 24.515.568 bytes) que habilita el comportamiento de transformer con bucles (looped transformer). Su relevancia radica en que demuestra una forma eficiente de especializar por dominio un modelo MoE ya cuantizado para ejecucion en Apple Silicon via MLX, y en su uso como pieza de una pila de agentes ofensivos/defensivos ("cyber"). A fecha de actualizacion (diciembre de 2026), el repo registra 0 descargas y 0 likes, por lo que el ecosistema de adopcion es incipiente.

La licencia declarada es Apache-2.0, aunque el propio autor advierte de que no existe una nota LICENSE independiente y de que el adaptador de recurrencia se atribuye al usuario `sliderforthewin/Looped-Zen 7 35B-A3B` bajo licencia MIT; con lo cual la trazabilidad de licencias es parcial y conviene revisar el NOTICE antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (adaptador sobre base MoE de 35B-A3B) |
| Parametros totales | 35B-A3B (base); los adaptadores suman ~44,6 MB |
| Parametros activos | ~3B (denominacion A3B, no explicitado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 3 bits (MLX); adaptadores en safetensors (no cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 declarada (sin LICENSE independiente; recurrencia atribuida a MIT) |
| Formato de pesos | safetensors (MLX), ficheros `adapters.safetensors` y `loop_adapter_mlx.safetensors` |

## Arquitectura y entrenamiento
El componente base es un modelo Mixto de Expertos con nomenclatura 35B-A3B (35.000 millones de parametros totales, aproximadamente 3.000 millones activos por token) cuantizado a 3 bits para el runtime MLX de Apple. Sobre ese modelo, el repo aporta dos adaptadores independientes:

- `adapters.safetensors`: un LoRA de 20.076.542 bytes con configuracion descrita en `adapter_config.json`, destinado a la especializacion "cyber"/appsec.
- `loop_adapter_mlx.safetensors`: un adaptador de recurrencia de 24.515.568 bytes con configuracion en `loop_adapter_mlx.json`, atribuido en la model card original a `sliderforthewin/Looped-Zen 7 35B-A3B` (licencia MIT).

El origen del proceso de entrenamiento se declara de forma trazable: el modelo fundacional Zen 7 35B-A3B corresponde al commit `c93e56b88723044caa5fb44d752795e41f7a0cc8` y el dataset/configuraciones/runner a `hanzoai/zen-agentic-dataset` en el commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro alineamiento. Tampoco se documentan innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.) mas alla del mecanismo de bucles habilitado por el adaptador de recurrencia.

## Capacidades
- Generacion de texto en el contexto del modelo base Zen 7 35B-A3B.
- Especializacion declarada en ciberseguridad y seguridad de aplicaciones (appsec), segun los tags `cyber` y `appsec`.
- Comportamiento de transformer con bucles habilitado por el adaptador de recurrencia (el modelo puede re-aplicar bloques en profundidad sin aumentar parametros).
- Ejecucion local en Apple Silicon mediante la libreria MLX del ecosistema de Apple.
- Uso dentro de configuraciones de agentes por la referencia al dataset `zen-agentic-dataset` del autor (que sugiere entrenamiento orientado a agentes).
- Tool calling, function calling y razonamiento multi-paso: no documentado explicitamente en la model card.
- Capacidades multilingues, vision y audio: no documentadas.

## Casos de uso
- Analisis automatico de codigo con foco en vulnerabilidades: el LoRA "cyber" permite clasificar fragmentos de codigo fuente en categorias de riesgo (identificacion de patrones de inyeccion, deserializacion insegura, etc.) dentro de un pipeline de revision de pull requests, aprovechando la adaptacion al dominio sin coste adicional de inferencia sobre la base cuantizada.
- Triaje de informes de bug bounty: el modelo puede enrutar descripciones de vulnerabilidades recibidas de plataformas como HackerOne hacia categorias CVE/CWE, con la ventaja de que el adaptador de recurrencia mejora la resolucion de cadenas de razonamiento largas en casos complejos.
- Generacion de reglas SAST: dado un patron de codigo vulnerable, el modelo propone una regla semgrep o CodeQL coherente con la sintaxis del lenguaje detectado, integrándose en un repositorio interno de deteccion.
- Asistencia a analistas SOC en triaje de alertas: normalizacion de eventos y generacion de resumenes explicativos de una alerta, con el modelo base de 35B-A3B ejecutandose en un Mac Studio o MacBook Pro de gama alta.
- Agentes de reconocimiento ofensivo controlado: el modelo puede orquestar llamadas a herramientas (nmap, burp, nuclei) en entornos de laboratorio, dado el entrenamiento sobre el dataset de agentes referenciado (`zen-agentic-dataset`).
- Evaluacion de politicas de seguridad en datos sinteticos: generacion de prompts adversarios para stress-test de clasificadores y LLM-guard sobre contenido sensible, con la ventaja de que el adaptador aplica reajuste de dominio sin reentrenar.
- Aplicaciones de educacion en ciberseguridad: generacion de explicaciones didacticas de vulnerabilidades para plataformas de formacion, con la ventaja de no necesitar conexion a un servicio en la nube gracias al despliegue MLX local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "This package includes no independent benchmark for the combined model."

## Requisitos de hardware
- VRAM estimada para el modelo base cuantizado a 3 bits: en torno a 13-16 GB para los pesos de un MoE de 35B en 3 bits (no declarado por el autor, calculo aproximado segun el patron 35B*3bits/8 = ~13,1 GB mas overhead de activaciones y KV cache).
- VRAM para los adaptadores: despreciable (44,6 MB en total), aunque requieren cargar el modelo base en memoria.
- GPU recomendadas: el runtime declarado es MLX, pensado para Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). Para GPU NVIDIA no hay soporte directo documentado en el repo; habria que reconvertir/reexportar a otro runtime.
- Cabe en consumer GPU: si y no segun variante: en una RTX 4090 (24 GB) cabria si se exporta el modelo base a un runtime compatible, aunque no esta documentado. En Apple Silicon de gama alta (M2 Ultra, M3 Max 64 GB+) es el escenario natural de despliegue.
- Opciones de despliegue: MLX (libreria nativa), llama.cpp si el modelo base se convierte a GGUF (no documentado en este repo), vLLM/TGI no aplican al pack tal cual (son para safetensors de Hugging Face con transformers) y no estan soportados por el runtime MLX indicado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dependencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Cyber 35B-A3B Loop LoRA | Base 35B-A3B (MoE) + 44,6 MB adaptadores | no disponible | Modelo base `zenlm/zen7-35b-a3b-mlx-3bit` | Apache-2.0 declarada (recurrencia MIT) | Hugging Face |
| Zen 7 35B-A3B (base) | 35B-A3B (MoE) | no disponible | - | segun base | Hugging Face (`zenlm/zen7-35b-a3b-mlx-3bit`) |
| Looped-Zen 7 35B-A3B | base | no disponible | base Zen 7 35B-A3B | MIT | Hugging Face (`sliderforthewin/Looped-Zen 7 35B-A3B`) |
| Alternativa generalista MoE 35B-A3B (ej. Qwen3-30B-A3B) | ~30B-A3B (MoE) | no disponible en la informacion proporcionada | - | Apache-2.0 (referencia) | Hugging Face |

Nota: las cifras de contexto y rendimiento para los modelos comparables no fueron proporcionadas en la informacion; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias
- La model card advierte de que este repositorio NO contiene los pesos base: es imprescindible instalar y cargar `zenlm/zen7-35b-a3b-mlx-3bit` en la revision `0616102dbedf4746b6f5174344029de1a59f9a6e`; usar otra revision puede cambiar los pesos y, por tanto, el efecto del adaptador.
- No se han realizado certificaciones de formato emparejado ("Paired-format certification remains unverified"), lo cual implica riesgo de incompatibilidad con runtimes distintos a MLX.
- El adaptador de recurrencia atribuido a `sliderforthewin/Looped-Zen 7 35B-A3B` esta bajo MIT; el conjunto se distribuye como Apache-2.0, pero sin fichero LICENSE propio, por lo que conviene revisar NOTICE y SHA256SUMS antes de uso comercial.
- No se documentan sesgos conocidos, tasa de alucinacion ni idiomas soportados; al ser un adaptador de dominio ciberseguridad, existe riesgo de sobreajuste y de generar contenido ofensivo si no se aplican filtros.
- El fichero `loop_adapter_mlx.json` implica modificaciones del bucle que pueden incrementar la latencia por paso (compute-aware del loop), aunque no hay mediciones publicadas.
- 0 descargas y 0 likes al dia de la consulta: ausencia de comunidad = ausencia de validacion por terceros.
- Tamanos del repo `0.0 GB` en la metadata: el paquete solo de adaptadores no incluye pesos y, por tanto, no sirve por si mismo sin el modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Repositorio del adaptador de recurrencia (atribucion MIT): https://huggingface.co/sliderforthewin/Looped-Zen%207%2035B-A3B
- Dataset referenciado: `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`)
- SHA256 de ficheros: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
