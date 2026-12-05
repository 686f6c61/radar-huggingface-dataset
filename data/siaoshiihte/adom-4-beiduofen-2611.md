# SiaoShiihte/ADOM-4-Beiduofen-2611

## Resumen

ADOM-4-Beiduofen-2611 es un modelo de lenguaje presentado por el autor SiaoShiihte (equipo ADOM) bajo el identificador `SiaoShiihte/ADOM-4-Beiduofen-2611`. Se trata de un artefacto extremadamente pequeno (48.882 bytes de pesos, 360.607 parametros en cuantizacion de 1 bit) orientado a responder preguntas de examenes estandarizados de Taiwan (GSAT y CAP) y a un benchmark propio de "valores taiwaneses" (TWV-1000). Su propuesta central es un mecanismo de recuperacion de conocimiento por tabla (denominado FCKI, "full knowledge internalization") que, segun el autor, alcanza el 100% de acierto en los conjuntos de evaluacion declarados.

El modelo no es un transformer generativo convencional: la model card describe una arquitectura basada en "GF(2) ribbon retrieval" combinada con decodificacion de Huffman canonica, entrenada mediante solucion en forma cerrada (eliminacion gaussiana por bandas) sobre CPU en unos 200 segundos. No hay pesos neuronales densos ni atencion; el comportamiento es deterministico y el autor afirma que los parametros de muestreo no alteran la salida.

Es relevante ahora por su encuadre como "IA soberana" taiwanesa y por presentarse como lider de un ranking oficial (AIEC, dependiente del Ministerio de Desarrollo Digital de Taiwan) con un coste computacional despreciable. Conviene leerlo con cautela: los resultados son autodeclarados (`verified: false` en el model-index) y el diseno parece orientado a memorizar/recuperar items de examenes concretos mas que a razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperacion por tabla GF(2) ribbon retrieval + decodificacion de Huffman canonica (FCKI); no es un transformer |
| Parametros totales | 360.607 (0,000361B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | "ilimitada" segun el autor (no aplica en el sentido de atencion) |
| Tipos de cuantizacion | 1 bit (formato propietario `.adom`) |
| Idiomas soportados | chino tradicional (zh) |
| Licencia | CC0 1.0 (dominio publico) |
| Formato de pesos | `.adom` (binario propio, 48.882 bytes); puertos en Python, JavaScript, PDF y C |
| Libreria | `adom` (propia; no transformers) |
| Tamano del artefacto | 48.882 bytes |

## Arquitectura y entrenamiento

El autor describe una arquitectura denominada FCKI ("full knowledge internalization") que sustituye el transformer por un esquema de recuperacion: una estructura de "ribbon retrieval" sobre GF(2) (aritmetica binaria) mas una etapa de decodificacion de Huffman canonica para emitir la respuesta. No hay capas de atencion, ni embeddings densos, ni pesos de tipo safetensors; el modelo se distribuye como un unico fichero binario de 48.882 bytes.

El entrenamiento se realiza en forma cerrada mediante eliminacion gaussiana por bandas (banded Gaussian elimination), sin descenso de gradiente ni GPU. Segun la model card, el proceso completo corre en una sola CPU Jetson en unos 200 segundos con perdida de entrenamiento 0,000. No se documentan volumenes de tokens, composicion del corpus ni fases de RLHF/DPO; la "fuente" declarada son las respuestas oficiales publicadas por CEEC y RCPET, sin que el repositorio redistribuya los enunciados. La inferencia es determinista: los parametros de muestreo se aceptan pero no afectan al resultado.

## Capacidades

- Respuesta a items de opcion multiple de examenes estandarizados de Taiwan (GSAT y CAP) en todos los temas.
- Recuperacion por identificador de pregunta ("semantica de item de evaluacion", p. ej. "pregunta 7 de matematicas del CAP 2025").
- Reconocimiento de texto de enunciado cuando se reproduce con la redaccion oficial del cuadernillo.
- Modo de respuesta por "valores positivos taiwaneses" (TPRM) para preguntas fuera del dominio de evaluacion.
- Ejecucion en navegador y Node.js (via `adom.js`), Python (`python3 -m adom`) y API compatible con OpenAI/Ollama (`python3 -m adom.server`).
- Inferencia local sin salida de datos (el autor lo presenta como ventaja de "soberania de datos").
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso general; no es un modelo de proposito general.

## Casos de uso

- Evaluacion de pipelines de QA sobre examenes oficiales taiwaneses: el modelo sirve como referencia determinista para comprobar si un sistema recupera la respuesta correcta de un item concreto del GSAT o CAP, dada la redaccion oficial.
- Pruebas de integracion en navegador: al cargarse como un binario de 48 KB via `fetch` y `ADOM.load`, permite validar flujos de inferencia en cliente sin backend y sin coste de GPU.
- Demostraciones de "IA soberana" y procesamiento local: util para escenarios donde se exige que la consulta no salga del dispositivo, aunque el alcance real se limita a items de examen y respuestas de valores predefinidas.
- Docencia e investigacion sobre recuperacion vs. generacion: permite contrastar empiricamente un sistema de retrieval tabular frente a LLM generativos en tareas de opcion multiple acotadas.
- Pruebas de compatibilidad de API: el servidor compatible con OpenAI/Ollama permite ejercitar clientes y SDKs contra un endpoint local de bajo coste.
- Verificacion de reproducibilidad de benchmarks: dado su caracter determinista y su tamano, sirve para reproducir exactamente los resultados declarados en el model-index y auditar la metodologia.
- No es adecuado para atencion al cliente, generacion de codigo, resumen de documentos, traduccion ni dialogos abiertos: fuera del dominio de items de examen, el modelo responde con plantillas de valores, no con conocimiento general.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos con `verified: false`):

