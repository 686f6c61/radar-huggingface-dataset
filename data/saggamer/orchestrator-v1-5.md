# saggamer/orchestrator-v1.5

## Resumen

Orchestrator v1.5 es un paquete de modelo y controlador para tareas agénticas publicado por el desarrollador independiente saggamer bajo el paraguas de su aplicación Kira Superapp. No es un modelo entrenado desde cero: parte del modelo de instrucciones google/gemma-4-E4B-it, del que incluye una conversión local a MLX, y le superpone adaptadores expertos enrutados por tarea junto con un controlador de ejecución acotado denominado Diagonal. El objetivo es ejecutar flujos de investigación web, navegación con formularios, coordinación de tareas de código y uso de herramientas MCP en local sobre Apple Silicon.

La propuesta encaja en la categoría de sistemas agénticos empaquetados: el modelo propone acciones, el controlador de Kira las ejecuta mediante sus manejadores de herramientas y devuelve observaciones al modelo antes de continuar. Por tanto, las métricas publicadas miden el conjunto modelo más controlador, no la generación de texto aislada. Es una research preview, con una licencia apache-2.0 sobre el bundle, aunque el modelo base conserva su propia atribución y condiciones.

Es relevante ahora porque ejemplifica una tendencia concreta: distribuir el "cerebro" de un agente junto con el bucle de ejecución, la memoria y los permisos, en lugar de entregar solo pesos. El repositorio ocupa 5,9 GB y la librería declarada es mlx, lo que restringe el despliegue al ecosistema de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B) con adaptadores expertos enrutados por tarea y controlador de ejecución externo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una conversión local a MLX, sin detallar precisión) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) junto con un bundle de runtime y manifest |

## Arquitectura y entrenamiento

El sistema se compone de tres capas. La primera es el modelo base google/gemma-4-E4B-it, convertido a MLX para ejecución local. La segunda son los adaptadores expertos enrutados por tarea, que dirigen las peticiones de aplicación, agente de código, navegador y presentaciones hacia su ruta de control correspondiente dentro de Kira. La tercera es el controlador Diagonal, un bucle de ejecución acotado que evalúa propuestas de acción independientes contra la evidencia observada dentro de un presupuesto finito de pasos.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO sobre los adaptadores. El manifest del release registra los hashes exactos del modelo base y de los adaptadores, así como el enrutamiento por tarea. La actualización de runtime del 26 de octubre de 2026 no modifica los pesos publicados: añade enrutamiento nativo a PDF y Word, corrige la intención negativa de web e imagen, repara el formato de salida de documentos y conecta el selector público de esfuerzo de razonamiento con sus ajustes de ejecución. El selector ofrece cuatro niveles: low, medium, high y Diagonal; en las comprobaciones locales, low usó una propuesta, medium añadió un memo de decisión, high usó dos propuestas y Diagonal tres ramas más evaluación independiente.

## Capacidades

- Investigación web con continuación a acciones: lee fuentes enlazadas, completa formularios observados, guarda una sola vez y verifica el resultado visible.
- Tareas cotidianas de navegador mediante Diagonal Browser: lectura de página, navegación, búsqueda, entrada en formularios, desplazamiento, comparación y captura de pantalla.
- Orquestación acotada: evalúa propuestas de acción independientes contra la evidencia observada dentro de un presupuesto finito de pasos.
- Conversación con historial local y preferencias recuperadas, tratando el texto recordado como contexto y no como instrucción nueva.
- Enrutamiento de peticiones entre rutas de control de aplicación, agente de código, navegador y presentaciones.
- Descubrimiento de herramientas desde una conexión MCP aprobada y uso de herramientas de solo lectura anunciadas con argumentos validados por esquema.
- Generación y verificación de documentos PDF y Word tras la actualización de runtime.
- Selector de esfuerzo de razonamiento en cuatro niveles.
- Uso de herramientas (tool calling) mediado por el controlador de Kira, no como función autónoma del modelo aislado.

## Casos de uso

