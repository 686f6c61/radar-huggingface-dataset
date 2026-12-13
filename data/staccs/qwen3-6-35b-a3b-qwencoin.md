# staccs/Qwen3.6-35B-A3B-Qwencoin

## Resumen

Qwen3.6-35B-A3B-Qwencoin es un repositorio derivado del modelo base Qwen/Qwen3.6-35B-A3B, publicado por el usuario staccs bajo licencia Apache 2.0. Se trata de un "open bake": un intento de incorporar capas o "circuitos" adicionales (sha256, QWork/1 y Leanify/1) sobre los pesos del modelo base sin modificar los tensores originales. El modelo base pertenece a la familia Qwen3_5MoeForConditionalGeneration, con arquitectura de mezcla de expertos (MoE) y capacidad multimodal image-text-to-text.

Segun la propia model card, el estado del bake es abierto y no probado: la puerta de validacion ("gate") tiene filas pendientes y una en estado "fail" (forward-reads-circuit), lo que significa que no se ha demostrado que el checkpoint cargado ejecute realmente el circuito declarado. El repositorio no incluye cuantizaciones; solo contiene pesos en safetensors bfloat16 (66,97 GiB en 26 archivos).

Por tanto, este repositorio no debe considerarse un modelo funcional listo para produccion, sino un artefacto de trabajo experimental. La relevancia actual es limitada: sirve como caso de estudio de trazabilidad de pesos y de validacion de integridad, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen3_5MoeForConditionalGeneration (model_type: qwen3_5_moe) |
| Parametros totales | 35.951.822.704 (~35,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguna en este repositorio (solo bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (terminos upstream preservados) |
| Formato de pesos | safetensors (bfloat16), 26 archivos, 66,97 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen3_5MoeForConditionalGeneration, con pipeline image-text-to-text, lo que implica capacidades multimodales de entrada de imagen y texto. El repositorio derivado no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) ni detalles sobre parametros activos por token.

El "bake" de staccs consiste en anadir tensores de circuito (sha256, QWork/1, Leanify/1) sobre los pesos originales, preservando nombres, dtypes, formas y contenido de los tensores upstream. Sin embargo, la model card reconoce que la construccion no ha producido tensores ejecutables y que no existe un manifiesto `qwencoin-circuits.json` que cubra el archivo `model-qwencoin-circuits.safetensors`. La fila `forward-reads-circuit` del gate esta en estado "fail", por lo que no se ha demostrado que el forward pass lea el circuito. No hay evidencia de entrenamiento adicional, RLHF ni fine-tuning verificado en este commit.

## Capacidades

- El modelo base declara pipeline image-text-to-text, por lo que se espera capacidad de procesamiento conjunto de imagen y texto, aunque no se detallan tareas concretas en la informacion disponible.
- El repositorio derivado pretende incorporar llamadas a herramientas en la sintaxis nativa de la familia (qwen_hermes/qwen35_xml), con soporte para `sha256(hex)` y `leanify(fragment)`, pero esta capacidad esta pendiente de validacion (fila `tool-slot` en estado pendiente).
- No se documentan capacidades de razonamiento multi-paso, agentes, codigo, matematicas ni modo thinking verificadas para este commit.
- Capacidades multilingues: no disponible.
- No se ha generado ningun token desde ningun checkpoint de este repositorio segun la propia model card.

## Casos de uso

- Auditoria de integridad de pesos: el repositorio sirve como ejemplo de trazabilidad entre tensores upstream y tensores anadidos, util para equipos que necesitan verificar que un bake no altera el modelo base.
- Validacion de pipelines de "baking": permite probar herramientas de comparacion de safetensors, verificacion de nombres y dtypes, y deteccion de tensores huerfanos (como el archivo de circuitos sin manifiesto).
- Investigacion sobre verificacion formal en modelos: el concepto de circuitos sha256 y Leanify/1 puede interesar a investigadores que exploran la incorporacion de kernels verificables en pesos, aunque en este commit no esta probado.
- Estudio de casos de model cards fallidas: util como ejemplo docente de como documentar un gate de validacion con filas pendientes y fallidas.
- Pruebas de carga con transformers/vLLM: el repositorio declara compatibilidad con transformers y vLLM para safetensors, por lo que puede usarse para probar la carga del modelo base en entornos de alta memoria (128 GB Strix Halo o superior).
- Referencia para despliegues en hardware de gran capacidad: al requerir 67,12 GiB totales, solo es viable en equipos con 128 GB de memoria unificada o GPUs de gran VRAM, lo que lo hace adecuado para experimentacion en estaciones de trabajo de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 67,12 GiB totales en bfloat16 (66,97 GiB de pesos mas overhead). No cabe en GPUs de 24 GB ni de 36 GB.
- GPU recomendadas: no se especifican modelos concretos, pero por tamano se requiere hardware con al menos 67 GiB de memoria, como A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cabe en consumer GPU: no en tarjetas de 24 GB (RTX 4090, etc.). Si cabe en plataformas con 128 GB de memoria unificada como Strix Halo, segun la tabla de la model card.
- Opciones de despliegue: transformers y vLLM para safetensors. No hay GGUF ni cuantizaciones en el repositorio, por lo que llama.cpp, Ollama o TGI no son viables sin conversion previa. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y sin tokens generados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Qwencoin (este) | ~35,95 B | no disponible | apache-2.0 | safetensors bfloat16 | Bake experimental, gate con fallos |
| Qwen/Qwen3.6-35B-A3B (base) | ~35,95 B | no disponible | apache-2.0 | safetensors | Modelo base upstream, sin circuito |
| Otros MoE de ~35 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El gate de validacion tiene una fila en estado "fail" (forward-reads-circuit) y varias pendientes, por lo que no hay evidencia de que el circuito declarado se ejecute en el forward pass.
- No se ha generado ningun token desde ningun checkpoint de este repositorio, segun la propia model card.
- El archivo `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto (`qwencoin-circuits.json` ausente), lo que impide verificar su contenido.
- No incluye cuantizaciones, lo que limita el despliegue a hardware de alta memoria.
- No hay plantilla de chat upstream ("Chat template: none upstream"), lo que complica el uso conversacional directo.
- Riesgo de alucinacion: no evaluado para este commit; el modelo base no ha sido validado en este repositorio.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 con terminos upstream preservados; no se documentan restricciones adicionales, pero el uso comercial debe verificarse contra la licencia del modelo base.
- El repositorio se presenta como "no es Qwencoin, no es Leanify" y retira afirmaciones previas sobre circuitos en los pesos, lo que indica inestabilidad en la documentacion.
- No apto para produccion en su estado actual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.6-35B-A3B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/5
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/6
