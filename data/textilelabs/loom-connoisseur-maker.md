# textilelabs/Loom-Connoisseur-Maker

## Resumen

Loom Connoisseur Maker es una aplicación de escritorio distribuida a través de Hugging Face por Textile Labs que permite construir asistentes expertos de dominio ("connoisseurs") a partir de documentos propios sin ningún tipo de entrenamiento. El sistema combina Loom Crucible 4.5, un modelo de lenguaje de 130 millones de parámetros entrenado desde cero por Textile Labs, con un fichero de notas pequeño que actúa como base de conocimiento. El modelo responde citando literalmente sus notas, muestra la fuente y declara explícitamente cuando una respuesta no está en su base documental.

El paquete no es un modelo de pesos en el sentido convencional: es una herramienta de recuperación (retrieval) que se ejecuta íntegramente en CPU, de forma offline, y que expone una API compatible con Ollama en `http://127.0.0.1:11435` mientras está abierta. El repositorio en Hugging Face tiene un tamaño de 0,0 GB, lo que confirma que el contenido principal es el instalador y los artefactos de la aplicación, no pesos de modelo alojados aquí; Loom Crucible 4.5 se descarga aparte (unos 520 MB) en el primer arranque.

Su relevancia actual radica en la propuesta de "experto pequeño sin entrenamiento": en lugar de ajustar finamente un modelo grande, se apoya en un modelo compacto de 130M parámetros y una base de notas curada, priorizando la trazabilidad de la respuesta y la privacidad (los documentos y las preguntas no salen del ordenador). Está pensado para consultas de tipo look-up respondidas en una frase de las notas, no para razonamiento complejo, comparación de documentos ni matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Loom Crucible 4.5 (transformer, 130M parámetros) más capa de recuperación sobre fichero de notas; arquitectura interna del transformer no disponible |
| Parametros totales | 130M (modelo base Loom Crucible 4.5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete descarga Loom Crucible 4.5, unos 520 MB, formato no especificado) |
| Idiomas soportados | No disponible (la model card está en inglés; no se documentan idiomas) |
| Licencia | MIT (código); licencia del modelo base no especificada en esta ficha |
| Formato de pesos | No disponible para este repo (0,0 GB); Loom Crucible 4.5 se descarga aparte, formato no indicado |

## Arquitectura y entrenamiento

La aplicación se apoya en Loom Crucible 4.5, un modelo de 130 millones de parámetros entrenado desde cero por Textile Labs. Sobre ese modelo, el sistema añade un mecanismo de recuperación que trabaja contra un fichero de notas generado a partir de los documentos aportados por el usuario (texto, Markdown, PDF o Word) o de artículos de Wikipedia seleccionados. No hay entrenamiento ni ajuste fino: el "conocimiento" del connoisseur reside en las notas, y el modelo se limita a localizar y citar el fragmento correspondiente. La model card no detalla la arquitectura interna del transformer, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación destacable no es arquitectónica sino de producto: el sistema muestra exactamente qué ha aprendido, permite probarlo antes de nombrarlo, expone una API compatible con Ollama (`/api/chat`, `/api/generate`, `/api/tags`) y prepara con un clic una carpeta lista para publicar el connoisseur en Hugging Face con su tarjeta, sus fuentes y sus resultados de test. Todo el cómputo se ejecuta en CPU, con un tiempo de respuesta de aproximadamente 5 segundos por pregunta en un portátil de 2019.

## Capacidades

- Respuesta extractiva con cita: localiza el fragmento relevante en las notas y lo cita, mostrando la fuente.
- Abstención explícita: responde "That isn't in my notes" cuando la respuesta no está en la base documental.
- Ingesta de documentos: admite texto, Markdown, PDF y Word, además de temas de Wikipedia seleccionables.
- Inspección del aprendizaje: permite ver exactamente qué ha aprendido el connoisseur antes de usarlo.
- API local compatible con Ollama: `/api/chat`, `/api/generate` y `/api/tags` en `http://127.0.0.1:11435` mientras la aplicación está abierta.
- Publicación y compartición: genera con un clic una carpeta para Hugging Face con el connoisseur, su tarjeta, sus fuentes y sus resultados de test.
- Ejecución offline en CPU: los documentos y las preguntas no abandonan el equipo.
- No soporta (según el autor): resumen, comparación de documentos, matemáticas ni opiniones; es más débil con el lenguaje cotidiano que con preguntas de consulta directa.

