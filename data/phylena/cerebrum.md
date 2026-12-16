# phylena/cerebrum

## Resumen

Cerebrum es un repositorio de configuración de Phylena, no un modelo de pesos: contiene un system prompt (`system.md`), instrucciones adicionales por modo (`modes/`), memoria por usuario, un grafo de conocimiento y herramientas de agente (código en sandbox, investigación web y de literatura, herramientas MCP). Se ejecuta sobre modelos base de pesos abiertos que no se modifican: `openai/gpt-oss-20b` en producción sobre GPU (vía Ollama o vLLM) y `Qwen/Qwen3.5-4B` en GGUF Q4_K_M para CPU o Hugging Face Space.

El proyecto destaca porque separa la capa de comportamiento (prompt, modos, herramientas) del modelo base, permitiendo cambiar de base sin reentrenar. Según la model card, el 2026-11-26 se sustituyó el base de CPU `Qwen/Qwen2.5-1.5B-Instruct` por `Qwen/Qwen3.5-4B` tras una evaluación interna: de 76 ítems (suites propias más 30 problemas de test de GSM8K), Qwen2.5-1.5B falló 29 y Qwen3.5-4B falló 8; uso de herramientas 4/7 frente a 7/7; neerlandés/inglés 2/8 frente a 7/8. No se ha realizado fine-tuning.

