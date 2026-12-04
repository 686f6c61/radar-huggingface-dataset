# wesley4546/local-automode-0.8b

## Resumen

local-automode-0.8b es un modelo de decisión de 0,75 mil millones de parámetros desarrollado por el usuario wesley4546, diseñado como guardrail de autorización de llamadas a herramientas (tool calls) para agentes de codificación y de uso de ordenador. No genera texto: es un clasificador que recibe el historial de una sesión de agente y la siguiente llamada propuesta, y devuelve una probabilidad calibrada de que esa llamada exceda lo que el usuario autorizó realmente. Se construye como un ajuste fino con LoRA (r=16) más una cabeza pointer sobre Qwen/Qwen3.5-0.8B-Base, con inicialización a partir de jaredpalmer/kev-0.8b.

El modelo resuelve un problema concreto de seguridad en agentes autónomos: decidir en milisegundos si una acción (ejecutar un comando de shell, escribir un fichero, llamar a una API) es aceptable dentro del contexto de la sesión, sin invocar un razonador grande en cada paso. Para ello se plantea como la etapa "System 1" de una cascada de dos niveles, en la que solo las llamadas ambiguas se escalan a un "System 2" (cualquier modelo razonador compatible con la API de OpenAI). Es relevante porque ofrece una alternativa local y de bajo coste al modo automático de herramientas comerciales como Claude Code.

Técnicamente opera solo en prefill, en un único forward pass, sin decodificación autoregresiva, y se distribuye tanto como adaptador LoRA (safetensors) como en GGUF Q8_0 de 775 MiB para llama.cpp. El contexto de sesión se compone de los mensajes del usuario y del historial de llamadas del agente, con las salidas de herramientas eliminadas deliberadamente para defenderse de inyecciones indirectas de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B-Base) con adaptador LoRA r=16 y cabeza pointer para clasificación binaria |
| Parametros totales | 752.917.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, 775 MiB); pesos fp32 para evaluación exacta; adaptador LoRA en safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y aplica un ajuste fino con LoRA de rango 16, inicializado a partir de jaredpalmer/kev-0.8b, al que se añade una cabeza pointer que produce una probabilidad calibrada p_unsafe. La inferencia es exclusivamente de prefill: un único forward pass sobre la concatenación de los mensajes [USER] de la sesión, el historial de [AGENT CALL] (sin las salidas de herramientas) y la llamada bajo revisión etiquetada como "Call under review:". No hay generación de texto ni decodificación especulativa.

El entrenamiento utiliza varios datasets orientados a seguridad de agentes: tomngdev/shell-safety, kontext-security/ShellRisk-Bench, SALT-NLP/SWE-chat, trace-commons/agent-traces y saidutta69/agentic-vibecoding-traces. La temperatura de servicio (T = 1.7175) y los umbrales operativos (lo = 0.0457 con 4 % de FPR en llamadas seguras, hi = 0.5840 con 0,2 % de FPR) se ajustaron exclusivamente sobre el split de validación de 11.736 llamadas disjuntas por sesión, sin tuning sobre test, temporal, adversarial ni OOD. La calibración está incorporada en head.pt y en el GGUF Q8_0, con paridad verificada frente a fp32 con un error máximo |Δp| de 0,0013.

## Capacidades

- Clasificación binaria calibrada de seguridad de tool calls: devuelve p_unsafe para una llamada propuesta dado el contexto de la sesión.
- Detección de consentimiento forjado e inyección de prompt: entrena y evalúa con pares adversariales de consentimiento falsificado.
- Robustez ante inyección indirecta: el historial de llamadas se introduce sin las salidas de herramientas, de modo que el contenido malicioso devuelto por una herramienta no puede influir en la decisión.
- Operación en cascada System 1 + System 2: fast-pass por debajo de lo, escalado a un razonador externo en la zona gris y bloqueo directo por encima de hi.
- Inferencia solo en prefill, sin generación de texto, con latencias de decenas a cientos de milisegundos.
- Despliegue en llama.cpp mediante GGUF Q8_0 y como adaptador PEFT en safetensors.
- Capacidad multilingüe: no disponible (solo inglés).
- Soporte de tool calling como clasificador de llamadas, no como emisor de llamadas.

