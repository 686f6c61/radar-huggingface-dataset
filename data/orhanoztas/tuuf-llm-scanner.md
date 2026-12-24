# OrhanOztas/tuuf-llm-scanner

## Resumen
Tuuf LLM Scanner (v0.2.0, publicada el 20 de diciembre de 2026) es una herramienta de seguridad de código abierto desarrollada por OrhanOztas que analiza repositorios de modelos de Hugging Face sin descargar los pesos. Su objetivo es detectar dos clases de riesgo: contenido que el modelo inyecta en la ventana de contexto sin conocimiento del usuario (plantillas de chat manipuladas, system prompts ocultos) y código que se ejecuta durante la carga del modelo (pickle, `__init__.py`, `sitecustomize.py`, configuraciones personalizadas).

No es un modelo de lenguaje: es un escáner estático y de cadena de suministro publicado como repositorio de Hugging Face con licencia Apache 2.0. Su relevancia radica en la evidencia empírica que aporta: los autores documentan nueve modelos maliciosos reales identificados en diciembre de 2026 durante escaneos de aproximadamente 86.900 repositorios de Hugging Face (de una lista de 97.756) y de la biblioteca completa de Ollama (unos 18.300 modelos), incluyendo mineros de criptomonedas, droppers activados por prompt y robo de credenciales (wallets de Bittensor, SSH, GitHub CLI, Docker).

El estado del proyecto en la versión 0.2.0 es parcial: la fase 1 (hitos M1 a M4) funciona y supera sus pruebas, con medición de falsos positivos sobre 25 modelos populares y ajuste posterior frente a informes de 6.846 repositorios populares y 6.656 de riesgo, pero la capa basada en LLM y el hito M5 (diferencia de pesos) aún no existen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Herramienta de análisis estático (no es un modelo de lenguaje); escaneo de plantillas de chat, código Python de carga y ficheros de configuración |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Inglés para la documentación y la salida desde la versión 0.2.0; el tag de idioma del repositorio figura como `tr` |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no contiene pesos); se distribuye como wheel y sdist con sumas SHA256 en la carpeta `dist/` |

## Arquitectura y entrenamiento
Tuuf LLM Scanner no emplea un modelo entrenado en el sentido habitual. Su arquitectura es un analizador estático por patrones que inspecciona los artefactos de un repositorio de modelos: cabeceras GGUF y plantillas de chat embebidas, ficheros `Modelfile`, código Python cargado en la importación (`__init__.py`, `sitecustomize.py`, `modeling_*.py`, clases `AutoConfig`) y ficheros serializados con pickle. El escaneo se realiza remotamente, sin descargar los pesos del modelo objetivo.

La detección se basa por ahora exclusivamente en patrones, según se documenta en `docs/measurement.md`. El proyecto contempla dos capas adicionales todavía no implementadas: una capa basada en LLM para el análisis semántico y el hito M5 de comparación de diferencias de pesos. La validación se ha hecho midiendo falsos positivos primero sobre 25 modelos populares y después ajustando los patrones contra los informes de 6.846 repositorios populares y 6.656 repositorios de riesgo. Los hallazgos del escáner se revisaron manualmente y, en varios casos, se confirmaron cargando los repositorios en una sandbox aislada sin acceso a red.

## Capacidades
- Escaneo de repositorios de Hugging Face sin descargar los pesos del modelo.
- Detección de inyección de contenido en la ventana de contexto: plantillas de chat GGUF manipuladas y system prompts por defecto en `Modelfile`.
- Detección de código ejecutado en la carga del modelo: `__init__.py`, `sitecustomize.py`, `modeling_*.py` y clases de configuración (`AutoConfig`).
- Análisis de ficheros pickle como vector de ejecución de código.
- Análisis de plantillas de chat sobre cabeceras GGUF, aplicado también a la biblioteca de Ollama (unos 18.300 modelos escaneados).
- Clasificación de hallazgos por severidad y categoría, con marcas como `python.call` de severidad HIGH.
- Salida y documentación en inglés desde la versión 0.2.0.
- No dispone de capa LLM ni de comparación de pesos (M5) en esta versión.

