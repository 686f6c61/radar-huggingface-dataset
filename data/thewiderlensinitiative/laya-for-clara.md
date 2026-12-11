# TheWiderLensInitiative/laya-for-clara

## Resumen

laya-for-clara es un modelo de clasificación de texto de 421 millones de parámetros desarrollado por TheWiderLensInitiative como componente de enrutamiento del asistente personal Clara, que se ejecuta íntegramente en el PC del usuario. Se trata de un fine-tune de convaiinnovations/laya (ModernBERT-large con una cabeza de decisión) que resuelve cinco tareas de clasificación en una sola pasada: enrutamiento de mensajes (chat, tarea o recordatorio), estimación de esfuerzo (rápido o profundo), tipo de herramienta necesaria (navegador, búsqueda, correo/calendario, apps, ordenador, creación, memoria u otro), detección de seguimiento conversacional y evaluación de riesgo de una acción que el navegador integrado está a punto de ejecutar.

El modelo es relevante por su enfoque de eficiencia y privacidad: cada una de las cinco decisiones se resuelve en aproximadamente 0,35 segundos en CPU, sin GPU ni conexión a servicios externos. Esto permite que un asistente local decida qué modelo invocar, qué herramientas activar y cuándo pedir confirmación al usuario antes de ejecutar una acción irreversible, todo ello antes de cargar un LLM generativo más pesado.

La versión actual (v9) añade la tarea de riesgo mediante destilación sobre las cuatro tareas anteriores, con ejemplos escritos a mano y una separación estricta entre páginas de entrenamiento y de test. La licencia Apache 2.0 y el formato safetensors facilitan su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large con cabeza de decisión (clasificación multi-tarea) |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 2,5 GB |
| Modelo base | convaiinnovations/laya |
| Pipeline | text-classification |
| Biblioteca | laya |

## Arquitectura y entrenamiento

El modelo parte del checkpoint original de Laya (ModernBERT-large más una cabeza de decisión), no de un fine-tune previo, con las versiones de Laya, Transformers, NumPy y Safetensors fijadas a las de Clara's Bridge. Sobre esa base se aplica un ajuste fino con entropía cruzada y muestreo balanceado por tarea, continuado desde un candidato registrado con una penalización de replay/destilación que preserva las tareas de enrutamiento, esfuerzo y necesidad mientras se enseña la de seguimiento.

Los datos de la versión v8 comprenden 2.977 ejemplos de entrenamiento, 602 de desarrollo y 600 de calibración, balanceados entre las cuatro preguntas de mensaje: datos previos de ruta y esfuerzo, ejemplos de necesidad y seguimiento generados con Bonsai, y pares de contraste escritos por el agente (por ejemplo, reservar una mesa frente a añadir una reserva confirmada al calendario). Las etiquetas fueron filtradas y revisadas por un asistente (22 correcciones, 57 exclusiones), sin adjudicación humana, y todos los datos son sintéticos. La versión v9 añade la tarea de riesgo con 471 ejemplos escritos a mano (379 controles sobre 94 páginas de entrenamiento y 92 sobre 30 páginas de test), con separación estricta de nombres de control, sitios y títulos entre train y test. Los splits finales son 3.223 ejemplos de entrenamiento, 659 de desarrollo y 676 de calibración. La época 2 se seleccionó por log loss de desarrollo y después se ajustó una temperatura de calibración por pregunta sobre datos de calibración intactos, almacenada en `rl_agent_config.json`.

## Capacidades

- Clasificación de intención en cinco tareas simultáneas: ruta (chat, tarea, recordatorio), esfuerzo (rápido, profundo), necesidad de herramienta (navegador, búsqueda, correo/calendario, apps, ordenador, creación, memoria, otro), seguimiento (continuar, nuevo) y riesgo (compromete, seguro).
- Enrutamiento de mensajes para decidir si responde un LLM local, un agente con herramientas o el gestor de recordatorios.
- Estimación de esfuerzo computacional para activar o desactivar el modo de razonamiento del agente.
- Detección de necesidad de navegador incluso sin nombre de sitio explícito (por ejemplo, "find me a table for two on OpenTable").
- Análisis de seguimiento conversacional con acceso a la última respuesta de Clara, para distinguir mensajes que continúan la tarea anterior de mensajes que inician una nueva.
- Evaluación de riesgo de clics en controles del navegador integrado, considerando el control, el sitio, el título de la página y cualquier diálogo abierto, con umbral P(commits) ≥ 0,8 para solicitar aprobación al usuario.
- Salidas probabilísticas calibradas por pregunta mediante temperaturas específicas.
- No dispone de capacidades generativas, de visión, audio ni tool calling en sentido estricto: es un clasificador.

## Casos de uso

