# tiny-random/qwen4-moe

## Resumen

`tiny-random/qwen4-moe` es un checkpoint de inicialización aleatoria de tamaño mínimo derivado de `Qwen/Qwen4-35B-A3B`, publicado por el usuario `tiny-random` con fecha de diciembre de 2026. No es un modelo entrenado ni utilizable para inferencia real: su propósito es servir como fixture de pruebas para validar que el cargador de pesos, la arquitectura y los kernels de los distintos runtimes (Transformers, SGLang) procesan correctamente el layout de tensores del modelo original.

El modelo reproduce la arquitectura Qwen4MoE (transformer híbrido con mezcla de expertos, atención lineal combinada con QSA, capas PLE y torre de visión) pero con dimensiones drásticamente reducidas: 5,41 millones de parámetros frente a los 56,82 mil millones del checkpoint fuente. Conserva, sin embargo, el vocabulario completo de 248.320 tokens, el contrato de carga `Qwen4MoeForConditionalGeneration` y el esquema de pesos `mtp.*`.

Su relevancia es exclusivamente de ingeniería: permite a desarrolladores de frameworks verificar la compatibilidad con la arquitectura Qwen4 MoE sin necesidad de descargar 113,65 GB de pesos. La model card advierte explícitamente de que la generación no es significativa al estar los pesos inicializados al azar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoE (transformer híbrido con MoE, atención lineal + QSA, PLE y visión) |
| Parámetros totales | 5.405.723 |
| Parámetros activos | no disponible (el checkpoint fuente es 35B-A3B; este tiny no declara activos) |
| Longitud de contexto | no disponible (el ejemplo de SGLang usa `--context-length 2048`) |
| Tipos de cuantización | no disponible (pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El checkpoint replica la topología de Qwen4 MoE con capas reducidas: 8 capas de backbone con hidden size 8 (frente a 40 capas y 2.048 del original), 16 cabezas Q y 2 KV con dimensión de cabeza 32. Mantiene el ciclo de atención de 3 capas lineales seguidas de 1 QSA, con dos ciclos completos, y las cabezas lineales de clave/valor con dimensiones 4/8 y cabeza 32. El bloque MoE usa 32 expertos enrutados con top-k 8 (frente a 256 expertos del original) y tamaño intermedio de experto/compartido de 128.

Conserva también los componentes auxiliares: Hyper-Connections con rango de mezcla 4, capas PLE (2 capas, órdenes n-grama 2 y 3, 8 cabezas por orden) con tabla de embeddings reducida a 9.216 filas y bucket base 512, y una torre de visión de profundidad 2 con hidden size 64 y salida 8 (frente a 27/1.152/2.048 del original). El MTP mantiene 1 capa QSA con fusión HC y embeddings de token compartidos. El M-RoPE intercalado se adapta a la cabeza de 32 dimensiones dividiendo sus 8 valores rotatorios como `[2, 1, 1]`.

No hay entrenamiento: los pesos son aleatorios. La model card documenta que el checkpoint conserva el contrato del cargador fuente, el embedding/head BF16 no atado de 248.320 filas y la tabla PLE fragmentada en 128 shards.

## Capacidades

- No dispone de capacidades funcionales reales: los pesos son aleatorios y la generación no es significativa.
- Sirve como fixture para validar la carga de tensores con `Qwen4MoeForConditionalGeneration` en Transformers (build con soporte nativo Qwen4 MoE, probado con snapshot 5.27.0).
- Permite verificar el pipeline `image-text-to-text` con procesador remoto (`trust_remote_code=True`) sobre entradas de imagen y vídeo.
- Valida el esquema de pesos `mtp.*` y la tabla PLE fragmentada en 128 shards.
- Compatible con SGLang a través de la rama `qwen4` (commit `b69214f3`), que mapea este tipo de modelo a su runtime Qwen4Exp.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en sentido funcional.

## Casos de uso

- Pruebas de integración en Transformers: cargar el checkpoint con `Qwen4MoeForConditionalGeneration.from_pretrained` para verificar que el build de desarrollo (5.27.0+) resuelve correctamente la arquitectura Qwen4 MoE sin errores de shape.
- Validación de kernels de atención: ejecutar el ciclo 3 lineales + 1 QSA con `attn_implementation="sdpa"` para comprobar que las dimensiones de cabeza (32) y el M-RoPE intercalado `[2, 1, 1]` se procesan sin fallos.
- CI de SGLang: lanzar `sglang serve` con la rama `qwen4` y `--mem-fraction-static 0.25` para verificar que el runtime Qwen4Exp carga el layout de tensores y arranca el servidor en hardware modesto (probado en H20).
- Test de offload de la tabla PLE: comprobar que el mecanismo de pinned offload de SGLang mantiene la tabla PLE en memoria de host y no rompe la inicialización.
- Desarrollo de procesadores multimodales: validar `apply_chat_template` con entradas de imagen y vídeo (frames predecodificados y `VideoMetadata`) sin necesidad de pesos reales.
- Verificación de contratos de vocabulario: asegurar que el embedding y el LM head no atados de 248.320 filas se cargan correctamente en pipelines que dependen del vocabulario fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo es de inicialización aleatoria y no produce salidas significativas, por lo que no procede evaluación de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el checkpoint pesa 10,86 MB en un único `model.safetensors` en BF16.
- GPU recomendadas: cualquier GPU con soporte BF16; el ejemplo de SGLang se verificó en una H20.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos unos pocos GB libres (el ejemplo de SGLang reserva `--mem-fraction-static 0.25`).
- Opciones de despliegue: Transformers (con soporte nativo Qwen4 MoE y `trust_remote_code=True`), SGLang rama `qwen4` (requiere `sglang-kernel==0.4.11` y FlashInfer 0.7.4). vLLM y SGLang main no incluyen aún implementación `qwen4_moe`.
- Latencia y throughput: no disponibles; irrelevantes al no ser un modelo funcional.
- Nota de entorno: en hosts con driver anterior a CUDA 13 (p. ej. R535) es necesario anteponer una librería de compatibilidad CUDA 13 en `LD_LIBRARY_PATH`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/qwen4-moe | 5,41 M | no disponible | Fixture de pruebas de arquitectura Qwen4 MoE | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 56,82 B (35 B activos) | no disponible | Modelo multimodal real (texto, imagen, vídeo) | no disponible | Hugging Face |
| Otros checkpoints `tiny-random` de transformers | variable | no disponible | Fixtures de pruebas de arquitecturas diversas | variable | Hugging Face |

La comparación relevante es con el modelo fuente: este checkpoint comparte arquitectura, vocabulario y contrato de carga, pero reduce parámetros en cuatro órdenes de magnitud y no es apto para uso productivo.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: la generación no es significativa y no debe usarse para ninguna tarea real.
- No es un modelo entrenado: no ha visto datos y no tiene capacidades de razonamiento, código, matemáticas ni visión funcional.
- Licencia no declarada: no hay garantías de uso comercial ni condiciones claras de redistribución.
- Idiomas no declarados: el vocabulario fuente se conserva, pero no hay comportamiento lingüístico verificable.
- Dependencia de builds específicos: requiere Transformers con soporte nativo Qwen4 MoE (snapshot 5.27.0) o la rama `qwen4` de SGLang en un commit concreto; vLLM y SGLang main no lo soportan.
- Riesgo de confusión: el nombre puede llevar a error si se interpreta como un modelo Qwen4 utilizable; es exclusivamente un fixture de ingeniería.
- Contexto máximo no documentado: el ejemplo de SGLang limita a 2.048 tokens, pero no se declara la ventana real del checkpoint fuente.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/qwen4-moe
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de creación: `.meta/create_model.py` (en el repo)
- Log de estructura: `.meta/model.log` (en el repo)
- Entorno: `.meta/env.json` (en el repo)
- SGLang (rama qwen4, commit b69214f35e86050e9e7663fefb0836c2b630b323): https://github.com/sgl-project/sglang
