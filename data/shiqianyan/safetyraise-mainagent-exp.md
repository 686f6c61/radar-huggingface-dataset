# shiqianyan/SafetyRAISE-MainAgent-Exp

## Resumen

SafetyRAISE-MainAgent-Exp es un repositorio experimental de modelos GGUF publicados por el usuario shiqianyan, orientado a la generacion de borradores de informes de analisis de accidentes de trafico. Se construye mediante ajuste fino del modelo base Qwen/Qwen3.8-27B (etiquetado por el autor como un modelo experimental de 27B) y contiene dos iteraciones: report-exp-v1, fruto de LoRA SFT, iteracion experta y optimizacion de preferencias sobre segmentos de informe, y report-exp-v2, que aplica una edicion direccional de rango 1 en las capas 36-52 de ffn_down sobre v1.

La relevancia del repositorio no reside en su calidad generalista, sino en su caracter metodologico: documenta una tecnica de edicion de pesos (weight editing) para revertir determinados sesgos introducidos durante el ajuste fino, con evaluacion controlada en un conjunto de desarrollo de 12 casos. El modelo esta cuantizado en Q4_K_M (15,66 GiB por iteracion, 31,31 GiB en el repositorio completo) y se distribuye con scripts de despliegue pensados para NVIDIA Jetson AGX Orin de 64 GB con llama.cpp y decodificacion especulativa mediante cabecera MTP reentrenada.

Su licencia Apache-2.0 coincide con la del modelo base, y el autor declara explicitamente que no se publican pesos en precision completa, adaptadores LoRA ni parametros de edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Qwen/Qwen3.8-27B; transformer con cabecera MTP para decodificacion especulativa) |
| Parametros totales | no disponible (el autor califica el base como "27B experimental", sin recuento verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de despliegue impone un presupuesto de razonamiento de 5120 tokens y un modo "compact" en la plantilla de chat) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico formato publicado) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp / llama-server) |

Artefactos concretos: v3h2m-Q4_K_M.gguf (16 810 714 624 bytes) en report-exp-v1 y v3h2m-wsp-mtp-Q4_K_M.gguf (mismo tamano) en report-exp-v2.

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen3.8-27B. Sobre el, report-exp-v1 se construyo con LoRA en dos fases (SFT mas una ronda de iteracion experta) y dos rondas posteriores de optimizacion de preferencias sobre segmentos de informe, tras lo cual los pesos se fusionaron, se cuantizaron a Q4_K_M y se les incorporo una cabecera MTP reentrenada y fusionada directamente en el GGUF. El resultado es un unico fichero autosuficiente: en tiempo de ejecucion no hace falta cargar adaptadores LoRA ni vectores de control.

report-exp-v2 parte de los pesos fusionados de v1 y anade, en las capas 36 a 52, una modificacion de rango 1 en cada tensor ffn_down. La direccion del desplazamiento se construye a partir de la diferencia entre las salidas con y sin un sufijo de prompt opcional (P2, "capturar el nucleo" causal). El resto de tensores es identico byte a byte a v1, y despues de la edicion se repite la cuantizacion Q4_K_M y el reentrenamiento y fusion de la cabecera MTP. Ademas del GGUF, cada subdirectorio incluye chat_template.jinja con nivel de razonamiento "compact", budget_msg.txt (mensaje que fuerza el cierre del bloque de razonamiento al alcanzar 5120 tokens) y serve.sh para llama-server con cache KV en q8_0 y tope de 5 borradores MTP. El autor no publica detalles como numero de tokens de entrenamiento, composicion del dataset ni hiperparametros de las preferencias.

## Capacidades

- Generacion de texto en chino orientada a un protocolo JSON de borrador de informe de accidente de trafico.
- Generacion de estructura de informe por fases: el flujo completo ha producido en la practica borradores marcados como "publicar", "pendiente de revision" o "fallido".
- Modo de razonamiento con presupuesto controlado: bloque de pensamiento acotado a 5120 tokens mediante el mensaje presupuestario incluido en el repositorio.
- Analisis de causalidad y responsabilidad dentro de extremos conservadores: en las pruebas del autor las formulaciones de responsabilidad se mantienen en negativa o condicional.
- Decodificacion especulativa mediante cabecera MTP reentrenada e integrada en el GGUF.
- Inferencia en unica ruta (single-stream) pensada para dispositivo de borde.
- No se documentan capacidades de tool calling, function calling, vision, audio, agentes multi-paso ni multilingue: los tags oficiales solo recogen text-generation y conversacional en chino.

