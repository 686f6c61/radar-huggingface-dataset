# RaulMermans/virtual-insanity

## Resumen

`RaulMermans/virtual-insanity` no es un modelo de lenguaje, sino la ficha de Hugging Face de un proyecto de ejecución de agentes híbridos local-first denominado Virtual Insanity, desarrollado en público por RaulMermans. El proyecto propone un runtime acotado sobre LangGraph que separa el control determinista (validación, política, presupuestos y terminación) de las propuestas generadas por un modelo, con el objetivo de evitar los bucles sin límite típicos de las demos de agentes que mezclan planificación, herramientas, navegador y capturas de pantalla.

El repositorio de Hugging Face tiene un tamaño de 0,0 GB, cero descargas y cero likes, y no publica pesos, arquitectura ni licencia. La model card describe el estado del proyecto en la sprint 7 (18 de diciembre de 2026, versión `0.6.0a1`) y la sprint 8 (21 de diciembre de 2026), con un SDK experimental de Python restringido, perfiles de capacidad aplicados por el runtime (`restricted-preview` por defecto y `experimental-visual` opcional), recuperación de artefactos acotada al espacio de trabajo y telemetría de solo lectura.

Su relevancia actual es limitada como modelo: se trata de un artefacto de proyecto en desarrollo, con la publicación en Hugging Face congelada a la espera de remediar artefactos de runtime encontrados en el repositorio público del modelo, y con la licencia todavía pendiente de aprobación por el propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el artefacto no es un modelo de lenguaje; el proyecto usa un runtime LangGraph acotado con propuestas de un modelo externo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Pendiente de aprobacion por el propietario (no disponible) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El proyecto Virtual Insanity no describe el entrenamiento de un modelo propio. Su arquitectura es un runtime de agente híbrido y acotado construido sobre LangGraph, con contratos de misión tipados, política fail-closed, trazas locales en JSONL y ejecución en espacios de trabajo aislados. El modelo únicamente propone acciones; los controles deterministas del runtime deciden si esas acciones pueden ejecutarse, de modo que el modelo no puede concederse permisos a sí mismo. La decisión de enrutamiento se deriva del registro de herramientas de confianza.

Soporta tres modalidades: `programmatic` (herramientas en lista blanca para ficheros, CSV, JSON, PDF y artefactos, con verificación de confianza y ejecución de Python bloqueada), `browser` (interacción estructurada con Playwright sobre Chromium de fixture, opcional, sin perfil de usuario y sin internet abierto) y `visual` (interpretación de pantalla y control de escritorio en un worker aislado con Xvfb o Docker, sin usar el escritorio del host). El proveedor de inferencia local es Ollama en `127.0.0.1`; también existe un proveedor con guiones para pruebas. No hay inferencia en la nube ni retroceso a servicios externos: las ejecuciones en vivo sin `--provider` se rechazan. No se documenta información sobre datos de entrenamiento, número de tokens ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Ejecución de misiones acotadas con contratos tipados y política fail-closed.
- Grafo de humo en modo `--dry-run`, sin modelo y sin efectos secundarios.
- Grafo de agente en vivo con CLI `vi-agent` (`doctor`, `--provider` y `--model`).
- Herramientas programáticas: calculadora, búsqueda sintética, transformación de texto e inspección de tareas sintéticas.
- Herramientas de ficheros en espacio de trabajo, con `python_execute` bloqueado.
- Oráculos de verificación de confianza, herramientas mutantes aisladas en procesos y evaluadores independientes.
- Navegador opcional con `--enable-browser --browser-fixture`, limitado a fixtures de Chromium.
- Puerta de investigación opcional con `--enable-research`, con búsqueda en Wikipedia por defecto.
- Herramientas visuales opcionales con `--enable-visual` y `--visual-only` en un worker Docker aislado.
- Enrutamiento adaptativo con techo de tres interruptores: `--adaptive-routing`, `--require-capability` y `--allow-modality`.
- Sesiones diferidas con `--lazy-sessions` para retrasar el arranque del navegador y del escritorio.
- SDK experimental de Python (`VirtualInsanity`) con perfiles de capacidad `restricted-preview` y `experimental-visual`, `read_artifact()` acotado al espacio de trabajo y `telemetry()` privada.
- Capacidad multilingüe, de visión y de audio: no disponibles.

## Casos de uso

