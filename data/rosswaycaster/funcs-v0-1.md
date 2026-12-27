# rosswaycaster/funcs-v0.1

## Resumen

Funcs v0.1.1 es un conjunto de modelos base, vocabularios y cartuchos de demostración publicados por rosswaycaster, orientados a la extracción de campos estructurados y la coincidencia de comandos de aplicación de forma local en JavaScript y TypeScript. El paquete se distribuye mediante npm como `@rosswaycaster/funcs@0.1.1` y ejecuta la inferencia en el navegador o en Node.js apoyándose en WebGPU y WebAssembly, sin depender de una API remota.

La colección incluye cuatro modelos base diferenciados por propósito: Light, Standard y Pro, asociados al vocabulario Ettin, e Intent, asociado al vocabulario MiniLM. Cada modelo se acompaña de cartuchos `.func` de demostración para dominios concretos como reservas, facturación, soporte, editor y comercio. El repositorio de Hugging Face ocupa 0,1 GB y contiene los pesos, vocabularios y artefactos de la versión 0.1.1.

Su relevancia radica en el enfoque de ejecución local en el cliente: permite extraer campos de texto y clasificar intenciones sin enviar datos a servidores externos, con licencias permisivas (MIT y Apache 2.0) y un flujo de entrenamiento propio mediante Trainer o CLI para adaptar los cartuchos a esquemas personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT (con componentes bajo Apache 2.0) |
| Formato de pesos | no disponible (el repositorio incluye modelos base, vocabularios y cartuchos `.func`; se descargan con la CLI `@rosswaycaster/funcs`) |

Datos adicionales del repositorio: tamaño 0,1 GB, 0 descargas, 0 likes, creado el 26 de diciembre de 2026 y actualizado el 27 de diciembre de 2026. El manifiesto `models.manifest.json` recoge tamaños, sumas SHA-256 y licencias; `NOTICES.txt` lista las fuentes upstream.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los modelos base (tipo de transformer, número de capas o dimensión de embeddings). Sí se indica que la colección se organiza en torno a dos vocabularios: Ettin, usado por los modelos Light, Standard y Pro, y MiniLM, usado por el modelo Intent. La asociación de cada modelo con un vocabulario concreto sugiere tokenizadores diferenciados, pero no se especifican detalles técnicos adicionales.

En cuanto al entrenamiento, la card menciona que el Trainer y la CLI admiten campos de valor único, mientras que las demostraciones de extracción incluidas incorporan esquemas anidados entrenados por separado. Se recomienda comparar resultados sobre ejemplos reservados (held-out) antes de usar un cartucho en decisiones automatizadas. No se informa del número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO.

## Capacidades

- Extracción de campos estructurados a partir de texto libre mediante esquemas definidos por el usuario.
- Coincidencia de comandos de aplicación (intent matching) con el modelo Intent.
- Ejecución local en JavaScript y TypeScript, tanto en Node.js 24 o superior como en entornos con WebGPU y WebAssembly.
- Soporte de esquemas anidados en las demostraciones de extracción incluidas.
- Entrenamiento y adaptación a texto propio mediante Trainer web o CLI.
- Cartuchos de demostración para dominios de reservas (booking), facturación (invoice), soporte, editor y comercio.
- Verificación de integridad de los artefactos descargados mediante la orden `verify` de la CLI.

No se documentan capacidades de generación libre de texto, razonamiento general, código, matemáticas, visión, tool calling ni agentes multi-paso.

## Casos de uso

- Extracción de datos de facturas: el modelo Standard o Pro con el cartucho `invoice` permite convertir texto de facturas en campos estructurados (importes, fechas, identificadores) ejecutándose en local, lo que evita enviar documentos financieros a servicios externos.
- Atención al cliente en navegador: los cartuchos `support` extraen los campos relevantes de las consultas del usuario directamente en el cliente con WebGPU, reduciendo la latencia y manteniendo la privacidad de la conversación.
- Gestión de reservas en aplicaciones web: el cartucho `booking` transforma texto libre ("mesa para cuatro el viernes a las nueve") en campos estructurados que la aplicación puede validar y procesar sin backend de inferencia.
- Clasificación de intenciones en editores: el modelo Intent con `intent-editor` asigna comandos de aplicación a partir de instrucciones del usuario, adecuado para paletas de comandos o asistentes embebidos en herramientas de edición.
- Asistencia en comercio electrónico: `intent-commerce` permite detectar intenciones como búsqueda, comparación o compra en interfaces de tienda, ejecutándose íntegramente en el dispositivo del usuario.
- Adaptación a dominios propios: mediante el Trainer o la CLI, un equipo puede entrenar un cartucho con esquemas personalizados sobre su propio texto y validarlo con ejemplos held-out antes de desplegarlo.
- Procesamiento por lotes en Node.js: la CLI permite descargar los modelos y ejecutar la extracción en pipelines locales de Node.js 24 o superior, útil para preprocesar documentos en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño de cada modelo individual no se especifica (el repositorio completo ocupa 0,1 GB, por lo que los modelos son de pequeña escala).
- GPU recomendadas: no disponibles; la ejecución se plantea sobre WebGPU, lo que abarca GPUs integradas y dedicadas con soporte de navegador.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido del repositorio, aunque no se detallan requisitos mínimos.
- Opciones de despliegue: Node.js 24 o superior con la CLI `@rosswaycaster/funcs@0.1.1`; entornos de navegador con WebGPU y WebAssembly. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Los modelos de extracción estructurada ligeros que ejecutan en cliente (por ejemplo, clasificadores basados en MiniLM o modelos NER compactos) serían las alternativas naturales, pero no hay datos de rendimiento de Funcs v0.1.1 para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de los modelos; se desconoce su comportamiento en dominios distintos a los cartuchos de demostración.
- Riesgo de alucinación no cuantificado: al tratarse de extracción estructurada, la card recomienda comparar resultados en ejemplos reservados antes de usar un cartucho en decisiones automatizadas.
- Idiomas soportados no disponibles; no consta que la colección esté evaluada en castellano ni en otros idiomas distintos del inglés implícito en la documentación.
- Longitud de contexto no disponible, lo que impide valorar el límite práctico de documentos o consultas procesables.
- La licencia es MIT con componentes Apache 2.0, ambas permisivas para uso comercial, pero deben revisarse `models.manifest.json` y `NOTICES.txt` para conocer la licencia concreta de cada artefacto y sus fuentes upstream.
- El proyecto es muy reciente (creado el 26 de diciembre de 2026) y no registra descargas ni likes, por lo que la madurez y el soporte de la comunidad son limitados.
- Los esquemas anidados de las demostraciones se entrenaron por separado; no debe asumirse que un único cartucho cubra esquemas complejos sin validación previa.
- Requiere Node.js 24 o superior y un entorno con WebGPU para la ejecución en navegador; entornos sin WebGPU pueden no ser compatibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rosswaycaster/funcs-v0.1
- Sitio del proyecto: https://funcs.com
- Trainer: https://funcs.com/trainer
- Documentación y guía de la CLI: https://funcs.com/docs#training
- Repositorio en GitHub: https://github.com/rosswaycaster/funcs
- Release v0.1.1: https://github.com/rosswaycaster/funcs/releases/tag/v0.1.1
- Definiciones de campos de las demostraciones: https://github.com/rosswaycaster/funcs/blob/v0.1.1/site/data/demos.mjs
