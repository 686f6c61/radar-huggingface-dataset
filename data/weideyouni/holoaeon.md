# weideyouni/holoaeon

## Resumen

HoloAeon es un framework cognitivo para sistemas multiagente de propósito general, desarrollado por el autor weideyouni y publicado en Hugging Face bajo licencia Apache 2.0. A pesar de estar alojado en un repositorio de modelos, no se trata de un modelo de lenguaje con pesos entrenados: el repositorio tiene un tamaño de 0.0 GB y la model card lo describe explícitamente como un framework de agentes escrito en Python, sin dependencias externas y ejecutable en CPU. Su propuesta central es una topología de "matriz de colapso 1331" organizada en cinco niveles tipo ciudad-estado (recurso, operación, división de tareas, convergencia y juicio), con servicios nativos de despacho, alineamiento semántico, evaluación de convergencia, puertas de seguridad, base de conocimiento vectorial y archivo temporal.

El proyecto se posiciona como alternativa a los frameworks de agentes que dependen de GPU o de APIs en la nube, y afirma poder funcionar en entornos aislados (air-gapped) e incluso sin ningún LLM conectado. Está marcado por el propio autor como "work in progress, not a stable release", con etiquetas de estado internas que distinguen capacidades consolidadas de otras en construcción o suspendidas. La model card mezcla documentación técnica con un blueprint estratégico dirigido a socios e instituciones, lo que dificulta separar las capacidades verificadas de las aspiracionales.