- Investigación web con ejecución verificada: el modelo lee varias fuentes enlazadas, sintetiza una recomendación y después ejecuta acciones de navegador para comprobarla. En la suite del autor, la tarea de recomendación con tres fuentes se completó en 53,05 segundos con ocho acciones de navegador.
- Documentación a formulario público: a partir de documentación web, el agente rellena un formulario y verifica el resultado visible. La prueba publicada tardó 112,73 segundos con siete acciones.
- Asistencia de navegador de uso diario: lectura, búsqueda, comparación y captura de pantalla de páginas, adecuado porque el controlador acota los pasos y verifica cada observación.
- Coordinación de tareas de código: el enrutamiento por tarea dirige las peticiones de agente de código a su ruta de control, útil en un espacio de trabajo local donde el agente propone y el runtime ejecuta.
- Integración con aplicaciones conectadas vía MCP: descubrimiento de herramientas de solo lectura desde una conexión aprobada, con argumentos validados por esquema, apropiado para entornos donde se quiere limitar la superficie de acción.
- Generación de documentos: producción de PDF y Word de una página con verificación posterior, útil para informes y memorandos generados dentro del flujo agéntico.
- Asistente local con memoria: conversaciones multi-turno apoyadas en historial local y preferencias recuperadas, con el recordatorio tratado como contexto y no como instrucción.

## Benchmarks y rendimiento

Las únicas métricas publicadas son evaluaciones internas de Kira Superapp que miden el flujo completo modelo más controlador, no el modelo aislado.

| Evaluacion del proyecto | Resultado |
| --- | ---: |
| Suite Everyday Diagonal Browser | 16/16 superadas |
| Flujos largos Diagonal | 6/6 superadas |
| Investigación seguida de ejecución verificada en navegador | 2/2 superadas |
| Tarea aislada de lectura MCP tipo Notes sobre stdio | 1/1 superada |

Además, la suite de regresión enfocada superó previamente 172 pruebas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Plataforma: Apple Silicon exclusivamente, dado que la librería declarada es mlx y el runtime de Kira se distribuye para ese ecosistema.
- VRAM: no disponible. El repositorio ocupa 5,9 GB, lo que da una cota superior aproximada del espacio en disco necesario para el bundle.
- GPU recomendadas: no disponible; no se documentan modelos de GPU compatibles.
- Cabe en GPU de consumo: no disponible como dato explícito; el requisito documentado es Apple Silicon, no una GPU discreta.
- Despliegue: runtime de Kira Superapp con el manifest del bundle, mediante la variable KIRA_V15_MANIFEST_PATH y el entorno .venv-orchestrator-v15. Se requiere instalar requirements-orchestrator-v15.txt y aplicar la carpeta runtime_overlay a un checkout de Kira Superapp. Para generación y verificación de documentos hacen falta fpdf2 y PyMuPDF.
- Latencia y throughput: solo se publican dos tiempos de tarea completa (53,05 s y 112,73 s) en las suites de investigación y ejecución; no hay datos de throughput de tokens.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye alternativas comparables con datos de parámetros, contexto o rendimiento. Como referencia estructural, el sistema se apoya en google/gemma-4-E4B-it, pero no se aportan cifras de ese modelo base ni de otros bundles agénticos para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Los adaptadores están pensados para el runtime de Kira; no se recomienda su uso para generación de texto autónoma.
- Solo se declara soporte de inglés.
- Las métricas publicadas son suites internas del proyecto y miden modelo más controlador, no capacidades generales; no equivalen a benchmarks estándar.
- Es una research preview con cero descargas en el momento de la consulta y un único like, lo que implica poca validación externa.
- El repositorio excluye perfiles de navegador, capturas generadas y entornos de Python del release actual.
- El bundle incorpora un runtime_overlay con el controlador y los ficheros de navegador, que debe revisarse antes de aplicarlo a un checkout de Kira.
- La licencia apache-2.0 cubre el bundle, pero el modelo base y los componentes de terceros conservan su atribución y condiciones originales; conviene verificar la licencia del modelo base antes de un uso comercial.
- No se detallan sesgos conocidos, tasas de alucinación ni límites de longitud de contexto en la información disponible.
- Al depender de un controlador con presupuesto finito de pasos, los flujos largos pueden truncarse si exceden ese límite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saggamer/orchestrator-v1.5
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Kira Superapp: https://kira-superapp.vercel.app/
- Repositorio de Kira Superapp: https://github.com/saggamer/KIRA-Superapp
- Código de Diagonal Browser: https://github.com/saggamer/KIRA-Superapp/tree/main/diagonal_browser
