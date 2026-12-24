# sanggusti/dev-gsm8k-min-kto-smoke-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-smoke-pref-r1` es un checkpoint experimental de ajuste fino por preferencias publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado con el método KTO (Kahneman-Tversky Optimization) dentro de un estudio de ajuste por preferencias nativo, identificado por el autor como una ejecución de desarrollo no registrada y de tipo piloto/smoke test.

El modelo se etiqueta para el idioma minangkabau (`min`), una lengua regional de Indonesia, y forma parte de una línea de trabajo orientada a lenguas de bajos recursos. El nombre del checkpoint sugiere que el entrenamiento se realizó sobre datos de tipo GSM8K en dicho idioma, aunque la model card no documenta el conjunto de datos empleado.

Su relevancia es acotada: no es un modelo listo para producción, sino un artefacto de investigación publicado para trazabilidad de experimentos. No incluye evaluación alguna, no registra hiperparámetros más allá de la configuración del adaptador y la información disponible sobre arquitectura y entrenamiento es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-2B; tipo de arquitectura no especificado en la informacion) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | min (minangkabau), segun la model card; lista completa no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano del repo de 3.9 GB, 85 descargas, 0 likes, creado el 2026-12-06 y actualizado el 2026-12-21. El modelo base declarado es `Qwen/Qwen3.5-2B` (el campo `base_model` figura como adaptador sobre dicho modelo). El recuento de parametros no esta verificado por la plataforma, por lo que no debe inferirse tamano de pesos ni requisitos de VRAM a partir de el.

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base `Qwen/Qwen3.5-2B`, pero la model card no detalla el tipo de arquitectura (transformer denso, MoE u otra), la longitud de contexto ni las caracteristicas tecnicas del backbone. El ajuste se realiza mediante LoRA con rango `lora_r = 16`, `lora_alpha = 32` y `lora_dropout = 0.05`, aplicado sobre los modulos `['k_proj', 'gate_proj', 'in_proj_b', 'v_proj', 'in_proj_z', 'o_proj', 'in_proj_a', 'out_proj', 'q_proj', 'up_proj', 'down_proj', 'in_proj_qkv']`. La presencia de modulos `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b` indica que el backbone incorpora capas con proyecciones de tipo SSM o hibridas, aunque no se confirma en la documentacion.

El metodo de entrenamiento es KTO (Kahneman-Tversky Optimization), una tecnica de ajuste por preferencias que no requiere pares estrictos de respuesta elegida/rechazada. No se registra el conjunto de datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron fases adicionales de RLHF, SFT o DPO. El autor describe el checkpoint como una ejecucion de desarrollo (pilot/smoke run) fuera del registro del estudio, con la nota de linaje de que los pines de datos estan en `data/dataset_revisions.json` y la contabilidad del estudio en `docs/experiments.md`, seccion 3. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto en un modelo afinado para el idioma minangkabau (`min`), segun la etiqueta declarada.
- Se asume capacidad conversacional derivada del modelo base y de la etiqueta `conversational`, aunque no se documenta explicitamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no especificada: la lista de idiomas soportados no esta disponible.
- Al ser un checkpoint sin evaluar, no hay evidencia publicada de que las capacidades heredadas del modelo base se conserven tras el ajuste KTO.

## Casos de uso

- Reproduccion de experimentos de ajuste por preferencias: el checkpoint sirve como referencia de una ejecucion KTO con LoRA sobre `Qwen/Qwen3.5-2B`, util para comparar configuraciones de adaptador en estudios de investigacion.
- Trazabilidad de estudios de lenguas de bajos recursos: al estar etiquetado con el idioma `min`, puede emplearse como punto de partida para documentar pipelines de ajuste en minangkabau, siempre con evaluacion posterior propia.
- Base para nuevas iteraciones de ajuste: los pesos LoRA pueden cargarse en el modelo base para continuar entrenamiento con datos adicionales o cambiar de metodo a DPO/ORPO.
- Linea base negativa en estudios de preferencias: al ser una ejecucion piloto sin evaluar, puede usarse como referencia de "checkpoint sin ajuste de calidad" frente a versiones posteriores evaluadas.
- Pruebas de infraestructura de inferencia: permite validar pipelines de carga de adaptadores con transformers sobre un modelo de base 2B en entornos de desarrollo.
- Documentacion metodologica: sirve para ilustrar la estructura de linaje que el autor define (pines de datos, exportaciones de evaluacion, libro de experimentos) en articulos o guias sobre gestion de experimentos.
- No se recomienda como modelo para atencion al cliente, generacion de codigo en produccion ni tareas que requieran fiabilidad, dado que no tiene evaluacion publicada y su proposito declarado es de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han encontrado evaluaciones de este checkpoint en `logs/` y que ninguna exportacion de barrido lo referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 3.9 GB y el recuento de parametros no esta verificado, por lo que no se deben inferir requisitos de memoria a partir de ese dato.
- GPU recomendadas: no disponibles. Por el tamano del repo y el modelo base declarado de 2B, es razonable esperar que el modelo pueda cargarse en GPU consumer, pero esto no esta confirmado en la informacion proporcionada.
- Cabe en GPU consumer: no disponible (sin datos verificados).
- Opciones de despliegue: transformers (libreria declarada). No se documentan configuraciones para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF. La etiqueta `endpoints_compatible` figura en los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos verificados de parametros, contexto y rendimiento. La referencia mas cercana es el propio modelo base `Qwen/Qwen3.5-2B`, del que este checkpoint es un adaptador LoRA afinado con KTO en el idioma `min`.

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto/smoke): el autor lo declara explicitamente como una ejecucion de desarrollo fuera del registro del estudio.
- Sin evaluacion: no hay resultados de benchmarks ni exportaciones de evaluacion que respalden su calidad.
- Datos de entrenamiento no registrados: se desconoce el conjunto de datos, su tamano y su composicion, lo que impide evaluar sesgos y cobertura.
- Hiperparametros incompletos: solo se registra la configuracion del adaptador LoRA; no se documentan tasa de aprendizaje, numero de pasos, epocas ni esquema de preferencias.
- Arquitectura y contexto desconocidos: no se detallan la arquitectura del backbone, la ventana de contexto ni las capacidades que se conservan del modelo base.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; el ajuste por preferencias sobre un modelo sin evaluar no garantiza reduccion de alucinaciones.
- Cobertura de idiomas limitada: la etiqueta declara solo `min` (minangkabau); el comportamiento en castellano u otros idiomas no esta documentado.
- Licencia MIT: permite uso comercial y modificaciones con atribucion, pero la ausencia de evaluacion desaconseja su uso en produccion sin validacion previa.
- El recuento de parametros del repositorio no esta verificado por la plataforma; no deben extraerse conclusiones de tamano o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-smoke-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Referencias internas citadas en la model card (no enlazadas): `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`, `docs/experiments.md` (seccion 3)
