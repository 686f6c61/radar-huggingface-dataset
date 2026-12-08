# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix es una distribucion cuantizada del modelo Nanbeige4.3-33B, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo base, desarrollado por el equipo Nanbeige, es un transformer de 33.000 millones de parametros orientado a generacion de texto en ingles y chino. Esta version concreta no introduce cambios en la arquitectura ni en el entrenamiento: su aportacion es un esquema de cuantizacion de bloque en coma flotante (block floating point) denominado BFP4, que reduce el peso de los pesos de atencion y MLP a bfloat4_b manteniendo el resto en bf16.

El resultado es un paquete de 22,07 GB (frente a los 66,3 GB del repositorio completo con todos los formatos) que puede cargarse directamente en hardware Tensix mediante tt-metal y ttnn, o bien ejecutarse en GPU convencional a traves de Transformers cargando los pesos como bfloat16. La cuantizacion reporta una divergencia media de KL de 0,0702 frente al modelo en BF16, medida sobre 16.220 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

La relevancia de esta ficha radica en que ejemplifica una tendencia practica: la aparicion de artefactos de cuantizacion especificos para aceleradores no-GPU (NPU, TPU, ASIC de inferencia) que permiten desplegar modelos de 33B en entornos de borde o centros de datos con hardware alternativo. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun tags del repo); detalles del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 33.000 millones (33B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP; resto en bf16); carpeta `bfp4/` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` e indice `model.safetensors.index.json`); pensado para ttnn/Tensix y compatible con Transformers |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Nanbeige4.3-33B mas alla de su pertenencia a la familia Llama (tag `llama`) y su naturaleza de modelo causal para generacion de texto. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion (MHA/GQA/MQA), funcion de activacion ni detalles del tokenizador. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o similares.

La innovacion tecnica de esta distribucion es el esquema de cuantizacion BFP4: los pesos de las proyecciones de atencion y de las capas MLP se almacenan en formato bfloat4_b (bloque de coma flotante de 4 bits), mientras que el resto de tensores permanece en bf16. El repositorio incluye herramientas (`pack_tensix.py` y `verify_grid.py`, procedentes de tensix-bfp-gptq v0.1.0) para empaquetar matrices en el formato Tensix y verificar el round-trip de los valores empaquetados. La carga en GPU se realiza con Transformers 5.22.2 o superior, indicando `dtype="bfloat16"`, lo que sugiere que los pesos cuantizados se de-cuantizan a bf16 al vuelo.

## Capacidades

- Generacion de texto causal en ingles y chino.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card es una pregunta factual simple).
- Ejecucion sobre aceleradores Tensix de Tenstorrent mediante ttnn, con layouts TILE y memoria DRAM.
- Compatibilidad con el ecosistema Transformers para inferencia en GPU (carga en bf16).
- Capacidades especificas del modelo base (codigo, matematicas, tool calling, agentes, vision, thinking mode) no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso de uso principal es ejecutar un modelo de 33B en NPU Tensix, empaquetando las matrices con `pack_tensix.py` y cargandolas con ttnn en formato bfloat4_b. Es adecuado porque el artefacto esta disenado y verificado para ese backend.
- Inferencia en GPU con espacio limitado: cargando la carpeta `bfp4/` con Transformers en bf16, se obtiene un checkpoint funcional sin necesidad de descargar los 66 GB del repo completo, util para entornos con almacenamiento restringido.
- Generacion de texto en ingles y chino: el modelo cubre ambos idiomas, por lo que sirve para asistentes de redaccion o resumen en entornos bilingues.
- Chat conversacional: la plantilla de chat permite integrarlo en interfaces de dialogo multi-turno con `apply_chat_template`.
- Validacion de pipelines de cuantizacion: los scripts `verify_grid.py` y el round-trip con `--device` permiten comprobar la fidelidad de la cuantizacion BFP4 antes de desplegar en produccion.
- Investigacion en cuantizacion de bajo bit: el par (modelo BF16, artefacto BFP4) y la metrica KL publicada sirven como referencia para estudiar el impacto de bfloat4_b en la calidad de salida.
- Prototipado en entornos de borde con aceleradores no-GPU: util para equipos que evaluan alternativas a GPU en inferencia de modelos de ~33B.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente al modelo en BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Tamano empaquetado (`bfp4/`) | 22,070 GB |
| KL medio frente a BF16 | 0,0702 |
| Cobertura de la medicion KL | 16.220 posiciones (WikiText-2 test en ingles y Wikipedia en coreano) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 66 GB para los pesos (33B x 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para comodidad.
- VRAM estimada cargando el artefacto BFP4 y de-cuantizando a bf16: similar a la anterior en el momento de la inferencia en GPU, ya que la carga se hace con `dtype="bfloat16"`.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`. No se indica soporte verificado en RTX 4090 (24 GB), que no cabria con los pesos completos en bf16.
- Hardware especifico: NPU Tensix de Tenstorrent, con tt-metal y ttnn; el artefacto esta pensado para este backend.
- Opciones de despliegue: Transformers >= 5.22.2 (GPU), ttnn/tt-metal (Tensix). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix (esta ficha) | 33B | no disponible | Apache 2.0 | Hugging Face, formato BFP4 para Tensix |
| Nanbeige4.3-33B (base) | 33B | no disponible | Apache 2.0 | Hugging Face, BF16 |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL medio 0,0702) frente a BF16; no es una copia exacta del modelo base y puede degradar tareas sensibles a precision.
- La medicion de KL se realizo sobre texto en ingles y coreano, no sobre chino, pese a que el modelo declara soporte de chino; la fidelidad en ese idioma no esta cuantificada.
- El modelo base solo declara ingles y chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- El uso esta pensado para el backend Tensix; la ruta en GPU requiere Transformers >= 5.22.2 y de-cuantiza a bf16, por lo que no ahorra VRAM en inferencia convencional.
- Aunque la licencia es Apache 2.0, conviene revisar `NOTICE` y `LICENSE` del repositorio para los cambios introducidos por el cuantizador.
- No se han publicado evaluaciones de tareas estandar, por lo que la calidad real en produccion no puede contrastarse con benchmarks publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Codigo del cuantizador (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado y verificacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card, dentro del propio repo de Hugging Face)
