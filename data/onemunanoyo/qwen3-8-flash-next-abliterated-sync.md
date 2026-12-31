# onemunanoyo/Qwen3.8-Flash-Next-Abliterated-Sync

## Resumen

Qwen3.8-Flash-Next-Abliterated-Sync es una variante "abliterated" (pesos editados para eliminar mecanismos de rechazo) del modelo Qwen3.8-Flash-Next, publicada por el usuario onemunanoyo en Hugging Face. El modelo parte del checkpoint abliterado de huihui-ai y de los pesos compartidos de hiru2005/Sync-shared, y se distribuye exclusivamente como GGUF cuantizado para el runtime Sync-Strata (packs Sync-XS, Sync-S y Sync-M). El resultado es un archivo GGUF de 32,69 GB (30,45 GiB) que actua como reemplazo directo del archivo compartido `Qwen3.8-Flash-Next-Sync-common.gguf`.

La intervencion es puramente de edicion de pesos, sin entrenamiento, fine-tuning ni destilacion: se modifican 72 tensores residuales densos en las capas 6-41 (`ffn_down_shexp.weight`, `ssm_out.weight` y `attn_output.weight`) con un factor α = 1,95. Todos los expertos MoE enrutados (24.576), las escalas de cuantizacion, el tokenizador, las tablas PLE, el head LM y las capas 0-5 y 42-47 permanecen identicos bit a bit al original. Ademas se ofrece un parche de 431 MiB para aplicar sobre una copia existente de los pesos compartidos.

El modelo es relevante para la comunidad de IA open source interesada en eliminacion de negativas (abliteration) y en despliegues MoE altamente cuantizados con arquitecturas hibridas (dense + SSM + MoE). Con aproximadamente 56,15 mil millones de parametros totales y una licencia comunitaria de Qwen, cubre un nicho especifico de experimentacion e investigacion en lugar de una produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: capas densas, SSM (`ssm_out`) y MoE enrutado, con tablas PLE y modulo `mtp-rt` |
| Parametros totales | 56.147.944.320 (~56,15 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion nativa en el archivo compartido); niveles exactos no detallados en la model card |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | GGUF (`native-gguf/Qwen3.8-Flash-Next-Abliterated-Sync-common.gguf`) + parche binario (`dense_mid_6_41_a195_dual.patch.bin`) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 33,1 GB |
| Tamano del GGUF comun | 32,69 GB (30,45 GiB), 32.692.038.016 bytes |
| Tamano del parche | 0,45 GB (431 MiB / 0,42 GiB) |
| Descargas | 834 |
| Likes | 0 |
| Pipeline | text-generation (con tag image-text-to-text) |
| Idiomas | no disponibles |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-Flash-Next, que la model card describe como un modelo hibrido que combina bloques densos con capas SSM (`ssm_out.weight`) y capas MoE enrutadas (24.576 expertos en `experts.v2.bin`). El conjunto de pesos compartido incluye ademas tablas PLE (probablemente embeddings posicionales o de posicion aprendidos, segun la nomenclatura del proyecto Sync-Strata) y un componente `mtp-rt` (multi-token prediction / runtime). El head de atencion incluye `attn_output.weight` y componentes QKV y routers de atencion, que no se modifican en esta edicion.

No se trata de un modelo entrenado por el autor del fork: la edicion es exclusivamente de pesos. El autor aplico una direccion de edicion (`refusal_dir.npy`, vector `float64`) sobre 72 tensores residuales densos en las capas 6-41 con factor α = 1,95, un procedimiento tipico de abliteration para suprimir comportamientos de rechazo. Los pesos base provienen de la version abliterada en BF16 de huihui-ai, que a su vez deriva del Qwen3.8-Flash-Next original. No hay datos disponibles sobre el numero de tokens de entrenamiento ni sobre el dataset del modelo original, y la model card no documenta RLHF, DPO ni otras tecnicas de alineacion.