## Casos de uso

- Generacion de borradores de informes periciales de trafico: el modelo produce un borrador JSON conforme al protocolo SafetyRAISE que un perito revisa antes de emitir cualquier conclusion, gracias a que la cuantizacion Q4_K_M cabe en 15,66 GiB y puede ejecutarse en hardware de borde.
- Replicacion de experimentos de edicion de pesos: v2 frente a v1 permite a investigadores reproducir el efecto de una edicion direccional de rango 1 sobre ffn_down (capas 36-52) manteniendo el resto de tensores byte a byte identicos.
- Evaluacion de decodificacion especulativa en Jetson AGX Orin: los scripts serve.sh y las cabeceras MTP permiten medir token/s en MAXN con cache KV q8_0 y 5 borradores, con cifras publicadas de 12,3 a 17,0 token/s en continuacion de 1200 tokens.
- Pruebas de captura de mecanismo causal en documentos de accidente: con el sufijo P2 opcional, el autor reporta 9 de 12 casos en los que se identifica la mecanica causante real, frente a 0 de 12 en v1, lo que sirve como punto de partida para estudiar prompts de analisis.
- Integracion en un pipeline llama-server sobre dispositivo embebido: el directorio incluye plantilla de chat, presupuesto de pensamiento y script de arranque listos para desplegar sin cargar adaptadores adicionales.
- Linea base negativa para auditar conservadurismo excesivo: v1 exhibe un sesgo conservador que evita formular responsabilidades; comparar ambos ficheros permite medir ese sesgo y su reversion mediante edicion de pesos.
- Estudio de protocolos JSON de salida bajo cuantizacion: ofrece un caso realista de si la cuantizacion Q4_K_M degrada el cumplimiento de esquemas JSON estructurados en un dominio tecnico.

## Benchmarks y rendimiento

Evaluacion en conjunto de desarrollo de 12 casos (no verificada por terceros). Flujo completo de protocolo en linea de report-exp-v1: 6 publicar, 5 pendiente de revision, 1 fallido (indistinguible de la linea base v3f). Sonda de continuacion sobre "captura del mecanismo causal real":

| Configuracion | Captura el mecanismo | Parcial | No lo captura |
|---|---:|---:|---:|
| report-exp-v1 (prompt original) | 0 | 2 | 10 |
| report-exp-v2 (prompt original) | 4 | 6 | 2 |
| report-exp-v2 + sufijo P2 | 9 | 2 | 1 |

Rendimiento de inferencia en una sola ruta (Jetson AGX Orin 64GB, MAXN, llama.cpp parcheado + MTP):