## Casos de uso

- Base de conocimiento interno de consulta rápida: cargar manuales de procedimientos en Markdown o PDF y consultarlos con respuestas citadas y trazables, adecuado porque el modelo muestra la fuente de cada respuesta.
- Soporte a atención al cliente con preguntas frecuentes: ingerir la documentación de producto y responder consultas de tipo look-up en una frase, con abstención cuando la respuesta no está documentada, lo que reduce respuestas inventadas.
- Documentación técnica de proyecto: convertir la wiki o los README de un repositorio en un connoisseur consultable desde otras aplicaciones mediante la API compatible con Ollama.
- Estudio y divulgación: usar los connoisseurs ya publicados de astronomía, biología, química, física, computación e historia de la Segunda Guerra Mundial como asistentes de consulta de un dominio concreto.
- Entornos con requisitos de privacidad: desplegar en portátiles sin conexión, ya que todo el procesado ocurre en CPU y los documentos no salen del equipo; encaja en sectores con restricciones de tratamiento de datos.
- Prototipado rápido de asistentes de dominio: crear un experto sobre un corpus propio en minutos sin entrenamiento, probarlo y publicarlo en Hugging Face para compartirlo con el equipo.
- Integración en pipelines existentes: al exponer una API compatible con Ollama, puede conectarse a herramientas que ya hablan ese protocolo sin cambios de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta un dato operativo: aproximadamente 5 segundos por pregunta en un portátil de 2019, ejecutando en CPU.

## Requisitos de hardware

- Ejecución en CPU: no requiere GPU; el autor indica que todo corre en CPU.
- Memoria: no se especifica; el modelo base ocupa unos 520 MB en disco.
- GPU recomendadas: no aplica; no se documenta soporte de GPU.
- ¿Cabe en GPU de consumo? No aplica, al estar diseñado para CPU.
- Despliegue: aplicación de escritorio con lanzadores para macOS (`Start Connoisseur Maker.command`), Windows (`Start Connoisseur Maker.bat`) y Linux (`start-connoisseur-maker.sh`); requiere Python 3.10 o superior. También disponible mediante Loom Runtime con el comando `loom run astronomy`.
- Latencia: aproximadamente 5 segundos por pregunta en un portátil de 2019; no se documenta throughput.
- Conectividad: solo se conecta a internet para descargar Loom Crucible 4.5 (una vez), los artículos de Wikipedia solicitados, los connoisseurs elegidos y, en la primera instalación, el `config.json` de esta página.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (asistentes de recuperación sobre documentos con modelo compacto en CPU), por lo que no se puede establecer una comparativa con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Alcance restringido: el autor indica que es más débil con el lenguaje cotidiano y que no resume, no compara documentos, no hace matemáticas ni da opiniones.
- Solo consultas de tipo look-up: está optimizado para preguntas respondidas en una frase de las notas; no es un modelo de razonamiento general.
- Dependencia de la calidad de las notas: la precisión del connoisseur está acotada por los documentos aportados; notas incompletas producen más abstenciones.
- Riesgo de alucinación mitigado pero no eliminado: el diseño prioriza citar y abstenerse, pero no se documenta una evaluación formal de tasa de error.
- Idiomas: no se documentan idiomas soportados; la interfaz y la documentación están en inglés, lo que puede limitar su uso en castellano.
- Licencia: el código es MIT, pero la licencia del modelo base Loom Crucible 4.5 no se especifica en esta ficha; conviene verificarla antes de un uso comercial.
- Contexto y cuantización: no disponibles, lo que impide estimar límites de longitud de consulta o de notas.
- Dependencia de la aplicación: la API solo está activa mientras el Maker está abierto, lo que condiciona su uso en producción continua.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Runtime: https://huggingface.co/textilelabs/Loom-Runtime
- Descarga del paquete: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker/resolve/main/loom-connoisseur-maker.zip?download=true
- Connoisseur de astronomía: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Astronomy
- Connoisseur de biología: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Biology
- Connoisseur de química: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Chemistry
- Connoisseur de física: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Physics
- Connoisseur de computación: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Computing
- Connoisseur de historia de la Segunda Guerra Mundial: https://huggingface.co/textilelabs/Loom-Connoisseur-of-WWII-History
- Sitio de Textile Labs: https://textilelabs.github.io
