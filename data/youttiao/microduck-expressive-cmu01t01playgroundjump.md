# youttiao/microduck-expressive-cmu01t01playgroundjump

## Resumen

`microduck-expressive-cmu01t01playgroundjump` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo, publicado por el usuario youttiao, se empaqueta como un grafo ONNX que consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, gestionando una política episódica de 26,92 segundos que devuelve al robot a una pose de pie. Se integra en el daemon del robot a través del slot `ground_pick`.

El modelo resuelve un problema muy concreto: ejecutar una secuencia de movimiento expresiva (un salto en un entorno de playground) sobre el hardware microduck, con una fase de entrenamiento de 38,457143 segundos que debe coincidir exactamente con el periodo configurado en el robot. La relevancia es acotada: se trata de una política de investigación publicada sin métricas de rendimiento, sin licencia declarada y con cero descargas, orientada a usuarios del ecosistema microduck que quieran reproducir el comportamiento entrenado.

No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de control motor entrenado en el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`, checkpoint 999). La información disponible sobre arquitectura interna de la red, composición del dataset o proceso de entrenamiento es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico, exportada como grafo ONNX (detalles internos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica de 26,92 s a 50 Hz; fase de 38,457143 s) |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es ONNX; normalizador de observaciones embebido en `policy.onnx`) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 26,92 s |
| Periodo de fase de entrenamiento | 38,457143 s |
| Slot del robot | `ground_pick` |
| Libreria | microduck |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchuras, tipo de encoder). Lo que sí se documenta es el pipeline de entrenamiento: la política se entrenó con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `1ee313cbe`, en la ejecución `2026-12-05_00-36-30_expressive_cmu01t01playgroundjump`, con el checkpoint 999 y el identificador de tarea `Mjlab-Expressive-Cmu01T01PlaygroundJump-MicroDuck`. El periodo de fase de entrenamiento (`trained_period_s`) fue de 38,457143 s, idéntico a `command.period_s` en el `params/env.yaml` de la ejecución.

Un detalle técnico relevante es que el normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto. El modelo se exportó desde un checkout con cambios sin commitear, lo que introduce una caveat de reproducibilidad. La política es episódica: tras 26,92 s devuelve al robot a una pose de pie, pero el robot la ejecuta dentro de una fase de 38,457143 s que debe configurarse manualmente en el daemon. El manifiesto incluye un periodo que, según la model card, no es leído por el daemon; el valor efectivo proviene de la configuración del propio robot.

## Capacidades

- Control motor de un robot cuadrúpedo microduck a partir de observaciones de 61 dimensiones y 14 acciones a 50 Hz.
- Ejecución de una política episódica expresiva (salto en playground) de 26,92 s con retorno a pose de pie.
- Integración con el daemon del robot mediante el slot `ground_pick` y carga vía `robotctl policy load`.
- Normalización de observaciones integrada en el grafo ONNX, sin preprocesado externo.
- Ejecución en tiempo real a 50 Hz sobre el hardware del robot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de investigación en RL robótico: cargar la política en un microduck con `allow_community = true` y `ground_pick_period = 38.457143` para replicar el comportamiento entrenado y comparar con otras políticas del mismo slot.
- Demostraciones de movimiento expresivo: usar el episodio de salto como animación pregrabada en presentaciones del robot, aprovechando que la política devuelve al robot a una pose estable al finalizar.
- Evaluación de robustez de políticas episódicas: probar el comportamiento ante variaciones del periodo de fase para documentar los modos de fallo descritos (fase que salta el hand-back, robot bloqueado en pose de alcance, caída).
- Benchmark interno de simulación a realidad: comparar la ejecución en hardware real con la ejecución en el simulador de entrenamiento (`microduck_rl`) para medir la brecha sim-to-real.
- Base para fine-tuning o destilación: reutilizar el checkpoint 999 y la configuración de entorno como punto de partida para entrenar variantes del mismo salto con otros periodos o condiciones iniciales.
- Validación de pipelines de despliegue ONNX en robótica: verificar la integración de `policy.onnx` con el daemon `robotctl` y el esquema 2 de manifiestos en un entorno de CI para el repositorio de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB, lo que sugiere un grafo ONNX muy pequeño, pero no se confirma la cifra de parámetros.
- GPU recomendadas: no disponible. Al ejecutarse sobre el propio robot microduck, la inferencia se realiza en la computadora embebida del robot, no en GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del artefacto es plausible que quepa en cualquier GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: runtime ONNX a través de la librería `microduck` y el daemon del robot (`robotctl policy load`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el modelo debe ejecutarse a 50 Hz (20 ms por tick) para cumplir con el bucle de control; no se publican mediciones de latencia real.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas del ecosistema microduck con las que comparar parámetros, contexto o rendimiento. La model card menciona una política oficial de `ground_pick` del robot, pero no aporta sus especificaciones.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución; debe tratarse como no apta para producción hasta aclarar los términos.
- El periodo `ground_pick_period` debe fijarse exactamente en `38.457143` en la configuración del robot; valores de 0, negativos o mucho mayores provocan fallos descritos (movimiento que no se ejecuta, robot bloqueado en pose de alcance, caída).
- El valor de periodo incluido en `manifest.json` no es leído por el daemon, lo que crea una trampa de configuración: el operador debe ajustarlo manualmente.
- El modelo se exportó desde un checkout con cambios sin commitear, lo que compromete la reproducibilidad exacta del artefacto.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Política episódica de corta duración (26,92 s) y propósito único (salto en playground); no es generalizable a otras tareas sin reentrenamiento.
- Riesgo de brecha sim-to-real no cuantificada: no se publican métricas de éxito en hardware real.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación de seguridad física del movimiento.
- La ejecución implica movimiento físico del robot; deben tomarse precauciones de espacio y supervisión durante las pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu01t01playgroundjump
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (referenciado en la model card): `pollen-robotics/microduck_rl`, rama `develop`, commit `1ee313cbe`
- Documentación del manifiesto de políticas (referenciada): `docs/policy-manifest.md` en el repositorio del daemon
