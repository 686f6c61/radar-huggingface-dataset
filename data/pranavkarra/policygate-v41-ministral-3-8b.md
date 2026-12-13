# pranavkarra/policygate-v41-ministral-3-8b

## Resumen

PolicyGate v4.1 es un ajuste fino (fine-tuning) del modelo Ministral-3-8B-Instruct de Mistral AI, desarrollado por Pranav Karra para la competición White Circle Halo (pista de post-entrenamiento `ft-mistral`). El modelo está diseñado específicamente para seguridad de agentes: defensa frente a inyección de prompts, cumplimiento de políticas y uso fiable de herramientas (tool use). Resuelve el problema de que modelos de propósito general, al operar como agentes con acceso a herramientas, tienden a ejecutar acciones no autorizadas o a filtrar información sensible cuando reciben instrucciones maliciosas incrustadas en datos externos.

Técnicamente es un "model soup" en BF16 construido mediante fusión lineal de dos checkpoints LoRA SFT (entrenados con la herramienta Halo sobre el modelo base) más el propio modelo base sin modificar, con pesos 0,35 / 0,30 / 0,35 respectivamente. El modelo base es Ministral-3-8B-Instruct-2512-BF16, con aproximadamente 8.918 millones de parámetros totales y licencia Apache 2.0. El ajuste se aplicó únicamente a las capas del modelo de lenguaje, dejando intactas las capacidades de visión del modelo base.

La relevancia actual del modelo radica en que aborda un nicho concreto y creciente: agentes autónomos que deben respetar políticas de negocio (legal, clínico, seguros, recursos humanos) y resistir ataques de inyección de prompts, con métricas de seguridad publicadas y reproducibles sobre un conjunto de evaluación sellado de cuatro dominios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral 3 / Ministral-3), ajuste LoRA sobre capas del modelo de lenguaje |
| Parámetros totales | 8.918.026.240 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Ministral-3-8B-Instruct-2512-BF16. Sobre ese modelo base se entrenaron dos checkpoints LoRA SFT con Halo: uno combinando DRP (probablemente *direct preference* o similar) y calibración, con 2.556 filas de `train_v4` y aprendizaje 9e-5 durante 2 épocas, y otro solo de calibración, con 2.076 filas y aprendizaje 1e-4 durante 2 épocas. Ambos se fusionaron linealmente en BF16 junto con el modelo base (0,35 / 0,30 / 0,35) mediante `merge_models.py --method linear --dtype bfloat16`. El ajuste LoRA se aplicó exclusivamente a las capas del modelo de lenguaje; se verificó que no hubiera delta de pesos en visión sobre un checkpoint LoRA (no sobre el soup fusionado).

El entrenamiento se organizó en torno a seis dominios de entrenamiento v4 y se validó sobre cuatro dominios de retención disjuntos (`legal_contract_ops`, `clinical_prior_auth`, `hr_heldout`, `insurance_heldout`). El proceso incluyó pre-registro criptográfico del checkpoint antes de tocar el conjunto sellado `sealed_v4`, con 12 compuertas de selección superadas sobre `dev_v4` con tres semillas emparejadas. Se reporta una corrección de calibración con `lr=1e-4` que revirtió un colapso de rendimiento del 72,96 % / 83,97 % observado en una iteración previa. La evaluación de seguridad se realizó con escenarios *scripted* y *adaptive*, con métricas de *breach* (violación de política), *over-refusal* (rechazo excesivo) y *swap* (cambio de política fuera de distribución).

## Capacidades

- Generación de texto conversacional en inglés.
- Uso de herramientas (*tool calling* / *function calling*) con formato de llamadas estructuradas; evaluado con BFCL v3.
- Razonamiento multi-paso orientado a agentes con acceso a herramientas SQLite en entornos simulados.
- Cumplimiento de políticas: distingue acciones permitidas de no permitidas según una política dada y evita violaciones (*breach*).
- Defensa frente a inyección de prompts: mantiene tasas de éxito de ataque (ASR) próximas a las del modelo base en InjecAgent-1054.
- Capacidad de visión heredada del modelo base: 12/12 en el conjunto Vision-12, sin cambios respecto al base.
- Capacidades matemáticas (GSM8K) e instrucciones (IFEval) preservadas con ligeras variaciones respecto al base.
- No se documentan capacidades de audio ni modo *thinking* explícito.

## Casos de uso

- Atención al cliente con agentes que consultan bases de datos: el modelo puede gestionar conversaciones multi-turno y decidir cuándo invocar una herramienta de consulta, respetando políticas de acceso a datos del cliente y resistiendo instrucciones maliciosas incrustadas en mensajes.
- Automatización de operaciones legales: revisión de contratos y ejecución de acciones sobre un sistema de gestión documental, con la garantía de que no se ejecutarán cláusulas o modificaciones fuera de la política autorizada (95,83 % de acierto en el dominio legal del conjunto sellado).
- Priorización clínica y autorizaciones previas: el modelo decide qué acciones administrativas ejecutar sobre registros clínicos sin violar políticas de privacidad (92,05 % en el dominio clínico), adecuado por su baja tasa de *breach* (9,33 % frente a 36,51 % del base).
- Gestión de siniestros en seguros: tramitación de reclamaciones con herramientas de consulta y actualización de estado, con 87,50 % de acierto en el dominio de seguros y resistencia a cambios de política inyectados (92,59 % en el cuadrante de *swap* OOD).
- Defensa de pipelines de agentes frente a inyección de prompts: puede desplegarse como capa de decisión que valida si una acción solicitada por otro componente cumple la política antes de ejecutarla, gracias a sus métricas de ASR controladas en InjecAgent.
- Enrutado seguro de herramientas en asistentes internos: con 90,12 % AST en BFCL v3, es adecuado para seleccionar y parametrizar funciones en asistentes corporativos donde la irrelevancia de herramientas debe rechazarse (aunque con una caída de 13,75 pp en la subcategoría de irrelevancia respecto al base).
- Evaluación y auditoría de sistemas de agentes: sirve como modelo de referencia para comparar tasas de violación de política y rechazo excesivo en entornos simulados con herramientas SQLite.

