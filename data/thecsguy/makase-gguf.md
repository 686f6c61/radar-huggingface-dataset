# thecsguy/makase-GGUF

## Resumen

Makase 135M es un modelo de lenguaje especializado en la traducción de instrucciones en lenguaje natural a comandos estructurados para el escritorio Linux Omarchy (basado en Hyprland). Lo desarrolla thecsguy como componente central de la herramienta Makase, una caja de texto que permite al usuario describir cambios en su entorno de escritorio y obtener una a tres acciones en formato JSON o listas de palabras. El modelo no es conversacional: responde siempre con una a tres líneas cortas que el binario de Makase interpreta y ejecuta.

Técnicamente es un fine-tune completo de SmolLM2-135M de Hugging Face, con todos los pesos ajustados sobre aproximadamente 496.000 ejemplos. Se promediaron seis ejecuciones de entrenamiento en un único conjunto de pesos y se cuantizó a Q4_K_M, resultando en un archivo de 105 MB que funciona en CPU. Está publicado bajo licencia Apache 2.0 y solo soporta inglés.

Su relevancia radica en que demuestra que un modelo de 135 millones de parámetros, con el entrenamiento y las restricciones gramaticales adecuadas, puede alcanzar precisión superior al 97% en una tarea de dominio muy acotado, superando en algunos conjuntos de prueba a modelos más grandes del mismo proyecto (153 MB y 343 MB). Es un caso práctico de especialización extrema frente a la tendencia de modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-135M) |
| Parametros totales | 530.881.344 (según safetensors del modelo base; el archivo GGUF Q4_K_M pesa 105 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros. Sobre esa base se realizó un fine-tune completo (no LoRA ni adaptadores) con todos los pesos ajustados sobre aproximadamente 496.000 ejemplos. Según la model card, se promediaron seis ejecuciones de entrenamiento independientes en un único conjunto de pesos, técnica que suele mejorar la robustez y estabilidad del modelo final. Posteriormente se cuantizó a Q4_K_M.

El entrenamiento está orientado exclusivamente a una tarea: mapear una instrucción en inglés a una a tres acciones de un conjunto fijo de comandos de Omarchy. El prompt de sistema incluye listas de temas y fuentes instaladas en la máquina, de modo que el modelo elige entre lo disponible. La respuesta termina con el token `<|im_end|>`. A diferencia de los modelos anteriores del proyecto, este no fue entrenado con etiquetas think, ya que SmolLM2 no dispone de ese token; el binario detecta por el vocabulario qué formato espera cada modelo. En decodificación se aplica una gramática construida a partir de la allowlist, los temas y fuentes instalados y las palabras de la petición del usuario, lo que restringe la salida y corrige posibles errores en nombres nunca vistos.

## Capacidades

- Traducción de instrucciones en lenguaje natural a comandos estructurados de Omarchy en formato JSON o listas de palabras.
- Generación de una a tres acciones por petición, con una línea por acción.
- Soporte de 62 reglas de comandos `omarchy`, 214 entradas del menú de Omarchy y 61 ajustes de Hyprland y escritorio.
- Gestión de temas, fuentes, fondos, barra, dock, gaps, bordes, esquinas, opacidad, comportamiento de puntero y touchpad, repetición de teclas, distribuciones de teclado, intercambio de Caps Lock, tiempos de inactividad, formato del reloj, volumen, brillo, luz nocturna, Bluetooth, perfiles de energía, recordatorios, aplicaciones por defecto, capturas de pantalla, instalación y eliminación de aplicaciones listadas, y bloqueo, cierre de sesión, reinicio y apagado.
- Generación de atajos de teclado (`bind`) con hasta 58 acciones de ventana, comandos permitidos, apertura de aplicaciones o URLs.
- Ajuste de 61 configuraciones (`set`) a un valor exacto, un cambio relativo o el valor por defecto.
- Lanzamiento de programas al inicio de sesión (`start`).
- Formulación de preguntas de aclaración (`ask`) entre 27 frases fijas cuando falta un detalle.
- Derivación (`handoff`) con uno de 8 motivos cuando la petición está fuera del alcance del modelo.
- No soporta tool calling genérico, agentes multi-paso, visión, audio ni razonamiento libre; su función está limitada al dominio del escritorio Omarchy.

## Casos de uso

- Configuración del escritorio mediante lenguaje natural: el usuario escribe "move the bar to the bottom" y el modelo devuelve `["bar","position","bottom"]`, que el binario ejecuta directamente. Es adecuado porque el modelo está entrenado exclusivamente para este mapeo y la gramática restringe la salida a comandos válidos.
- Creación de atajos de teclado: "super shift y opens youtube" se traduce a `{"bind":"SUPER + SHIFT + Y","label":"YouTube","webapp":"https://youtube.com"}`. El modelo garantiza que el nombre de la aplicación sea una palabra que el usuario haya escrito.
- Cambio de tema o fondo de pantalla: "tokyo night" produce `["theme","set","Tokyo Night"]` y "change the background to sunset.jpg" produce `["theme","bg","set","sunset.jpg"]`. La lista de temas y fuentes se inyecta en el prompt desde la máquina, por lo que el modelo elige entre lo instalado.
- Programación de recordatorios: "remind me in 10 min to call mom" devuelve `["reminder","10","call mom"]`, donde el mensaje debe ser una secuencia de palabras de la petición original, lo que evita invenciones.
- Ajuste de parámetros del sistema: "increase the mouse speed by 50%" se convierte en `{"set":"input.sensitivity","to":"up 50%"}`, cubriendo 61 ajustes de Hyprland y escritorio.
- Automatización de tareas de mantenimiento del escritorio: instalación o eliminación de aplicaciones listadas, capturas de pantalla, control de volumen, brillo, luz nocturna, Bluetooth y perfiles de energía, todo mediante una frase en inglés.
- Integración en el plugin de Omarchy: el comando `omarchy plugin add https://github.com/itsthecsguy/omarchy-makase --enable` instala Makase y descarga automáticamente este modelo, sin intervención manual del usuario.
- Desarrollo de asistentes de escritorio especializados: sirve como referencia de cómo un modelo de 135M con fine-tune completo y decodificación con gramática puede resolver una tarea de dominio acotado con alta precisión en CPU.

## Benchmarks y rendimiento

Los datos de la model card corresponden a evaluaciones realizadas a través del binario real de Makase en Q4_K_M, con la gramática activada. Una fila cuenta como correcta solo si la respuesta completa coincide. Las columnas comparan el modelo de 105 MB (este modelo), el de 153 MB (Makase 0.3.0, LFM2.5-230M-Base) y el de 343 MB (Makase 0.1 y 0.2, Qwen3.5-0.8B con vocabulario recortado).

| Test | Filas | 105 MB | 153 MB | 343 MB |
|---|---|---|---|---|
| Quinto conjunto manuscrito | 140 | 100% | 99,3% | 98,6% |
| Cuarto conjunto manuscrito | 131 | 97,7% | 99,2% | 98,5% |
| Tercer conjunto manuscrito | 114 | 97,4% | 95,6% | 94,7% |
| Segundo conjunto manuscrito | 176 | 98,9% | 98,9% | 98,3% |
| Primer conjunto manuscrito | 191 | 97,4% | 97,9% | 97,4% |
| Todos los cinco conjuntos | 752 | 739 correctas | 739 correctas | 734 correctas |
| Nombres no vistos | 420 | 100% | 100% | 98,3% |
| Filas generadas reservadas | 600 | 99,5% | 99,5% | 99,3% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo Q4_K_M de 105 MB cabe en memoria RAM y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con al menos 1 GB de VRAM puede alojarlo.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (previa importación del GGUF), y cualquier runtime compatible con GGUF. El binario de Makase lo carga directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (135M parámetros, Q4_K_M), se espera latencia de milisegundos en CPU, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Makase 135M (este) | 135M (530,9M en safetensors del base) | No disponible | Apache 2.0 | GGUF Q4_K_M (105 MB) | Comandos de escritorio Omarchy |
| Makase 230M (0.3.0) | 230M | No disponible | LFM Open License v1.0 | GGUF Q4_K_M (153 MB) | Comandos de escritorio Omarchy |
| Makase 0.8B (0.1 y 0.2) | 0,8B | 32k (según nombre del archivo) | Apache 2.0 | GGUF Q4_K_M (343 MB) | Comandos de escritorio Omarchy |
| SmolLM2-135M (base) | 135M | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo generalista de texto |

La comparativa se limita a los modelos del mismo proyecto, ya que no se dispone de información sobre alternativas externas especializadas en comandos de escritorio Linux. Frente a su modelo base SmolLM2-135M, Makase 135M está fine-tuneado para una tarea concreta y no es adecuado para generación de texto general.

## Limitaciones y advertencias

- No es un modelo conversacional: responde siempre con una a tres líneas de acciones y no mantiene diálogo multi-turno.
- Solo soporta inglés; no se ha entrenado para otros idiomas.
- Su dominio está limitado a Omarchy, Hyprland y los 62 comandos, 214 entradas de menú y 61 ajustes definidos; cualquier petición fuera de ese alcance devuelve un `handoff`.
- Sin la gramática de decodificación activada, el modelo puede escribir mal nombres que nunca ha visto, según advierte la model card.
- Riesgo de alucinación en nombres de aplicaciones, URLs o mensajes de recordatorio si no se aplica la restricción gramatical que exige que provengan de las palabras del usuario.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del ecosistema Omarchy y de su binario para funcionar correctamente.
- El archivo de 153 MB (Makase 230M) tiene licencia LFM Open License v1.0, distinta de Apache 2.0; hay que verificar compatibilidad si se reutiliza.
- No se han publicado datos sobre sesgos, contexto máximo ni comportamiento fuera de distribución más allá de los conjuntos de prueba internos.
- El modelo fue creado en diciembre de 2026 según los metadatos, con actualizaciones posteriores; las versiones antiguas se conservan por compatibilidad con binarios ya publicados.

## Enlaces

- Hugging Face: https://huggingface.co/thecsguy/makase-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Modelo Makase v2 (64 MB, Makase 0.4): https://huggingface.co/thecsguy/makase-v2-GGUF
- Repositorio del proyecto Makase: https://github.com/itsthecsguy/makase
- Plugin de Omarchy: https://github.com/itsthecsguy/omarchy-makase