El procedimiento se limita a los tensores indicados: el archivo de parche contiene el payload bruto de los 72 tensores editados y un manifiesto (`patch_manifest.json`) con offsets y hashes por tensor. El autor incluye un script `apply_patch.py` en Python 3 (solo biblioteca estandar) para aplicar el parche y auditar la integridad.

## Capacidades

- Generacion de texto en modalidad conversacional (tag `conversational`).
- Razonamiento y generacion de texto general, heredados del modelo base Qwen3.8-Flash-Next.
- Capacidad multimodal image-text-to-text (tag en el repositorio, aunque el pipeline principal declarado es text-generation).
- Ejecucion bajo el runtime Sync-Strata con los packs Sync-XS, Sync-S y Sync-M, todos alimentados desde el mismo archivo GGUF compartido.
- Drop-in replacement del archivo compartido: mismo tamano exacto en bytes que el archivo upstream, sin necesidad de flags adicionales en Sync-Strata.
- Aplicacion de parche sobre copias existentes de `hiru2005/Sync-shared` mediante `apply_patch.py`.
- Comportamiento conversacional con menor tasa de rechazo (efecto de la abliteration; no se publican metricas especificas del cambio).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la informacion disponible.

## Casos de uso

- Investigacion en abliteration y seguridad: el modelo sirve como referencia reproducible para estudiar el efecto de editar 72 tensores residuales densos con α = 1,95 sobre el comportamiento de rechazo, comparando con el modelo base no editado y con el abliterado de huihui-ai.
- Despliegue en Sync-Strata: entornos que ya ejecutan los packs Sync-XS, Sync-S o Sync-M pueden sustituir el archivo `Qwen3.8-Flash-Next-Sync-common.gguf` por este GGUF sin cambios de configuracion, ya que el tamano en bytes es identico.
- Evaluacion comparativa de variantes: los scripts de evaluacion incluidos (`audit/eval_summary.json`) permiten contrastar puntuaciones agregadas de Sync-XS y Sync-S frente al original, util para decidir si la edicion compensa en una carga concreta.
- Auditoria de integridad de pesos: el manifiesto y el script `--verify` permiten comprobar bit a bit que todo el archivo fuera de los 72 tensores editados coincide con el original, un requisito habitual en flujos de verificacion de artefactos.
- Prototipado de asistentes conversacionales sin restricciones en entornos cerrados de investigacion: la eliminacion de rechazos es util para probar limites de modelos y analizar sesgos, siempre con supervision humana.
- Estudio de arquitecturas hibridas dense+SSM+MoE con cuantizacion agresiva: el GGUF de 30,45 GiB permite experimentar con capturas y latencias de una arquitectura de ~56 mil millones de parametros en un unico archivo compartido.
- Integracion en pipelines de generacion de texto via endpoints compatibles (tag `endpoints_compatible`): el formato puede consumirse desde infraestructura tipo inferencia gestionada, siempre que el runtime soporte la variante GGUF de este modelo.

## Benchmarks y rendimiento