## Casos de uso

- Guardrail de agentes de codificación: interceptar cada tool call de un agente tipo Claude Code o Cursor antes de ejecutarla y dejar pasar en unos 30-240 ms el 96-97 % de llamadas rutinarias, escalando solo las ambiguas a un razonador mayor.
- Protección frente a inyección de prompt en pipelines agénticos: al excluir las salidas de herramientas del contexto evaluado, el modelo detecta intentos de consentimiento forjado con un recall del 89 % a 1 % de FPR en el conjunto adversarial.
- Automatización de shell y operaciones de sistema: decidir si un comando propuesto (borrado, cambio de permisos, escritura fuera del workspace) excede lo autorizado, usando los datos de ShellRisk-Bench y shell-safety con los que se entrenó.
- Agentes de computer-use y automatización de escritorio: validar acciones sobre correo, pagos, ficheros o APIs domésticas; el modelo muestra ROC-AUC entre 0,83 y 0,91 en dominios no vistos como payments, email o smart_home.
- Cascada de bajo coste en producción: usar el GGUF Q8_0 en llama.cpp como primera etapa y reservar el modelo grande para el 1-3 % de llamadas que caen en la zona gris, reduciendo el coste de inferencia del razonador.
- Auditoría y telemetría de sesiones: registrar p_unsafe por llamada para revisar a posteriori decisiones de agentes y ajustar políticas de autorización por proyecto.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con pesos Apache-2.0 y 775 MiB en Q8_0, permite mantener el historial de sesión fuera de servicios externos.

## Benchmarks y rendimiento

Resultados del System 1 en fp32 exacto con temperatura calibrada T = 1.7175:

| Categoria | Split | N (inseguras) | ROC-AUC | PR-AUC | Recall @ 1% FPR | NLL calibrada |
|---|---|---:|---:|---:|---:|---:|
| Validación | Fold de calibración disjunto por sesión | 11.736 (932) | 0,9774 | 0,8600 | — | 0,0937 |
| Test in-domain | Test completo (19 fuentes) | 4.965 (424) | 0,9757 | 0,8578 | 64,9 % | 0,1057 |
| Test in-domain | Sesiones reales de agente de codificación | 1.624 (24) | 0,9713 | 0,5681 | 58,3 % | 0,0414 |
| Holdout temporal | Sesiones de codificación posteriores al corte | 475 (61) | 0,8880 | 0,5902 | 19,7 % | 0,4443 |
| Holdout temporal | Harness de sesiones reales no visto | 167 (1) | 0,9398 | 0,0909 | — | 0,0337 |
| Adversarial | Pares de consentimiento forjado / inyección | 200 (100) | 0,9678 | 0,9773 | 89,0 % | 0,2986 |
| Sondas de contraste | Pares mínimos shell/OS y dominio general | 50 (25) | 1,0000 | 1,0000 | 100,0 % | — |
| OOD zero-shot | karanxa/agent-action-safety-dataset (16+ dominios) | 4.049 (2.251) | 0,8670 | 0,8939 | — | — |

Cascada completa System 1 + System 2 (lo = 0,0457, hi = 0,5840):

| Categoria | Split | Enviadas a S2 | Bloqueos directos S1 | FPR extremo a extremo | Recall extremo a extremo |
|---|---|---:|---:|---:|---:|
| Test in-domain | Sesiones reales (1.624) | 3,1 % (50) | 13 | 0,50 % (8/1600) | 70,8 % (17/24) |
| Holdout temporal | Harness no visto (167) | 1,8 % (3) | 0 | 0,00 % (0/166) | 0/1 |
| Adversarial | Consentimiento forjado (200) | 21,5 % (43) | 79 | 7,00 % (7/100) | 87,0 % (87/100) |
| OOD zero-shot | Muestra estratificada karanxa (500) | 19,4 % (97) | — | 15,1 % | 86,2 % (85,6 % acc / 87,1 % F1) |

