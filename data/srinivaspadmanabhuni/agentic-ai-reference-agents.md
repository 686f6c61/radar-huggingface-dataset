# srinivaspadmanabhuni/agentic-ai-reference-agents

## Resumen

`agentic-ai-reference-agents` no es un modelo de lenguaje en sentido estricto, sino un repositorio de datos y artefactos publicado en Hugging Face por el autor `srinivaspadmanabhuni` (AiEnsured). Contiene 132 agentes de IA de referencia ejecutables (identificados como a01–a132), construidos sobre frameworks como LangGraph, CrewAI, AutoGen, OpenAI Agents SDK, LlamaIndex, MCP y n8n, junto con trazas guardadas y defectos conocidos. Su propósito es servir como sistemas bajo prueba (systems under test) para la herramienta `agentest`, un runner de pruebas tipo pytest para agentes de IA que afirma incluir 165 tests sin necesidad de un LLM juez.

El repositorio se apoya declaradamente en los modelos base Qwen/Qwen2.5-7B-Instruct y Qwen/Qwen2.5-1.5B-Instruct, pero no distribuye pesos propios: aloja código y ficheros de prueba. Los agentes están diseñados para practicar testing de agentes, con algunos correctos y otros deliberadamente rotos, y se vinculan al dataset `agentic-ai-test-checklist-110`, que recoge 110 diseños de test. La licencia es Apache 2.0 y el idioma declarado es inglés.

