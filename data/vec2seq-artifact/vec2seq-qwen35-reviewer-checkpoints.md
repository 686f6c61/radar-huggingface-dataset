# vec2seq-artifact/vec2seq-qwen35-reviewer-checkpoints

## Resumen

Vec2Seq reviewer checkpoints for Qwen3.5 es un artefacto de reproducibilidad publicado por el usuario `vec2seq-artifact` en Hugging Face. No es un modelo de lenguaje entrenado para generacion de texto, sino una coleccion de nueve checkpoints de "reconstructores" Vec2Seq que invierten representaciones internas (vectores ocultos) de vuelta a texto, usando como victimas tres modelos de la familia Qwen3.5 (0.8B, 4B y 9B). El objetivo es permitir a revisores reproducir un estudio sobre fuga de representaciones (representation leakage) sin necesidad de reentrenar.

El artefacto contiene exclusivamente pesos de inferencia (`model_slim`) de cada reconstructor, junto con configuraciones de entrenamiento portables y metadatos de evaluacion. Los pesos de las victimas Qwen3.5 congeladas, los tokenizadores y los textos crudos de entrenamiento/prueba no se incluyen y deben obtenerse por separado segun los terminos upstream. El repositorio ocupa 8,9 GB y se distribuye bajo licencia Apache 2.0, publico y sin gating.

