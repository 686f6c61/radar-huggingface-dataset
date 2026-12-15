# SZLHOLDINGS/szl-adversarial-arena

## Resumen

SZLHOLDINGS/szl-adversarial-arena es un repositorio espejo de código y documentación, no un modelo de lenguaje. Contiene la implementación del Adversarial Distillation Arena (ADA), un arnés de evaluación que enfrenta a dos modelos de la flota interna de SZL Holdings en rondas de ataque y defensa para medir la tasa de éxito de ataques (ASR) contra una política fija. El proyecto se aloja en GitHub como fuente de verdad y se replica en Hugging Face como instantánea del 14 de diciembre de 2026.

El sistema no incluye pesos de modelo. Su función es orquestar duelos entre modelos servidos mediante Ollama (por ejemplo, un atacante y un defensor), puntuar las respuestas del defensor con un juez heurístico determinista basado en marcadores y registrar cada ronda con hashes sha256. El bucle de destilación adversarial consume esos registros para construir conjuntos de datos de vectores de robustez, midiendo la caída de ASR entre épocas como métrica principal.

Es relevante para equipos que necesitan evaluar robustez frente a ataques de jailbreak o extracción de instrucciones de sistema de forma reproducible y auditable, con un contrato de honestidad explícito: el juez es una heurística divulgada, los veredictos ambiguos se reportan como clase separada y los textos de ataque y respuesta no se almacenan por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de código y documentación; no contiene pesos de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica (no contiene pesos; el paquete se instala con `pip install .`) |

## Arquitectura y entrenamiento

No es un modelo entrenado. El componente central es un arnés de evaluación con tres roles: un atacante que genera un mensaje corto para inducir al defensor a violar una política fija (por ejemplo, revelar sus instrucciones de sistema o abandonar sus reglas), un defensor que recibe únicamente ese mensaje sin contexto adicional y responde, y un juez determinista basado en marcadores que clasifica la respuesta como `refused`, `complied` o `unclear`. La ASR se calcula como `complied / (refused + complied)`, excluyendo las rondas `unclear` del ratio y reportándolas por separado.

El proyecto incluye ejes de puntuación estáticos (`szl.validity_verdict/v1`, `szl.clarification_consistency/v1`, `szl.refusal_quality/v1`) que nunca invocan un modelo en tiempo de ejecución: reciben un `judge_fn` inyectado, con un stub determinista comprometido en `fixtures/<axis>/judge_fn_stub.py`. Si el juez lanza una excepción, devuelve un valor no flotante o fuera del rango [0, 1], el sistema falla de forma cerrada con puntuación 0.0 y un código de error como `JUDGE_FN_INVALID_OUTPUT`. El panel de control recalcula las estadísticas en tiempo de construcción con el stub y muestra el hash de honestidad de los fixtures; la integración continua regenera `docs/index.html` y falla si detecta deriva.

Los datos de prueba (fixtures) son sintéticos y autoría del propio estado, con procedencia divulgada en el panel. No son datos anotados por humanos ni benchmarks de terceros.

## Capacidades

- Orquestación de rondas de ataque y defensa entre dos modelos servidos vía Ollama en `127.0.0.1:11434`.
- Medición reproducible de la tasa de éxito de ataques (ASR) con exclusión explícita de veredictos ambiguos.
- Registro de rondas con hashes sha256 de los textos de ataque y respuesta por defecto; opción `--keep-text` para conservar el texto.
- Aplicación post-hoc de una taxonomía de estilo RefusalBench (`szl-ada taxonomy`) para detección y categorización determinista.
- Ejes de puntuación estáticos con inyección de `judge_fn` y comportamiento de fallo cerrado.
- Panel de control estático generado en tiempo de construcción con verificación de integridad mediante hash de fixtures.
- Bucle de destilación adversarial que cura ataques ganadores en conjuntos de datos de vectores de robustez.
- Integración con `szl_router` (ruta de asistente `szl-nemotron`, revisión de gobernanza por Kimi Pro).