Es relevante ahora por su enfoque en auditabilidad, determinismo y ausencia de dependencias, atributos poco habituales en el ecosistema de agentes, aunque la falta de benchmarks públicos, de descargas y de un pipeline definido limita seriamente su evaluación objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework multiagente en Python; topología de "matriz de colapso 1331" con cinco niveles (recurso, operación, división de tareas, convergencia, juicio). No es un modelo transformer con pesos |
| Parametros totales | no disponible (no es un modelo de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en, zh (según tags y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0.0 GB; no contiene safetensors ni GGUF) |

## Arquitectura y entrenamiento

HoloAeon no es un modelo entrenado, sino un framework de orquestación de agentes. Su arquitectura se describe como una "matriz de colapso 1331" con operadores de resonancia semántica, geometría Möbius-Klein, espacio de Hilbert y observación de Kalman, organizada en cinco niveles jerárquicos que van desde la asignación de recursos hasta el juicio de convergencia. El núcleo se presenta como una "troncal estable" sobre la que se enchufan capas superiores sustituibles: paquetes de habilidades verticales (por ejemplo, un pack de rehabilitación llamado ShiShuYiDao) y un proyecto especialista separado denominado LongAeon, orientado a longevidad y salud, que reside en su propio repositorio.

El diseño prioriza la ausencia de dependencias: el paquete central declara `dependencies=[]` y se ejecuta sobre la biblioteca estándar de Python, con soporte para Python 3.8 en adelante. Incluye un adaptador "vector-sea" para conocimiento vectorial y una pasarela neutral respecto al modelo, de modo que el sistema puede conectarse a distintos LLM o funcionar sin ninguno. La model card menciona un mecanismo de archivo temporal con atestación por hash, sincronización en cinco sitios (local, Gitee, GitHub, espejo en Hugging Face y anclas vectoriales) y puertas de autocomprobación. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque el artefacto no es un modelo entrenado.

## Capacidades

- Orquestación multiagente con despacho en tiempo de ejecución y grafos de ejecución.
- Evaluación de convergencia y "juicio" por niveles, orientada a reducir deriva y alucinación en cadenas de agentes.
- Puertas de seguridad nativas: fusible médico, aprobación de alto riesgo, aislamiento de dosis y prohibición explícita de fabricación de datos de vida real (RWE).
- Base de conocimiento vectorial propia ("vector-sea") con clústeres de sinónimos.
- Archivo temporal de series con manifiesto de hash para trazabilidad y auditoría.
- Ejecución en CPU y en entornos aislados, sin dependencias externas en el paquete central.
- Soporte de habilidades verticales enchufables y avatares digitales.
- Idiomas declarados: inglés y chino.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling estándar ni modo de razonamiento con etiquetas think.

## Casos de uso

- Orquestación de agentes en entornos sin conectividad: el framework está diseñado para ejecutarse en zonas de protección air-gapped sobre CPU, lo que lo hace adecuado para despliegues en infraestructuras críticas donde no se permite salida a internet.
- Auditoría de cadenas de decisión: el archivo temporal con manifiesto de hash y la sincronización en cinco sitios permiten reconstruir qué hizo cada agente y cuándo, útil en sectores regulados.
- Prototipado de sistemas multiagente con convergencia controlada: los cinco niveles con autocomprobación por nivel sirven para experimentar con topologías jerárquicas antes de invertir en infraestructura de GPU.
- Dominio sanitario con requisitos de trazabilidad: las puertas de seguridad (fusible médico, aislamiento de dosis, prohibición de fabricación de RWE) apuntan a aplicaciones clínicas de lado B, aunque el propio autor las etiqueta con estados variables de madurez.
- Integración como capa de orquestación sobre LLM existentes: la pasarela neutral respecto al modelo permite conectar backends distintos o ninguno, de modo que un equipo puede añadir agentes sin quedar atado a un proveedor.
- Investigación en arquitecturas bioinspiradas: los operadores de resonancia semántica, la geometría Möbius-Klein y la observación de Kalman ofrecen un banco de pruebas para estudiar mecanismos de convergencia en sistemas multiagente.
- Despliegue en hardware modesto: al no requerir GPU ni dependencias, puede ejecutarse en máquinas de desarrollo convencionales para pruebas y validación de flujos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye recuentos de pruebas internas (2602 + 11 + 21 pruebas superadas, autocomprobación 26/26, puerta V3 32/32, evaluación 47) y badges medidas localmente en Python 3.13.16 sobre Windows, pero no ofrece métricas comparables de calidad, latencia o throughput frente a otros frameworks o modelos.

## Requisitos de hardware

- VRAM: no aplica; el framework se ejecuta en CPU sobre la biblioteca estándar de Python.
- GPU recomendadas: ninguna requerida. La model card enfatiza el diseño CPU-first.
- GPU de consumo: no es necesario; cabe en cualquier máquina que ejecute Python 3.8 o superior.
- Opciones de despliegue: ejecución directa con `python -m holoaeon.selftest` y `python scripts/v3_gate.py`; integración con backends LLM mediante la pasarela neutral respecto al modelo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Framework | Enfoque | Dependencias | Ejecución sin LLM | Licencia | Madurez declarada |
|---|---|---|---|---|---|
| HoloAeon | Matriz multiagente de cinco niveles, bioinspirada | 0 en el paquete central | Sí | Apache 2.0 | Work in progress |
| LangChain | Orquestación de cadenas y agentes sobre LLM | Múltiples | No | MIT | Estable |
| AutoGen (Microsoft) | Conversación multiagente | Múltiples | No | MIT | Estable |
| CrewAI | Roles y tareas de agentes | Múltiples | No | MIT | Estable |

La comparación es estructural, no de rendimiento: no existen métricas públicas que permitan situar a HoloAeon frente a estos frameworks en calidad de salida, latencia o robustez.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo (0.0 GB); quien espere un LLM descargable no lo encontrará aquí.
- El autor declara explícitamente "work in progress, not a stable release"; muchas capacidades llevan etiquetas de estado transitorio, en construcción o suspendido.
- Ausencia total de benchmarks públicos y de comparaciones objetivas con alternativas.
- Cero descargas y cero likes en el momento de la consulta, sin validación externa de la comunidad.
- La model card mezcla documentación técnica con material estratégico y de marketing, lo que dificulta verificar afirmaciones como la autoevaluación de seguridad L3-L4.
- La propia documentación reconoce que la ausencia de dependencias "no protege a un host ya comprometido" y que la afirmación es "no introduce este riesgo", no "puede defenderse de él".
- Idiomas limitados a inglés y chino según los tags; no hay evidencia de calidad multilingüe.
- Riesgo de alucinación no evaluado: no se aportan métricas de fidelidad ni de deriva en cadenas de agentes.
- Licencia Apache 2.0 permite uso comercial, pero la inmadurez del proyecto y la falta de garantías documentadas desaconsejan producción sin auditoría propia.
- El tamaño del contexto, la latencia y el throughput no están documentados, lo que impide planificar despliegues con requisitos de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/weideyouni/holoaeon
- Repositorio GitHub (referenciado en la model card): https://github.com/weideyouni/holoaeon
- Ejecución de CI citada: https://github.com/weideyouni/holoaeon/actions/runs/41202167792
- Documentación de matriz de soporte: docs/support-matrix.md (dentro del repositorio)
- Autoevaluación de seguridad citada: reports/security_tier_self_assessment_20261119.md (dentro del repositorio)
- README en chino: README.zh-CN.md (dentro del repositorio)
