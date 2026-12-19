# shikhyy/drevk-qwen35-4b-diagnostic-lora

## Resumen

DREVK-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario shikhyy, que transforma paquetes estructurados de evidencia de incidentes de seguridad (formato `dre-v1`) en planes de diagnóstico JSON restringidos. El adaptador no genera texto libre: su salida es un único objeto JSON con campos como `classification`, `severity`, `affected_assets`, `evidence_refs`, `failure_path`, `test_plan`, `verification_assertions`, `rollback_requirements`, `human_approval_required` y `uncertainty`.

El modelo resuelve un problema concreto de respuesta a incidentes en entornos con agentes y herramientas: convertir evidencia heterogénea (procedencia de agentes, evidencias de MCP y herramientas, procedencia de artefactos y criptografía, observaciones de red, evidencias de recuperación, vista de políticas y acciones permitidas) en un plan de diagnóstico estructurado y verificable. Su relevancia radica en que está entrenado exclusivamente con oráculos deterministas de un simulador, sin etiquetado por LLM, lo que permite auditar la cadena de verdad de las etiquetas.

El adaptador se entrenó mediante SFT de instrucciones con LoRA (r=16, alpha=32, dropout=0, all-linear) durante 1 época, con learning rate 5e-5, schedule coseno, batch=max y `train_on_inputs=false`, sobre 1.266 filas prompt/completion del dataset `drevk-v2-train`. El repositorio ocupa 0,1 GB y contiene pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adaptador sobre transformer Qwen/Qwen3.5-4B (PEFT) |
| Parametros totales | no disponible (adaptador LoRA; modelo base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a los términos del modelo base más la licencia del repositorio DREVK) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B mediante PEFT. La configuración LoRA es r=16, alpha=32, dropout=0 y all-linear, entrenada durante 1 época con learning rate 5e-5, schedule coseno, batch=max y `train_on_inputs=false`. El entrenamiento se realizó en la plataforma Adaption AutoScientist (experimento `5d62000e-c907-460c-bb3a-df43d3e02385`).

El dataset `drevk-v2-train` contiene 1.266 filas prompt/completion generadas de forma determinista por el simulador/oráculo DREVK (dataset de Adaption `c7ffa339-f951-43c0-a6ca-8c94a70b8a65`), importadas en bruto sin aumento de datos. La verdad de referencia proviene únicamente de oráculos deterministas del simulador, sin etiquetas juzgadas por LLM. La evaluación se realizó sobre un conjunto de test sellado y congelado de 6 casos (`submission/frozen-evaluation.jsonl`), una muestra de variantes held-out de 24 casos repartidos en tres escenarios held-out, y el harness `research/eval-harness/evaluate.py`. La model card menciona una línea base con Qwen3.5-397B alojado (métricas en `metrics/` del repositorio) y una win-rate de AutoScientist frente al base sin ajustar registrada en el experimento.

## Capacidades

- Clasificación de incidentes de seguridad en categorías definidas: manipulación de entrada de agentes, desajuste de integridad de herramientas, violaciones de identidad/delegación, fallos de firma de artefactos y procedencia de build, violaciones de política de red, fallos de dependencias y rutas de recuperación, incidentes compuestos, operaciones benignas y abstención por evidencia insuficiente.
- Generación de planes de diagnóstico JSON restringidos al esquema `dre-v1`, con campos de severidad, activos afectados, referencias de evidencia, ruta de fallo, plan de pruebas, aserciones de verificación, requisitos de rollback, necesidad de aprobación humana e incertidumbre.
- Razonamiento estructurado sobre evidencia heterogénea (procedencia de agentes, MCP/herramientas, artefactos/criptografía, red, recuperación, políticas).
- Abstención explícita cuando la evidencia es insuficiente.
- No soporta tool calling ni function calling de forma nativa: la salida es un JSON de diagnóstico, no llamadas a herramientas.
- No hay capacidades multimodales, de visión, audio ni modo de razonamiento extendido documentadas.
- Capacidades multilingües: no disponibles (la model card no las documenta).

