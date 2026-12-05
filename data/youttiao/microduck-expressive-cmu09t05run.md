# youttiao/microduck-expressive-cmu09t05run

## Resumen

Microduck-expressive-cmu09t05run es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una política episódica que genera comandos motores a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 acciones, ejecutando una maniobra de agacharse y recoger un objeto del suelo (ground pick) durante 3,18 segundos antes de volver a una postura erguida.

El autor del repositorio es el usuario youttiao, que publica esta política derivada del repositorio de entrenamiento `pollen-robotics/microduck_rl`. La política se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio grafo, de modo que el consumidor debe alimentar observaciones en crudo. Se integra en el daemon del robot a través del sistema de manifiestos de políticas de microduck (esquema 2) y se asigna a la ranura `ground_pick`.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero interacciones en el momento de la consulta, sin licencia declarada ni idiomas especificados, y con un requisito de configuración crítico en el robot (el periodo de fase debe fijarse exactamente en 4,542857 s) que, si se ignora, provoca fallos de ejecución descritos por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por aprendizaje por refuerzo (red neuronal exportada a ONNX); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica; ventana temporal de 3,18 s a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, tipo de capas). Lo que sí se especifica es la interfaz: 61 dimensiones de observación de entrada y 14 dimensiones de acción de salida, con una frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en el propio `policy.onnx`, por lo que la inferencia debe recibir observaciones sin normalizar. La política es episódica: ejecuta la maniobra durante 3,18 s y devuelve el robot a una postura erguida.

El entrenamiento se realizó con el pipeline `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`), en la ejecución `2026-12-05_05-00-24_expressive_cmu09t05run`, con checkpoint 999 y `task_id` `Mjlab-Expressive-Cmu09T05Run-MicroDuck`. El periodo de fase de entrenamiento fue de 4,542857 s, coincidente con `command.period_s` del fichero `params/env.yaml` de la ejecución. El autor indica que la exportación se hizo desde un checkout con cambios sin confirmar, lo que introduce incertidumbre sobre la reproducibilidad exacta del artefacto. No se especifican el número de pasos de entrenamiento, la composición del dataset de simulación ni si se aplicaron técnicas de ajuste fino posteriores.

## Capacidades

- Control motor de un robot cuadrúpedo microduck: genera 14 acciones a partir de 61 observaciones a 50 Hz.
- Ejecución de una maniobra específica de agacharse y recoger un objeto del suelo (`ground_pick`), con retorno automático a postura erguida al final del episodio.
- Operación episódica con duración fija de 3,18 s y fase de 4,542857 s.
- Integración con el daemon del robot mediante el manifiesto de políticas (esquema 2) y la ranura `ground_pick`.
- Inferencia ONNX autocontenida: el normalizador de observaciones va embebido, lo que simplifica el despliegue.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Demostración de manipulación básica con el microduck: la política ejecuta de forma autónoma la secuencia de agacharse, recoger y volver a la postura erguida, útil para vídeos de demostración y validación del hardware.
- Prueba de integración del stack de políticas del daemon microduck: sirve para verificar el flujo `robotctl policy load` con políticas de la comunidad y el manejo del parámetro `ground_pick_period`.
- Investigación en aprendizaje por refuerzo aplicado a robótica: el artefacto permite inspeccionar una política entrenada con `microduck_rl` y comparar el comportamiento exportado con el de la ejecución original.
- Docencia y talleres de robótica: al ser una maniobra corta y acotada, resulta adecuada para ilustrar el ciclo observación-acción a 50 Hz en un cuadrúpedo de bajo coste.
- Recolección de objetos ligeros en entornos controlados: dentro de las limitaciones de un robot de pequeñas dimensiones, la política cubre la fase de aproximación y recogida del suelo.
- Base para ajuste fino o destilación: el manifiesto y el ONNX pueden servir como punto de partida para reentrenar variantes de la maniobra con el pipeline `microduck_rl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se publica el número de parámetros de la red, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible. Al ser una política de control a 50 Hz con observaciones de 61 dimensiones, es plausible que la inferencia en CPU sea suficiente, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada por el autor.
- Opciones de despliegue: el artefacto está pensado para ejecutarse en el propio robot mediante `robotctl policy load ground_pick youttiao/microduck-expressive-cmu09t05run`, con el runtime ONNX del daemon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms por tick) según la model card; no se publican medidas de latencia de inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas / salidas | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| youttiao/microduck-expressive-cmu09t05run | Política RL episódica (ONNX) | 61 obs. / 14 acciones | 50 Hz | no disponible | Hugging Face, 0 descargas |
| Política oficial `ground_pick` de microduck | Política RL del fabricante | no disponible | no disponible | no disponible | Incluida en el ecosistema microduck |
| Otras políticas comunitarias de microduck | Políticas RL | variable | variable | variable | Repositorios comunitarios |

La comparación cuantitativa con alternativas no es posible: no se publican parámetros, benchmarks ni métricas de éxito para esta política, y la política oficial de referencia solo se menciona de forma indirecta en la model card a propósito del valor por defecto de `ground_pick_period`.

## Limitaciones y advertencias

- Configuración crítica: `ground_pick_period` debe fijarse exactamente en 4,542857 en la configuración del robot; el daemon no lo lee del `manifest.json`. Con valor 0 la maniobra no se ejecuta; con un valor negativo el robot queda bloqueado en la postura de alcance; con un valor mucho mayor la red recibe muestras de fase fuera de distribución y puede fallar, cojear o caer.
- Licencia no declarada: no hay autorización explícita de uso comercial ni condiciones de redistribución, lo que impide asumir permisos de producción.
- Artefacto de investigación con cero descargas y cero interacciones: no hay evidencia de uso independiente ni validación por terceros.
- Exportación desde un checkout con cambios sin confirmar: la reproducibilidad exacta del ONNX a partir del commit indicado no está garantizada.
- Ámbito funcional muy estrecho: una única maniobra episódica de 3,18 s; no generaliza a otras tareas ni a otros robots.
- Sin datos de robustez: no se documentan tasas de éxito, comportamiento ante perturbaciones, variación de iluminación, masas de objeto o superficies distintas.
- Sin idiomas ni sesgos lingüísticos aplicables, pero tampoco hay evaluación de seguridad física del comportamiento motor en entornos reales.
- No es un modelo de lenguaje: no debe evaluarse con MMLU, HumanEval ni métricas similares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu09t05run
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento (referenciado en la model card): `pollen-robotics/microduck_rl`, rama `develop`, commit `1ee313cbe`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
