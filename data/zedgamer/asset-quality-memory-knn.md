# zedgamer/asset-quality-memory-knn

## Resumen

Asset Quality Memory k-NN es un sistema de control de calidad para activos 3D basado en k-vecinos más cercanos (k-NN), desarrollado por zedgamer (zedarvates) dentro del proyecto Botte Secrète. No es un modelo de lenguaje neuronal: es una implementación determinista y explicable que evalúa la calidad de assets (imágenes, texturas, mallas, animaciones y paquetes de Godot) combinando comprobaciones duras —integridad, licencia, manifiesto, SHA-256 y tamaño— con una búsqueda k-NN sobre vecinos verificados externamente de la misma familia de activos.

Su relevancia radica en su enfoque "local-first" y "zero-cloud": todo el procesamiento ocurre en local, el sistema es capaz de abstenerse cuando no hay suficientes ejemplos comparables (menos de tres), y funciona en modo shadow (solo aconseja, nunca importa, activa ni publica assets). El repositorio de Hugging Face distribuye el contrato de implementación y la documentación, no un índice de vecinos privado del usuario.

El proyecto incluye además una implementación nativa en Bellium (paquete `bellium_ai-0.1.0-py3-none-any.whl`) publicada el 9 de octubre de 2026, con API `evaluate_asset` y un contrato documentado en `asset-quality-v0.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k-NN determinista con comprobaciones duras (no es una red neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no distribuye pesos; distribuye código Python, wheel y documentación) |

## Arquitectura y entrenamiento

El sistema no se entrena con datos masivos: es un baseline k-NN que opera sobre un índice de vecinos verificados externamente, almacenado en local en `.botte/asset-quality.jsonl`. El flujo de evaluación consta de cinco pasos: comprobaciones deterministas de integridad, licencia, manifiesto, SHA-256 y tamaño; comprobaciones específicas por familia (imágenes, texturas, mallas, animaciones o paquetes de Godot); búsqueda restringida a vecinos verificados de la misma familia; devolución de una etiqueta (`FAIL`, `UNCERTAIN`, `PASS`, `PASS_ROBUST`) junto con los IDs de los vecinos; y abstención cuando hay menos de tres ejemplos comparables.

La innovación principal es la separación entre gates deterministas y memoria de calidad: una GPU puede generar características aguas arriba, pero nunca puede saltarse las comprobaciones duras. El sistema se plantea como baseline para decidir si merece la pena promover un micro-modelo neuronal especializado, y solo si este supera al k-NN en un holdout temporal representativo sin debilitar las comprobaciones deterministas ni la calidad verificada.

## Capacidades

- Evaluación de calidad de assets 3D con etiquetas `FAIL`, `UNCERTAIN`, `PASS` y `PASS_ROBUST`.
- Comprobaciones deterministas de integridad, licencia, manifiesto, SHA-256 y tamaño.
- Comprobaciones específicas por familia: imágenes, texturas, mallas, animaciones y paquetes de Godot.
- Búsqueda k-NN restringida a vecinos verificados de la misma familia.
- Abstención explícita cuando hay menos de tres ejemplos comparables.
- Explicabilidad: devuelve los IDs de los vecinos que justifican la decisión.
- Modo shadow: no puede importar, activar ni publicar assets.
- Ejecución local sin nube; CPU suficiente para la inferencia.
- API Python (`evaluate_asset`) en la implementación Bellium y CLI (`python -m skills.asset_quality.cli evaluate`) en la implementación Botte.

## Casos de uso

- Control de calidad en pipelines de producción de assets 3D: antes de publicar una malla o textura, el sistema ejecuta los gates deterministas y consulta el índice local de vecinos verificados para emitir `PASS` o `FAIL` con justificación mediante IDs de vecinos.
- Integración en flujos de trabajo de Godot: los paquetes de Godot tienen comprobaciones específicas de familia, lo que permite validar assets antes de incorporarlos a un proyecto sin depender de servicios externos.
- Auditoría de licencias y manifiestos: el paso determinista verifica licencia, manifiesto y SHA-256, útil para cumplimiento en estudios que gestionan assets de terceros.
- Decisión sobre promoción de modelos aprendidos: el baseline sirve para comparar contra un micro-modelo neuronal en un holdout temporal; solo se promueve el modelo aprendido si supera al k-NN sin debilitar los gates.
- Entornos con requisitos de privacidad: al ser local-first y no subir el índice `.botte/asset-quality.jsonl`, encaja en estudios que no pueden enviar datos operativos a la nube.
- Detección de anomalías en lotes de assets: la abstención con menos de tres comparables evita falsos positivos en familias poco representadas, lo que permite marcar lotes para revisión manual (`UNCERTAIN`).
- Validación previa en CI: el CLI con salida JSON (`--json`) permite integrar la evaluación en pipelines de integración continua y bloquear merges con assets defectuosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- CPU suficiente para la inferencia; el autor indica explícitamente que no se necesita GPU.
- GPU opcional para generar características aguas arriba, sin capacidad de saltarse los gates deterministas.
- No requiere VRAM específica para el modelo en sí, al no ser una red neuronal.
- Despliegue local mediante Python: CLI de Botte Secrète o paquete `bellium_ai-0.1.0-py3-none-any.whl` con `from bellium.knn.asset_quality import evaluate_asset`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Se trata de un baseline k-NN específico de control de calidad de assets 3D, sin alternativas comparables identificadas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal entrenada; no debe evaluarse con métricas de LLM.
- Requiere un índice de vecinos verificados externamente; sin al menos tres comparables, el sistema se abstiene.
- El archivo `.botte/asset-quality.jsonl` puede revelar huellas operativas o historial de evaluación: no debe subirse a repositorios públicos.
- El repositorio de Hugging Face no incluye el índice de vecinos privado de ningún usuario.
- Modo shadow: no puede importar, activar ni publicar assets; cualquier automatización de publicación debe implementarse fuera del sistema.
- Licencia MIT: permite uso comercial, pero conviene revisar el LICENSE del repositorio fuente para condiciones exactas.
- Idiomas soportados: no disponibles en la información proporcionada.
- Sin benchmarks publicados, no hay evidencia cuantitativa de precisión frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/zedgamer/asset-quality-memory-knn
- Repositorio fuente: https://github.com/zedarvates/botte-secrete
- Skill de calidad de assets: https://github.com/zedarvates/botte-secrete/tree/main/skills/asset_quality
- Implementación Bellium (revisión): https://github.com/zedarvates/Bellium-AI/tree/1a7817915e3b7c5677082eb4f14138c6bbe47766
- Licencia: https://github.com/zedarvates/botte-secrete/blob/main/LICENSE
