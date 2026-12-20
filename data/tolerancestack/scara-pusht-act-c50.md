# ToleranceStack/scara-pusht-act-c50

## Resumen

scara-pusht-act-c50 es un checkpoint de política robótica basado en ACT (Action Chunking Transformer) entrenado con la librería LeRobot de Hugging Face para la tarea Push-T. Lo publica el usuario ToleranceStack y corresponde al checkpoint 040000 de la ejecución `act_pusht150_c50_aug_2026-12-01`, con 40.000 pasos de entrenamiento sobre 58 episodios y aumento de imagen como única técnica de regularización.

El modelo está diseñado para controlar un brazo robótico SCARA de 2 ejes construido con motores paso a paso NEMA17 y placas step_servo (RP2040 + TMC2209 + MT6701) que emulan servos seriales Feetech STS3215, de modo que LeRobot puede pilotarlo con su código estándar de bus Feetech. La observación combina el estado del efector (posición x, y del pusher en milímetros, en el marco del brazo) con una cámara cenital de un iPhone a 640x360 y 15 fps.

Es relevante como ejemplo reproducible de entrenamiento de una política de imitación con ACT en hardware de bajo coste, aunque el propio autor advierte que el entrenamiento se detuvo antes de tiempo y nunca se probó adecuadamente sobre el brazo real. Se conserva únicamente como registro del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), chunk de 50 pasos |
| Parametros totales | 51.609.218 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 50 acciones futuras a partir de la observación actual, lo que reduce el error de compounding típico de las políticas paso a paso. En este caso la entrada es el estado del pusher (x, y en mm) más la imagen cenital de 640x360 a 15 fps, y la salida son las acciones del efector en el mismo espacio.

El entrenamiento se realizó con LeRobot durante 40.000 pasos sobre 58 episodios de la tarea Push-T, aplicando aumento de imagen. No se documenta el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplica en un modelo de imitación supervisada). El autor indica explícitamente que el entrenamiento se detuvo antes de tiempo y que el checkpoint nunca se validó correctamente sobre el brazo físico, por lo que no hay métricas de éxito en la tarea.

## Capacidades

- Generación de acciones de control para un brazo SCARA de 2 ejes en la tarea Push-T (empujar un objeto en T hasta una posición objetivo).
- Predicción de chunks de 50 acciones por inferencia, lo que permite ejecutar varios pasos sin recalcular la política.
- Consumo de observaciones multimodales: estado proprioceptivo (x, y en mm) e imagen RGB cenital de 640x360.
- Integración nativa con LeRobot y con el bus Feetech emulado por las placas step_servo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de imitación en robótica de bajo coste: sirve como referencia para montar un pipeline LeRobot completo (dataset, entrenamiento ACT, checkpoint) sobre hardware con motores NEMA17 y RP2040.
- Banco de pruebas de emulación de servos Feetech: el checkpoint permite validar que las placas step_servo (RP2040 + TMC2209 + MT6701) responden correctamente al protocolo de bus de LeRobot antes de entrenar políticas nuevas.
- Estudio de políticas con chunking: útil para analizar cómo el tamaño de chunk (50) afecta a la estabilidad en tareas de empuje con contacto físico.
- Punto de partida para fine-tuning en Push-T: al estar en formato safetensors y con licencia MIT, puede reentrenarse con más episodios o con datos de un brazo real distinto.
- Docencia e investigación en aprendizaje por imitación: ejemplo mínimo (58 episodios, 40k pasos) para ilustrar el efecto del aumento de imagen en políticas visuomotoras.
- Validación de infraestructura de inferencia robótica: permite probar latencias y throughput de ACT en un entorno controlado antes de desplegar políticas más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta tasas de éxito en Push-T ni comparativas con otras políticas, y señala que el modelo nunca se probó adecuadamente sobre el brazo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en fp32 (≈206 MB) y el encoder de imagen, cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente. En robótica embebida suele ejecutarse en CPU o en Jetson.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también es viable en CPU para inferencia a 15 fps.
- Opciones de despliegue: LeRobot (librería nativa), con exportación a safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles. La cámara opera a 15 fps y el chunk de 50 acciones amortigua el coste de inferencia, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scara-pusht-act-c50 | 51,6 M | no aplica | Push-T (SCARA 2 ejes) | MIT | Hugging Face (LeRobot) |
| Políticas ACT de LeRobot (checkpoints de referencia) | del orden de decenas de millones | no aplica | Tareas de imitación variadas | MIT/Apache según checkpoint | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | Imitación visuomotora | según implementación | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte que el entrenamiento se detuvo antes de tiempo y que el modelo nunca se probó correctamente sobre el brazo real; no debe usarse en producción sin validación previa.
- Entrenado con solo 58 episodios, lo que limita la generalización a variaciones de posición, iluminación o fricción del objeto.
- La observación depende de una cámara cenital concreta (iPhone vía Camo, 640x360, 15 fps); cambiar de cámara o resolución probablemente degrade el rendimiento.
- El espacio de estado/acción está fijado al marco del brazo SCARA en milímetros; no es transferible a otras cinemáticas sin reentrenar.
- Riesgo de sobreajuste a las condiciones exactas del dataset de entrenamiento (posición inicial del objeto, fondo, iluminación).
- Licencia MIT: permite uso comercial y modificación, pero sin garantía alguna por parte del autor.
- No apto para tareas distintas de Push-T ni para control de seguridad crítico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja que es un artefacto de registro y no un modelo validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToleranceStack/scara-pusht-act-c50
- LeRobot (librería de entrenamiento e inferencia): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
