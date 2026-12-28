# sungguk/TickCUA-0.2M

## Resumen

TickCUA-0.2M es un agente de computer-use de muy pequeno tamano (0,2 millones de parametros) desarrollado por el usuario sungguk. Su tarea es concreta y bien delimitada: observar una secuencia de capturas RGB de una interfaz de lista de trabajos (jobs) y determinar, segun el orden temporal de los eventos, que boton pulsar. El problema que resuelve es la razon temporal: dos secuencias que terminan con los mismos pixeles pueden requerir clics distintos si los eventos ocurrieron en orden inverso.

El modelo procesa un frame RGB cada vez (352x576x3, uint8) mediante un encoder visual y un lector de 4 bits, manteniendo una clave visual en memoria para el trabajo solicitado. Soporta cuatro comandos: `first failed`, `last failed`, `first passed` y `last passed`. Es relevante como ejemplo de diseno extremadamente compacto para tareas de grounding visual con razonamiento temporal, entrenable en CPU.

El repositorio incluye implementacion, generador de pantallas sinteticas, recetas de entrenamiento, codigo de evaluacion y tests, pero no incluye pesos preentrenados, adaptadores ni registros de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual + lector de 4 bits con memoria de clave visual (detalles internos no disponibles) |
| Parametros totales | 0,2 M (200.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento en streaming frame a frame) |
| Tipos de cuantizacion | lector de 4 bits; cuantizacion adicional no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (generado localmente tras entrenamiento); no hay pesos preentrenados en el repositorio |

## Arquitectura y entrenamiento

La arquitectura combina un encoder visual que procesa cada frame RGB de forma secuencial (streaming) con un lector de 4 bits que, sobre las salidas congeladas del encoder, produce una propuesta de punto (x, y) o `None` para esperar. El agente mantiene un estado de memoria por comando que se reinicia con `reset(command)`. La innovacion principal es el diseno para razonamiento temporal sobre secuencias de frames con cambios de estado (alertas, movimiento de trabajos, desbloqueo de botones), donde el orden de los eventos determina la accion correcta aunque el frame final sea identico.

El entrenamiento se realiza desde cero con el dataset sintetico TickCUA-Boards: 1.188 listas y 8.316 pantallas RGB etiquetadas. La receta entrena el encoder visual durante 40 epocas y despues el lector de 4 bits durante 650 actualizaciones sobre las salidas congeladas del encoder. El encoder puede entrenarse en GPU (`--device cuda`), mientras que el lector se entrena en CPU. Los splits son: train (256 listas, 1.792 pantallas), validation (36 listas, 252 pantallas), test (384 listas, 2.688 pantallas) y fresh (512 listas, 3.584 pantallas) para comparacion emparejada. No se mencionan RLHF, DPO ni datos de entrenamiento fuera del dataset sintetico.

## Capacidades

- Grounding visual: localiza botones en listas de trabajos de 4 a 7 filas en columnas fijas.
- Razonamiento temporal: distingue el orden de eventos (alertas, movimiento de trabajos) para elegir la accion correcta.
- Procesamiento en streaming: consume frames RGB uno a uno y devuelve `None` mientras espera o un punto `(x, y)` cuando decide actuar.
- Soporte de cuatro comandos: `first failed`, `last failed`, `first passed`, `last passed`.
- Memoria por comando con reinicio explicito (`reset`).
- No soporta tool calling, function calling, agentes multi-paso generales, vision fuera de pantallas sinteticas, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Automatizacion de paneles de monitorizacion: el agente observa capturas sucesivas de una lista de jobs y propone el clic sobre el primer o ultimo trabajo fallido o completado, util para pipelines de alertas donde el orden temporal importa.
- Pruebas de interfaz con orden de eventos variable: en entornos de QA se pueden generar secuencias sinteticas con el mismo estado final y distinto orden para verificar que el agente elige el boton correcto en cada caso.
- Investigacion en modelos ultraligeros de computer-use: sirve como banco de pruebas reproducible (entrenamiento en CPU, tests sin red ni fuentes) para estudiar razonamiento temporal con 0,2 M de parametros.
- Educacion y prototipado: el codigo completo (encoder, paquetes de streaming, reinicio de memoria, scoring de primera accion, recuperacion de comparaciones interrumpidas) permite ensenar diseno de agentes visuales sin infraestructura GPU.
- Evaluacion de grounding visual en listas: el script de scoring mide aciertos cuando el primer punto propuesto cae dentro del boton correcto sobre un tick fuente habilitado, util para comparar variantes de ancho y configuraciones.
- Generacion de datos sinteticos: el generador de pantallas produce 4.732 imagenes verificadas contra un digest unico, reutilizable para entrenar otros modelos de grounding en interfaces de lista.
- Despliegue en entornos con recursos minimos: al ser entrenable y ejecutable en CPU, puede integrarse en entornos sin GPU para tareas acotadas de seleccion de botones en listas fijas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe metricas de evaluacion (aciertos por historia individual, pares resueltos en ambos ordenes y listas resueltas bajo las ocho historias) y experimentos temporizados que contabilizan retardos de procesamiento y cola, pero no incluye cifras concretas en la informacion proporcionada. Tampoco hay pesos preentrenados en el repositorio, por lo que los resultados dependen del entrenamiento local.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo tiene 0,2 M de parametros y la model card indica ejecucion en CPU (`device="cpu"`).
- GPU recomendadas: no se especifican; el entrenamiento del encoder admite `--device cuda`, pero no se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en cualquier GPU consumer y en CPU; los tests no requieren GPU, red, fuentes ni navegador.
- Opciones de despliegue: uso directo via la clase `TickCUA.from_pretrained(..., device="cpu")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card menciona experimentos temporizados que contabilizan retardos de procesamiento y cola, pero no publica cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (agentes de computer-use ultraligeros con razonamiento temporal) ni datos de rendimiento para establecer comparacion.

## Limitaciones y advertencias

- Especializacion estrecha: solo funciona con listas de 4 a 7 trabajos en columnas fijas; mover la columna de nombres o eliminar el objetivo puede provocar un clic incorrecto.
- No incluye pesos preentrenados, adaptadores ni registros de experimentos; es necesario entrenar localmente desde cero.
- El entrenamiento depende de la reproducibilidad exacta del renderizado: pixeles distintos por fuentes, Pillow o FreeType pueden invalidar el digest; existe `--allow-renderer-drift` para variantes locales.
- La interfaz solo propone un punto; no ejecuta clics ni verifica el resultado de la accion.
- Idioma limitado al ingles.
- Riesgo de alucinacion no evaluado en la informacion disponible; el scoring se basa en aciertos del primer punto propuesto.
- La variacion en el entrenamiento puede cambiar las puntuaciones.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias de fuentes (DejaVu Sans, Liberation Sans y Mono) si se redistribuye el renderizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungguk/TickCUA-0.2M
- Dataset TickCUA-Boards: https://huggingface.co/datasets/sungguk/TickCUA-Boards
- Archivo NumPy de pantallas: https://huggingface.co/datasets/sungguk/TickCUA-Boards/resolve/main/tickcua-npz-v1.zip
- Guia de experimentos: https://huggingface.co/sungguk/TickCUA-0.2M/blob/main/EXPERIMENTS.md
- Demo en navegador: https://sunggukcha.github.io/tickcua/#try
- Figura 2 interactiva: https://sunggukcha.github.io/tickcua/#paperPair
- Preprint: https://sunggukcha.github.io/tickcua/TickCUA.pdf