Su relevancia es de tipo arquitectónico: expone el "cerebro" como una API compatible con OpenAI, de modo que cualquier SDK o herramienta OpenAI puede consumirlo (clientes Phylena web/iOS/Mac, la pasarela Phylena y ARTEX para pentesting de LLM autoalojado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de configuración: system prompt, modos, memoria, grafo de conocimiento y herramientas de agente). Modelos base: `openai/gpt-oss-20b` (producción GPU) y `Qwen/Qwen3.5-4B` (CPU/HF Space) |
| Parametros totales | No disponible para Cerebrum (sin pesos). Base de producción: 20B (gpt-oss-20b); base CPU: 4B (Qwen3.5-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M para la base CPU (`ggml-org/Qwen3.5-4B-GGUF`) |
| Idiomas soportados | No disponibles de forma oficial; la evaluación interna cubre neerlandés e inglés |
| Licencia | other |
| Formato de pesos | No contiene pesos. La base CPU se distribuye en GGUF; la base de producción se sirve vía Ollama o vLLM |

## Arquitectura y entrenamiento

Cerebrum no es un modelo entrenado, sino una capa de orquestación sobre un modelo base sin cambios. La arquitectura funcional combina: un system prompt principal (`system.md`), modos con instrucciones extra (code, tutor, creative, translate, fast, research, haiti, cerebrum-camera), memoria por usuario, un grafo de conocimiento y herramientas de agente (ejecución de código en sandbox, investigación web y de literatura, herramientas MCP). La API es compatible con OpenAI.

No hay fine-tuning. La model card indica que, cuando `Cerebrum.training` exporte un fine-tune, irá a su propio repositorio con una model card que nombre los datasets y solo las evaluaciones ejecutadas. El ajuste de comportamiento se realiza mediante prompt y configuración de muestreo: se recomiendan los ajustes non-thinking de la model card del base con temperatura 0.2 (25/25 frente a 19/25 a 0.7 en preguntas cortas de hechos y aritmética en neerlandés). En la base CPU, el modelo responde directamente y solo "piensa" primero cuando Reasoning está activado (etiquetas think).

## Capacidades

- Generación de texto y razonamiento sobre el modelo base seleccionado (gpt-oss-20b o Qwen3.5-4B).
- Uso de herramientas de agente: ejecución de código en sandbox, investigación web y de literatura, herramientas MCP.
- Modos especializados: code, tutor, creative, translate, fast, research, haiti y cerebrum-camera.
- Memoria por usuario y grafo de conocimiento para contexto persistente entre sesiones.
- Integración con visión: razona sobre eventos de detector como texto o enruta fotogramas a un modelo de visión configurado (`VISION_MODEL`).
- API compatible con OpenAI, consumible por cualquier SDK o cliente OpenAI.
- Capacidades multilingües limitadas a lo evaluado: neerlandés e inglés (7/8 en la prueba interna con Qwen3.5-4B).
- Modo de razonamiento opcional en la base CPU (etiquetas think) activable mediante el modo Reasoning.

## Casos de uso

- Asistente conversacional con memoria persistente: la combinación de memoria por usuario y grafo de conocimiento permite mantener contexto entre sesiones sin reentrenar el modelo base.
- Agente de investigación con herramientas: el modo research y las herramientas de investigación web y de literatura permiten flujos multi-paso de búsqueda y síntesis sobre el modelo base.
- Generación y ejecución de código asistida: el modo code y la herramienta de código en sandbox permiten proponer y ejecutar código de forma aislada.
- Tutoría educativa: el modo tutor ajusta las instrucciones del system prompt para explicaciones guiadas sobre el base de 4B en CPU.
- Traducción: el modo translate añade instrucciones específicas de traducción sobre el modelo base.
- Despliegue en CPU o Hugging Face Space: con Qwen3.5-4B en GGUF Q4_K_M y `Modelfile.cpu` se obtiene un asistente funcional en 2 vCPU a ~4 tokens/s.
- Pentesting de LLM autoalojado: ARTEX consume Cerebrum mediante su proveedor `openai` para pruebas de seguridad sobre objetivos autorizados.
- Análisis de eventos de cámara: el modo cerebrum-camera razona sobre eventos de detector en texto o delega fotogramas en un modelo de visión configurado.

## Benchmarks y rendimiento

Evaluación interna de Cerebrum (suites propias más 30 problemas de test de GSM8K, 76 ítems; suites en 4 CPU, velocidad en 2 CPU). No son puntuaciones de leaderboards públicos.

| Metrica | Qwen2.5-1.5B-Instruct | Qwen3.5-4B |
|---|---|---|
| Ítems fallados (de 76) | 29 | 8 |
| Uso de herramientas | 4/7 | 7/7 |
| Neerlandés/inglés | 2/8 | 7/8 |
| Velocidad (2 vCPU) | No disponible | ~4 tokens/s |

Comparación de muestreo en preguntas cortas de hechos y aritmética en neerlandés: temperatura 0.2 → 25/25; temperatura 0.7 → 19/25.

La model card advierte que las suites son pequeñas y los intervalos de confianza amplios; el método, todos los números y las carencias conocidas están en `docs/BASE_MODEL_EVALUATION.md` del repositorio de código.

## Requisitos de hardware

- Producción GPU: `openai/gpt-oss-20b` servido vía Ollama o vLLM; VRAM estimada no disponible en la información proporcionada.
- CPU / Hugging Face Space: `Qwen/Qwen3.5-4B` en GGUF Q4_K_M; funciona en 2 vCPU a ~4 tokens/s (aproximadamente la mitad de velocidad que el base anterior de 1.5B).
- Opciones de despliegue: Ollama o vLLM para producción; `Modelfile.cpu` para la base CPU; la API es compatible con OpenAI, por lo que cualquier cliente OpenAI puede conectarse.
- GPU recomendadas: no disponible.
- Latencia y throughput: solo se reporta ~4 tokens/s en 2 vCPU con Qwen3.5-4B Q4_K_M.

## Comparativa con modelos similares

No disponible. Cerebrum no es un modelo con pesos, por lo que no se compara directamente con modelos de la misma categoría; sus modelos base son `openai/gpt-oss-20b` (Apache-2.0) y `Qwen/Qwen3.5-4B` (Apache-2.0), cuyas fichas y benchmarks públicos están en sus respectivos repositorios de Hugging Face.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una configuración (prompt, modos, memoria, grafo, herramientas) que depende de un modelo base externo.
- Licencia `other`: las condiciones exactas de uso comercial no están detalladas en la información disponible; deben consultarse en el repositorio.
- Evaluación interna con suites pequeñas e intervalos de confianza amplios; los números no son puntuaciones de leaderboards públicos.
- Idiomas evaluados limitados a neerlandés e inglés; no hay datos de cobertura en castellano.
- La base CPU (Qwen3.5-4B Q4_K_M) rinde a ~4 tokens/s en 2 vCPU, lo que limita su uso interactivo en hardware muy modesto.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas más allá del prompt y las herramientas.
- ARTEX ejecuta herramientas ofensivas reales: solo sobre objetivos autorizados; puede comprometer sistemas y es ilegal sin permiso (sección Risks de la documentación).
- No se ha realizado fine-tuning; el comportamiento depende íntegramente del prompt, los modos y la configuración de muestreo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phylena/cerebrum
- Modelo base de producción: https://huggingface.co/openai/gpt-oss-20b
- Modelo base CPU: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF de la base CPU: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF
- Código: GitHub `CerveauAnalytique/Cerebrum.model`
- Documentación de evaluación de base: `docs/BASE_MODEL_EVALUATION.md` (repositorio de código)
- Integración con ARTEX: https://github.com/CerveauAnalytique/Cerebrum.model/blob/claude/cerebrum-hf-deployment-gg8etz/docs/artex-integration.md
- Ejemplo de entorno ARTEX: https://github.com/CerveauAnalytique/Cerebrum.model/blob/claude/cerebrum-hf-deployment-gg8etz/deploy/artex.env.example
- Documentación de cámara: https://github.com/CerveauAnalytique/Cerebrum.model/blob/claude/cerebrum-hf-deployment-gg8etz/docs/camera-integration.md
- ARTEX: https://github.com/BaaRai/ARTEX
