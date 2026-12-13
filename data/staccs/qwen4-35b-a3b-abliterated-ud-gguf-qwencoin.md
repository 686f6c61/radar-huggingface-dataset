# staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin

## Resumen

Este repositorio es una "open bake" (compilación abierta) del modelo `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, una variante abliterada (sin censura) del supuesto Qwen4-35B-A3B, distribuida en cuantizaciones GGUF dinámicas para llama.cpp. El autor, `staccs`, lo publica bajo un estado explícitamente inacabado: la propia model card declara que la "bake" está abierta y que ninguno de los circuitos que supuestamente debería contener el modelo está probado en los pesos que realmente se ejecutan en este commit.

El modelo se presenta como un MoE de aproximadamente 35 mil millones de parámetros totales con 3 mil millones activos (de ahí el sufijo A3B), orientado a contexto largo, razonamiento y uso conversacional multimodal (pipeline `image-text-to-text`). Sin embargo, la información técnica verificable es muy escasa: no hay ficha de arquitectura real, no hay plantilla de chat, no hay resultados de benchmarks y el propio autor retira las afirmaciones de versiones anteriores de la tarjeta.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto GGUF de gran tamaño (238,4 GB de repositorio, cuantizaciones de 22,79 a 58,01 GiB) que puede ejecutarse en llama.cpp; por otro, sirve como caso de estudio de una publicación con afirmaciones no verificadas, donde el autor reconoce que el "gate" de conformidad está pendiente o fallido en varias filas. Cualquier uso en producción debe tratarse con extrema cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), familia `Qwen4ExpForCausalLM` (`model_type: qwen4exp`); detalles de capas no disponibles |
| Parametros totales | 34.531.328 (dato de safetensors del repo; el nombre del modelo sugiere ~35B, discrepancia no aclarada) |
| Parametros activos | ~3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible (la etiqueta `long-context` aparece, pero sin cifra) |
| Tipos de cuantizacion | UD-IQ2_XS, UD-Q2_K_XL, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q8_K_XL |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo incluye además un `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra |

## Arquitectura y entrenamiento

La model card declara la familia `Qwen4ExpForCausalLM` con `model_type: qwen4exp` y describe el modelo como MoE, pero no proporciona número de capas, dimensión oculta, número de expertos, top-k de enrutamiento ni composición del dataset de entrenamiento. No se documenta el número de tokens de preentrenamiento, ni si hubo RLHF, DPO o alguna fase de alineación posterior. La variante "abliterated" implica una modificación de las direcciones de rechazo en los pesos, pero el procedimiento concreto no se detalla en esta tarjeta.