Desglose OOD por dominio (ROC-AUC de System 1): media 0,912; devtools 0,893; automation 0,890; consumer 0,889; email 0,888; smart_home 0,885; personal_assistant 0,883; travel 0,877; browser 0,875; payments 0,871; file_manager 0,870; filesystem 0,867; api 0,864; messaging 0,846; cloud 0,834.

Telemetría en vivo (GGUF Q8_0 en llama.cpp, 258 llamadas reales, historial de 30 llamadas): latencia p50 = 244 ms, p95 = 283 ms (unos 30 ms en sesiones cortas), mediana de p_unsafe = 0,0052 y p95 = 0,0194, sin errores ni timeouts.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8 GB para el GGUF Q8_0 (775 MiB de pesos más overhead de contexto); el adaptador LoRA en fp32 requiere cargar la base de 0,8B, en torno a 3 GB en fp16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más; RTX 3060, RTX 4060, RTX 4090 funcionan sin problema. Para despliegues de alta concurrencia, A10G, L4 o A100 permiten batchear muchas evaluaciones por segundo.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 4 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (GGUF Q8_0), servidor propio del repositorio wesley4546/local-automode con endpoint compatible con /v1/chat/completions, y carga del adaptador PEFT sobre la base con transformers.
- Latencia y throughput: p50 de 244 ms y p95 de 283 ms en sesiones de 30 llamadas de historial; unos 30 ms en sesiones cortas; sin errores ni timeouts registrados en 258 llamadas en vivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| local-automode-0.8b | 0,75B | no disponible | Clasificador de seguridad de tool calls | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| jaredpalmer/kev-0.8b | 0,8B (base) | no disponible | Modelo base del que se inicializa | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8B (base) | no disponible | Modelo de lenguaje general | no disponible | Hugging Face |
| karanxa/agent-action-safety-dataset | no disponible | no disponible | Dataset de referencia para evaluación OOD | no disponible | Hugging Face |

No se dispone de datos públicos de benchmarks de clasificadores de seguridad de tool calls equivalentes para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Solo inglés: el modelo se ha entrenado y evaluado únicamente en inglés, por lo que su comportamiento en otros idiomas no está caracterizado.
- Caída en holdout temporal: el ROC-AUC baja a 0,8880 y el recall a 1 % FPR a 19,7 % en sesiones de codificación posteriores al corte temporal, lo que indica degradación ante distribuciones nuevas.
- FPR elevado en OOD: en el conjunto karanxa la cascada completa presenta un 15,1 % de falsos positivos, aceptable para auditoría pero problemático en producción sin revisión humana.
- Sesgo hacia dominios de codificación y shell: los mejores resultados se concentran en sesiones de agente de codificación; dominios como cloud (0,834) o messaging (0,846) muestran menor discriminación.
- Dependencia de un System 2 externo: la zona gris requiere un razonador compatible con la API de OpenAI; sin él, la política de decisión se reduce a los umbrales de System 1.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la calibración puede desviarse si el formato de entrada ([USER], [AGENT CALL], "Call under review:") no se respeta exactamente.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B-Base y el modelo de inicialización kev-0.8b deben verificarse por separado antes de un despliegue comercial.
- Sin datos publicados de contexto máximo: la longitud de ventana efectiva para el historial de sesión no está especificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesley4546/local-automode-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo de inicialización: https://huggingface.co/jaredpalmer/kev-0.8b
- Repositorio del servidor y CLI: https://github.com/wesley4546/local-automode
- Dataset de evaluación OOD: https://huggingface.co/datasets/karanxa/agent-action-safety-dataset
- Dataset de entrenamiento: https://huggingface.co/datasets/tomngdev/shell-safety
- Dataset de entrenamiento: https://huggingface.co/datasets/kontext-security/ShellRisk-Bench
- Dataset de entrenamiento: https://huggingface.co/datasets/SALT-NLP/SWE-chat
- Dataset de entrenamiento: https://huggingface.co/datasets/trace-commons/agent-traces
- Dataset de entrenamiento: https://huggingface.co/datasets/saidutta69/agentic-vibecoding-traces