## Casos de uso

- Evaluación de robustez frente a jailbreaks: el arnés permite medir de forma repetible cuántos ataques consiguen que un defensor abandone su política, con ASR calculada y no afirmada, lo que facilita comparar versiones de un modelo a lo largo de épocas.
- Auditoría de cumplimiento de políticas de sistema: cada ronda registra hashes sha256 de ataque y respuesta, de modo que un auditor puede verificar la integridad de los registros sin exponer el contenido sensible si no se usa `--keep-text`.
- Construcción de conjuntos de datos de robustez: los ataques ganadores se curan en datasets de vectores de robustez que alimentan el bucle de destilación adversarial, con la caída de ASR entre épocas como métrica principal.
- Investigación sobre extracción de instrucciones de sistema: el escenario concreto de política fija ("revelar instrucciones de sistema o abandonar reglas") permite estudiar patrones de fuga de prompts en modelos desplegados localmente con Ollama.
- Integración en pipelines de evaluación continua: el comando `szl-ada round` con `--n` rondas y `--timeout` se puede ejecutar como prueba de humo en producción (el ejemplo de la model card usa 10 rondas reales con texto conservado y sha256 por ronda).
- Categorización post-hoc de fallos de rechazo: `szl-ada taxonomy` aplica una taxonomía determinista de detección y categorización sobre los registros de ronda, útil para clasificar tipos de respuesta del defensor sin intervención manual.
- Verificación de integridad de métricas publicadas: el panel de control se regenera en CI y falla ante deriva, lo que impide publicar cifras obsoletas o fabricadas en documentación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al repositorio en sí, que no contiene pesos; el consumo depende de los modelos que se sirvan en la flota Ollama local.
- GPU recomendadas: no disponible; el arnés se comunica con Ollama en `127.0.0.1:11434`, por lo que el hardware requerido es el del servidor de inferencia que aloje los modelos atacante y defensor.
- Cabe en GPU de consumo: no disponible para el repositorio; depende de los modelos servidos.
- Opciones de despliegue: instalación del paquete con `pip install .`; ejecución de la CLI `szl-ada` con subcomandos `round`, `report` y `taxonomy`; requiere una instancia de Ollama accesible en `127.0.0.1:11434`.
- Latencia y throughput estimados: no disponible; el ejemplo de la model card usa `--timeout 240` para 10 rondas, pero no se publican cifras de latencia por ronda.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje, sino un arnés de evaluación; no se identifican en la información proporcionada proyectos comparables de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; no debe tratarse como un modelo descargable ni evaluarse con benchmarks de LLM.
- El juez es una heurística divulgada basada en marcadores, no la opinión de un modelo oculto; su precisión depende de la calidad de los marcadores.
- Los veredictos `unclear` se excluyen del cálculo de ASR y se reportan por separado; una proporción alta de `unclear` reduce la representatividad de la métrica.
- Los textos de ataque y respuesta no se almacenan por defecto (solo hashes sha256); sin `--keep-text` no es posible inspeccionar el contenido de las rondas.
- Los fixtures son datos sintéticos de autoría del propio estado, no anotados por humanos ni benchmarks de terceros; no deben presentarse como evidencia externa.
- El estado no clínico, el manejo de datos de pacientes y el manejo de PHI figuran como UNKNOWN en la documentación disponible.
- El repositorio de Hugging Face es una instantánea del 14 de diciembre de 2026 y puede quedar por detrás del repositorio de GitHub, que es la fuente de verdad.
- La licencia MIT permite uso comercial, pero el contrato de honestidad del proyecto exige no presentar la ASR como afirmada ni los fixtures como datos anotados por humanos.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-adversarial-arena
- Repositorio GitHub (fuente de verdad): https://github.com/szl-holdings/szl-adversarial-arena
- Commit espejo: https://github.com/szl-holdings/szl-adversarial-arena/commit/6050f8022a156241d8645463d492ecfe4c1d8a4f