## Casos de uso

- Triaje automatizado de incidentes en plataformas de agentes: el adaptador recibe un paquete `dre-v1` con procedencia de agentes y evidencias de herramientas MCP y devuelve una clasificación y severidad consistentes con el esquema, lo que permite encolar el incidente en el flujo de respuesta adecuado sin revisión manual inicial.
- Validación de integridad de cadena de suministro: ante evidencias de firma de artefactos y procedencia de build, el modelo produce un `failure_path` y un `test_plan` que alimentan los validadores deterministas de DREVK antes de cualquier acción.
- Detección de violaciones de identidad y delegación: el modelo clasifica incidentes de delegación y propone `verification_assertions` que el sistema puede comprobar de forma automática.
- Análisis de incidentes de red: con observaciones de red y vista de políticas, el adaptador genera un plan con acciones permitidas y requisitos de rollback, útil en pipelines de respuesta automatizada con aprobación humana obligatoria.
- Diagnóstico de fallos compuestos: el modelo maneja incidentes compuestos combinando evidencias de múltiples planos y emite un plan único con incertidumbre explícita, lo que reduce la fragmentación de análisis entre equipos.
- Generación de planes de prueba y rollback para operaciones de recuperación: el adaptador produce `test_plan`, `verification_assertions` y `rollback_requirements` que pueden integrarse en runbooks ejecutables tras validación determinista.
- Filtrado de operaciones benignas y abstención: el modelo distingue operaciones benignas de incidentes reales y se abstiene cuando la evidencia es insuficiente, lo que evita falsos positivos en sistemas de alerta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un conjunto de test sellado de 6 casos, una muestra held-out de 24 casos, una línea base con Qwen3.5-397B alojado y una win-rate de AutoScientist frente al base sin ajustar, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general, un modelo base de 4B en precisión bf16 requiere aproximadamente 8-10 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB, pero estos valores no están confirmados en la model card.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la model card muestra carga mediante `peft` y `transformers` (`PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-4B`). No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para diagnóstico de incidentes de seguridad sobre modelos de 4B).

## Limitaciones y advertencias

- La salida del modelo es no confiable por diseño: sus planes deben pasar los validadores deterministas de DREVK (esquema, resolución de IDs de evidencia, enumeración de acciones permitidas, restricciones de política) antes de considerarse cualquier acción. El modelo no puede autorizar, ejecutar ni mutar nada.
- Entrenado y evaluado solo sobre la taxonomía sintética de escenarios S1-S5; la generalización a familias de escenarios no vistas no está medida.
- Los tamaños de muestra de evaluación son pequeños (6 casos en el test sellado, 24 en la muestra held-out).
- Riesgo de alucinación en referencias de evidencia y campos del plan si la entrada no sigue el formato `dre-v1` esperado; la decodificación debe hacerse con temperatura 0 y parseando el primer objeto JSON de la completion.
- Licencia no disponible de forma explícita: la model card remite a los términos del modelo base más la licencia del repositorio DREVK, por lo que el uso comercial debe verificarse contra ambos.
- Idiomas soportados no documentados; el formato de entrada y salida es JSON estructurado, lo que reduce la dependencia del idioma natural pero no la elimina.
- No se documentan sesgos conocidos ni comportamiento multilingüe.
- El adaptador depende del modelo base Qwen/Qwen3.5-4B; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/shikhyy/drevk-qwen35-4b-diagnostic-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (referenciado en la model card)
- Repositorio DREVK: no disponible como URL en la información proporcionada (la model card menciona `LICENSE`, `metrics/`, `submission/frozen-evaluation.jsonl` y `research/eval-harness/evaluate.py` dentro del repositorio)
- Dataset de entrenamiento (Adaption): `c7ffa339-f951-43c0-a6ca-8c94a70b8a65` (sin URL disponible)
- Experimento AutoScientist: `5d62000e-c907-460c-bb3a-df43d3e02385` (sin URL disponible)
