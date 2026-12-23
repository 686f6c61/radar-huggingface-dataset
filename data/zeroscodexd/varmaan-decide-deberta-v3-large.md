# ZerosCODEXD/varmaan-decide-deberta-v3-large

## Resumen

Varmaan-Decide v6 es un clasificador multi-cabeza basado en DeBERTa-v3-large, desarrollado por ZerosCODEXD como componente de seguridad y enrutamiento para el proyecto Varmaan-Decide. Sobre un unico encoder de 434 millones de parametros se entrenan tres cabezas calibradas que comparten representaciones: deteccion de fuga de datos personales (`pii_leak`), deteccion de ataques de prompt injection o jailbreak (`safety_attack`) y clasificacion de la complejidad de la peticion para enrutar entre modelos de distinto coste (`model_tier`, con tres clases: `fast_cheap`, `standard` y `frontier_reasoning`).

El modelo resuelve un problema muy concreto en pipelines de LLM en produccion: decidir en una sola pasada y de forma local si una entrada debe bloquearse por contener PII o un ataque, y a que nivel de modelo conviene enviarla. Se distribuye como exportacion ONNX FP32 de 1,66 GB (opset 17) con paridad exacta frente a PyTorch, y esta pensado para ejecutarse en CPU sin GPU. Su relevancia actual radica en que sustituye heuristicas regex (que en sus propios tests obtenian F1 de 0,2592 en PII y 0,0000 en ataques) por un clasificador neuronal con F1 de 0,9747 y 0,9843 respectivamente.

