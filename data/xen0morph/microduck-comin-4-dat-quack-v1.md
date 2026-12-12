# xen0morph/microduck-comin-4-dat-quack-v1

## Resumen

`microduck-comin-4-dat-quack-v1` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador de locomoción que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetado como grafo ONNX listo para ejecutarse en el demonio de control del robot. Lo publica el usuario xen0morph en Hugging Face bajo la librería `microduck`.

La política se describe como «perpetua»: ejecuta una marcha de forma continua hasta que se le indique lo contrario, y se carga en una ranura de política del robot mediante el comando `robotctl policy load`. Según la model card, se trata de una continuación de una versión previa con mayor desviación estándar de exploración y un currículo de entrenamiento reducido, orientada a ganar velocidad a costa de una postura menos erguida de la cabeza.

El interés de esta ficha es acotado: es un artefacto de robótica de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas declarados y con un tamaño de repositorio de 0,0 GB. No hay información pública sobre benchmarks, cuantizaciones ni requisitos de hardware más allá de lo que implica su despliegue en el propio robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (no se especifica la red subyacente; no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red neuronal (número de capas, anchura, tipo de capa). Lo que sí se especifica es la interfaz: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz y normalizador de observaciones integrado dentro de `policy.onnx`, de modo que se alimentan observaciones en bruto. El entrenamiento se realizó con el framework mjlab (base `mjlab-microduck 0.1.0 @ 1efd853be`), sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `AdityaVersion34/microduck-challenges`, en la rama `main`, commit `6244753d9`, checkpoint `1900` y semilla `1`, con inicio el 2026-12-11T20:29:57Z.

Respecto a la innovación técnica, la card menciona dos cambios frente a la versión anterior: un aumento de la desviación estándar de exploración y una reducción del currículo. El comando de reproducción usa `--agent.max-iterations 2000`, `--agent.seed 1`, reanudación desde la ejecución `warm-mk0-999-std05` y el checkpoint `model_0.pt`. El autor advierte explícitamente de que el entrenamiento por refuerzo con GPU no es reproducible bit a bit entre máquinas: repetir el proceso produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción continua del robot microduck: ejecuta una marcha perpetua hasta recibir una orden contraria.
- Control a 50 Hz con 14 acciones y observaciones de 61 dimensiones en bruto (normalización integrada en el grafo ONNX).
- Política orientada a velocidad, con postura de cabeza menos elevada según la descripción del autor.
- Despliegue mediante el demonio de control del robot: carga en una ranura con `robotctl policy load`.
- Compatibilidad con el manifiesto de políticas microduck en su esquema 2.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Locomoción autónoma en el microduck: cargar la política en una ranura del robot y dejar que mantenga la marcha de forma indefinida, adecuado porque está diseñada como política perpetua y no episódica.
- Demostraciones de velocidad en cuadrúpedos de bajo coste: la política prioriza avance rápido sobre postura erguida, útil para vídeos o pruebas comparativas de marchas.
- Investigación en aprendizaje por refuerzo aplicado a robótica: sirve como referencia reproducible (mismo código, mismo `uv.lock`, misma semilla) para comparar variaciones de exploración y currículo.
- Evaluación de pipelines de despliegue ONNX en robótica: al incluir el normalizador dentro del grafo, permite probar la cadena observación bruta a acción sin preprocesado externo.
- Base para ajuste fino o continuación de entrenamiento: el autor documenta el comando exacto de reanudación desde un checkpoint previo, lo que facilita iterar sobre la política.
- Pruebas de integración del demonio `robotctl`: útil para validar la carga de políticas en ranuras y el cumplimiento del esquema 2 del manifiesto en un entorno real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se publican parámetros del modelo.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó con aprendizaje por refuerzo en GPU, sin especificar modelo.
- Cabe en GPU de consumo: no disponible como dato explícito; por el tamaño del artefacto (ONNX dentro de un repo de 0,0 GB) es plausible, pero no está confirmado.
- Opciones de despliegue: el demonio de control del microduck mediante `robotctl policy load <slot> xen0morph/microduck-comin-4-dat-quack-v1`; el runtime ONNX subyacente no se detalla.
- Latencia y throughput: la política opera a 50 Hz por diseño (20 ms por paso de control); no se publican métricas adicionales de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-comin-4-dat-quack-v1 | Política RL para microduck (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| Versión previa del mismo autor (referida como «prev version») | Política RL para microduck | no disponible | no disponible | no disponible | no disponible |
| Otras políticas del ecosistema microduck | Políticas RL para microduck | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- Artefacto de nicho con cero descargas y cero likes: no hay evidencia de validación por terceros.
- Sin benchmarks publicados: el rendimiento descrito («más velocidad, menos cabeza alta») es cualitativo y proviene del propio autor.
- Entrenamiento no reproducible bit a bit: repetir el pipeline genera pesos distintos, lo que complica la auditoría y la comparación exacta.
- Especialización total: solo funciona con el robot microduck y su interfaz de 61 observaciones y 14 acciones; no es reutilizable en otras plataformas sin reentrenamiento.
- Sin información sobre sesgos, alucinación o comportamiento en dominios no vistos; al ser una política de control, los riesgos son de seguridad física (caídas, choques) más que de contenido.
- La dependencia de un demonio y un manifiesto concretos (esquema 2) puede romper la compatibilidad si el ecosistema microduck cambia de versión.
- No hay datos sobre robustez ante terrenos irregulares, cargas externas o perturbaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xen0morph/microduck-comin-4-dat-quack-v1
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: https://github.com/AdityaVersion34/microduck-challenges (rama `main`, commit `6244753d9`)