Es relevante ahora porque documenta de forma auditable un ataque de inversion de representaciones sobre modelos de la familia Qwen3.5, una linea de investigacion activa en privacidad de modelos. La seleccion de los nueve checkpoints se hizo maximizando exact match sobre 400 pasajes de validacion bloqueados, con semilla unica (1234) y anchura de reconstruccion 128; no constituye una estimacion multi-semilla ni cubre las 135 configuraciones del estudio completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconstructor Vec2Seq sobre representaciones de Qwen3.5 (victima congelada); no es un transformer generativo standalone |
| Parametros totales | no disponible (el repo pesa 8.932.822.902 bytes en total para 9 checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la anchura de reconstruccion es 128 tokens |
| Tipos de cuantizacion | no disponible (exports en punto flotante PyTorch, `model_slim`) |
| Idiomas soportados | no disponible (depende de la victima Qwen3.5 y del corpus de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, `torch.load` con `weights_only=True`); no safetensors, no GGUF |

## Arquitectura y entrenamiento

Cada checkpoint es un reconstructor entrenado especificamente para una combinacion de modelo victima (Qwen3.5-0.8B, 4B o 9B) y superficie de observacion (secuencia completa, vector pooled o token final), con anchura de reconstruccion 128 y semilla 1234. No hay transferencia de checkpoint entre victimas ni entre interfaces: cada modelo/superficie tiene su propio reconstructor entrenado. Los exports conservan exactamente todos los tensores de `model_slim`; los campos de optimizador, scheduler, scaler, RNG y EMA estan a null, por lo que no permiten reanudar la trayectoria original de entrenamiento.

La seleccion de checkpoints se hizo maximizando exact match sobre 400 pasajes de validacion bloqueados, con desempate hacia el checkpoint mas tardio. Los resultados de test y de dominios externos no participaron en la seleccion. El artefacto incluye `resolved_config.json` por run, un manifiesto con revisiones inmutables de las victimas y mapeos SHA-256 original-a-export, y auditorias de igualdad de tensores verificadas con PyTorch 2.5.1+cu124. La inferencia requiere ademas el modelo Qwen congelado y tokenizador en la revision indicada en `metadata/model_revisions.json`, la arquitectura Vec2Seq y el perfil de runtime correspondiente, preservando la mascara de cache congelada, el left-padding, las convenciones de posicion, la decodificacion greedy de anchura forzada y el perfil de gradiente/atencion de restauracion registrado.

## Capacidades

- Inversion de representaciones: reconstruye texto a partir de estados internos (secuencia completa, vector pooled o token final) de modelos Qwen3.5 congelados.
- Reproducibilidad de investigacion: permite verificar puntuaciones archivadas de validacion interna y de dominios externos.
- Auditoria de integridad: checksums SHA-256 por fichero y auditoria de serializacion de los exports.
- Inspeccion sin victima: los checkpoints pueden cargarse en CPU con `weights_only=True` sin cargar el modelo Qwen.
- No soporta generacion de texto autonoma, tool calling, agentes, vision, audio ni modo thinking.
- No es un modelo AutoModel-compatible: no se puede usar como LM standalone.

## Casos de uso

- Revision de artefactos de investigacion: un revisor descarga el subconjunto y verifica con `sha256sum -c SHA256SUMS` que los ficheros coinciden con el manifiesto antes de evaluar el estudio.
- Reproduccion a nivel de evidencia: ejecutar los reconstructores con la victima Qwen3.5 y el runtime Vec2Seq para contrastar las puntuaciones de `internal_evaluations.csv` (1.000 pasajes de Wikipedia) y `external_evaluations.csv` (54 puntuaciones de dominio, seis por checkpoint).
- Auditoria de privacidad de modelos: estudiar cuanto texto es recuperable desde interfaces white-box especificas, informando evaluaciones de riesgo de fuga de representaciones.
- Analisis de superficies de observacion: comparar la fidelidad de reconstruccion entre secuencia completa, vector pooled y token final para un mismo modelo victima.
- Validacion de contratos de runtime: comprobar que una implementacion de Vec2Seq respeta las convenciones de cache-mask, padding y decodificacion greedy forzada descritas en las guias del repositorio.
- Docencia e investigacion en seguridad de ML: usar los checkpoints como caso de estudio reproducible de ataques de inversion sobre modelos open weights.
- Verificacion de integridad de exports: comparar los tensores de `model_slim` con los hashes originales recogidos en `checkpoint_manifest.csv`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el formato habitual (MMLU, HumanEval, GSM8K, etc.). El artefacto incluye metricas propias del estudio de inversion:

| Metrica | Definicion | Resultado |
|---|---|---|
| Validacion interna | Igualdad estricta de secuencia sobre 1.000 pasajes de Wikipedia retenidos | Puntuaciones archivadas en `metadata/internal_evaluations.csv` (no disponibles como valor numerico en la informacion proporcionada) |
| Evaluacion externa | Exact target-prefix match con clusters de prefijo ponderados por igual | 54 puntuaciones de dominio en `metadata/external_evaluations.csv` (no disponibles como valor numerico) |
| Seleccion de checkpoint | Exact match sobre 400 pasajes de validacion bloqueados | Maximizado; desempate hacia checkpoint posterior |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Los nueve exports suman 8,9 GB en disco; el consumo en GPU depende de la victima Qwen3.5 cargada (0.8B, 4B o 9B) y del runtime Vec2Seq.
- GPU recomendadas: no disponible. La victima de 9B sugiere GPU con al menos 24 GB de VRAM en precision reducida, pero no se confirma en la model card.
- Compatibilidad con GPU de consumo: no confirmada; depende de la victima y del perfil de runtime.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo AutoModel-compatible. Requiere PyTorch (auditado con 2.5.1+cu124) y la arquitectura Vec2Seq del repositorio companion.
- Latencia y throughput: no disponibles. No se realizo inferencia GPU nueva durante el export.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vec2seq-qwen35-reviewer-checkpoints | Artefacto de inversion de representaciones | no disponible | no aplica | Apache 2.0 | Publico, sin gating |
| Coleccion previa Vec2Seq Llama-2 | Artefacto de inversion (victima Llama-2) | no disponible | no aplica | no disponible | Publica (referenciada como sin cambios) |
| Coleccion previa Vec2Seq Qwen2.5 | Artefacto de inversion (victima Qwen2.5) | no disponible | no aplica | no disponible | Publica (referenciada como sin cambios) |

No se dispone de comparativas con modelos generativos porque este artefacto no es un LM standalone y no se publican benchmarks estandar.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto de forma autonoma ni es compatible con AutoModel; los pesos son un state dict de atacante.
- Los nueve checkpoints no reproducen las medias de tres semillas, la variabilidad entre runs de entrenamiento ni las anchuras de reconstruccion restantes del estudio de 135 fits.
- No hay transferencia entre victimas ni entre interfaces: cada modelo/superficie requiere su reconstructor entrenado.
- Cargar los mismos pesos con un runtime distinto no garantiza predicciones identicas; deben respetarse las convenciones de cache-mask, left-padding, posicion, decodificacion greedy y perfil de restauracion.
- Los exports tienen hashes distintos a los snapshots originales y no permiten reanudar el optimizador.
- No se incluyen pesos de victimas, tokenizadores, texto crudo de entrenamiento/prueba ni texto de predicciones; deben obtenerse por separado y cumpliendo los terminos upstream de Qwen.
- Uso previsto limitado a investigacion y revision autorizadas de fuga de representaciones; prohibido usar los pesos para recuperar texto privado de terceros sin permiso.
- Los resultados miden interfaces white-box especificas y no establecen recuperacion desde APIs cerradas ni constituyen una garantia de privacidad.
- Riesgo de alucinacion y sesgos: no aplica en el sentido habitual de un LM, pero las reconstrucciones pueden ser inexactas y no deben tratarse como recuperacion fiel del texto original.
- La informacion no detalla restricciones adicionales de la licencia Apache 2.0 mas alla de las estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vec2seq-artifact/vec2seq-qwen35-reviewer-checkpoints
- Evidencia de revision (estudio numerico completo): https://github.com/22081105/vec2seq-code/tree/8c636d7f745346f9fc5e824edc3d6fa3ca73376b/revision
- Guia de longitud de pasaje: https://github.com/22081105/vec2seq-code/blob/8c636d7f745346f9fc5e824edc3d6fa3ca73376b/revision/run_docs/passage_length/README.md
- Guia de evaluacion externa: https://github.com/22081105/vec2seq-code/blob/8c636d7f745346f9fc5e824edc3d6fa3ca73376b/revision/run_docs/external_domains/README.md