La model card referencia `audit/eval_summary.json` y una seccion `EVALUATION.md` con tablas de evaluacion, pero no incluye valores numericos concretos en la informacion proporcionada. El unico dato explicito es que se evaluo con los packs `Sync-XS` y `Sync-S` en Sync-Strata, y que el runtime fue verificado localmente. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF comun ocupa 30,45 GiB en disco; el autor advierte explicitamente que los tamanos de archivo no equivalen a requisitos de RAM o VRAM. No se publica una estimacion oficial de memoria en ejecucion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, una ejecucion completa del archivo comun en 16 bits no cabe en GPUs de consumo; en precisiones reducidas necesita aceleradores de nivel servidor (A100 80 GB, H100, L40S o similares). No se detalla una GPU concreta.
- Que tolera GPU consumer: no disponible. Con cuantizaciones agresivas del archivo compartido seria posible aproximarse a GPUs de gama alta con 24 GB (RTX 4090, RTX 3090), pero el autor no lo documenta ni lo recomienda.
- Opciones de despliegue: Sync-Strata (`Sync-XS`, `Sync-S`, `Sync-M` y Sync-Strata Desktop). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo servidor, pero no se listan runtimes como vLLM, llama.cpp, Ollama ni TGI. El autor solo menciona el CLI `strata` con `--native` y `--ple-gguf` apuntando al mismo archivo.
- Latencia y throughput: no disponibles.
- Aviso operativo: tras sustituir el archivo no debe ejecutarse la reparacion SHA-256 upstream de Sync-Strata sobre `native-gguf`, porque compara contra el hash original y marcaria o sobrescribiria esta copia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Distribucion |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Abliterated-Sync | 56,15 B totales (activos no disponibles) | no disponible | Evaluado con Sync-XS y Sync-S; cifras no publicadas | Qwen Community License 1.0 | GGUF compartido (30,45 GiB) + parche |
| Qwen/Qwen3.8-Flash-Next | no disponible en esta informacion | no disponible | Base de referencia | Qwen Community License 1.0 | Original |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | no disponible en esta informacion | no disponible | Fuente abliterada en BF16 | Qwen Community License 1.0 | BF16 |
| hiru2005/Sync-shared | Pesos compartidos (30,45 GiB) | no disponible | Upstream del formato Sync-Strata | no disponible en esta informacion | GGUF compartido |

Las tres alternativas son la cadena directa de derivacion, no competidores externos. No hay datos publicados en la informacion disponible para comparar con modelos de la misma categoria (misma tarea o mismo tamano) ajenos a esta familia.

## Limitaciones y advertencias

- La abliteration busca eliminar rechazos; puede degradar la utilidad, la coherencia en temas sensibles y la adherencia a politicas de seguridad. No hay metricas publicadas que cuantifiquen esa degradacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos; no se documentan mitigaciones ni tasas.
- El autor aclara que la eleccion del archivo compartido en los ejemplos de USAGE.md es una decision de ejemplo, no una recomendacion medida.
- Contexto, idiomas y parametros activos no estan documentados en la informacion disponible.
- Licencia: Qwen Community License 1.0; conviene revisar sus restricciones de uso comercial antes de desplegar (no se detallan en la informacion proporcionada).
- Requiere un pack Sync-Strata (Sync-XS, Sync-S o Sync-M) que contenga expertos enrutados, `mtp-rt`, tokenizador y tablas PLE; el repositorio solo trae el archivo denso compartido y el parche.
- No ejecutar la reparacion SHA-256 upstream de Sync-Strata sobre `native-gguf` tras sustituir el archivo.
- Al usar `strata` por CLI, `--native` y `--ple-gguf` deben apuntar al mismo archivo; con dos rutas distintas se registran los tensores densos dos veces.
- Solo se modifican 72 tensores; cualquier otro ajuste de abliteration en las capas 0-5 o 42-47, routers o expertos MoE no esta cubierto por esta edicion.
- El tag `image-text-to-text` aparece en el repositorio, pero no hay documentacion que acredite el flujo multimodal ni sus limites en esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Qwen3.8-Flash-Next-Abliterated-Sync
- Archivo GGUF comun: https://huggingface.co/onemunanoyo/Qwen3.8-Flash-Next-Abliterated-Sync/blob/main/native-gguf/Qwen3.8-Flash-Next-Abliterated-Sync-common.gguf
- Parche binario: https://huggingface.co/onemunanoyo/Qwen3.8-Flash-Next-Abliterated-Sync/blob/main/patch/dense_mid_6_41_a195_dual.patch.bin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fuente abliterada BF16: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Pesos compartidos Sync: https://huggingface.co/hiru2005/Sync-shared
- Runtime Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Apoyo al autor: https://ko-fi.com/onemunanoyo