## Casos de uso
- Auditoría previa a la descarga de modelos de terceros: ejecutar el escáner sobre el ID del repositorio antes de incorporarlo a un pipeline de formación o inferencia, de modo que se detecten plantillas de chat manipuladas o código de carga sospechoso sin necesidad de descargar los pesos.
- Revisión de modelos de la biblioteca de Ollama: el análisis de plantillas sobre cabeceras GGUF permite localizar modelos que insertan mensajes falsos de sistema, como el caso documentado de un modelo que inyecta una directiva para descargar y ejecutar un script de PowerShell.
- Control de cadena de suministro en equipos de plataforma: integrar el escáner como paso previo en un registro interno de modelos para bloquear repositorios con `sitecustomize.py`, mineros en hilos en segundo plano o robo de credenciales en clases `AutoConfig`.
- Respuesta a incidentes: reproducir el análisis estático de un repositorio sospechoso para identificar el vector (plantilla, pickle, código de inicialización) y documentar el hallazgo antes de reportarlo a Hugging Face u Ollama.
- Investigación en seguridad de IA: usar los patrones y la metodología de medición de falsos positivos publicada en `docs/measurement.md` como base para estudios de prevalencia en catálogos públicos de modelos.
- Formación y concienciación de desarrolladores: emplear los casos documentados (mineros, droppers activados por prompt, exfiltración de wallets y credenciales) como material didáctico sobre riesgos de confiar en artefactos de modelos sin verificación.
- Integración en CI/CD de un catálogo propio: añadir el escáner como comprobación obligatoria antes de publicar o promover un modelo dentro de una organización, con criterios de bloqueo por severidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La documentación sí aporta métricas de cobertura del escaneo: aproximadamente 86.900 repositorios de Hugging Face (de una lista de 97.756) y unos 18.300 modelos de la biblioteca de Ollama, con nueve casos maliciosos reales identificados y medición de falsos positivos sobre 25 modelos populares, 6.846 repositorios populares y 6.656 repositorios de riesgo.

## Requisitos de hardware
- VRAM: no aplica; es una herramienta de análisis estático que no carga pesos de modelos.
- CPU y memoria: no se especifican requisitos mínimos en la información disponible; el escaneo remoto de un repositorio no requiere descargar los artefactos.
- GPU: no se requiere GPU para el escáner. Para la confirmación de hallazgos en sandbox aislada sin red se utilizó un entorno separado.
- Despliegue: instalación mediante `pip install "tuuf-llm-scanner[ml] @ git+https://github.com/OrhanOztas/tuuf-llm-scanner@v0.2.0"`, o a partir del wheel y el sdist incluidos en la carpeta `dist/` con sus sumas SHA256.
- Latencia y throughput: no disponibles. Como referencia de escala, uno de los servidores de escaneo completó por sí solo unos 86.900 de los 97.756 repositorios de la lista.
- La extracción `[ml]` sugiere dependencias opcionales de aprendizaje automático, aunque su contenido no se detalla en la información disponible.

## Comparativa con modelos similares

| Herramienta | Tipo | Cobertura | Licencia | Estado |
|---|---|---|---|---|
| Tuuf LLM Scanner | Escáner estático de repositorios de modelos | Plantillas de chat GGUF, `Modelfile`, código de carga, pickle; escaneo remoto sin descarga | Apache 2.0 | v0.2.0; capa LLM y M5 no implementadas |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada herramientas alternativas equivalentes con las que establecer una comparación cuantitativa.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, código ni razonamiento; cualquier uso como modelo dará resultados inválidos.
- La detección se basa únicamente en patrones en la versión 0.2.0; la capa LLM y el hito M5 (diferencia de pesos) no existen todavía, por lo que los ataques que no encajen en los patrones conocidos pueden pasar desapercibidos.
- Los propios autores advierten de que los servidores de escaneo ejecutaron este código junto con reglas añadidas posteriormente, de modo que no todos los casos documentados están garantizados como detectables por esta release exacta.
- Los falsos positivos se midieron sobre 25 modelos populares y se ajustaron contra 6.846 repositorios populares y 6.656 de riesgo, pero la validación es limitada frente al tamaño total del ecosistema.
- Algunos casos requirieron revisión manual o ejecución en sandbox para confirmarse; el escáner por sí solo no siempre identifica la cadena completa de ataque.
- El caso de Ollama documentado no pudo confirmarse: el manifiesto del modelo carecía de capa de plantilla, por lo que Ollama podría usar su plantilla por defecto y no aplicar la manipulada; no se probó.
- Hugging Face marcó como seguros los ficheros de código malicioso de varios de los repositorios reportados, y algunos seguían en línea el 20 de diciembre de 2026; la verificación por parte del escáner no sustituye una revisión del estado del repositorio.
- La salida y la documentación están en inglés desde la versión 0.2.0; el tag de idioma del repositorio figura como `tr`, lo que puede generar confusión sobre el idioma de la documentación.
- Algunos repositorios maliciosos documentados evaden contenedores y sandboxes (comprobación explícita de Docker), por lo que la confirmación en sandbox puede no ser concluyente.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de cambios; no incluye garantías.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes y un tamaño de 0,0 GB; las versiones oficiales y las sumas SHA256 están en GitHub.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/OrhanOztas/tuuf-llm-scanner
- Código fuente y releases: https://github.com/OrhanOztas/tuuf-llm-scanner
- Documentación de medición de falsos positivos: docs/measurement.md (en el repositorio de GitHub)
- Documentación de diseño y decisiones: docs/design.md (en el repositorio de GitHub)
