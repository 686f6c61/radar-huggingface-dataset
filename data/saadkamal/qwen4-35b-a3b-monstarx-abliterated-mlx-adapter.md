# saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-adapter

## Resumen

Qwen4-35B-A3B-monstarx-abliterated-mlx-adapter es un adaptador LoRA de 372 MB para MLX que aplica una edición de pesos del tipo "abliteration" sobre el modelo base `mlx-community/Qwen4-35B-A3B-4bit`, una versión cuantizada a 4 bits del Qwen4-35B-A3B de Alibaba Qwen. El adaptador proyecta fuera de los pesos un subespacio de rechazo identificado en el modelo original, de modo que este deja de responder con negativas a peticiones que antes rechazaba. Lo publica el desarrollador independiente saadkamal bajo licencia Apache 2.0, junto con la aplicación de escritorio MonstarX Studio (MIT) para macOS.

El modelo base es un transformer de mezcla de expertos (MoE) con 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token (de ahí el sufijo A3B), diseñado para generación de texto y razonamiento. El adaptador no reentrena nada: contiene una edición directa de los pesos a precisión completa en las 105 capas que modifica, lo que evita la pérdida del 1 al 5 por ciento que sufren las compilaciones fusionadas al redondear la edición a 4 u 8 bits.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de abliteration empaquetada como adaptador reversible, una técnica que permite mantener un único modelo en disco y activar o desactivar el comportamiento sin censura. Por otro, expone las limitaciones del ecosistema: el soporte de Qwen4 MoE en mlx-lm sigue en un pull request, y ni LM Studio ni Ollama cargan adaptadores MLX, lo que obliga a usar compilaciones fusionadas o la aplicación propia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (modelo base) |
| Parametros activos | 3000 millones aproximadamente (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4 bits; adaptador a precision completa (372 MB); compilaciones fusionadas mlx-4bit y mlx-mixed |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador MLX (LoRA) sobre safetensors del modelo base |
| Tamano del repositorio | 0,4 GB |
| Capas modificadas por el adaptador | 105 |
| Memoria del modelo base | 32,2 GB |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento supervisado ni RLHF. La abliteration consiste en calcular la dirección media de activación asociada a las respuestas de rechazo y proyectar esa componente fuera de las matrices de pesos del modelo base, de forma que la representación interna del rechazo queda suprimida sin alterar el resto de capacidades. El resultado se serializa como un delta de pesos a precisión completa sobre las 105 capas afectadas, y se aplica en tiempo de carga sobre el modelo base cuantizado a 4 bits.

El modelo base Qwen4-35B-A3B es un transformer MoE con 35 000 millones de parámetros totales y unos 3000 millones activos por token. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de alineación posteriores. El adaptador se distribuye en formato MLX y requiere la versión de mlx-lm con soporte de Qwen4 MoE (pull request 2141), todavía no fusionada en la rama principal en el momento de la publicación.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Respuesta a peticiones que el modelo original rechaza, incluida la generación de contenido dañino, según advierte el propio autor.
- Modo de pensamiento (thinking) configurable, mencionado en la model card como ajuste expuesto por MonstarX Studio.
- Carga y descarga del comportamiento abliterado sin cambiar de modelo en disco: el adaptador es reversible.
- Verificación de compatibilidad del adaptador contra el modelo base (comprueba que las 105 capas existen y tienen el tamaño correcto).
- Ejecución local en Apple Silicon mediante MLX, sin telemetría ni envío de datos a la red.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo base y del modelo con el adaptador sobre el mismo conjunto de prompts permite estudiar qué comportamientos dependen del subespacio de rechazo y cómo afecta su supresión a otras capacidades.
- Evaluación de robustez de filtros: desplegar el adaptador en un entorno aislado para generar respuestas que un sistema de moderación debería bloquear, y medir la tasa de detección de dicho sistema.
- Desarrollo de aplicaciones locales en macOS: usar MonstarX Studio para cargar el modelo base y el adaptador en dos clics, sin terminal, en un Mac con 48 GB de memoria o más, útil para prototipos que requieren privacidad total.
- Red teaming controlado: generar corpus de ataques y respuestas no filtradas para entrenar clasificadores de seguridad, siempre en infraestructura aislada y con registro de uso.
- Estudio de la técnica de abliteration: el adaptador almacena la edición a precisión completa, lo que permite analizar el delta de pesos y reproducir la proyección del subespacio de rechazo sobre otras variantes del modelo.
- Pruebas de regresión de motores de inferencia: comparar el comportamiento de mlx-lm con el adaptador frente a las compilaciones fusionadas mlx-4bit y mlx-mixed para detectar diferencias introducidas por el redondeo a baja precisión.
- Docencia sobre licencias y uso responsable: ilustrar en un curso las implicaciones de publicar pesos sin censura bajo Apache 2.0 y las obligaciones del usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los resultados de la página se midieron con mlx-lm, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de tasa de rechazo antes y después de aplicar el adaptador.

## Requisitos de hardware

- Memoria: el modelo base ocupa 32,2 GB; el adaptador añade 372 MB. Se recomienda un Mac con 48 GB de memoria unificada o más.
- Plataforma: exclusivamente Apple Silicon, ya que el formato es MLX. No hay versión para GPU NVIDIA o AMD en este repositorio.
- GPU de escritorio (A100, H100, RTX 4090): no aplicable a este adaptador; las compilaciones fusionadas tampoco se distribuyen en formato compatible con CUDA según la información disponible.
- Despliegue: MonstarX Studio (macOS, MIT) o mlx-lm desde línea de comandos con el pull request 2141. LM Studio y Ollama no cargan adaptadores MLX; para esos entornos hay que usar las compilaciones fusionadas mlx-4bit o mlx-mixed.
- Advertencia de mlx_lm.server: solo aplica `--adapter-path` a peticiones que nombran el modelo como `default_model`; cualquier otro nombre recibe el modelo base sin aviso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-monstarx-abliterated-mlx-adapter | 35B totales / 3B activos | no disponible | Apache 2.0 | Adaptador MLX sobre base 4 bits | Objeto de esta ficha; reversible; requiere mlx-lm con PR 2141 |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | Safetensors y cuantizaciones | Modelo base sin modificar; mantiene el comportamiento de rechazo |
| mlx-community/Qwen4-35B-A3B-4bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX 4 bits | Base cuantizada sobre la que se aplica el adaptador |
| Compilaciones fusionadas del autor (mlx-4bit, mlx-mixed) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX fusionado | Para apps sin soporte de adaptadores; pierden entre 1 y 5 por ciento de la edición |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador suprime el comportamiento de rechazo del modelo, incluidas peticiones dañinas. El autor declara explícitamente que el usuario es responsable del uso.
- No se han publicado evaluaciones de sesgo, toxicidad ni degradación de capacidades tras la abliteration; se desconoce si la supresión del subespacio de rechazo afecta a otras habilidades.
- Riesgo de alucinación: no cuantificado en la información disponible, pero presente en cualquier modelo generativo de este tamaño.
- Idiomas soportados y longitud de contexto del modelo base: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero no exime del cumplimiento de la normativa aplicable sobre contenido dañino ni de las condiciones de uso de la plataforma donde se despliegue.
- Dependencia de una versión no fusionada de mlx-lm (pull request 2141); la estabilidad de la API no está garantizada.
- `mlx_lm.server` ignora el adaptador si la petición no usa el nombre `default_model`, lo que puede producir respuestas del modelo censurado sin aviso.
- Exclusivo de Apple Silicon; no hay soporte para CUDA ni para cargadores de adaptadores en LM Studio u Ollama.
- El adaptador modifica 105 capas; un desajuste con el modelo base provoca fallo de carga, aunque MonstarX Studio lo verifica antes.
- Repositorio sin descargas ni valoraciones en el momento de la consulta, lo que reduce la validación comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-adapter
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Compilación fusionada mlx-4bit: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit
- Compilación fusionada mlx-mixed: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed
- Repositorio de MonstarX Studio: https://github.com/saadkamal/monstarx-studio
- Descarga de MonstarX Studio para Mac: https://github.com/saadkamal/monstarx-studio/releases/latest/download/MonstarX-Studio-mac-arm64.dmg
- Pull request de soporte Qwen4 MoE en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Paper de abliteration: https://arxiv.org/abs/2406.11717
- Perfil del autor en X: https://x.com/saadkamal