| Prueba | report-exp-v1 | report-exp-v2 |
|---|---|---|
| Flujo completo por fases | ~16 token/s en la fase de razonamiento, ~31 token/s en la de respuesta | no disponible |
| Continuacion de 1200 token, temperatura 1,0, 4 casos | 12,6 token/s | 12,3 token/s |
| Continuacion de 1200 token, decodificacion voraz, 5 casos | iguala a v2 | 17,0 token/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: cada GGUF ocupa 15,66 GiB (16 810 714 624 bytes); el repositorio completo suma 31,31 GiB. A esto se anade cache KV en q8_0 y el proceso conductor (llama-server), por lo que el margen operativo real ronda 18-20 GiB.
- Dispositivo recomendado por el autor: NVIDIA Jetson AGX Orin 64GB en modo MAXN, entorno de referencia validado.
- Comportamiento en GPU de consumo: cabe tecnicamente en RTX 4090 (24 GB) con el fichero unico, pero no esta validado por el autor; no hay datos de latencia en ese hardware.
- Despliegue: llama-server (llama.cpp), incluyendo el repositorio llama.cpp parcheado que el autor publica en GitHub; el formato GGUF amplia el soporte a llama.cpp, Ollama y toolchains compatibles, aunque solo llama-server esta documentado.
- Rendimiento publicado: 12,3-17,0 token/s en continuacion de 1200 tokens en Orin 64GB; 16 token/s en razonamiento y 31 token/s en respuesta con el flujo completo de v1.
- Descarga: no requiere habilitar inference API en Hugging Face (el campo inference es false); descargue por subdirectorio con hf download --include para evitar bajar dos veces 15,66 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafetyRAISE-MainAgent-Exp (este) | no disponible (base "27B" experimental) | no disponible (presupuesto de pensamiento 5120 tok, modo compact) | 9/12 en captura causal con sufijo P2; 12,3-17,0 token/s en Orin | Apache-2.0 | GGUF Q4_K_M publico, pesos completos no publicados |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | no aplica (no ajustado al protocolo SafetyRAISE) | Apache-2.0 | publico, pesos completos |
| shiqianyan/SafetyRAISE-TS-Qwen3 (modelo auxiliar experto) | no disponible | no disponible | no disponible | no disponible | publico en Hugging Face |
| report-exp-v1 frente a report-exp-v2 (variantes internas) | identicos en tamano | igual | 0/12 frente a 4/12 y 9/12 en captura causal | Apache-2.0 | ambos publicos |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de otros autores de la misma categoria (generacion de informes tecnicos de trafico).

## Limitaciones y advertencias

- Publicacion experimental: la evaluacion se limita a un conjunto de desarrollo de 12 casos y no ha sido verificada por terceros; v2 no ha repetido la evaluacion end-to-end del flujo completo de protocolo.
- Alcance restringido: el autor lo declara inadecuado para conversacion general y para tareas distintas del analisis de accidentes de trafico.
- Salida no vinculante: los resultados son borradores de informe que requieren revision humana y no constituyen determinacion legal de responsabilidad.
- Alcance de la edicion de pesos: la direccion MLP de v2 se deriva de la diferencia entre prompts con y sin sufijo P2, por lo que solo corrige lo que el prompt es capaz de inducir (principalmente exceso de cautela introducido por el ajuste fino), y no demuestra levantar una supresion profunda de capacidades en el modelo base.
- Idioma: solo chino; cualquier uso en castellano o en otros idiomas carece de garantia.
- Riesgo de alucinacion: aunque el autor reporta ausencia de cifras inventadas en las sonda de continuacion revisadas, no hay garantia fuera de ese protocolo, especialmente en el modo "compact" y con presupuesto de pensamiento forzado.
- Sesgos: el sesgo conservador documentado en v1 puede llevar a no formular responsabilidades o a quedarse en plano descriptivo; la correccion parcial de v2 no ha sido evaluada en produccion.
- Licencia: Apache-2.0, igual que el base, pero los pesos en precision completa, adaptadores LoRA, cabecera MTP aislada y parametros de edicion no se distribuyen, lo que impide reproducir el entrenamiento desde cero a partir del repositorio.
- Estado de inferencia: el campo inference del repositorio es false; no se garantiza ejecucion en la Inference API de Hugging Face.
- Protocolo de despliegue acoplado: el funcionamiento esperado depende de chat_template.jinja, budget_msg.txt y settings de llama-server (cache KV q8_0, 5 borradores MTP); desviarse de ellos invalida las cifras publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiqianyan/SafetyRAISE-MainAgent-Exp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo auxiliar experto: https://huggingface.co/shiqianyan/SafetyRAISE-TS-Qwen3
- GitHub del proyecto (codigo de entrenamiento y evaluacion, datos, llama.cpp parcheado, informe tecnico, assets de protocolo): https://github.com/QianYan-Art/SafetyRAISE-MainAgent
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Subdirectorio report-exp-v1: https://huggingface.co/shiqianyan/SafetyRAISE-MainAgent-Exp/tree/main/report-exp-v1
- Subdirectorio report-exp-v2: https://huggingface.co/shiqianyan/SafetyRAISE-MainAgent-Exp/tree/main/report-exp-v2
