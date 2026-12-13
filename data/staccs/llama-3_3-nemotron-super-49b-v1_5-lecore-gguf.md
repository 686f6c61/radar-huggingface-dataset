# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF

## Resumen

Esta ficha describe `staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF`, una cuantizacion en formato GGUF del modelo `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5`, publicada por el usuario staccs. No es un modelo entrenado desde cero ni un fine-tuning: es un artefacto de conversion de pesos orientado a inferencia local mediante llama.cpp, Ollama y LM Studio. El modelo subyacente es un transformer denso de NVIDIA derivado de la familia Llama 3.3, con aproximadamente 49.867 millones de parametros y arquitectura NAS (Neural Architecture Search) identificada como `nemotron-nas` / `DeciLMForCausalLM`.

La relevancia de esta publicacion es limitada y conviene ser explicitos: la propia model card reconoce que el repositorio se encuentra en estado "open bake", con varias compuertas de verificacion en estado `fail` o `pending`. En concreto, el loader estandar de transformers no reconoce la clase `DeciLMForCausalLM`, no existe un mapa de pesos que demuestre que el forward pass lee los tensores del circuito declarado y faltan los ficheros de conformidad SHA-256, Leanify y de nodos. La construccion declarada es "none", es decir, ningun proceso de conversion de esta familia ha superado la compuerta de validacion.

Por tanto, el artefacto debe tratarse como una cuantizacion experimental y no verificada, util para experimentacion controlada pero no recomendable como base de un despliegue en produccion sin una validacion independiente de los pesos y del comportamiento del modelo. Los tamanos publicados son 18,37 GiB para la variante `lecore-mix` y 28,14 GiB para `Q4_K_M`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `nemotron-nas` (`DeciLMForCausalLM`), derivada de Llama 3.3 |
| Parametros totales | 49.867.145.280 (~49,9 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `lecore-mix` (18,37 GiB), `Q4_K_M` (28,14 GiB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | `other` (heredada del modelo base; consultar terminos de NVIDIA) |
| Formato de pesos | GGUF (repo de 53,0 GB); el modelo base upstream usa safetensors |
| Tag de pipeline | text-generation |
| Compatibilidad de endpoints | marcada como `endpoints_compatible` |
| Fecha de creacion / actualizacion | 2026-10-15 / 2026-12-10 |
| Descargas / likes | 1.286 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de NVIDIA con arquitectura de busqueda de arquitectura neuronal (NAS), registrada en transformers como `nemotron-nas` bajo la clase `DeciLMForCausalLM`. Esta familia se caracteriza por haber sido optimizada mediante NAS para reducir coste de inferencia manteniendo calidad, aunque la model card de esta cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo original.

El artefacto de staccs no incluye entrenamiento adicional: se declara "stock base" (no abliterado) y en modo "card revision (no weights changed)". La model card describe un conjunto de compuertas de validacion (`stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace`, `node-invariant`, `card`) de las que solo `card` aparece como `pass`. El commit upstream referenciado es `420ba7d28211abf116b8b103ab700d92619daf98`. No se documenta ninguna innovacion tecnica de decodificacion, atencion lineal o decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag `conversational` y la pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones heredados del modelo base NVIDIA Nemotron Super 49B v1.5 (no verificados en esta cuantizacion concreta).
- Soporte de tool calling segun la sintaxis nativa de la familia (`llama_mistral`/`llama3_tool_calls` con `<|python_tag|>`), mencionada en la lista de trabajo de la model card.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Modo "thinking" o razonamiento extendido: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.
- Soporte de agentes multi-paso: no confirmado; la model card lo menciona solo como objetivo pendiente de la lista de trabajo.

## Casos de uso

- Experimentacion local en hardware de consumo: la variante `lecore-mix` (18,37 GiB) cabe en GPUs de 24 GB y en equipos con 36 GB de memoria unificada, lo que permite probar el modelo en estaciones de trabajo sin infraestructura dedicada.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad entre `lecore-mix` y `Q4_K_M` frente al modelo base en bf16, siempre que se validen previamente los pesos.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada y debe medirse empiricamente.
- Pruebas de integracion con llama.cpp, Ollama y LM Studio: el repositorio incluye instrucciones concretas para estos tres runners, lo que facilita la validacion del pipeline de inferencia.
- Investigacion sobre tool calling: la model card describe la sintaxis nativa de herramientas de la familia Llama, lo que permite experimentar con function calling en un entorno local.
- Analisis de artefactos GGUF y de procesos de cuantizacion: el repositorio documenta explicitamente sus fallos de validacion, lo que lo convierte en un caso de estudio util sobre verificacion de pesos y trazabilidad de conversiones.

## Benchmarks y rendimiento

La model card reporta un unico resultado, medido con lm-eval-harness 0.4.9 sobre los pesos desquantizados a bf16 en GPU, usando subconjuntos reducidos (primeras 10 preguntas de cada una de las 57 materias de MMLU y primeros 100 problemas de GSM8K), por lo que el autor advierte de un ruido de muestreo de aproximadamente ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,1 % | no disponible | no disponible |

No se han publicado resultados adicionales de benchmarks en la informacion disponible, ni comparaciones con el modelo base en bf16 u otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: 18,37 GiB para `lecore-mix` y 28,14 GiB para `Q4_K_M`, segun los tamanos declarados en la model card.
- GPU de 24 GB: solo cabe la variante `lecore-mix` (segun la tabla del autor, `Q4_K_M` no cabe).
- GPU de 36 GB: caben ambas variantes.
- Equipos con 128 GB de memoria unificada (Strix Halo): caben ambas variantes.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada; la model card solo distingue por capacidad de memoria.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama (via `Modelfile` o `ollama run hf.co/...:Q4_K_M`), LM Studio (busqueda en el navegador de modelos). TensorFold para ROCm, MLX y MPS esta en PRs abiertos y, segun el autor, ningun checkpoint ha generado tokens aun con esos loaders.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF | ~49,9 B | no disponible | GGUF | other | Hugging Face (1.286 descargas) |
| nvidia/Llama-3_3-Nemotron-Super-49B-v1_5 (base) | ~49,9 B | no disponible | safetensors | other | Hugging Face (modelo oficial) |
| Otras cuantizaciones GGUF del mismo base | ~49,9 B | no disponible | GGUF | other | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto no verificado: la propia model card declara `stock-loader: fail`, `forward-reads-circuit: fail` y varias compuertas en `pending`; no hay evidencia de que el forward pass lea los tensores declarados.
- Construccion declarada como "none": ningun proceso de conversion de esta familia ha superado la compuerta de validacion, segun el autor.
- Ficheros de conformidad ausentes: no se incluyen `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` ni `NODE-CONFORMANCE.json`.
- Incompatibilidad con transformers estandar: la clase `DeciLMForCausalLM` no existe en transformers, lo que impide cargar el modelo con el loader por defecto.
- Solo ingles: el campo `language` declara unicamente `en`; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia `other`: los terminos exactos dependen del modelo base de NVIDIA y deben revisarse antes de cualquier uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, el modelo puede generar contenido incorrecto con apariencia de veracidad.
- Sesgos: no documentados en la informacion proporcionada.
- Longitud de contexto desconocida: no se especifica en la model card, lo que dificulta planificar casos de uso con contextos largos.
- Repositorio con 0 likes y creado recientemente: senal de baja validacion por parte de la comunidad.
- Advertencia del autor: "a card does not make a bake; the forward pass does", es decir, la documentacion no garantiza que los pesos funcionen como se describe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
