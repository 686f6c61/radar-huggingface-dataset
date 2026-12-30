# sameerkharel/CharCore-2B-GSPO

## Resumen

CharCore-2B-GSPO es un ajuste fino (LoRA, librería `peft`) del modelo base `unsloth/Qwen3.5-2B` desarrollado por el usuario `sameerkharel`. El modelo está especializado en una tarea muy concreta: convertir prompts breves de dirección de personajes 3D (alrededor de 20 tokens) en especificaciones JSON denominadas `CharSpec` (unos 110 tokens) con poses biomecánicamente válidas y parámetros de simulación de tela, además de realizar reelaboraciones no destructivas (*delta rework*) de especificaciones existentes. Está entrenado mediante RLVR (*Reinforcement Learning with Verifiable Rewards*) con los algoritmos GRPO y GSPO sobre el dataset `sameerkharel/CharCore-Physics-Dataset` (2.640 pares).

El modelo se posiciona como un especialista compacto para pipelines de animación de personajes en Blender (la model card menciona Blender 5.2) que evita bucles de prueba y error prolongados, giros de torso de 360 grados, rodillas invertidas y pilas de modificadores `Cloth`/`Armature` mal ordenadas. Su relevancia radica en su enfoque de bajo coste computacional: el repo pesa 0,2 GB, está pensado para inferencia en CPU mediante GGUF y está orientado a integración vía MCP (Model Context Protocol).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `unsloth/Qwen3.5-2B`); adaptador LoRA con `peft` |
| Parametros totales | 2B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (repositorio separado, p. ej. Q4_K_M); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `unsloth/Qwen3.5-2B` y se distribuye como adaptador LoRA (`peft`). El entrenamiento utiliza RLVR (*Reinforcement Learning with Verifiable Rewards*) con GRPO y GSPO, es decir, aprendizaje por refuerzo con recompensas verificables orientadas a la validez física y estructural de las especificaciones JSON generadas. El dataset de entrenamiento y evaluación es `sameerkharel/CharCore-Physics-Dataset`, con 2.640 pares. La model card menciona técnicas de "sparse-keyframes" y "delta-rework" como parte del pipeline de datos y evaluación, pero no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de SFT o DPO previas.

La innovación técnica destacable es la especialización en dos modos de operación: creación (*CREATE*), que genera `CharSpec` JSON con restricciones biomecánicas y de física de tela, y reelaboración (*DELTA REWORK*), que aplica parches no destructivos sobre especificaciones existentes con un coste medio de 52,3 tokens. También se menciona integración con MCP y un compilador de Blender (`blender_runtime/charcore_compiler.py`) para convertir el JSON en humanoides con skinning y tela.

## Capacidades

- Generación de texto especializada en especificaciones JSON (`CharSpec`) para animación de personajes 3D.
- Generación de parámetros de física de tela (`Cloth`) y ordenación correcta de pilas de modificadores (`Cloth` sobre `Armature`).
- Aplicación de restricciones biomecánicas (evitar giros de torso de 360 grados y rodillas invertidas).
- Reelaboración no destructiva (*delta rework*) de especificaciones existentes con bajo consumo de tokens.
- Soporte de "sparse-keyframes" para representación eficiente de animaciones.
- Integración con MCP (Model Context Protocol) según las etiquetas de la model card.
- Generación conversacional en inglés (pipeline `text-generation`).
- Capacidad de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Generación de personajes 3D desde prompts breves: el modelo transforma una descripción de ~20 tokens en un `CharSpec` JSON de ~110 tokens listo para compilar en Blender, reduciendo el trabajo manual de configuración de rigs y físicas.
- Reelaboración iterativa de animaciones: en lugar de regenerar la especificación completa, el modo *delta rework* aplica parches no destructivos con un coste medio de 52,3 tokens, adecuado para flujos de edición donde se ajustan poses o parámetros de tela de forma incremental.
- Automatización de pipelines de animación en Blender: el compilador `charcore_compiler.py` consume el JSON generado para producir humanoides con skinning y simulación de tela, integrándose en scripts de producción.
- Asistentes dentro de Blender vía MCP: el modelo puede exponerse como herramienta MCP para que un agente de IA genere o modifique personajes directamente desde el entorno de modelado.
- Prototipado rápido en CPU: al disponer de GGUF y ejecutarse con `llama-server` en CPU a velocidades declaradas de 150+ tok/s, es adecuado para estaciones de trabajo sin GPU dedicada.
- Validación y corrección de especificaciones: el modelo puede usarse para comprobar restricciones biomecánicas y de física de tela en `CharSpec` existentes antes de compilarlas, aunque la métrica de auto-corrección (*HEAL*) reportada es del 0,0%.
- Generación de datasets sintéticos de animación: al producir JSON estructurado y validable, puede alimentar pipelines de datos para otros modelos de animación.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 240 prompts no vistos (*locked unseen prompts*):

