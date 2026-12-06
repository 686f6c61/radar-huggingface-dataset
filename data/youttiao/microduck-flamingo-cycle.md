# youttiao/microduck-flamingo-cycle

## Resumen

Microduck-flamingo-cycle es una política de control motriz entrenada por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador neuronal que ejecuta una habilidad concreta de locomoción, en este caso mantener el equilibrio sobre una pata (a izquierda o derecha según una señal de mando) y regresar a la postura de apoyo bipodal. El autor del repositorio es el usuario youttiao y el artefacto se distribuye en formato ONNX con una librería propia de carga (`microduck`).

El modelo resuelve un problema acotado y bien definido dentro de la robótica de locomoción: generar una política perpetua (se ejecuta de forma continua hasta recibir otra orden) que responda a un vector de mando de tres componentes (`twist = [flag, side, 0]`) y produzca 14 acciones de actuación a 50 Hz a partir de una observación de 61 dimensiones. Esta especialización lo hace directamente desplegable en el robot físico mediante la herramienta `robotctl`, sin necesidad de un pipeline de inferencia adicional.

Su relevancia es limitada fuera del ecosistema microduck: no hay métricas publicadas, el repositorio ocupa 0.0 GB según Hugging Face (probablemente por redondeo de un artefacto pequeño), no declara licencia ni idiomas, y cuenta con cero descargas y cero likes en el momento de la consulta. Es, por tanto, un artefacto experimental de investigación reproducible más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control motriz (entrenada con aprendizaje por refuerzo); topología interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia); observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX (presumiblemente FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en simulación mediante el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`), usando la tarea `Mjlab-FlamingoCycleHard-Flat-MicroDuck`. El entrenamiento se ejecutó localmente durante 3000 iteraciones con 4096 entornos paralelos, y el checkpoint exportado corresponde al paso 2999. La exportación se realizó desde una copia de trabajo con cambios no confirmados, lo que introduce una advertencia de reproducibilidad: el binario puede no corresponder exactamente al commit declarado.

El entorno de simulación es plano ("Flat"), lo que implica que la política no ha sido expuesta a terrenos irregulares durante el entrenamiento. La observación tiene 61 dimensiones y la acción 14 dimensiones, coherentes con la morfología del microduck. El normalizador de observaciones está embebido en `policy.onnx`, de modo que la política consume observaciones en crudo. La frecuencia de control es de 50 Hz y la política es perpetua: no tiene condición de terminación propia y se ejecuta hasta que el daemon recibe otra orden. No se detalla en la información disponible la composición del dataset (generado por el simulador), la presencia de RLHF/DPO (no aplica en robótica) ni innovaciones como decodificación especulativa.

## Capacidades

- Control de equilibrio monopodal: mantiene el apoyo sobre una pata, seleccionable mediante el componente `side` del vector de mando.
- Retorno a postura bipodal: transición controlada desde el equilibrio sobre una pata a la postura de dos apoyos.
- Ejecución perpetua: la política corre de forma continua a 50 Hz hasta recibir una nueva orden.
- Respuesta a mando condicionado: interpreta el vector `twist = [flag, side, 0]` para modular la habilidad.
- Despliegue directo en robot físico mediante `robotctl policy load walk youttiao/microduck-flamingo-cycle`.
- Inferencia ONNX autocontenida: normalización de observaciones incluida en el grafo.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento; no es un modelo generativo de texto.

## Casos de uso

- Demostración de equilibrio monopodal en el microduck: cargar la política en la ranura `walk` con `robotctl` y enviar el vector de mando para que el robot se sostenga sobre una pata, útil en demostraciones de laboratorio y divulgación.
- Investigación en aprendizaje por refuerzo para robótica de bajo coste: servir como línea base reproducible para comparar variantes de entrenamiento (iteraciones, número de entornos, recompensas) sobre la tarea FlamingoCycleHard.
- Pruebas de robustez de controladores: evaluar en el robot físico el comportamiento de una política entrenada solo en terreno plano, midiendo degradación ante perturbaciones.
- Desarrollo de habilidades compuestas: usar esta política como módulo dentro de una secuencia de habilidades (caminar, equilibrarse, volver a apoyar) coordinadas por el daemon.
- Validación de la cadena de exportación ONNX y del manifiesto de políticas: comprobar que el esquema 2 y la normalización embebida funcionan en el pipeline `microduck_rl` → `policy.onnx` → `robotctl`.
- Docencia en robótica: ejemplo práctico de política condicionada por mando y de despliegue de un controlador neuronal en hardware real.
- Benchmarking interno de simulación: comparar la tasa de éxito del equilibrio monopodal entre checkpoints de la misma ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, recompensas finales, curvas de aprendizaje ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB según Hugging Face, lo que sugiere un artefacto ONNX muy pequeño, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible; por la naturaleza de la tarea (observación de 61 dimensiones, 14 acciones, 50 Hz) es plausible que la inferencia en CPU sea suficiente, pero no se documenta.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: `robotctl` (herramienta del ecosistema microduck) y runtime ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de la misma tarea ni modelos comparables del ecosistema microduck con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenada exclusivamente en terreno plano (`Flat`): el rendimiento en superficies irregulares o con pendientes no está caracterizado y podría degradarse.
- Exportación desde una copia con cambios no confirmados: el binario puede no ser reproducible a partir del commit `1ee313cbe`.
- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de cualquier uso más allá de la experimentación.
- Cero descargas y cero likes: sin validación externa ni evidencia de uso por terceros.
- Sin métricas publicadas: no es posible evaluar la tasa de éxito del equilibrio monopodal ni la robustez ante perturbaciones.
- Especialización estrecha: solo ejecuta la habilidad de equilibrio monopodal y retorno bipodal; no es un modelo de propósito general ni un modelo de lenguaje.
- Dependencia del ecosistema microduck: requiere el daemon y la herramienta `robotctl` del proyecto Pollen Robotics para su despliegue.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es una acción motriz incorrecta que provoque caída, con el consiguiente desgaste mecánico del robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-flamingo-cycle
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (ruta citada en la model card, sin URL directa disponible)