- Automatización de tareas de oficina con ficheros locales: el runtime permite analizar datos en CSV, JSON o PDF dentro de un espacio de trabajo explícito, con verificación de confianza y ejecución de Python deshabilitada para reducir el riesgo de código arbitrario.
- Extracción y transformación de datos estructurados: las herramientas de ficheros y los oráculos de verificación permiten procesar lotes de documentos y validar los resultados con evaluadores independientes antes de dar la misión por completada.
- Investigación documental acotada: con `--enable-research`, el agente consulta Wikipedia por defecto y devuelve resultados con trazabilidad local en JSONL, útil en entornos sin acceso a internet general.
- Pruebas de extremo a extremo de flujos web sobre fixtures: la modalidad `browser` con Chromium de fixture sirve para validar interacciones estructuradas en entornos sintéticos, sin perfil de usuario ni conexión a internet abierta.
- Integración en pipelines de desarrollo: el SDK experimental `VirtualInsanity` y la paridad de `vi-agent run --profile` permiten invocar misiones desde código Python con perfiles de capacidad restringidos.
- Evaluación y depuración de agentes: las trazas JSONL locales, `--dry-run` y la telemetría privada facilitan auditar propuestas del modelo y decisiones de política sin enviar datos fuera del host.
- Pruebas de flujos visuales aislados: con `--enable-visual` y un worker Xvfb o Docker, se pueden ejercitar tareas de interpretación de pantalla sin tocar el escritorio del host, aunque los flujos GUI complejos están deshabilitados en el SDK público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explícita que no se reclama certificación oficial de GAIA: una ejecución privada reciente completó las 20 tareas oficiales, pero la cobertura de respuestas no vacías no constituye una puntuación, y el Space público requerido no está publicado.

## Requisitos de hardware

- VRAM para inferencia: no disponible como modelo; la inferencia en vivo se delega en Ollama en `127.0.0.1`, por lo que los requisitos dependen del modelo local elegido (el ejemplo de la documentación usa `hf-qwen3-0.6b-bf16`).
- GPU recomendadas: no disponibles; el proyecto está diseñado para ejecución local-first y no documenta GPU objetivo.
- GPU de consumo: no disponible; el único requisito de software documentado es Python 3.12 y `uv`, más `playwright install chromium` para el modo navegador.
- Despliegue: Ollama como proveedor de inferencia local, LangGraph como runtime, Playwright con Chromium para la modalidad de navegador y un worker Xvfb o Docker para la modalidad visual. No se documentan vLLM, llama.cpp, TGI ni MCP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Virtual Insanity | Runtime de agente en Python sobre LangGraph | No disponible | No disponible | Pendiente de aprobacion | Experimental, `0.6.0a1`, publicacion en HF congelada |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se ha identificado en la informacion proporcionada un proyecto comparable con el que contrastar cifras de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado, pero las propuestas del modelo pasan por política, presupuestos y oráculos de verificación del runtime precisamente para acotar acciones no válidas.
- Limitaciones de alcance: no implementados el acceso a internet abierto del navegador, el control del escritorio del host, la inferencia en la nube, OSWorld, FastAPI, MCP, la ingesta de Reeprov ni los checkpoints duraderos.
- Flujos GUI complejos y el round-trip gráfico completo del motor están deshabilitados en el SDK público.
- La licencia está pendiente de aprobación por el propietario, por lo que el uso comercial no está autorizado de forma explícita.
- La publicación en Hugging Face está congelada a la espera de remediar artefactos de runtime detectados en el repositorio público del modelo.
- El repositorio aparece sin pesos (0,0 GB), sin descargas y sin likes, y solo tiene la etiqueta `region:us`.
- El SDK es experimental y restringido; no debe considerarse un agente de uso general de ordenador.
- La cobertura de respuestas no vacías en las tareas GAIA no equivale a una puntuación y no se ha publicado el Space público requerido.

## Enlaces

- [Repositorio en Hugging Face: RaulMermans/virtual-insanity](https://huggingface.co/RaulMermans/virtual-insanity)
- [Repositorio en GitHub: RaulMermans/virtual-insanity](https://github.com/RaulMermans/virtual-insanity)
- [Documentación del SDK (docs/SDK.md)](docs/SDK.md)
- [Arquitectura (docs/ARCHITECTURE.md)](docs/ARCHITECTURE.md)
- [Estrategia de evaluación (docs/evals/evaluation-strategy.md)](docs/evals/evaluation-strategy.md)
- [Hoja de ruta (docs/ROADMAP.md)](docs/ROADMAP.md)
- [Estado del proyecto (docs/STATUS.md)](docs/STATUS.md)
- [Informe de sprint 6 (docs/sprints/sprint-06-implementation-report.md)](docs/sprints/sprint-06-implementation-report.md)