| Benchmark (n = 240) | Antes (base sin ajustar) | Después (CharCore-GSPO) |
|---|---|---|
| JSON estrictamente válido | 61,2% | 54,6% |
| 100% biomecánicamente seguro | 28,8% | 53,3% |
| CREATE: coincidencia exacta de física de tela | 0,0% | 34,2% |
| CREATE: MAE de pose articular (menor es mejor) | 36,44 grados | 22,35 grados |
| CREATE: tokens medios de salida | 139,3 | 309,1 tokens |
| DELTA REWORK: parche no destructivo exacto | 0,0% | 93,3% |
| DELTA REWORK: tokens medios por reelaboración | 143,5 | 52,3 tokens (~95% de ahorro) |
| HEAL: auto-reparación de especificaciones corruptas | 0,0% | 0,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Cabe señalar que la tasa de JSON estrictamente válido empeora respecto al modelo base (de 61,2% a 54,6%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2B parámetros en cuantización Q4_K_M el peso ronda los 1,2-1,5 GB, por lo que cabe en GPUs de consumo con 4 GB o más.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está diseñado para ejecutarse también en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en cuantización Q4_K_M (dato inferido, no confirmado en la model card).
- Opciones de despliegue: `llama-server` (llama.cpp) con GGUF; la model card muestra el comando `llama-server -hf sameerkharel/CharCore-2B-GSPO-GGUF:Q4_K_M --port 8081`. Otras opciones (vLLM, Ollama, TGI) no se mencionan.
- Latencia y throughput: la model card declara 150+ tok/s en CPU con GGUF; no se proporcionan datos de latencia.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. El modelo base `unsloth/Qwen3.5-2B` es el único punto de referencia directo, y los benchmarks de la model card lo usan como línea base ("antes"). No se dispone de datos de otros especialistas en generación de especificaciones de animación 3D con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La tasa de JSON estrictamente válido empeora respecto al modelo base (54,6% frente a 61,2%), lo que indica que una parte significativa de las salidas puede no ser parseable sin validación adicional.
- La métrica de auto-reparación de especificaciones corruptas (*HEAL*) es del 0,0%, por lo que el modelo no debe usarse para corregir `CharSpec` dañados.
- Solo se declara soporte de inglés; el comportamiento en castellano u otros idiomas no está documentado.
- La coincidencia exacta de física de tela en CREATE es del 34,2%, por lo que los parámetros de simulación de tela generados requieren revisión humana en producción.
- El modelo está altamente especializado en un dominio estrecho (animación 3D de personajes y física de tela); su uso fuera de ese dominio no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`unsloth/Qwen3.5-2B`) y el adaptador deben cumplir sus respectivas condiciones; no se detallan restricciones adicionales.
- Riesgo de alucinación en campos JSON no cubiertos por el dataset de entrenamiento; no hay datos sobre sesgos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado evaluaciones independientes.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de integraciones con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sameerkharel/CharCore-2B-GSPO
- GGUF: https://huggingface.co/sameerkharel/CharCore-2B-GSPO-GGUF
- Dataset: https://huggingface.co/datasets/sameerkharel/CharCore-Physics-Dataset
- Compilador de Blender: https://huggingface.co/sameerkharel/CharCore-2B-GSPO/blob/main/blender_runtime/charcore_compiler.py
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
