# Ngseo/microvla-mic-ur5

## Resumen
MicroVLA es una familia de políticas de manipulación robótica entrenadas mediante clonación de comportamiento (behavior cloning) sobre un UR5 real. La publica el usuario Ngseo bajo licencia MIT y se distribuye como un repositorio de 7,7 GB que contiene nueve políticas organizadas en tres recetas de entrenamiento (clonación pura, solo aumento de datos y aumento con pérdida auxiliar AC-CPC) y tres tamaños de modelo (XS, S y L, sobre las arquitecturas theia-tiny y theia-base). El modelo resuelve el problema de mapear observaciones visuales multimodales (cámara de muñeca y de escena) más el estado propioceptivo del robot a secuencias de acciones articulares, en concreto trozos de 48 acciones absolutas de junta más el gripper.

El interés actual de esta ficha es acotado: se trata de un artefacto de investigación reproducible, con métricas de validación abiertas pero sin ninguna evaluación en el robot real. Los números publicados son error L1 en lazo abierto sobre episodios reservados, no tasas de éxito, por lo que sirven para comparar recetas de entrenamiento entre sí, no para afirmar capacidad de manipulación en producción. El contexto, los idiomas y cualquier capacidad de lenguaje natural no están disponibles: es un modelo de robótica, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA basada en theia-tiny (XS y S, 6 bloques) y theia-base (L); visión + propiocepción a acciones |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible; pesos en fp32 |
| Idiomas soportados | No disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch): `ckpt_25000.pt` y `ckpt_50000.pt` |
| Entrada | Cámara de muñeca + cámara de escena (224x224) + estado propioceptivo (6 juntas + gripper) |
| Salida | Trozo de 48 acciones: 6 objetivos absolutos de junta + gripper, normalizados con `action_stats.npz` |
| Frecuencia de datos | 15 fps (submuestreo desde 30 fps) |
| Pipeline | robotics |

## Arquitectura y entrenamiento
La política sigue el esquema de un VLA (vision-language-action) aplicado a manipulación: un codificador visual procesa las imágenes de cámara de muñeca y de escena, se concatena la propiocepción (7 dimensiones: 6 posiciones de junta más gripper) y una cabeza de acción predice un trozo de 48 acciones (3,2 s a 15 fps). Los tamaños XS y S usan theia-tiny con 6 bloques; el tamaño L usa theia-base. Las definiciones de modelo coinciden con la parrilla de tamaños de LIBERO, adaptadas a anchura propioceptiva 7 y trozo 48.

El entrenamiento se realizó durante 50.000 pasos, con batch 32, semilla 0, learning rate 1e-4 para cabeza y torre visual, en fp32. Se comparan tres recetas: clonación de comportamiento pura; aumento de datos de imagen únicamente; y aumento (recorte, brillo-contraste y deformación de perspectiva sobre la cámara de escena) más una pérdida auxiliar CPC condicionada a la acción (peso 1, temperatura 0,1, offset 8). Las cabezas auxiliares solo existen en entrenamiento. El conjunto de datos son 320 episodios de 5 tareas (pulsar tecla, 120 episodios; arranque, dado, autobús de juguete y maíz, 50 cada una), con 43.448 fotogramas a 15 fps tras submuestreo, de los que 40.028 son de entrenamiento y 3.420 de validación (25 episodios reservados).

## Capacidades
- Predicción de acciones de manipulación para un UR5 con espacio de juntas absolutas y control de gripper.
- Fusión de dos vistas (muñeca y escena) con estado propioceptivo en una única política.
- Cinco tareas concretas: pulsar tecla, arranque, dado, autobús de juguete y maíz.
- Predicción en trozos de 48 acciones, lo que permite ejecución a 15 Hz con horizonte de 3,2 s.
- Variantes comparables para estudiar el efecto de aumento de datos y de la pérdida AC-CPC.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües, ni visión general, ni audio, ni modo de razonamiento explícito.

## Casos de uso
- Investigación en clonación de comportamiento: usar las nueve carpetas como línea base reproducible para comparar clonación pura frente a aumento de datos y AC-CPC con la misma semilla y presupuesto de pasos.
- Estudio de recetas de aumento: replicar el pipeline de recorte, brillo-contraste y deformación de perspectiva sobre la cámara de escena para medir su efecto en error L1 de validación.
- Aprendizaje de representaciones condicionadas a la acción: reutilizar la pérdida AC-CPC (temperatura 0,1, offset 8) como auxiliar en otros conjuntos de manipulación con cámaras múltiples.
- Punto de partida para fine-tuning en un UR5 propio: adaptar los pesos de `ckpt_50000.pt` a un nuevo conjunto de episodios con el mismo formato de estado y acción, ajustando `action_stats.npz`.
- Evaluación de escalado de tamaño: comparar XS, S y L sobre el mismo dato para decidir el coste computacional mínimo que mantiene el error de validación aceptable.
- Docencia y reproducción: el repositorio incluye `train.log`, `val.jsonl` (validación cada 2.500 pasos) y configuración, lo que permite auditar la curva de entrenamiento paso a paso.

