# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix es una distribucion cuantizada del modelo Ornith-1.5-9B, publicada por Xylolabs, especificamente empaquetada para su ejecucion en las NPU Tensix de Tenstorrent. El modelo base, desarrollado por el equipo de Ornith AI, es un transformer de 9 mil millones de parametros construido sobre la arquitectura Qwen3.5, orientado a generacion de texto en ingles y coreano. Esta version concreta no es un modelo nuevo, sino una conversion de pesos a un formato propietario de tiles Tensix con cuantizacion de bloque flotante de 4 y 8 bits (bfloat4_b y bfloat8_b), pensada para desplegarse sobre hardware de aceleracion dedicado.

La relevancia de esta publicacion radica en que demuestra el flujo de trabajo de cuantizacion post-entrenamiento (GPTQ con formatos de bloque flotante) aplicado a un modelo de 9B para un backend hardware no convencional, las NPU Tensix de Tenstorrent (familia Blackhole, como el TT-QuietBox 2). Frente a las distribuciones habituales en GGUF o safetensors para GPU, este repositorio ofrece pesos empaquetados como tiles TT-NN que cargan directamente con el runtime tensix-runner, con una divergencia media de KL de 0.0545 respecto al checkpoint BF16 de referencia.

El repositorio ocupa 9.652 GB e incluye unicamente la carpeta `bfp4-packed/`. No se han publicado resultados de benchmarks de rendimiento en la informacion disponible, y la model card indica que ninguna carpeta del repositorio tiene todavia un resultado destacado sobre Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (con capas DeltaNet y atencion) |
| Parametros totales | 9 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (entradas DeltaNet, Q/K/V de atencion y MLP), bfloat8_b (salidas DeltaNet/atencion), resto bf16; empaquetado como tiles Tensix |
| Idiomas soportados | en, ko |
| Licencia | MIT (modelo base); Apache 2.0 upstream de Qwen3.5 |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`); desmpaquetable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea una arquitectura derivada de Qwen3.5, que combina mecanismos de atencion con capas DeltaNet (una variante de atencion lineal/recurrente). Esta distribucion concreta no entrena el modelo, sino que aplica cuantizacion post-entrenamiento GPTQ con formatos de bloque flotante (BFP) adaptados al hardware Tensix. Segun la model card, las entradas de DeltaNet, las proyecciones Q/K/V de atencion y las capas MLP se almacenan en bfloat4_b, mientras que las salidas de DeltaNet y atencion usan bfloat8_b, manteniendo el resto en bf16. El resultado se empaqueta como tiles TT-NN para carga directa en NPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, mas alla de la referencia a la publicacion "From Self-Scaffolding to Self-Improvement" del equipo Ornith. La innovacion tecnica destacable de esta distribucion es el propio pipeline de cuantizacion BFP-GPTQ para Tensix, con una divergencia KL media de 0.0545 frente a BF16, y la posibilidad de desmpaquetar los pesos a bf16 mediante la herramienta `tensix_bfp.packed` para su uso en Transformers.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y respuesta a instrucciones heredados del modelo base Ornith-1.5-9B.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.
- Ejecucion en NPU Tensix de Tenstorrent mediante el runtime tensix-runner.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal de esta distribucion es ejecutar un modelo de 9B sobre NPU Tensix (por ejemplo, TT-QuietBox 2) usando tensix-runner, sin necesidad de GPU convencional.
- Investigacion en cuantizacion BFP: sirve como referencia practica para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad de un transformer de 9B, con una metrica de divergencia KL publicada (0.0545).
- Evaluacion de pipelines de conversion: permite validar el flujo tensix-bfp-gptq desde un checkpoint BF16 hasta tiles empaquetados y de vuelta a bf16.
- Prototipado de inferencia en entornos de bajo consumo: al reducir el peso a 9.652 GB empaquetados, facilita pruebas en dispositivos con memoria limitada frente al checkpoint BF16 completo.
- Generacion de texto en ingles y coreano: util para aplicaciones de asistencia textual o resumen en esos dos idiomas sobre infraestructura Tensix.
- Comparacion de backends hardware: permite medir la calidad (via KL) y el comportamiento de un mismo modelo base en NPU frente a despliegues en GPU con otros formatos de cuantizacion.

## Benchmarks y rendimiento

La model card unicamente reporta la divergencia de calidad frente a BF16 para la carpeta empaquetada:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4-packed/`) | DeltaNet/atencion/MLP bfloat4_b, salidas bfloat8_b, resto bf16, tiles Tensix | 9.652 | 0.0545 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) ni de rendimiento (throughput, latencia) en la informacion disponible. La model card indica explicitamente que ninguna carpeta del repositorio tiene todavia un resultado destacado sobre Tenstorrent Blackhole (TT-QuietBox 2).

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (familia Blackhole, p. ej. TT-QuietBox 2). No esta pensado para GPU convencional en su formato empaquetado.
- VRAM/memoria: el repositorio empaquetado ocupa 9.652 GB; se requiere memoria en la NPU suficiente para cargar los tiles completos.
- GPU recomendadas: no aplica para el formato Tensix; para el checkpoint bf16 desmpaquetado se necesitarian aproximadamente 18 GB en BF16 (estimacion a partir de 9B parametros), aunque este dato no se confirma en la informacion.
- Cabe en GPU consumer: no disponible para el formato empaquetado; el checkpoint bf16 desmpaquetado podria caber en GPU de 24 GB, pero no se confirma.
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) para ejecucion directa; `tensix_bfp.packed` de tensix-bfp-gptq para desmpaquetar a bf16 y usar con Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix | ~9B | no disponible | Tensix tiles (BFP4/BFP8) para NPU Tenstorrent | MIT | Hugging Face (174 descargas) |
| Ornith-1.5-9B (base) | ~9B | no disponible | safetensors/BF16 para GPU | MIT | Hugging Face |
| Qwen3.5 (upstream) | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado en hardware: los pesos empaquetados solo cargan con tensix-runner (e4361257 o posterior) sobre NPU Tensix; no son utilizables directamente en GPU sin desmpaquetar.
- Cobertura idiomatica limitada: solo ingles y coreano segun los metadatos; el rendimiento en castellano no esta garantizado.
- Divergencia de calidad: la cuantizacion BFP4/BFP8 introduce una KL media de 0.0545 frente a BF16, lo que implica cierta perdida de fidelidad en las distribuciones de salida.
- Sin benchmarks de tareas: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, lo que dificulta evaluar su calidad practica.
- Sin resultados en Blackhole: la model card reconoce que no hay resultados destacados sobre TT-QuietBox 2, por lo que el rendimiento real en ese hardware es incierto.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en esta distribucion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: MIT para el modelo base, con aviso de copyright Apache 2.0 de Qwen3.5 en `UPSTREAM_QWEN_LICENSE`; conviene revisar `NOTICE` para cambios respecto al upstream.
- Actualizaciones recientes: la carpeta `bfp4/` desmpaquetada se elimino el 2026-12-12; solo queda `bfp4-packed/`, lo que puede romper scripts que apunten a la ruta antigua.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Publicacion de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
