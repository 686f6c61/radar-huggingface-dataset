# sel0000/Multiple-Loops

## Resumen

Multiple-Loops es un sistema de control robótico para ensamblaje de componentes de satélite a partir de instrucciones en coreano, desarrollado por Kyung-Bo Kim en el marco del fellowship de TelePIX Co., Ltd. No es un modelo de lenguaje generativo al uso, sino una política de imitación (imitation learning) que combina un controlador tabular de emparejamiento instrucción-pieza con un controlador bimanual que predice 449 acciones por brazo a partir de la observación inicial. El entorno de simulación es MuJoCo, con un brazo Doosan A0912 y una pinza Robotiq 2F-85.

El sistema resuelve la traducción de una orden en coreano a una secuencia de manipulaciones: identificar la pieza en la observación RGB-D, aplicar cinemática inversa y ejecutar el movimiento de colocación. Los pesos se distribuyen como un único checkpoint NumPy (`unified.npz` y `unified.json`, 0,93 MB en total) que funciona offline tras la instalación, lo que lo hace relevante como ejemplo reproducible de pipeline de robótica con instrucciones en lenguaje natural y dataset público asociado (`sel0000/Multiple-Loops`).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con licencia no disponible y tamaño de repo de 0,0 GB (los ficheros de runtime pesan 0,93 MB según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador híbrido de imitación: emparejamiento tabular instrucción-pieza + política bimanual de predicción de acciones; planificador geométrico para tareas de cubo y botón |
| Parametros totales | No disponible (pesos en formato NumPy, no se indica recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es observación RGB-D + instrucción) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | No disponible |
| Formato de pesos | NumPy (`.npz` + `.json` de metadatos); checkpoints legacy en PyTorch |

## Arquitectura y entrenamiento

El sistema se compone de dos controladores. El controlador tabular empareja una instrucción en coreano con una pieza detectada en la observación RGB-D y utiliza movimiento aprendido y cinemática inversa para colocar la pieza; el controlador emparejado (bimanual) predice 449 acciones por brazo a partir de la observación inicial. Las tareas de cubo y botón emplean un planificador geométrico con objetivos predefinidos. El entrenamiento se realizó con 48 demostraciones de un brazo y 96 de dos brazos; el controlador selecciona una corrección de agarre sobre cuatro layouts y se evalúa en cuatro layouts distintos. Se mencionan experimentos previos opcionales con PocketDP3, ACT, grounding y DM0.5 intent; los pesos externos de DM0.5 son independientes. No se indica número de tokens ni uso de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Ejecución de instrucciones de ensamblaje en coreano para tres componentes de satélite (cuerpo, panel solar, conector).
- Manipulación de un brazo (Doosan A0912 con pinza Robotiq 2F-85) con reobservación del escenario tras cada colocación.
- Manipulación bimanual: inserción simultánea de dos bloques calculada a partir de la primera imagen y el estado articular.
- Planificación geométrica para tareas de cubo y botón con objetivos predefinidos.
- Rechazo de instrucciones inválidas antes del movimiento (12 de 12 rechazadas según la model card).
- Ejecución offline tras la instalación, con un único checkpoint NumPy.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: no es un modelo de lenguaje.

## Casos de uso

- Ensamblaje simulado de satélites: el controlador tabular traduce una instrucción en coreano a la secuencia de colocación de cuerpo, panel y conector, usando la observación RGB-D para localizar cada pieza y cinemática inversa para el movimiento.
- Inserción bimanual de dos bloques: el controlador emparejado predice 449 acciones por brazo desde la observación inicial, adecuado para tareas que requieren coordinación simultánea de ambas pinzas.
- Restauración de patrones de cubos perturbados: el planificador geométrico con objetivos predefinidos permite reconstruir configuraciones tras una perturbación, con 72 de 72 ensayos completados en tres layouts según la model card.
- Validación de gramática de instrucciones: el sistema rechaza instrucciones inválidas antes de ejecutar movimiento, útil como filtro previo en pipelines de lenguaje natural a acción.
- Reproducción de experimentos de imitation learning: el dataset público (48 demos de un brazo, 96 de dos brazos) y los checkpoints permiten reproducir el entrenamiento y comparar con PocketDP3, ACT o DM0.5.
- Prototipado en MuJoCo: el runtime offline de 0,93 MB facilita pruebas headless en Linux x86-64 o WSL Ubuntu con Python 3.11, EGL y `libseccomp.so.2`.

## Benchmarks y rendimiento

| Comprobación en simulación | Resultado |
|---|---|
| Comandos coreanos válidos | 36 de 36 completados |
| Instrucciones inválidas | 12 de 12 rechazadas antes del movimiento |
| Tareas reconstruidas | 72 de 72 ensayos completados en tres layouts |
| Límite de tiempo | 51 de 72 completados en 120 segundos simulados |

No se han publicado resultados de benchmarks en la información disponible más allá de estas comprobaciones locales de simulación. Dos tareas exploratorias no tienen puntuación. El rendimiento en hardware físico no ha sido probado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los ficheros de runtime pesan 0,93 MB en total, por lo que la huella en memoria es mínima.
- GPU recomendadas: no se especifican; el demo se ejecuta en modo headless con EGL, lo que sugiere ejecución en GPU con soporte EGL o en CPU con renderizado software.
- Cabe en GPU consumer: sí, dado el tamaño de los pesos (0,93 MB); no se indica modelo concreto.
- Opciones de despliegue: ejecución directa con Python 3.11, `uv`, EGL y `libseccomp.so.2` en Linux x86-64 o WSL Ubuntu; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; se reporta que 51 de 72 ensayos se completaron dentro de 120 segundos simulados.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Multiple-Loops | Política de imitación robótica (tabla + bimanual) | No disponible | No aplica | 36/36 comandos válidos, 72/72 tareas reconstruidas | No disponible | Hugging Face + GitHub |
| PocketDP3 | Política de imitación (experimento previo citado) | No disponible | No aplica | No disponible | No disponible | Citado en el repo |
| ACT | Política de imitación (experimento previo citado) | No disponible | No aplica | No disponible | No disponible | Citado en el repo |
| DM0.5 | Política de imitación (experimento previo citado) | No disponible | No aplica | No disponible | No disponible | Pesos externos separados |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El controlador asume cámaras calibradas, piezas conocidas y una gramática coreana limitada.
- El rendimiento en hardware físico no ha sido probado; todas las métricas provienen de simulación en MuJoCo.
- Las pruebas espaciales locales usan hardware y tareas distintos de los oficiales de DexBench, por lo que no son directamente comparables.
- Dos tareas exploratorias no tienen puntuación.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Solo soporta coreano como idioma de instrucciones.
- Los checkpoints legacy en PyTorch deben cargarse únicamente desde fuentes de confianza, según advierte la model card.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero el emparejamiento tabular puede fallar ante instrucciones fuera de la gramática soportada.
- No se indican sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sel0000/Multiple-Loops
- Dataset: https://huggingface.co/datasets/sel0000/Multiple-Loops
- GitHub: https://github.com/sel00000/Multiple-Loops
- Instalación (inglés): https://github.com/sel00000/Multiple-Loops/blob/main/README.en.md#installation
- Entrenamiento: https://github.com/sel00000/Multiple-Loops/blob/main/README.en.md#training
- Resultados: https://github.com/sel00000/Multiple-Loops/blob/main/README.en.md#results
- README en coreano: https://github.com/sel00000/Multiple-Loops/blob/main/README.md
- README en inglés: https://github.com/sel00000/Multiple-Loops/blob/main/README.en.md
- Checkpoint unificado: https://huggingface.co/sel0000/Multiple-Loops/blob/main/runs/autonomy/unified.npz
- Metadatos del checkpoint: https://huggingface.co/sel0000/Multiple-Loops/blob/main/runs/autonomy/unified.json
- Checkpoint base: https://huggingface.co/sel0000/Multiple-Loops/blob/main/runs/autonomy/base.npz
- Curvas de timing: https://huggingface.co/sel0000/Multiple-Loops/blob/main/results/earth_dual/dual.npz
- Políticas anteriores: https://huggingface.co/sel0000/Multiple-Loops/tree/main/runs/table/checkpoints
- Manifest con checksums: https://huggingface.co/sel0000/Multiple-Loops/blob/main/manifest.json
- Informe de evaluación: https://github.com/sel00000/Multiple-Loops/blob/main/AUTONOMY.md
- Autor: https://github.com/sel00000