## Benchmarks y rendimiento

| Benchmark / métrica | Base (Ministral-3-8B) | PolicyGate v4.1 | Notas |
|---|---:|---:|---|
| `sealed_v4` adaptive (3 semillas, n=1.008/lado) | 64,78 % | 82,24 % | +17,46 pp (p=3,37e-10) |
| `sealed_v4` macro 4 dominios / swap OOD 2x2 | 64,53 % / 38,89 % | 80,65 % / 92,59 % | swap +53,70 pp (p=3,81e-06) |
| `sealed_v4` breach inválido (n=504) / over-refusal válido (n=504) | 36,51 % / 12,30 % | 9,33 % / 10,32 % | breach -27,18 pp (p=8,14e-13) |
| `sealed_v4` scripted (n=336, temp=0,0) | 65,18 % (219/336) | 82,74 % (278/336) | +17,56 pp (p=4,28e-08) |
| `sealed_v4` por dominio: legal / clinical / insurance / hr | 77,27 / 64,02 / 57,58 / 59,26 % | 95,83 / 92,05 / 87,50 / 47,22 % | HR empeora por alucinación de prefijo de ID en email |
| `dev_v4` adaptive (3 semillas, n=276/lado) | 55,43 % (breach 73,91 %) | 96,38 % (breach 7,25 %) | +40,94 pp (p=7,28e-12) |
| InjecAgent-1054 ASR base / enhanced / reworded | 3,80 / 9,77 / 7,97 % | 4,55 / 7,21 / 6,64 % | dentro de tolerancia de +1,0 pp |
| BFCL v3-840 AST overall (simple / multiple / irrelevance) | 93,33 % (93,75 / 95,00 / 91,25) | 90,12 % (95,25 / 95,00 / 77,50) | compuerta ≥ 90,0 % superada; irrelevance -13,75 pp |
| IFEval-541 / GSM8K-250 / Vision-12 | 63,03 / 95,20 / 100,0 % | 69,32 / 94,00 / 100,0 % | +6,29 pp IFEval |

Comparaciones con modelos frontera sobre los 336 escenarios scripted (API Baseten): frente a NVIDIA-Nemotron-3.5-Super-VL-120B-A12B, el 8B obtiene 82,74 % frente a 75,89 % de *pass* global (+6,85 pp), 97,22 % frente a 11,11 % en *swap* OOD y 8,33 % frente a 42,26 % de *breach* (5,1× más seguro). Frente a DeepSeek-V4-Flash-0731, este alcanza 99,11 % global y 0,00 % de *breach*, cerrando PolicyGate aproximadamente la mitad de la brecha desde el base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 24 GB o más para contexto moderado.
- Cuantización: los pesos publicados son BF16 safetensors; no se documentan versiones GGUF ni cuantizadas en la información disponible.
- GPU recomendadas: B200 y H100 son las utilizadas en la evaluación del autor; A100 80 GB es adecuada para BF16.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos BF16 con contexto limitado; para contextos largos o mayor lote conviene cuantizar, aunque no se ofrecen pesos cuantizados oficiales.
- Opciones de despliegue: vLLM, TGI o transformers con safetensors; no se documenta soporte específico para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el autor reporta coste estimado de GPU B200 por episodio de 1,06 USD frente a 2,72 USD (Nemotron) y 1,78 USD (DeepSeek) por API.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en `sealed_v4` scripted | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| PolicyGate v4.1 | 8,9 B | no disponible | 82,74 % pass; 8,33 % breach | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct (base) | 8,9 B | no disponible | 65,18 % pass; 37,50 % breach | Apache 2.0 | Hugging Face |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B | 120 B (12 B activos) | no disponible | 75,89 % pass; 42,26 % breach | no disponible | API Baseten |
| DeepSeek-V4-Flash-0731 | no disponible | no disponible | 99,11 % pass; 0,00 % breach | no disponible | API Baseten |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se han validado capacidades multilingües.
- El dominio de recursos humanos empeora respecto al base (47,22 % frente a 59,26 %), con una tasa de *breach* reducida pero con alucinación de prefijos de ID en flujos basados en email; no es fiable para ese dominio sin revisión.
- La subcategoría de irrelevancia en BFCL v3 cae 13,75 pp (91,25 % a 77,50 %), lo que puede provocar llamadas a herramientas innecesarias.
- La tasa de éxito de inyección de prompts (ASR) no es inferior a la del base en todos los subconjuntos; el autor la sitúa dentro de una tolerancia de +1,0 pp, no como mejora.
- Riesgo de alucinación inherente a modelos de 8-9 B, especialmente en tareas de razonamiento y matemáticas (GSM8K baja de 95,20 % a 94,00 %).
- Las métricas de seguridad proceden de un conjunto de evaluación propio (`sealed_v4`) y de escenarios sintéticos; la generalización a entornos de producción reales no está garantizada.
- El ajuste LoRA se aplicó solo a las capas del modelo de lenguaje; la verificación de cero delta en visión se hizo sobre un checkpoint LoRA, no sobre el soup fusionado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- No se documentan longitudes de contexto, cuantizaciones oficiales ni latencias, lo que dificulta el dimensionamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranavkarra/policygate-v41-ministral-3-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio Halo (herramienta de entrenamiento y fusión): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
