# staccs/Qwen4-35B-A3B-Dflash2-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-Dflash2-Qwencoin` es un repositorio derivado del modelo base `RadixArk/Qwen4-35B-A3B-Dflash2`, publicado por el usuario staccs bajo licencia Apache 2.0. A pesar del nombre, la model card aclara de forma explícita que se trata de un "open bake" (un intento de construcción experimental) y no de un modelo terminado: el propio autor indica que "el circuito no está probado en los pesos que corren en este commit", por lo que el repositorio no recibe ni el nombre "Qwencoin" ni el nombre "Leanify".

El contenido real del repositorio es mínimo: un único archivo safetensors en bfloat16 de 0,74 GiB, con 395.158.784 parámetros reportados, y sin cuantizaciones GGUF ni manifiestos de circuitos. La model card describe un estado de "bake pendiente" con una tabla de comprobaciones (gate) en la que varias filas fallan o quedan pendientes, incluyendo que la clase `DFlash2DraftModel` no existe en transformers y que el checkpoint no tiene mapa de pesos.

Se trata, por tanto, de un artefacto de investigación en estado embrionario, no de un modelo listo para producción. Su interés es documental: ilustra un flujo de trabajo de "baking" de circuitos sobre un modelo base de la familia Qwen, con decodificación especulativa (tags `speculative-decoding`, `dflash2`) y una lista de trabajo abierta. No debe confundirse con el modelo base original ni usarse como sustituto de este.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; `model_type: qwen3`), con decodificación especulativa (DFlash2DraftModel) |
| Parametros totales | 395.158.784 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (términos del upstream preservados) |
| Formato de pesos | safetensors (bfloat16, 0,74 GiB en 1 archivo) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3 (`model_type: qwen3`) y el repositorio se etiqueta como `DFlash2DraftModel`, lo que sugiere un componente de borrador (draft model) para decodificación especulativa. La model card indica que la familia es `DFlash2DraftModel` y que el formato es safetensors, pero no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El repositorio en sí no contiene un entrenamiento nuevo: según la card, el modo es "card revision (no weights changed)" y la construcción es "none: no conversion of this family has passed the gate". Es decir, no se ha producido una conversión válida de los pesos; el artefacto es una revisión de la model card sobre el checkpoint base, sin cambios en los pesos. La innovación que se pretende introducir (circuitos SHA-256, QWork/1 y Leanify/1 embebidos en los pesos) no está verificada: las filas `forward-reads-circuit` y `stock-loader` del gate fallan, y las de conformidad (`sha256-trace`, `leanify-trace`, `node-invariant`) están pendientes.

## Capacidades

- Generación de texto: pipeline declarado `text-generation`, aunque no hay evidencia de que el checkpoint cargue correctamente con el loader estándar.
- Decodificación especulativa: el tag `speculative-decoding` y la familia `DFlash2DraftModel` apuntan a un uso como modelo borrador, pero la card indica que `DFlash2DraftModel` no existe en transformers.
- Tool calling / function calling: la card menciona un "tool slot" nativo, pero afirma que no se detecta plantilla de chat ni slot de herramientas en el upstream; la fila `tool-slot` está abierta.
- Razonamiento multi-paso y agentes: no disponible; la card no documenta capacidades de agente.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible; no se documentan.

## Casos de uso

- Investigación sobre decodificación especulativa: el repositorio puede servir para estudiar el formato de un draft model de la familia DFlash2, aunque la card advierte que ningún token se ha generado todavía desde ningún checkpoint de esta familia.
- Reproducción de flujos de "baking" de circuitos: útil para quien quiera entender la metodología propuesta (manifiestos `qwencoin-circuits.json`, ficheros de conformidad SHA256/LEANIFY/NODE) y las razones por las que el gate falla.
- Auditoría de model cards: caso de estudio de una card que documenta honestamente el estado fallido de un artefacto, con tabla de gate y lista de trabajo abierta.
- Docencia sobre licencias y atribución: ejemplo de preservación de términos upstream y de aclaración de no-claims.
- Pruebas de carga de safetensors en transformers/vLLM: el archivo bfloat16 de 0,74 GiB permite experimentar con loaders, aunque sin garantía de que el forward funcione.
- Referencia para integraciones ROCm/MLX/MPS: la card menciona PRs abiertos de TensorFold para estos backends, útiles como punto de partida para quien implemente loaders alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo bfloat16 ocupa 0,74 GiB, por lo que en teoría cabría en GPUs consumer de 8 GB o más; sin embargo, la card no confirma que el forward funcione.
- GPU recomendadas: la card incluye una tabla de compatibilidad con 24 GB, 36 GB y 128 GB (Strix Halo), marcando "yes" en las tres columnas para el safetensors bfloat16.
- ¿Cabe en consumer GPU? Sí según el tamaño del archivo, pero la ausencia de un loader funcional (`stock-loader: fail`) impide confirmarlo en la práctica.
- Opciones de despliegue: la card indica transformers / vLLM (safetensors); la librería declarada es sglang. No hay GGUF ni cuantizaciones en el repositorio. TensorFold (ROCm, MLX, MPS) está en PRs abiertos y sin tokens generados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-Dflash2-Qwencoin | 395.158.784 | no disponible | apache-2.0 | Bake abierto, gate con fallos |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | no disponible | no disponible | apache-2.0 (upstream) | Modelo base de referencia |
| Qwen3 (familia, `model_type: qwen3`) | no disponible | no disponible | no disponible | Familia upstream citada en la card |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El propio autor retira las afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos de este commit; el gate es el único estado válido.
- `stock-loader: fail`: la clase `DFlash2DraftModel` no existe en transformers, por lo que el checkpoint no carga con el loader estándar.
- `forward-reads-circuit: fail`: el checkpoint preparado no tiene mapa de pesos; una construcción que no produjo tensores no es un bake.
- Sin plantilla de chat ni slot de herramientas nativo detectado en el upstream, lo que limita el uso conversacional y el tool calling.
- Solo precisión completa (bfloat16); no hay GGUF ni cuantizaciones en el repositorio, lo que restringe el despliegue en entornos con poca VRAM.
- No hay evidencias de generación de tokens desde ningún checkpoint de esta familia; el artefacto no está validado para producción.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Restricciones de licencia: se preservan los términos del upstream `RadixArk/Qwen4-35B-A3B-Dflash2`; las restricciones de uso aceptable del modelo base aplican en su totalidad.
- El nombre del repositorio ("Qwencoin") puede inducir a confusión: la card aclara que no es Qwencoin ni Leanify.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Dflash2-Qwencoin
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
