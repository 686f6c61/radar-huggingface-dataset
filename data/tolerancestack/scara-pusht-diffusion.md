# ToleranceStack/scara-pusht-diffusion

## Resumen

`scara-pusht-diffusion` es una política de difusión (Diffusion Policy) para robótica entrenada con LeRobot sobre una tarea Push-T ejecutada por un brazo SCARA de dos ejes construido con motores paso a paso NEMA17. Lo publica el usuario ToleranceStack y el checkpoint corresponde al entrenamiento `dp_pusht150_clean_2026-12-11`, paso 100.000, sobre 93 episodios limpios del dataset `pusht-scara-150-clean`.

El modelo no es un modelo de lenguaje: es un controlador de imitación que mapea observaciones (imagen cenital de 640x360 a 15 fps y estado del efector en milímetros) a acciones de dos dimensiones (posición x, y del empujador en el marco del brazo). Su relevancia radica en que demuestra una cadena completa de bajo coste: hardware SCARA con RP2040 + TMC2209 + MT6701 emulando servos Feetech STS3215, de modo que LeRobot lo controla con su código de bus Feetech sin modificaciones.

Según la model card, el modelo consigue "sentar la T" sin ayuda con un pico de cobertura de 0,99–1,00 y se ejecuta con 5 pasos de muestreo DDIM. El repositorio pesa 1,1 GB y los metadatos del Hub declaran 262.709.146 parámetros en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para robótica, librería LeRobot) |
| Parametros totales | 262.709.146 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada = imagen 640x360 + estado x, y en mm) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar documentada) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy, es decir, un modelo generativo que produce trayectorias de acción mediante un proceso de difusión condicionado por las observaciones. La entrada combina una imagen cenital capturada con un iPhone (aplicación Camo) a 640x360 y 15 fps con el estado del empujador (x, y en milímetros en el marco del brazo); la salida son acciones de dos dimensiones en el mismo espacio. En inferencia se usan 5 pasos DDIM, lo que reduce el coste frente a un muestreo completo.

El entrenamiento se realizó con LeRobot durante 100.000 pasos sobre 93 episodios limpios del dataset `pusht-scara-150-clean` (checkpoint 100000 del run `dp_pusht150_clean_2026-12-11`). El brazo es un SCARA de dos ejes con motores NEMA17 de transmisión directa o con engranajes; cada junta es un motor paso a paso con una placa step_servo (RP2040 + TMC2209 + MT6701) que emula un servo serie Feetech STS3215, permitiendo que LeRobot lo controle con su código de bus Feetech estándar. No se documentan detalles de aumentos de datos, función de pérdida ni composición del dataset más allá del número de episodios.

## Capacidades

- Control robótico de imitación para la tarea Push-T: empujar una pieza en forma de T hasta una posición objetivo.
- Generación de acciones continuas de 2 grados de libertad (x, y del empujador en milímetros).
- Condicionamiento por visión: consume imágenes cenitales de 640x360 a 15 fps.
- Ejecución con muestreo acelerado: 5 pasos DDIM por acción.
- Integración nativa con LeRobot y con el bus Feetech (gracias a la emulación de servos STS3215).
- No soporta tool calling, agentes, razonamiento multi-paso, lenguaje natural ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de otras modalidades (audio, vídeo, etc.).

## Casos de uso

- Investigación en imitación robótica de bajo coste: reproducir el montaje completo (SCARA con NEMA17, RP2040, TMC2209 y MT6701) para validar algoritmos de Diffusion Policy en un banco de pruebas económico.
- Benchmark de políticas de difusión en Push-T: usar el checkpoint como referencia entrenada con 93 episodios limpios y comparar contra otras políticas (ACT, VQ-BeT, etc.) en la misma tarea.
- Control de brazos SCARA experimentales: servir como política base para brazos de dos ejes con efector tipo empujador, aprovechando que el bus emula servos Feetech y LeRobot lo reconoce sin cambios.
- Prototipado de pipelines de visión cenital: el modelo asume cámara cenital a 640x360 y 15 fps, por lo que es útil para validar configuraciones de cámara y calibración de espacio de trabajo en montajes similares.
- Educación y demostraciones de robótica: tarea Push-T acotada, con métrica objetiva (cobertura de la T) y hardware reproducible con impresión 3D y electrónica asequible.
- Base para fine-tuning en tareas de empuje: al estar bajo licencia MIT y en formato safetensors con LeRobot, se puede reentrenar con nuevos episodios para tareas de manipulación planar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo "sentó la T" sin ayuda con un pico de cobertura de 0,99–1,00 y que se ejecuta con 5 pasos DDIM; no se aportan tasas de éxito agregadas, curvas de aprendizaje ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 262,7 M de parámetros en safetensors (1,1 GB de repo) el peso en memoria es del orden de 1 GB en precisión nativa, más el coste de la pila de visión y del bucle DDIM.
- GPU recomendadas: no disponible; por tamaño, una GPU consumer con 4–8 GB de VRAM debería ser suficiente, aunque no se especifica.
- Cabe en GPU consumer: previsiblemente sí (cualquier GPU con al menos 4 GB de VRAM), si bien el autor no lo confirma.
- Opciones de despliegue: LeRobot (librería declarada en el Hub) sobre el bus Feetech; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; la model card solo menciona 5 pasos DDIM y una cámara a 15 fps, sin cifras de latencia por acción.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa de la categoría (políticas de imitación para Push-T en LeRobot), cabría comparar con Diffusion Policy estándar de LeRobot, ACT y VQ-BeT, pero no hay cifras en la documentación para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scara-pusht-diffusion | 262,7 M | no aplica | cobertura pico 0,99–1,00 (model card) | MIT | Hugging Face |
| Diffusion Policy (LeRobot, referencia) | no disponible | no aplica | no disponible | no disponible | no disponible |
| ACT (LeRobot) | no disponible | no aplica | no disponible | no disponible | no disponible |
| VQ-BeT (LeRobot) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de una única tarea (Push-T) y de un único montaje físico (SCARA de dos ejes con empujador); no generaliza a otras tareas sin reentrenamiento.
- Entrenado con solo 93 episodios limpios; la robustez frente a perturbaciones, cambios de iluminación o posiciones iniciales fuera de distribución no está documentada.
- Depende de una cámara cenital concreta (iPhone con Camo, 640x360, 15 fps); cambios de cámara, resolución o encuadre pueden degradar el rendimiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, razonamiento ni multilingüismo.
- Riesgo de sobreajuste al espacio de trabajo del brazo concreto (coordenadas x, y en milímetros del marco del brazo).
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- La model card no incluye métricas de éxito agregadas ni protocolo de evaluación reproducible; el dato de cobertura 0,99–1,00 es una afirmación cualitativa del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ToleranceStack/scara-pusht-diffusion
- LeRobot (librería): https://github.com/huggingface/lerobot
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
