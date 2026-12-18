# tedpeters/RecursiveEpistemicIntelligence

## Resumen

Recursive Epistemic Intelligence (REI) es un proyecto de investigacion de razonamiento de IA con enfoque filosofico y consciente de la evidencia, desarrollado por tedpeters. No se trata de un modelo preentrenado: es software de investigacion (REI-1.0) que modela como las creencias provisionales permanecen abiertas a impugnacion, como las fuentes pueden apoyar o contradecir afirmaciones y como los cambios en la evidencia se propagan por un grafo epistemico estructurado. El proyecto explora el regreso infinito filosofico como una obligacion abierta de justificar, manteniendo la computacion y las salvaguardas operativas finitas.

El repositorio no contiene pesos de red entrenados. La aplicacion local que ofrece el proyecto conecta un motor acotado de consulta y grafo con un modelo de lenguaje open-weight alojado en Ollama, de forma independiente, para ofrecer una interfaz de chat en navegador y un endpoint HTTP compatible con OpenAI. El propio autor advierte que REI-1.0 no ha demostrado superar a la IA convencional y que las demos publicas usan ejemplos ficticios y metadatos de revision guionizados.

Su relevancia actual es metodologica: propone un marco auditable de estados de evidencia (NEITHER, SUPPORT_ONLY, ATTACK_ONLY, BOTH) y una hoja de ruta (REI 2.0, no publicada) con puertas de liberacion medibles, evaluacion ciega y limites autenticados de evidencia. No es un candidato para despliegue en produccion como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal preentrenado; motor de grafo epistemico y consulta acotada en Python (rei0/) con integracion opcional a un LLM open-weight via Ollama |
| Parametros totales | No disponible (sin pesos entrenados en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo Ollama conectado, no del proyecto REI) |
| Tipos de cuantizacion | No disponible (heredados del modelo Ollama externo) |
| Idiomas soportados | Ingles (tag `en` en la model card; el campo de idiomas de Hugging Face figura como no disponible) |
| Licencia | MIT (REI 1.0); aviso de derechos de Adaptive REI 1.2.0 en LICENSE |
| Formato de pesos | No disponible (no hay pesos; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

REI no emplea una arquitectura de red neuronal propia. El componente central es `rei0/`, un motor de investigacion en Python que representa afirmaciones, fuentes y relaciones de soporte u oposicion en un grafo epistemico, y que propaga cambios de evidencia a traves de ese grafo. La model card describe cuatro estados de evidencia: `NEITHER` (sin soporte ni oposicion verificables admisibles), `SUPPORT_ONLY`, `ATTACK_ONLY` y `BOTH` (coexisten soporte y oposicion admisibles). Ninguno de estos estados establece verdad objetiva, probabilidad de correccion ni autenticidad de la fuente.

No hay datos de entrenamiento, numero de tokens ni proceso de RLHF/DPO porque no existe un modelo entrenado. La inferencia de lenguaje se delega en un modelo open-weight externo ejecutado con Ollama, y el proyecto ofrece un modo "Adaptive (experimental)" que enruta de forma determinista y sin coste ciertas consultas acotadas a un modo Direct, o al modo de consulta selectiva con grafo REI para preguntas investigativas. El autor aclara que se trata de una heuristica de control de costes, no de evidencia verificada ni de precision calibrada. El runtime produce razonamiento provisional originado en el modelo, no evidencia factual autenticada.

## Capacidades

- Representacion y propagacion de evidencia en un grafo epistemico estructurado con cuatro estados de evidencia.
- Revision auditable: el registro (audit) indica siempre que modo se ejecuto realmente (Direct, REI o Adaptive).
- Interfaz de chat local en navegador y endpoint HTTP compatible con OpenAI.
- Despliegue local-first con Docker Compose y script nativo para Mac con Apple Silicon.
- Integracion con modelos open-weight via Ollama, sin cuenta de ChatGPT ni API de pago.
- Modo Adaptive experimental de enrutamiento determinista para control de costes.
- Soporte de tool calling, agentes, vision, audio o modo think: no disponible (no documentado).
- Capacidades multilingues: solo ingles documentado.

## Casos de uso

- Investigacion epistemica y auditoria de fuentes: el motor permite registrar afirmaciones con soporte y oposicion admisibles y observar como un cambio de evidencia se propaga por el grafo, util para estudiar razonamiento provisional en entornos academicos.
- Prototipado de sistemas de revision de afirmaciones: los cuatro estados de evidencia ofrecen una taxonomia concreta para construir interfaces que distingan entre "sin evidencia", "solo soporte", "solo ataque" y "evidencia mixta" en flujos de fact-checking.
- Experimentos de control de costes en inferencia: el modo Adaptive enruta consultas acotadas a Direct y consultas investigativas al grafo REI, permitiendo medir el compromiso entre tokens consumidos y calidad de respuesta en un modelo Ollama local.
- Evaluacion comparativa de estrategias de razonamiento: el proyecto incluye protocolos y codigo en `research/challenge5/` para comparar Direct, Full REI, Adaptive y baselines de autocritica con registro de tokens.
- Docencia y divulgacion sobre regreso infinito y justificacion: el marco traduce el problema filosofico del regreso infinito a una obligacion abierta de justificar con computacion finita, adecuado para seminarios y materiales docentes.
- Entorno local de pruebas sin dependencias de API: con Docker y Ollama se levanta un chat en `http://127.0.0.1:7861/` para experimentar con el motor sin coste de API ni cuenta externa, siempre en localhost por ausencia de autenticacion remota.

## Benchmarks y rendimiento

El autor publica un resultado de desarrollo con Qwen3 4B sobre 12 preguntas publicas, explicitamente no ciego y no emparejado por tokens:

| Estrategia | Aciertos | Tokens consumidos |
|---|---|---|
| Adaptive | 11/12 | 20.833 |
| Direct | 10/12 | 5.551 |
| Full REI | 9/12 | 35.889 |
| Baseline de autocritica (4 llamadas) | 9/12 | 47.419 |

El autor indica que todos los fallos de calificacion end-to-end fueron errores de formato de salida y que este estudio pequeno, no ciego y no emparejado por tokens no demuestra superioridad general. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no existe un modelo entrenado que evaluar.

## Requisitos de hardware

- VRAM para inferencia: no aplica al motor REI en si; depende del modelo Ollama conectado (el ejemplo documentado usa Qwen3 4B, que cabe en GPU de consumo con cuantizacion adecuada).
- GPU recomendadas: no disponible; el proyecto no especifica requisitos de GPU propios.
- GPU de consumo: el motor Python puede ejecutarse en CPU; la inferencia del LLM asociado depende del modelo elegido en Ollama.
- Despliegue: Docker Compose (`docker compose up --build`) con interfaz en `http://127.0.0.1:7861/`; en Mac con Apple Silicon, `bash scripts/start_rei_mac.sh` con Ollama nativo.
- Endpoint HTTP compatible con OpenAI, integrable con clientes que hablen ese protocolo.
- Latencia y throughput: no disponible.
- Nota de seguridad: la aplicacion no incluye autenticacion remota de usuarios; debe mantenerse en localhost.

## Comparativa con modelos similares

No disponible. REI no es un modelo de lenguaje preentrenado, por lo que no es comparable en parametros, contexto o benchmarks con modelos de la misma categoria. Como referencia del componente LLM usado en los experimentos del autor, se cita Qwen3 4B, pero la comparativa de REI frente a otros marcos de razonamiento epistemico o de grafos de conocimiento no esta documentada en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos de red entrenados ni un endpoint de inferencia de proposito general; no es un modelo preentrenado.
- REI-1.0 no ha demostrado superar a la IA convencional en tareas independientes retenidas.
- Las salidas de benchmarks sinteticos no son medidas de rendimiento real de IA.
- Una firma de verificador prueba que un revisor tomo una decision, no que un hecho sea verdadero.
- El texto de las preguntas de Challenge 5 ha circulado y no constituye un holdout realmente ciego.
- El runtime produce razonamiento provisional originado en el modelo, no evidencia factual autenticada.
- Los estados de evidencia no establecen verdad objetiva, probabilidad de correccion ni autenticidad de fuente.
- El modo Adaptive es una heuristica de control de costes, no evidencia verificada ni precision calibrada.
- Las demos publicas usan ejemplos ficticios y metadatos de revision guionizados.
- Los Spaces publicos no exponen secretos ni ejecutan inferencia de pago en vivo por defecto.
- La aplicacion local carece de autenticacion remota; debe permanecer en localhost.
- Idioma documentado: solo ingles.
- Restricciones de licencia: MIT para REI 1.0, con aviso de derechos adicional para material original de Adaptive REI 1.2.0; revisar LICENSE antes de uso comercial.
- REI 2.0 es un hito en desarrollo, no una version estable publicada ni un nuevo modelo fundacional preentrenado.

## Enlaces

- Hugging Face: https://huggingface.co/tedpeters/RecursiveEpistemicIntelligence
- Repositorio GitHub: https://github.com/ted-peters/RecursiveEpistemicIntelligence
- Issue de seguimiento de REI 2.0: https://github.com/ted-peters/RecursiveEpistemicIntelligence/issues/22
- Ejecucion auditada del experimento con Qwen3 4B: https://github.com/ted-peters/RecursiveEpistemicIntelligence/actions/runs/43672078062