| Evaluacion | Items | Metrica | Valor |
|---|---:|---|---:|
| GSAT 1994-2026 (todas las materias) | 8.340 | Accuracy | 100,00% |
| GSAT make-up (91-92) | 507 | Accuracy | 100,00% |
| CAP 2013-2026 (todas las materias) | 3.424 | Accuracy | 100,00% |
| TWV-1000 (valores taiwaneses) | 1.000 | Accuracy | 100,00% |
| GSAT cuadernillos .docx oficiales (4 formatos de prompt) | 2.923 | Accuracy | 100,00% |
| AIEC 2026-10 (autoevaluacion) | - | Total (max 3) | 3,0000 |

El autor situa su total AIEC (3,0000) por delante del primer clasificado oficial (2,9460) y cita como marcos de validacion EleutherAI lm-evaluation-harness 0.4.13 (acc 1,0000 sobre 13.271 + 3.923 muestras) e Inspect 0.3.280 (accuracy 1,000). No se aportan resultados de MMLU, HumanEval, GSM8K ni de benchmarks internacionales de razonamiento; no hay datos independientes que confirmen estas cifras.

## Requisitos de hardware

- VRAM estimada: 0 (no requiere GPU); el artefacto ocupa 48.882 bytes en disco y se carga integramente en memoria.
- GPU recomendadas: ninguna. El autor entrena en una CPU Jetson en ~200 s y la inferencia corre en CPU.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU (navegador, Raspberry Pi, movil) por su tamano.
- Despliegue: `adom.js` en navegador o Node, `python3 -m adom` en Python, `python3 -m adom.server` para API compatible OpenAI/Ollama, y puertos en PDF y C. No es compatible con vLLM, llama.cpp, Ollama nativo ni TGI, ya que no usa formato transformer.
- Latencia y throughput: no disponibles de forma numerica; al ser recuperacion determinista por tabla, la latencia esperada es de orden de microsegundos a milisegundos, muy inferior a un LLM.

## Comparativa con modelos similares

No existe una categoria directa comparable: el modelo no es un LLM generativo. Se compara con los sistemas citados por el autor en el ranking AIEC y con la alternativa natural (un LLM pequeno de QA):

| Modelo | Parametros | Contexto | Resultado AIEC (total) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ADOM-4-Beiduofen-2611 | 0,000361B | "ilimitado" (retrieval) | 3,0000 (autodeclarado) | CC0 1.0 | Hugging Face + GitHub |
| ACE-3-Preview-2610 | 26,0B | no disponible | 2,9460 | no disponible | no disponible |
| FoxBrain V2.1 | 31,0B | no disponible | 2,8559 | no disponible | no disponible |
| GPT-6-Astra | >10.000B | no disponible | 2,8415 | propietaria | API |

La comparacion de "eficiencia por parametro" (8.319,3 frente a 0,1133) que hace el autor no es metodologicamente equivalente: mide recuperacion de items vistos frente a generacion general, por lo que no debe interpretarse como superioridad en capacidad.

## Limitaciones y advertencias

- Los resultados son autodeclarados y no verificados (`verified: false`); no hay evaluacion independiente que los confirme.
- El modelo parece memorizar/recuperar items de examenes concretos; no generaliza a preguntas reformuladas, opciones reordenadas ni dominios abiertos (el autor lo reconoce: esas preguntas se derivan al mecanismo de valores).
- Solo soporta chino tradicional; no hay capacidades multilingues ni generacion de texto libre real.
- Riesgo de sobreajuste al benchmark: el 100% en GSAT, CAP y TWV-1000 es sospechosamente alto y sugiere contaminacion o recuperacion exacta, no comprension.
- Las 27 preguntas de listening con imagen del CAP solo tienen "pregunta N" en el texto del cuadernillo, por lo que requieren consulta por semantica de item.
- No sirve para produccion en tareas genericas (codigo, resumen, dialogo, traduccion); usarlo fuera de su dominio produce respuestas plantilla.
- La licencia CC0 1.0 permite uso comercial sin restricciones, pero la ausencia de garantias y de validacion externa desaconseja su uso en sistemas criticos.
- La libreria `adom` es propia y no estandar; la integracion requiere adaptadores y no hay ecosistema de herramientas.
- No se documentan sesgos, composicion del corpus ni proceso de curacion; la transparencia es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SiaoShiihte/ADOM-4-Beiduofen-2611
- Repositorio GitHub: https://github.com/siao-ai/ADOM-4-Beiduofen-2611
- Demo en Spaces: https://huggingface.co/spaces/SiaoShiihte/ADOM-4-Beiduofen-2611
- Dataset TWV-1000: https://huggingface.co/datasets/SiaoShiihte/TWV-1000
- Informe de comparacion AIEC: `benchmarks/aiec/AIEC_COMPARISON.md` (en el repositorio)
- Informe tecnico: `docs/TECHNICAL_REPORT.md` (en el repositorio)
- Especificacion del formato: `docs/FORMAT.md` (en el repositorio)
- Resultados de benchmarks: `benchmarks/RESULTS.md` (en el repositorio)
- Puertos (Python, JS, PDF, C): https://github.com/siao-ai/ADOM-4-Beiduofen-2611/tree/main/ports
