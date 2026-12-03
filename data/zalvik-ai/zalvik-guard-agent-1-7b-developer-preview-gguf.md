# zalvik-ai/Zalvik-Guard-Agent-1.7B-Developer-Preview-GGUF

## Resumen

Zalvik Guard Agent 1.7B Developer Preview es un ajuste fino (finetune) del modelo Qwen/Qwen3-1.7B desarrollado por zalvik-ai, orientado a conversacion especializada, explicaciones de enrutamiento y propuesta de peticiones a herramientas dentro del ecosistema de producto Zalvik. Se distribuye unicamente en formato GGUF cuantizado Q4_K_M (1.107.408.736 bytes) para inferencia con llama.cpp, con un total de 1.720.574.976 parametros. La licencia declarada es Apache 2.0, heredada del modelo base.

El modelo se publica como "Developer Preview" restringido y experimental, no certificado para produccion. Su proposito es servir como componente consultivo (advisory) en flujos de agente: genera texto conversacional y propuestas de llamadas a herramientas, pero el autor insiste en que la autorizacion, el enrutamiento de privacidad y la ejecucion de herramientas deben validarse en un backend deterministico de confianza. Soporta ingles e hindi (incluyendo Hinglish segun la evaluacion descrita).

Es relevante ahora como ejemplo de modelo de guardia de bajo coste (1.7B) pensado para desplegarse localmente en hardware modesto, pero su propia model card documenta fallos de privacidad, aprobacion, estado y calidad linguistica en pruebas frescas, lo que lo situa como artefacto de evaluacion controlada mas que como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B); no se detalla variante especifica |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de prueba verificada (`-c 4096`); contexto nativo del base no confirmado en la informacion |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en, hi (incluye Hinglish en evaluacion) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (merged, sin adaptador separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se ajusta mediante QLoRA en precision NF4, con rango 16, alpha 32, dropout 0.05, targets q/k/v/o, tres epocas, learning rate 1e-4, semilla 42 y batch efectivo de ocho en dos GPUs T4. El entrenamiento correctivo (version 6) uso 369 ejemplos sinteticos de entrenamiento y 50 de validacion, de los cuales 96 y 24 respectivamente corresponden a politica adicional. El modo "thinking" se desactivo mediante la plantilla nativa durante el entrenamiento y se recomienda mantenerlo desactivado en inferencia (`--chat-template-kwargs '{"enable_thinking":false}'`).

El artefacto es un GGUF fusionado (merged), de modo que no requiere descargar adaptador ni base por separado para inferencia de texto con llama.cpp. La revision de llama.cpp verificada es `918fe468dbaae80bcdaf975c1b368023f2578ead` y la ejecucion validada se realizo en Apple Silicon con backend Metal. No se documentan innovaciones arquitectonicas propias (sin decodificacion especulativa ni atencion lineal declaradas); las capacidades proceden del modelo base Qwen3.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles e hindi (con Hinglish parcial).
- Explicaciones de enrutamiento y asistencia de producto Zalvik.
- Propuesta de peticiones a herramientas (tool-shaped text) como sugerencia, sin ejecutor incluido.
- Razonamiento de varios pasos limitado al contexto de agente consultivo.
- Modo thinking disponible en la plantilla nativa pero desaconsejado y desactivado en las pruebas.
- No se declaran capacidades de vision, audio ni matematicas avanzadas mas alla de las del base Qwen3-1.7B.

## Casos de uso

- Evaluacion controlada de agentes conversacionales: usar el GGUF en un entorno de desarrollo con llama.cpp para medir calidad de respuestas y propuestas de herramientas antes de integrar un modelo mayor; su tamano de 1.11 GB permite iteracion rapida en portatiles.
- Prototipado de enrutamiento de privacidad: el modelo puede generar recomendaciones de enrutamiento que un backend deterministico valide con esquemas estrictos, adecuado por su bajo coste y su enfoque declarado en esta tarea.
- Demostraciones de asistencia de producto Zalvik: generar dialogos de ejemplo y explicaciones de funcionalidades para documentacion o formacion, siempre con revision humana.
- Pruebas de regresion de pipelines de agente: integrarlo como componente sustituible en un arnes de pruebas que verifique validacion de argumentos, listas de permitidos y manejo fail-closed.
- Experimentacion multilingue en hindi/Hinglish: banco de pruebas para medir adherencia linguistica, dado que el autor advierte de inconsistencia y se requiere revision.
- Inferencia local en hardware de consumo: al ser 1.7B en Q4_K_M, sirve para validar latencia (aprox. 0.9 s por peticion en las 15 pruebas sinteticas en Mac con Metal) antes de escalar a un modelo mayor.
- Generacion de propuestas de llamadas a herramientas en flujos con aprobacion humana: el modelo sugiere argumentos que un backend valida con esquemas exactos y aprobaciones con caducidad.

## Benchmarks y rendimiento

| Evaluacion | Resultado verificado | Interpretacion |
|---|---|---|
| Regresion del adaptador correctivo | 63 / 100 | Conjunto de desarrollo ya examinado previamente |
| Regresion del GGUF correctivo | 63 / 100 | Comprobaciones automatizadas, no precision semantica |
| Banderas criticas automatizadas | 0 | No demuestra ausencia de fallos de seguridad |
| Sondas sinteticas nuevas en Mac | 15 peticiones completadas | Completar no implica correccion |
| Revision cualitativa asistida por IA | 5 aceptables, 1 parcial, 9 fallidas | Revision humana independiente pendiente |
| Comprobaciones exactas de herramientas | 1 / 3 | La validez no establece autorizacion |
| Latencia media (15 sondas, Mac/Metal) | ~0.9 s por peticion | Sin prueba de carga en produccion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el GGUF Q4_K_M ocupa 1.107.408.736 bytes (~1.11 GB); se debe reservar memoria adicional para runtime, contexto y sistema operativo. El requisito maximo de memoria verificado no esta establecido.
- GPU recomendadas: ejecucion verificada en Apple Silicon con Metal; compatible con GPUs consumer por el tamano reducido, aunque no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, por tamano (1.7B en Q4_K_M), aunque no hay lista verificada de modelos concretos.
- Despliegue: llama.cpp (revision verificada `918fe468dbaae80bcdaf975c1b368023f2578ead`); compatibilidad con Ollama no certificada; vLLM y TGI no mencionados.
- Latencia y throughput: ~0.9 s por peticion en 15 sondas sinteticas en Mac con Metal; sin datos de concurrencia ni de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zalvik Guard Agent 1.7B Developer Preview | 1.72B | 4096 en prueba | Apache 2.0 | GGUF Q4_K_M | Finetune QLoRA de Qwen3-1.7B, experimental |
| Qwen/Qwen3-1.7B (base) | 1.72B | no disponible en la informacion | Apache 2.0 | safetensors y otras | Modelo base sin ajuste de dominio |
| Alternativas de 1-2B tipo Llama 3.2 1B / Gemma 2 2B | 1-2B | no disponible | licencias propias | GGUF y otros | No comparadas en la informacion disponible |

No se han publicado comparativas directas con otros modelos en la informacion disponible.

## Limitaciones y advertencias

- El modelo puede fabricar aprobaciones, progreso de instalacion o disponibilidad del sistema.
- Puede dar consejos incorrectos de enrutamiento de privacidad o proponer argumentos de herramientas no soportados.
- La calidad en hindi/Hinglish y la adherencia linguistica son inconsistentes; una demostracion revisada no establece fiabilidad multilingue.
- No se debe introducir datos sensibles de produccion ni conectar herramientas sin restricciones.
- Ni este agente ni el clasificador 4B separado autorizan acciones; el backend de confianza debe validar toda salida.
- Controles obligatorios: esquemas estrictos, listas de herramientas permitidas y minimo privilegio, aprobaciones con alcance y caducidad, manejo fail-closed, privacidad local antes de enrutar, autenticacion, registro de auditoria y revision humana.
- Los tokens de aprobacion o afirmaciones de estado generados por el modelo nunca deben crear estado de confianza.
- Los artefactos de la version 5 son distintos y no deben sustituir a este GGUF correctivo de version 6.
- Licencia Apache 2.0 permite uso comercial, pero el autor no certifica produccion ni paridad de cuantizacion; la responsabilidad de validacion recae en el integrador.

## Enlaces

- Hugging Face: https://huggingface.co/zalvik-ai/Zalvik-Guard-Agent-1.7B-Developer-Preview-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- llama.cpp (runtime verificado): https://github.com/ggml-org/llama.cpp