## Benchmarks y rendimiento
Los únicos números publicados son errores L1 en lazo abierto sobre 25 episodios reservados, en unidades de acción normalizadas (menor es mejor), con una semilla por celda. No son tasas de éxito ni se han ejecutado en el robot.

| Carpeta | Tamano | Receta | Val L1 @25k | Val L1 @50k | Train L1 @50k |
|---|---|---|---|---|---|
| `mic_XS_purebc_s0` | XS (theia-tiny, 6 bloques) | BC pura | 0,203 | 0,203 | 0,038 |
| `mic_XS_aug_s0` | XS | solo aumento | 0,185 | 0,186 | 0,042 |
| `mic_XS_augacpc_s0` | XS | aumento + AC-CPC | 0,180 | 0,178 | 0,049 |
| `mic_S_purebc_s0` | S (theia-tiny) | BC pura | 0,185 | 0,185 | 0,027 |
| `mic_S_aug_s0` | S | solo aumento | 0,181 | 0,179 | 0,031 |
| `mic_S_augacpc_s0` | S | aumento + AC-CPC | 0,178 | 0,173 | 0,031 |
| `mic_L_purebc_s0` | L (theia-base) | BC pura | 0,191 | 0,190 | 0,019 |
| `mic_L_aug_s0` | L | solo aumento | 0,183 | 0,180 | 0,020 |
| `mic_L_augacpc_s0` | L | aumento + AC-CPC | 0,176 | 0,176 | 0,022 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni tasas de éxito en robot.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 7,7 GB e incluye nueve carpetas con dos checkpoints cada una; una sola política en fp32 es una fracción de ese total, pero el peso exacto por modelo no se publica.
- GPU recomendadas: no disponibles. El entrenamiento usó fp32 con batch 32 y trozo de 48; para inferencia en tiempo real a 15 Hz se requiere una GPU con latencia inferior a 66 ms por paso, lo que en la práctica apunta a GPUs de gama media-alta, aunque el autor no lo especifica.
- Cabe en GPU de consumo: probablemente sí para los tamaños XS y S, dado que theia-tiny tiene 6 bloques; no confirmado por el autor.
- Opciones de despliegue: no se documentan. Los pesos son `.pt` de PyTorch, por lo que la integración requiere cargar el `config.json` y `action_stats.npz` con el código de definición del modelo (parrilla LIBERO adaptada), no vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroVLA (este repo) | No disponible (XS/S/L) | No aplica | Val L1 0,173-0,203 en 5 tareas UR5 | MIT | Hugging Face, 0 descargas |
| Políticas de la parrilla LIBERO | No disponible | No aplica | Referencia de definición de tamaños citada por el autor | No disponible | No disponible en la información |
| Otros VLA de manipulación (p. ej. familias tipo OpenVLA o RT-2) | No disponible en la información | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la única referencia interna es la propia parrilla de tamaños LIBERO.

## Limitaciones y advertencias
- Ninguna política se ha ejecutado en el robot: los números son error L1 en lazo abierto, no tasas de éxito, y no garantizan manipulación funcional.
- Una sola semilla por celda y 25 episodios de validación: la señal estadística es débil y las diferencias entre recetas (del orden de 0,01-0,02 en L1) podrían no ser significativas.
- Dominio muy estrecho: cinco tareas, un único UR5, una configuración de cámaras y 320 episodios; la generalización a otras tareas, objetos o robots no está demostrada.
- Sin capacidades de lenguaje, tool calling ni razonamiento: no debe presentarse como un VLA conversacional.
- Riesgo de sobreajuste al conjunto: el error de entrenamiento baja hasta 0,019 en L y la brecha con validación (0,190) es amplia, lo que sugiere memorización parcial.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni mantenimiento.
- Sin descargas ni likes en el momento de la consulta: no hay validación externa de la comunidad.
- No se documentan sesgos, idiomas ni comportamiento fuera de distribución; cualquier despliegue en producción exige evaluación propia en el robot.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Ngseo/microvla-mic-ur5
- Conjunto de datos: https://huggingface.co/datasets/Ngseo/mic_data_lerobot
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales.
