# simplexityrobotics/DRAM-PI05-RMBench

## Resumen

DRAM-PI05-RMBench es un checkpoint de política robótica que equipa el modelo π₀.₅ (pi05) con Delta-rule Recurrent Associative Memory (DRAM), desarrollado por simplexityrobotics para manipulación bimanual en el benchmark RMBench. Se publica como un fine-tune del modelo base `lerobot/pi05_base` dentro del ecosistema LeRobot, con pesos en formato safetensors y una configuración orientada a evaluación en simulador.

El modelo resuelve el problema de memoria recurrente en tareas de manipulación de horizonte largo: la memoria lee del estado anterior y se actualiza conjuntamente con todos los tokens del frame actual, usando las claves y valores nativos del backbone. La política consume tres vistas de cámara y un estado articular de 14 dimensiones, predice 50 acciones por chunk y ejecuta las cinco primeras antes de la siguiente actualización de memoria.

Su relevancia radica en que introduce un mecanismo de memoria asociativa recurrente sobre una política visuomotora ya establecida, con un protocolo de evaluación reproducible frente al simulador RMBench. El repositorio ocupa 17,8 GB y los metadatos del Hub reportan 4.446.154.944 parámetros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora π₀.₅ (pi05) con Delta-rule Recurrent Associative Memory (DRAM) sobre el backbone; detalles internos de capas no disponibles |
| Parametros totales | 4.446.154.944 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la memoria se actualiza por frame, no por ventana de tokens declarada) |
| Tipos de cuantizacion | no disponible (el ejemplo de evaluación usa bfloat16) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje natural declarada) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El checkpoint parte de `lerobot/pi05_base` y le añade un módulo DRAM (Delta-rule Recurrent Associative Memory). La memoria lee el estado previo y lo actualiza de forma conjunta con todos los tokens del frame actual, empleando las claves y valores nativos del backbone (variante "native kv"). La entrada de la política son tres vistas de cámara más un estado articular de 14 dimensiones, propia de un robot bimanual. La salida es un chunk de 50 acciones, de las cuales se ejecutan las cinco primeras antes de la siguiente actualización de memoria; la memoria debe reiniciarse al inicio de cada episodio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal más allá del propio mecanismo DRAM. La configuración de entrenamiento incluida en el repositorio emplea rutas portables en lugar de directorios específicos de máquina, lo que facilita la reproducibilidad.

## Capacidades

- Predicción de acciones robóticas en espacio articular a partir de observaciones visuales y de estado propioceptivo.
- Manipulación bimanual: el estado de entrada de 14 dimensiones corresponde a un robot de dos brazos.
- Memoria recurrente entre frames mediante DRAM, con actualización conjunta sobre los tokens del frame actual.
- Generación de chunks de acción: 50 acciones por chunk con ejecución de las cinco primeras antes de la siguiente actualización.
- Procesamiento multimodal de entrada: tres vistas de cámara simultáneas más estado articular.
- Integración con el ecosistema LeRobot (política, configuración, tokenizador y procesadores de entrada/salida con estadísticas de normalización).
- Evaluación mediante servidor de política recurrente conectado al simulador RMBench.
- No se declaran capacidades de generación de texto, razonamiento lingüístico, tool calling, agentes o multilingüismo.

## Casos de uso

- Evaluación comparativa en RMBench: el checkpoint está diseñado específicamente para medirse contra el simulador RMBench mediante el servidor de política recurrente del proyecto DRAM, lo que permite comparar el efecto de la memoria recurrente frente a π₀.₅ sin DRAM en las mismas tareas.
- Manipulación bimanual simulada de horizonte largo: al mantener memoria entre frames, el modelo es adecuado para tareas donde la información de frames anteriores condiciona la decisión actual, como recoger y recolocar objetos con dos brazos.
- Investigación en memoria asociativa para políticas visuomotoras: sirve como referencia reproducible para estudiar variantes de DRAM (por ejemplo, la variante "native kv" frente a otras) sobre un backbone fijo.
- Desarrollo de servidores de inferencia robótica: el script de evaluación arranca un servidor en un puerto configurable (19000 en el ejemplo) con dispositivo CUDA y dtype bfloat16, patrón reutilizable para integrar la política en un bucle cliente-servidor con el simulador.
- Generación de datos de demostración en simulación: la ejecución por chunks de 50 acciones con cinco pasos entre actualizaciones de memoria facilita registrar trayectorias coherentes para entrenamiento posterior o análisis de políticas.
- Validación de pipelines LeRobot: el repositorio incluye procesadores de entrada y salida con estadísticas de normalización, lo que permite probar el flujo completo de carga, preprocesado y despliegue de una política LeRobot en un entorno controlado.
- Estudio de reinicio de memoria por episodio: el requisito explícito de reiniciar la memoria al inicio de cada episodio lo convierte en un caso de prueba útil para evaluar la sensibilidad de la política a la gestión del estado recurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.446.154.944 parámetros, en bfloat16 los pesos ocupan aproximadamente 8,9 GB; a ello hay que sumar el estado de DRAM, los tres flujos de cámara y los búferes de activación, por lo que el requisito real será superior a esa cifra.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de evaluación usa `--policy.device=cuda --policy.dtype=bfloat16`.
- Cabe en GPU de consumo: no confirmado. Por tamaño de pesos en bfloat16 (≈8,9 GB) cabría en GPUs de 16 GB o más, pero no hay datos publicados de consumo real ni de latencia.
- Opciones de despliegue: servidor de política recurrente del proyecto DRAM (`scripts/eval_recurrent_pi05_with_rmbench.py`) con cliente separado en el entorno RMBench; carga mediante `hf download` y la librería LeRobot. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRAM-PI05-RMBench | 4.446.154.944 | no disponible | sin benchmarks publicados | no disponible | Hugging Face (simplexityrobotics) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (lerobot) |
| Alternativas de manipulación bimanual en RMBench | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa identificable es con el modelo base `lerobot/pi05_base`, del que este checkpoint es un fine-tune con el módulo DRAM añadido. No se dispone de datos de parámetros, contexto, rendimiento ni licencia del modelo base en la información proporcionada, ni de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento frente al modelo base ni frente a otras políticas en RMBench.
- Dependencia del simulador y del proyecto DRAM: la evaluación requiere el servidor de política recurrente del repositorio DRAM y un cliente separado en el entorno RMBench; no es un modelo autónomo de uso general.
- Gestión de estado obligatoria: la memoria debe reiniciarse al inicio de cada episodio; no hacerlo puede degradar las predicciones.
- Entrada rígida: espera exactamente tres vistas de cámara y un estado articular de 14 dimensiones; no admite otras configuraciones sin reentrenamiento o adaptación.
- Ejecución por chunks: solo se ejecutan las cinco primeras acciones de cada chunk de 50 antes de la siguiente actualización de memoria, lo que condiciona la frecuencia de control efectiva.
- Sesgos y alucinación: no hay información sobre sesgos del modelo; en políticas robóticas el riesgo equivalente es la ejecución de acciones incorrectas, y no se documentan medidas de seguridad.
- Idiomas y contexto: no se declaran idiomas soportados ni una longitud de contexto en tokens, por lo que no debe asumirse comportamiento multilingüe ni ventanas de contexto largas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validación externa del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/simplexityrobotics/DRAM-PI05-RMBench
- Paper: https://arxiv.org/abs/2609.32453
- Código DRAM: https://github.com/simplexityrobotics/DRAM
- Modelo base: https://huggingface.co/lerobot/pi05_base
