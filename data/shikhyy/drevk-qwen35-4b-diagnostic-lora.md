# shikhyy/drevk-qwen35-4b-diagnostic-lora

## Resumen

DREVK-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario shikhyy, que convierte paquetes estructurados de evidencias de incidentes de seguridad (formato `dre-v1`) en planes de diagnostico JSON restringidos y validables. El adaptador cubre clasificaciones como manipulacion de entradas de agente, desajustes de integridad de herramientas, violaciones de identidad/delegacion, fallos de firma de artefactos y procedencia de build, violaciones de politica de red, fallos de dependencias y rutas de recuperacion, incidentes compuestos, operaciones benignas y abstencion por evidencia insuficiente.

El modelo resuelve un problema acotado: estandarizar el diagnostico de incidentes de seguridad en entornos con agentes, herramientas MCP y cadenas de suministro de software, generando salidas JSON con campos como `classification`, `severity`, `affected_assets`, `evidence_refs`, `failure_path`, `test_plan`, `verification_assertions`, `rollback_requirements`, `human_approval_required` y `uncertainty`. Es relevante porque propone un formato de salida verificable por validadores deterministas, en lugar de depender de juicio libre del modelo.

El adaptador se entreno mediante SFT de instrucciones sobre un dataset sintetico de 1.266 filas generadas por un simulador/oraculo determinista (sin etiquetas juzgadas por LLM). El repo ocupa 0,1 GB y contiene unicamente los pesos LoRA en safetensors, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; r=16, alpha=32, all-linear) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en` en tags y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 16, alpha 32, dropout 0 y aplicado a todas las capas lineales (`all-linear`) sobre el modelo base Qwen/Qwen3.5-4B. El entrenamiento consistio en SFT de instrucciones durante 1 epoca, con learning rate 5e-5, scheduler coseno, batch=max y `train_on_inputs=false`. Se realizo en la plataforma Adaption AutoScientist (experimento `5d62000e-c907-460c-bb3a-df43d3e02385`).

El dataset de entrenamiento, `drevk-v2-train`, contiene 1.266 filas de prompt/completion generadas de forma determinista por el simulador/oraculo DREVK (dataset `c7ffa339-f951-43c0-a6ca-8c94a70b8a65`), importadas en crudo sin aumento de datos. La verdad de referencia proviene exclusivamente de oraculos deterministas del simulador, sin etiquetas evaluadas por LLM. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de planes de diagnostico JSON estructurados en formato `dre-v1` a partir de paquetes de evidencia de incidentes de seguridad.
- Clasificacion de incidentes en categorias predefinidas: manipulacion de entradas de agente, desajuste de integridad de herramientas, violaciones de identidad/delegacion, fallos de firma de artefactos y procedencia de build, violaciones de politica de red, fallos de dependencias y recuperacion, incidentes compuestos, operaciones benignas y abstencion por evidencia insuficiente.
- Asignacion de severidad, identificacion de activos afectados y referencias a evidencias (`evidence_refs`).
- Generacion de planes de prueba (`test_plan`), aserciones de verificacion (`verification_assertions`) y requisitos de rollback (`rollback_requirements`).
- Indicacion de si se requiere aprobacion humana (`human_approval_required`) y nivel de incertidumbre (`uncertainty`).
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido. El modelo no autoriza, ejecuta ni muta acciones: solo produce planes que deben pasar validadores deterministas.

## Casos de uso

- Triaje automatizado de incidentes de seguridad en pipelines de agentes: el adaptador recibe un paquete de evidencias con procedencia de agente, evidencias MCP/herramientas y observaciones de red, y devuelve una clasificacion y severidad normalizadas que alimentan un sistema de ticketing.
- Validacion de integridad de cadena de suministro: ante un fallo de firma de artefacto o de procedencia de build, el modelo genera un `failure_path` y un `test_plan` que un sistema posterior puede ejecutar de forma determinista.
- Generacion de planes de rollback: el campo `rollback_requirements` permite a un orquestador construir automaticamente los pasos de recuperacion a partir de la evidencia de recuperacion incluida en el paquete.
- Deteccion de violaciones de identidad y delegacion en sistemas multi-agente: el modelo clasifica el incidente y propone aserciones de verificacion sobre los permisos y la cadena de delegacion.
- Abstencion controlada ante evidencia insuficiente: en lugar de inventar un diagnostico, el adaptador puede emitir la categoria de abstencion, lo que permite al sistema solicitar mas evidencias antes de actuar.
- Pre-filtrado en un SOC (centro de operaciones de seguridad): el modelo reduce el volumen de alertas clasificandolas y priorizando por severidad antes de que un analista humano revise las que requieran aprobacion.
- Evaluacion de politicas de red en entornos aislados: a partir de observaciones de red y la vista de politica, el modelo identifica violaciones y sugiere aserciones de verificacion conformes a la politica permitida.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona un conjunto de test sellado de 6 casos (`submission/frozen-evaluation.jsonl`), una muestra de variantes held-out de 24 casos en tres escenarios, un harness de evaluacion (`research/eval-harness/evaluate.py`), una linea base del modelo base (Qwen3.5-397B hosted) en `metrics/` y una tasa de victoria de AutoScientist frente al base sin ajustar en el registro del experimento, pero no se proporcionan los valores concretos.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el requisito real de VRAM depende del modelo base Qwen/Qwen3.5-4B, cuyos parametros y contexto no estan detallados en la informacion disponible.
- Para un modelo base de 4B en precision BF16 se estiman del orden de 8-10 GB de VRAM para inferencia, y menos con cuantizacion de 4 bits (aproximadamente 3-4 GB), aunque estos valores son estimaciones generales y no estan confirmados en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, cabria en GPUs consumer de gama alta (por ejemplo RTX 3090/4090) en cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: el adaptador se carga con `peft` y `transformers` (`PeftModel.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la cuantizacion GGUF no esta disponible para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador esta especializado en un formato propietario (`dre-v1`) y un dominio muy acotado (diagnostico de incidentes de seguridad), por lo que no hay alternativas equivalentes documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DREVK-4B (adaptador sobre Qwen3.5-4B) | No disponible (LoRA r=16) | No disponible | No disponible | apache-2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La salida del modelo es no confiable por diseno: los planes deben pasar los validadores deterministas de DREVK (esquema, resolucion de IDs de evidencia, enum de acciones permitidas, restricciones de politica) antes de considerarse validos. El modelo no puede autorizar, ejecutar ni mutar nada.
- Entrenado y evaluado solo sobre la taxonomia sintetica de escenarios S1-S5; la generalizacion a familias de escenarios no vistas no esta medida.
- Los tamanos de evaluacion son pequenos (6 casos en el test sellado, 24 en la muestra held-out), lo que limita la confianza estadistica en las metricas.
- El dataset de entrenamiento es completamente sintetico y generado por un simulador; puede no reflejar la distribucion de incidentes reales.
- Idioma soportado: ingles unicamente; no hay soporte multilingue documentado.
- Riesgo de alucinacion en campos como `evidence_refs` o `failure_path` si la evidencia de entrada es ambigua o incompleta; el mecanismo de abstencion mitiga parcialmente este riesgo pero no lo elimina.
- Licencia: los pesos del adaptador se rigen por los terminos del modelo base mas la licencia del repo (apache-2.0); debe revisarse el fichero `LICENSE` del repositorio DREVK para el uso comercial.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos sinteticos y en un dominio de seguridad, puede heredar sesgos del simulador y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/shikhyy/drevk-qwen35-4b-diagnostic-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio DREVK: no disponible en la informacion proporcionada
- Paper: no disponible
- Demo: no disponible