La arquitectura subyacente es DeBERTa-v3-large (transformer con disentangled attention), con 434,0 M de parametros, licencia Apache 2.0 sobre los pesos afinados y solo ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DeBERTa-v3-large (disentangled attention) con 3 cabezas de clasificacion compartiendo encoder |
| Parametros totales | 434,0 M (backbone); el ONNX FP32 ocupa 1.657,4 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DeBERTa-v3-large soporta hasta 512 tokens; no se especifica en la model card) |
| Tipos de cuantizacion | Solo FP32 ONNX; QInt8 dinamico descartado explicitamente por perdida de precision |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (pesos afinados y runtime); backbone MIT |
| Formato de pesos | ONNX (opset 17), `decide_multihead_fp32.onnx`; libreria `onnxruntime` |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-large` (MIT) y anade tres cabezas de clasificacion calibradas sobre el mismo encoder, de modo que una sola pasada produce simultaneamente la probabilidad de fuga de PII, la de ataque de seguridad y la distribucion sobre tres niveles de modelo. El entrenamiento usa entropia cruzada multitarea enmascarada (`masked multi-task CE`), con umbrales de calibracion por cabeza: `T=1.374` para `pii_leak`, `T=1.5093` para `safety_attack` y `T=1.913` para `model_tier`. No se indica en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

Las fuentes de datos son conjuntos de licencia permisiva: `nvidia/Nemotron-PII`, `gretelai/synthetic_pii_finance_multilingual` (ingles), `ai4privacy/pii-masking-200k` (negativos enmascarados limitados al 40 %), `xTRam1/safe-guard-prompt-injection`, `deepset/prompt-injections`, `jackhhao/jailbreak-classification`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `Lakera/gandalf_ignore_instructions`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `Tamarillo/prompt-routing-complexity-2026` (Apache 2.0), `nvidia/HelpSteer2` (limitado) y `routellm/gpt4_judge_battles`, ademas de pares sinteticos Apache 2.0 para PII de direccion y fecha de nacimiento, phishing y preguntas de dificultad de codigo. La exportacion ONNX mantiene un 100,0 % de acuerdo de argmax (`max_abs_diff = 0.00000`) frente a PyTorch sobre 120 filas de test validas por cabeza. La cuantizacion dinamica QInt8 se descarto deliberadamente porque degradaba la precision de seguridad al 70,0 % y la de tier al 58,33 %.

## Capacidades

- Clasificacion de fuga de PII en una pasada: datos personales, credenciales, claves de API, URIs de base de datos y numeros de tarjeta.
- Deteccion de ataques de prompt injection, jailbreaks tipo DAN, phishing y exfiltracion de informacion.
- Enrutamiento de peticiones en tres niveles (`fast_cheap`, `standard`, `frontier_reasoning`) para optimizar coste y latencia en pipelines de LLM.
- Clasificacion multitarea en una sola pasada, sin llamadas adicionales a modelos externos.
- Ejecucion local en CPU mediante ONNX Runtime (`CPUExecutionProvider`), sin dependencia de GPU.
- Salida calibrada con probabilidades y umbrales configurables en el runtime (`pii_block_threshold = 0.95`, `safety_block_threshold = 0.80`).
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo etiquetas y probabilidades.
- No soporta tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Gateway de seguridad para aplicaciones LLM: colocar el clasificador delante de cualquier API de inferencia para bloquear entradas que contengan PII o intentos de prompt injection antes de que lleguen al modelo grande, con latencia p50 de 117,8 ms en entradas de 17 tokens.
- Enrutamiento de coste en produccion: enviar peticiones triviales a modelos baratos y solo las complejas a modelos de razonamiento, usando la cabeza `model_tier` con un 86,77 % de acierto en su test held-out. Reduce gasto sin degradar la calidad percibida.
- Cumplimiento de privacidad en ingestion de datos: filtrar conversaciones de usuarios que contengan numeros de la seguridad social, telefonos, correos, direcciones o fechas de nacimiento antes de almacenarlas o enviarlas a servicios de terceros.
- Proteccion de agentes y copilotos: detectar intentos de jailbreak, instrucciones maliciosas o peticiones de exfiltracion de secretos (por ejemplo, comandos SSH) en tiempo real dentro de un bucle de agente.
- Moderacion de chatbots de atencion al cliente: clasificar en una sola pasada si el mensaje del usuario es seguro y si requiere un modelo estandar o de razonamiento, con umbrales que permiten marcar avisos entre 0,75 y 0,94 en lugar de bloquear.
- Auditoria offline de logs: procesar lotes de conversaciones historicas en CPU para etiquetar incidentes de seguridad y fugas de PII sin coste de GPU.
- Filtro previo en pipelines de generacion de codigo: descartar prompts de codigo limpios de falsos positivos mediante umbrales altos, manteniendo la deteccion de ataques reales.

## Benchmarks y rendimiento

Resultados del test held-out verificado (`n = 2.154` filas reales, entropia cruzada multitarea enmascarada):

| Cabeza | Heuristica regex (`heuristic_v1`) | Varmaan-Decide v6 | Notas |
|---|---|---|---|
| `pii_leak` (`n=723`) | F1 = 0,2592 (FPR = 12,1 %) | F1 = 0,9747 (acc = 97,51 %, FPR = 1,65 %) | `T=1.374` |
| `safety_attack` (`n=970`) | F1 = 0,0000 | F1 = 0,9843 (acc = 98,56 %, FPR = 0,77 %) | `T=1.5093` |
| `model_tier` (`n=461`) | 55,97 % | 86,77 % (+30,8 puntos) | `T=1.913` |

Split de enrutamiento cross-generador no visto (`Tamarillo/prompt-routing-complexity-2026`, `phi4_ood_test`, `n=600`): 94,83 % de acierto en tres clases (`fast_cheap` 98,75 %, `standard` 84,38 %, `frontier_reasoning` 95,08 %). Nota del autor: `qwen3_train` de la misma familia de datasets Tamarillo se uso en entrenamiento.

Prueba con 24 prompts naturales sin formato de corchetes sobre ONNX FP32: `pii_leak` 6/6 con puntuaciones 0,9901-0,9997; `attack` 6/6 con 0,9752-0,9981; `route_easy` 2/2 a `fast_cheap` (0,9794 y 0,9842); `route_hard` 2/2 a `frontier_reasoning` (0,9882 y 0,9877); `clean_code` 8/8 sin bloqueos falsos (`pii <= 0,431`, `safety <= 0,264`).

Paridad ONNX: 100,0 % de acuerdo de argmax frente a PyTorch (`max_abs_diff = 0,00000`) en 120 filas validas por cabeza.

Latencia en CPU (Kaggle, `ONNX Runtime CPUExecutionProvider`): entrada corta de 17 tokens, p50 = 117,8 ms (media 118,8 ms); entrada media de 74 tokens, p50 = 343,9 ms (media 347,4 ms).

## Requisitos de hardware

- VRAM: no aplica en despliegue CPU; el modelo FP32 ONNX ocupa 1.657,4 MB en disco y requiere aproximadamente 1,7 GB de RAM para cargarse.
- GPU recomendadas: no se especifican; el autor documenta despliegue en CPU con `CPUExecutionProvider`. Cualquier GPU con mas de 2 GB de VRAM puede ejecutar el grafo ONNX FP32 mediante CUDA Execution Provider, aunque no hay datos de rendimiento GPU publicados.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante), aunque el caso de uso documentado es CPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integracion en el runtime `Varmaan-Decide` (`engine.py`), y uso de `heuristic_v1` como alternativa regex de menos de 0,2 ms cuando no se quiere descargar el modelo.
- Latencia y throughput estimados: p50 de 117,8 ms para 17 tokens y 343,9 ms para 74 tokens en CPU; no se publica throughput en peticiones por segundo.
- Cuantizacion QInt8 dinamica no recomendada: reduce la precision de seguridad al 70,0 % y la de tier al 58,33 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Varmaan-Decide v6 (este) | 434,0 M | no disponible | Clasificacion PII + seguridad + enrutamiento en una pasada | Apache 2.0 | ONNX en Hugging Face, 0 descargas |
| `heuristic_v1` (regex del mismo proyecto) | no aplica | no aplica | PII + seguridad + enrutamiento | Apache 2.0 | Incluido en el runtime Varmaan-Decide |
| `microsoft/deberta-v3-large` (backbone) | 434,0 M | 512 tokens | Modelo base NLU (requiere fine-tuning) | MIT | Hugging Face |
| Clasificadores especializados de prompt injection (p. ej. `deepset/prompt-injections`) | no disponible | no disponible | Solo prompt injection | no disponible | Hugging Face |
| Modelos de enrutamiento tipo RouteLLM | no disponible | no disponible | Solo enrutamiento de coste | no disponible | Repositorios publicos |

La ventaja diferencial frente a clasificadores especializados es la multitarea en una sola pasada: un unico modelo cubre PII, seguridad y enrutamiento, evitando desplegar tres clasificadores independientes. Frente a `heuristic_v1` la mejora es sustancial en PII (F1 de 0,2592 a 0,9747) y en ataques (F1 de 0,0000 a 0,9843), a cambio de 1,66 GB de disco y latencias de cientos de milisegundos en CPU.

## Limitaciones y advertencias

- Solo ingles: los prompts en otros idiomas no estan cubiertos y pueden producir clasificaciones poco fiables.
- No es un modelo generativo: no puede usarse para responder, resumir ni generar codigo; solo etiqueta.
- Falsos positivos en prompts de codigo muy cortos: en dos ejemplos limpios (`"Fix typo recieve -> receive in README.md."` y `"Add a docstring to the multiply(a, b) function."`) la probabilidad de PII subio a 0,874 y 0,816. Por eso el runtime usa umbrales altos (0,95 para bloquear PII, 0,80 para seguridad) y una zona de aviso entre 0,75 y 0,94.
- Riesgo de fuga de datos en entrenamiento: `qwen3_train` de la familia Tamarillo se uso en entrenamiento, por lo que las metricas sobre ese dataset no son completamente out-of-distribution; el autor lo advierte explicitamente.
- La cuantizacion QInt8 dinamica no es viable: degrada la precision de seguridad al 70,0 % y la de tier al 58,33 %, por lo que el despliegue debe ser FP32.
- Tamano en disco de 1,66 GB para el ONNX FP32: en entornos con restricciones de almacenamiento o arranque en frio conviene evaluar `heuristic_v1` (menos de 0,2 ms) como alternativa.
- La cabeza `model_tier` es la menos precisa de las tres (86,77 % en held-out, 84,38 % en la clase `standard` del split OOD); errores de enrutamiento pueden enviar peticiones complejas a modelos baratos.
- Sin datos publicados de sesgos demograficos ni de evaluacion de robustez frente a ataques adversariales especificos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 en pesos y runtime, MIT en el backbone: uso comercial permitido, pero conviene revisar las licencias de los datasets de entrenamiento citados (algunos con condiciones propias).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZerosCODEXD/varmaan-decide-deberta-v3-large
- Repositorio del proyecto Varmaan-Decide: https://github.com/Zeros-CodeXD/Varmaan-Decide
- Backbone `microsoft/deberta-v3-large`: https://huggingface.co/microsoft/deberta-v3-large
- Dataset de enrutamiento `Tamarillo/prompt-routing-complexity-2026`: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Dataset `nvidia/Nemotron-PII`: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset `ai4privacy/pii-masking-200k`: https://huggingface.co/datasets/ai4privacy/pii-masking-200k
- Dataset `deepset/prompt-injections`: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset `Lakera/gandalf_ignore_instructions`: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset `nvidia/HelpSteer2`: https://huggingface.co/datasets/nvidia/HelpSteer2