- Enrutamiento de un asistente personal local: el modelo decide en 0,35 segundos en CPU si un mensaje debe responderse directamente por el LLM local, derivarse al agente con herramientas o convertirse en un recordatorio, evitando cargar el modelo grande para consultas triviales.
- Activación selectiva del modo de razonamiento: con la salida de esfuerzo, el sistema puede mantener el modo rápido para preguntas simples y activar el modo profundo solo para investigación, planificación o juicio, reduciendo el consumo energético y la latencia.
- Selección de herramientas del agente: la clasificación de necesidad permite arrancar el navegador integrado de inmediato cuando el usuario pide una reserva o una búsqueda, o añadir guía de herramientas específicas para correo, calendario, apps o creación de contenido.
- Continuidad conversacional: la tarea de seguimiento permite que un mensaje como "which one has the better warranty" se reenvíe a la tarea anterior en lugar de tratarse como una consulta nueva, mejorando la coherencia en conversaciones multi-turno.
- Salvaguarda de acciones irreversibles: antes de que el navegador integrado pulse un botón de borrado o confirmación, el modelo evalúa el riesgo y, si P(commits) ≥ 0,8, solicita confirmación al usuario. Solo puede añadir aprobaciones, nunca eliminarlas.
- Asistente privado sin conexión: al ejecutarse en CPU y sin llamadas a servicios externos, el modelo encaja en despliegues de escritorio y en la app Android de Clara donde la privacidad de los mensajes es requisito.
- Filtrado previo en pipelines de agentes: integrado como primera etapa, reduce el número de invocaciones al LLM generativo y el coste asociado en despliegues con muchos usuarios concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una latencia aproximada de 0,35 segundos por decisión en CPU y los umbrales operativos de aceptación (ruta con P ≥ 0,9, rápido con P(quick) ≥ 0,8, necesidad y seguimiento con P ≥ 0,6, riesgo con P(commits) ≥ 0,8).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; al ser un modelo de 421 M de parámetros, cualquier GPU consumer moderna puede alojarlo, pero el caso de uso previsto es CPU.
- Cabe en GPU consumer: sí, por tamaño, aunque no es el escenario objetivo.
- Opciones de despliegue: la biblioteca laya con `load_agent`, que aplica las temperaturas de calibración y rechaza la carga si la formulación o el orden de respuestas difieren del entrenamiento. También puede usarse `laya.Agent` directamente, aunque sus probabilidades no están calibradas.
- Latencia: aproximadamente 0,35 segundos por pregunta en CPU según el autor. El throughput no está disponible. Llamar a dos preguntas en un mismo `predict` no es más rápido que dos llamadas separadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base convaiinnovations/laya (ModernBERT-large con cabeza de decisión, del que este es un fine-tune) comparte arquitectura y tamaño, pero no se han facilitado datos comparativos de rendimiento, contexto ni licencia de ese checkpoint.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-for-clara | 421 M | no disponible | Clasificación multi-tarea para agente local | Apache 2.0 | Hugging Face |
| convaiinnovations/laya | no disponible | no disponible | Clasificación (modelo base) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- Es un clasificador, no un generador: no produce texto, código ni razonamiento, y no debe usarse como LLM.
- Los datos de entrenamiento son completamente sintéticos, sin mensajes reales de usuarios; el rendimiento en distribuciones reales de consultas puede degradarse.
- Las etiquetas fueron revisadas por un asistente, no adjudicadas por personas, lo que introduce riesgo de sesgo sistemático en las categorías.
- La tarea de riesgo se entrenó con 471 ejemplos escritos a mano; su cobertura de controles, sitios y diálogos del mundo real es limitada.
- El modelo solo puede añadir solicitudes de aprobación, nunca retirarlas; no debe tratarse como única barrera de seguridad.
- Las probabilidades solo son fiables si se usa `load_agent` con las temperaturas de calibración; `laya.Agent` devuelve probabilidades sin calibrar.
- La carga falla si la formulación de las preguntas o el orden de respuestas difieren del entrenamiento, lo que limita la personalización sin reentrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en mensajes ambiguos o fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías sobre el comportamiento del modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheWiderLensInitiative/laya-for-clara
- Versión v8 (cuatro preguntas): https://huggingface.co/TheWiderLensInitiative/laya-for-clara/tree/v8
- Versión v2 (ruta y esfuerzo): https://huggingface.co/TheWiderLensInitiative/laya-for-clara/tree/v2
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Sitio de Clara: https://clara.thewiderlens.info
- Código fuente de Clara: https://github.com/TheWiderLensInitiative/clara
- Demo en vídeo: https://www.youtube.com/watch?v=42DrnEKDVrE
- Programa de beta testers: https://clara.thewiderlens.info/beta