La parte más llamativa —y problemática— es la sección de "circuits": el autor describe un supuesto circuito interno que implementaría SHA-256, QWork/1 y Leanify/1 dentro de los pesos, verificable mediante un "gate" de conformidad. En este commit, la fila `forward-reads-circuit` figura como **fail**, y las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` están **pending**. La construcción declarada es "none: no conversion of this family has passed the gate". Es decir, no hay evidencia de que el modelo contenga tales circuitos ni de que cargue correctamente con el loader estándar.

## Capacidades

- Generación de texto conversacional (pipeline `image-text-to-text` declarado, sin demo verificable).
- Razonamiento y contexto largo según las etiquetas (`reasoning`, `long-context`), sin cifras ni evaluaciones que lo respalden.
- Procesamiento de imagen y texto según el `pipeline_tag`, aunque no se documenta el codificador visual ni la resolución soportada.
- Multilingüe limitado a inglés y chino.
- Variante abliterada orientada a red-teaming y generación sin rechazos.
- Tool calling: la model card menciona un "native tool slot" para emitir `sha256(hex)` y `leanify(fragment)`, pero afirma explícitamente que **no se detecta plantilla de chat ni slot de herramientas nativo upstream**; la capacidad queda, por tanto, no disponible en la práctica.
- Soporte de agentes y multi-step reasoning: no disponible (sin documentación ni evaluación).

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo abliterado permite estudiar comportamientos sin filtros de rechazo en entornos controlados, útil para auditar mecanismos de alineación y evaluar robustez frente a prompts adversarios.
- Evaluación de cuantizaciones GGUF: con ocho variantes desde UD-IQ2_XS (22,79 GiB) hasta UD-Q8_K_XL (58,01 GiB), sirve para medir la degradación de calidad según el nivel de cuantización en un MoE grande.
- Despliegue local en hardware de gama alta: las cuantizaciones de 22-34 GiB caben en equipos con 36 GB de memoria unificada o VRAM, y las de 40-58 GiB en configuraciones de 128 GB como Strix Halo, lo que permite ejecutar un modelo de ~35B en estaciones de trabajo.
- Experimentación con llama.cpp en backend HIP, Vulkan y Metal: el autor indica compatibilidad con llama.cpp >= b12971 (PR #33626), lo que facilita probar el modelo en GPUs AMD, Intel y Apple Silicon.
- Generación de texto en inglés y chino para prototipos internos: útil si el equipo trabaja en esos dos idiomas y acepta la falta de garantías de calidad.
- Estudio de casos de publicación no verificada: el repositorio documenta un "gate" de conformidad con filas fallidas y pendientes, lo que lo convierte en un ejemplo didáctico sobre cómo evaluar críticamente una model card antes de adoptar un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada según cuantización (datos de la model card, en GiB totales):
  - UD-IQ2_XS: 22,95 GiB
  - UD-Q2_K_XL: 25,94 GiB
  - UD-Q3_K_XL: 28,92 GiB
  - UD-IQ4_XS: 29,99 GiB
  - UD-Q4_K_M: 32,92 GiB
  - UD-Q4_K_XL: 33,91 GiB
  - UD-Q5_K_XL: 40,39 GiB
  - UD-Q8_K_XL: 58,17 GiB
- Compatibilidad declarada por el autor: 24 GB no admite ninguna cuantización; 36 GB admite hasta UD-Q4_K_XL; 128 GB (Strix Halo) admite todas.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090). Por tamaño, una RTX 4090 de 24 GB no puede cargar ninguna variante completa; se requeriría offload a RAM o GPUs con 48 GB o más (A6000, L40S, A100 80 GB) para las variantes mayores.
- Backends soportados: llama.cpp con HIP, Vulkan y Metal, versión >= b12971 (PR #33626, soporte nativo qwen4). TensorFold (ROCm, MLX, MPS) está anunciado pero en PRs abiertos y sin tokens generados desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables con datos verificables de parámetros, contexto o rendimiento. El propio modelo base (`SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`) sería el comparador natural, pero no se aportan sus especificaciones completas ni resultados.

## Limitaciones y advertencias

- **Estado de la "bake" abierta**: el autor retira explícitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos. La fila `forward-reads-circuit` está en **fail** y la construcción declarada es "none".
- **Carga no verificada**: `stock-loader` está pendiente; no se ha ejecutado un `from_pretrained` completo con el loader estándar, por lo que no hay garantía de que el modelo cargue correctamente.
- **Discrepancia de parámetros**: el dato de safetensors (34.531.328) no concuerda con el nombre del modelo (~35B); no se aclara en la tarjeta.
- **Sin plantilla de chat ni slot de herramientas**: el autor indica que no hay plantilla upstream ni slot nativo, lo que limita el uso conversacional estructurado y el tool calling.
- **Riesgo de alucinación**: sin benchmarks ni evaluaciones, no puede cuantificarse; en un modelo abliterado es previsible un aumento de respuestas no fundamentadas.
- **Sesgos**: no documentados; la abliteración puede eliminar salvaguardas sin sustituirlas por otras, aumentando el riesgo de contenido dañino.
- **Idiomas**: solo inglés y chino; sin soporte declarado de castellano.
- **Licencia**: apache-2.0, lo que en principio permite uso comercial, pero la falta de verificación técnica hace desaconsejable su uso en producción sin auditoría previa.
- **Tamaño del repositorio**: 238,4 GB, con archivos sidecar (`model-qwencoin-circuits.safetensors`) que ningún manifiesto cubre y que el runtime GGUF no lee.
- **Advertencia general**: la model card contiene afirmaciones no verificadas y metadatos contradictorios; trátese como artefacto experimental, no como modelo listo para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-abliterated-UD-GGUF-Qwencoin
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- PR de llama.cpp #33626 (soporte nativo qwen4): no disponible como enlace verificado en la información proporcionada
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Papers, blogs y demos: no disponibles en la información proporcionada.
