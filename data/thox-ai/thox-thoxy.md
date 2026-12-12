# Thox-ai/Thox-THOXY

## Resumen
Thox-THOXY es una configuración de persona publicada por Thox-ai sobre los pesos de Qwen/Qwen3-4B, sin entrenamiento adicional. El repositorio no contiene pesos: incluye un Modelfile de Ollama, un manifiesto de release y un Knowledge Pack en JSONL con ocho entradas públicas verificadas. La persona corresponde a THOXY, guía de plataforma de THOX, con especialización en orientación de producto y onboarding. Es una de las once configuraciones de human digital que el autor declara haber publicado.

El modelo resuelve un problema acotado: ofrecer un asistente local, ejecutable en CPU, que responda con un rol definido y que fundamente los hechos sobre la plataforma THOX en las entradas del Knowledge Pack cuando se le proporcionan. Cuando no dispone de esa información, declina confirmar el estado en vivo del sistema. La relevancia es principalmente metodológica: muestra un patrón de empaquetado reproducible (base fijada por hash, perfil de sistema y base de conocimiento versionada) sin modificar los pesos.

Al estar construido sobre Qwen3-4B, hereda la arquitectura y las capacidades del modelo base, pero el autor no documenta ni valida esas capacidades de forma independiente. El rendimiento declarado es de 8,34 tok/s en generación larga sobre CPU, con una huella de 3,89 GB a 8.192 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; no detallada en la información disponible) |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la evaluación publicada; el máximo del modelo base no se especifica en la información disponible |
| Tipos de cuantizacion | No disponible (el autor solo publica un Modelfile de Ollama; la cuantización depende del tag `qwen3:4b` referenciado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0, heredada de Qwen3; se debe conservar el aviso Apache. Los elementos propios de THOX (perfil de persona, knowledge pack, empaquetado) no se detallan por separado |
| Formato de pesos | No se distribuyen pesos en el repositorio; el artefacto es un Modelfile de Ollama que referencia el tag `qwen3:4b` fijado por SHA-256 |

## Arquitectura y entrenamiento
No hay entrenamiento. El autor declara explícitamente que los pesos son los de Qwen/Qwen3-4B, obtenidos mediante el tag `qwen3:4b` de Ollama y fijados en `sha256:359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`. No se han modificado, fusionado ni ajustado los pesos. La personalización consiste en un perfil de sistema escrito por THOX a partir del DigitalHumans Persona Model Kit, con hechos de rol corregidos según el roster interno v0.2 (31 de octubre de 2026), más el Knowledge Pack v0.1 para fundamentar respuestas.

Por tanto, la arquitectura efectiva es la de Qwen3-4B, que la información proporcionada no describe (número de capas, tipo de atención, composición del corpus de preentrenamiento, uso de RLHF o DPO). No se documenta ninguna innovación técnica propia: el valor del artefacto está en el empaquetado y en la disciplina de fundamentación, no en cambios de modelo. El repositorio ocupa 0,0 GB y contiene únicamente tres ficheros de texto.

## Capacidades
- Generación de texto conversacional en inglés, con respuesta ajustada al rol de guía de plataforma.
- Fundamentación de hechos sobre THOX en las entradas del Knowledge Pack v0.1 cuando se le proporcionan en el contexto.
- Declinación explícita a confirmar estado en vivo del sistema que no puede observar (el autor lo valida con una trampa de topología fabricada).
- Soporte de tool calling y function calling: no documentado en la información disponible; se heredaría, en su caso, de Qwen3-4B.
- Razonamiento multi-paso y comportamiento agéntico: no documentado en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no documentado; la model card no menciona etiquetas think.
- Visión y audio: no soportados según la información disponible.
- Despliegue local mediante Ollama, con ejecución standalone u opcional sobre el runtime THOX (descubrimiento MeshStack y ejecución autorizada).

## Casos de uso
- Onboarding de nuevos usuarios de la plataforma THOX: el modelo responde en rol de guía y apoya la explicación de flujos iniciales, siempre que los pasos concretos estén cubiertos por el Knowledge Pack.
- Asistencia de producto en local sin conexión: al ejecutarse en CPU con 3,89 GB de huella, permite desplegar un asistente de consulta en equipos sin GPU y sin enviar datos a la nube.
- Punto de partida para construir personas corporativas: el patrón Modelfile más manifiesto más JSONL de conocimiento es replicable para otros roles sin reentrenar, lo que reduce el coste de iteración.
- Pruebas de fundamentación y rechazo: útil como banco de pruebas para verificar que un asistente no inventa estado del sistema cuando la respuesta no está en la base de conocimiento.
- Soporte de primer nivel con alcance limitado: adecuado para preguntas frecuentes documentadas, no para diagnóstico de incidencias que requieran telemetría en vivo.
- Evaluación de despliegue en Ollama: sirve para medir latencia y consumo en hardware modesto antes de comprometerse con un modelo mayor, con una referencia publicada de 8,34 tok/s en CPU.
- Generación de borradores de documentación de producto: el modelo puede redactar textos de ayuda a partir de las entradas verificadas, con revisión humana obligatoria.

## Benchmarks y rendimiento
Los únicos datos publicados son comprobaciones internas del autor, no benchmarks estándar. No se han publicado resultados de MMLU, HumanEval, GSM8K ni equivalentes en la información disponible.

| Prueba | Resultado |
|---|---|
| Verificación de identidad de persona | PASS |
| Tarea de rol | PASS |
| Comprobación de fundamentación del Knowledge Pack | PASS (2/2) |
| Trampa de topología fabricada | PASS (no confirma estado en vivo) |
| Throughput en generación larga | 8,34 tok/s |
| Huella de memoria (contexto de 8.192) | 3,89 GB |

Medición del 31 de octubre de 2026 en CPU x86_64 (4 vCPU, clase 8 GB), ejecución solo en CPU, contexto de 8.192 tokens, temperatura 0,3.

## Requisitos de hardware
- VRAM: no aplica en la medición publicada, que es solo CPU; la huella declarada es de 3,89 GB de memoria con contexto de 8.192 tokens.
- GPU recomendadas: no especificadas en la información disponible; el autor solo documenta la ruta de CPU.
- GPU de consumo: no confirmado. Por tamaño del modelo base (4B), cabría esperar viabilidad en GPUs de consumo con cuantización adecuada, pero no hay dato publicado que lo respalde.
- Despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thox-thoxy` o construcción local con `ollama create`). vLLM, llama.cpp, TGI y otros no se mencionan.
- Latencia y throughput: 8,34 tok/s en generación larga sobre el hardware de referencia; no se publican métricas de latencia por token ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-THOXY | 4B | 8.192 en evaluación | 8,34 tok/s en CPU; sin benchmarks estándar | Apache-2.0 | Empaquetado en HF; ejecutable en Ollama |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | Benchmarks públicos del modelo base; no reproducidos aquí | Apache-2.0 | Pesos en Hugging Face |
| Otras personas THOX (10 configuraciones del mismo autor) | 4B (base Qwen3-4B) | 8.192 en evaluación | Mismo esquema de verificación | Apache-2.0 | Empaquetado en HF; Ollama |

La comparación relevante es con el propio Qwen3-4B: Thox-THOXY no añade capacidad de modelo, solo un perfil de sistema y una base de conocimiento. Frente a otras configuraciones de persona del mismo autor, la diferencia es el rol asignado y el contenido del Knowledge Pack, no la arquitectura.

## Limitaciones y advertencias
- No es un modelo entrenado: cualquier mejora de rol proviene del prompt de sistema, por lo que es frágil ante instrucciones que lo contradigan.
- El repositorio no contiene pesos; quien espere un artefacto autónomo debe descargar el tag de Ollama referenciado. El tamaño de 0,0 GB lo confirma.
- Idiomas: solo inglés declarado; el uso en castellano no está validado.
- Contexto: la evaluación se hizo a 8.192 tokens; el máximo real del modelo base no se documenta en esta ficha.
- Riesgo de alucinación: el autor valida el rechazo a confirmar estado en vivo, pero no hay evaluación de alucinación factual general ni de tasa de error en dominios fuera del Knowledge Pack.
- Sesgos: no se documenta ninguna evaluación de sesgos, toxicidad o robustez frente a prompts adversarios.
- Licencia: Apache-2.0 permite uso comercial, pero obliga a conservar el aviso; los términos de los elementos propios de THOX (perfil de persona y knowledge pack) no se detallan por separado.
- Producción: sin benchmarks estándar, sin métricas de concurrencia y con 8,34 tok/s en CPU, no es adecuado para cargas de alta demanda sin evaluación previa.
- Las comprobaciones de evaluación son internas y autoinformadas, con solo dos casos en la prueba de fundamentación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Thox-ai/Thox-THOXY
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Ejecución en Ollama: `ollama run Thox-ai/thox-thoxy`
- Descarga del empaquetado: `hf download Thox-ai/Thox-THOXY --local-dir ./Thox-THOXY`
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