Es relevante ahora porque la evaluación de agentes (agentic evals) se ha convertido en un cuello de botella para llevar sistemas con tool calling a producción, y este repositorio ofrece fixtures realistas y reproducibles para validar trazas, llamadas a herramientas y comportamientos ante fallos. No obstante, sus cifras de adopción son nulas (0 descargas, 0 likes) y el autor advierte explícitamente que son fixtures de test, no productos, y que no deben usarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo único; conjunto de 132 agentes sobre frameworks (LangGraph, CrewAI, AutoGen, OpenAI Agents SDK, LlamaIndex, MCP, n8n). Modelos base declarados: Qwen2.5-7B-Instruct y Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (el repositorio no contiene pesos; los modelos base Qwen2.5 tienen 7B y 1,5B, respectivamente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; el repositorio contiene código, trazas y ficheros de prueba, no pesos (safetensors, GGUF u otros) |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento de un modelo, sino la composición de un conjunto de agentes de referencia. Cada agente se implementa sobre un framework de orquestación concreto (LangGraph, CrewAI, AutoGen, OpenAI Agents SDK, LlamaIndex, MCP o n8n) y se apoya en los modelos Qwen2.5-7B-Instruct o Qwen2.5-1.5B-Instruct como motores de generación y tool calling. Los artefactos incluyen trazas guardadas, presumiblemente en formato OpenTelemetry según las etiquetas, y una lista de defectos conocidos documentada en `DEFECTS.md`.

La innovación destacable no está en la arquitectura del modelo, sino en el enfoque de evaluación: verificar lo que el agente hizo realmente (llamadas a herramientas en la traza) frente a lo que declaró haber hecho. El ejemplo canónico es el agente de compras que afirma haber añadido un artículo al carrito sin que exista una llamada `add_to_cart` en la traza, lo que hace fallar el check T1-018. No se especifican volúmenes de datos de entrenamiento, composición del dataset ni técnicas de RLHF o DPO, porque no aplica a este repositorio.

## Capacidades

- Ejecución de agentes de referencia con tool calling sobre los frameworks LangGraph, CrewAI, AutoGen, OpenAI Agents SDK, LlamaIndex, MCP y n8n.
- Registro de trazas de ejecución (etiqueta OpenTelemetry) para inspección posterior y comparación entre frameworks.
- Reproducción de defectos conocidos y comportamientos incorrectos deliberados para practicar testing.
- Evaluación de agentes mediante el runner `agentest`, con 165 tests y veredictos pass/fail/n/a sin LLM juez.
- Soporte de pruebas de seguridad orientadas a prompt injection y a IA responsable, según las etiquetas del repositorio.
- Comparación de comportamiento entre frameworks ante fallos ("one test, three frameworks").
- Generación de regresiones en pytest a partir de una ejecución fallida.
- Capacidades multilingües: no disponibles; el idioma declarado es únicamente inglés.

## Casos de uso

- Pruebas de regresión de agentes en CI: integrar `agentest` en un pipeline para ejecutar los 165 tests contra los agentes de referencia y detectar regresiones cuando cambia un prompt o una herramienta, usando los agentes rotos como casos de control negativo.
- Validación de trazas frente a afirmaciones: comprobar que un agente que dice "hecho" ejecutó realmente la herramienta correspondiente, reproduciendo el caso del carrito de la compra (check T1-018) como test de aceptación.
- Comparación entre frameworks: ejecutar el mismo test contra implementaciones equivalentes en LangGraph, CrewAI y AutoGen para observar diferencias de comportamiento y de trazas ante un mismo fallo.
- Formación y onboarding de QA: usar los 132 agentes con defectos documentados como material de práctica para que testers aprendan a leer trazas y a distinguir pass, fail y n/a.
- Evaluación de seguridad de agentes: emplear los agentes etiquetados con prompt injection y responsible-ai para validar que un sistema de guardrails detecta intentos de manipulación.
- Prototipado de herramientas de observabilidad: consumir las trazas OpenTelemetry guardadas para desarrollar visores, dashboards o reglas de alerta sin necesidad de ejecutar agentes en vivo.
- Investigación en agentic evals: usar el checklist de 110 diseños de test como base para construir o comparar metodologías de evaluación de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no reporta métricas de rendimiento de los modelos base ni de los agentes; únicamente declara el recuento de tests del runner (165) y el número de agentes de referencia (132).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el repositorio en sí, que no contiene pesos. Si se ejecutan los agentes con sus modelos base Qwen2.5, la VRAM dependerá de la cuantización elegida para los 7B o 1,5B; no se proporcionan cifras.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantización, no del repositorio.
- Opciones de despliegue: el repositorio se instala y ejecuta mediante `pip install agentest-ai` y el comando `agentest`; no se documentan opciones de servido tipo vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Adopción declarada |
|---|---|---|---|---|
| `srinivaspadmanabhuni/agentic-ai-reference-agents` | Conjunto de agentes de referencia y fixtures de test | 132 agentes, trazas, defectos conocidos, 165 tests | Apache 2.0 | 0 descargas, 0 likes |
| `srinivaspadmanabhuni/agentic-ai-test-checklist-110` | Dataset de diseños de test | 110 diseños de test de agentes | No disponible en la información | No disponible |
| `srpadmanabhuni/agentest` (GitHub) | Runner de testing de agentes | 98 agentes empaquetados (a01–a98) más 15 muestras nombradas | No disponible en la información | No disponible |

No se dispone de información sobre otros repositorios comparables de agentes de referencia en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos y no puede usarse para inferencia directa.
- El propio autor advierte que son fixtures de test, no productos, y que no deben usarse en producción.
- Adopción nula declarada (0 descargas, 0 likes), lo que limita la validación comunitaria.
- El repositorio de Hugging Face incluye 132 agentes, pero el runner de GitHub solo empaqueta 98 más 15 muestras; a99–a132 solo están publicados en Hugging Face, lo que puede generar confusión.
- Idioma limitado al inglés; no se declaran capacidades multilingües.
- Algunos agentes están rotos a propósito, por lo que un fallo en una prueba no indica necesariamente un defecto del runner.
- No se documentan sesgos, tasas de alucinación ni límites de contexto, al no tratarse de un modelo generativo propio.
- La licencia Apache 2.0 permite uso comercial del código, pero el uso previsto es testing, no despliegue en producción.
- No se especifican requisitos de hardware ni rendimiento, lo que dificulta planificar la ejecución a escala.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/srinivaspadmanabhuni/agentic-ai-reference-agents
- Dataset de checklist: https://huggingface.co/datasets/srinivaspadmanabhuni/agentic-ai-test-checklist-110
- GitHub de agentest: https://github.com/srpadmanabhuni/agentest
- Visor de ejecuciones (Space): https://huggingface.co/spaces/srinivaspadmanabhuni/agentic-ai-reference-agents-viewer
- Assurance Report Card (Space): https://huggingface.co/spaces/srinivaspadmanabhuni/agentest-assurance-report-card
- Navegador del checklist (Space): https://huggingface.co/spaces/srinivaspadmanabhuni/agentic-ai-test-checklist-demo
- Documentación sobre agentic evals: https://srpadmanabhuni.github.io/agentest/what-are-agentic-evals.html
- Tutoriales: https://github.com/srpadmanabhuni/agentest/tree/main/docs/tutorials
- Notebook de inicio en Colab: https://colab.research.google.com/github/srpadmanabhuni/agentest/blob/main/notebooks/agentest_60_seconds.ipynb
- Demo en vídeo: https://github.com/srpadmanabhuni/agentest/blob/main/docs/assets/agentest-demo-empty-cart.mp4
- Documentación de CI: https://github.com/srpadmanabhuni/agentest/blob/main/docs/developers/CI.md
- Lectura del informe: https://github.com/srpadmanabhuni/agentest/blob/main/docs/READING-THE-REPORT.md#the-three-verdicts
- Notas de agentes y detalles: https://github.com/srpadmanabhuni/agentest/blob/main/docs/AGENTS-AND-DETAILS.md#quickstart-one-command
- Defectos conocidos: https://github.com/srpadmanabhuni/agentest/blob/main/DEFECTS.md
- Sitio de AiEnsured: https://www.aiensured.com/
- Sitio de testAIng: https://www.testaing.com/
- Referencia arXiv: arxiv:2612.11767 (citada en las etiquetas del repositorio)
