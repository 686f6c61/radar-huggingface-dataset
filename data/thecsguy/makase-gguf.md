# thecsguy/makase-GGUF

## Resumen

Makase 0.8B es un modelo de lenguaje especializado en la conversión de instrucciones en lenguaje natural a acciones estructuradas para el escritorio Linux Omarchy (basado en Hyprland). Lo desarrolla thecsguy y se distribuye como cuantización GGUF para llama.cpp. Deriva de Qwen/Qwen3.5-0.8B mediante un ajuste fino completo sobre aproximadamente 121.000 ejemplos, seguido de una reducción del vocabulario de 248.320 a 32.000 tokens y una cuantización Q4_K_M.

No es un modelo conversacional: su única función es responder con una a tres líneas cortas en formato JSON o lista, correspondientes a comandos `omarchy`, atajos de teclado (`bind`), cambios de ajustes (`set`), programas de inicio (`start`), preguntas de aclaración (`ask`) o derivaciones (`handoff`). Cubre 62 reglas de comando `omarchy`, 214 entradas del menú Omarchy y 61 ajustes de Hyprland y del escritorio.

El modelo resulta relevante por su enfoque extremo de especialización: un modelo de 530 millones de parámetros con vocabulario reducido que cabe en 343 MB y se ejecuta en CPU, diseñado para integrarse en un plugin de escritorio con decodificación restringida por gramática. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B) |
| Parametros totales | 530.881.344 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de 530 millones de parámetros. Se realizó un ajuste fino completo de todos los pesos sobre aproximadamente 121.000 ejemplos, seguido de una reducción del vocabulario de 248.320 a 32.000 tokens y una cuantización final a Q4_K_M. El resultado son dos artefactos: el modelo actual de 343 MB con vocabulario reducido y un modelo previo de 535 MB sin reducción, conservado para comparación.

El entrenamiento se orientó a una tarea única: mapear peticiones en lenguaje natural a un conjunto cerrado de acciones. La decodificación se realiza bajo una gramática construida a partir de la lista de permitidos del binario, los temas y fuentes instalados en la máquina y las palabras de la propia petición del usuario. Esta restricción gramatical es parte esencial del sistema: sin ella, el modelo puede escribir mal nombres que nunca ha visto. Las puntuaciones publicadas se midieron siempre con la gramática activada.

## Capacidades

- Generación de acciones estructuradas en formato JSON o lista a partir de instrucciones en lenguaje natural.
- Mapeo a comandos `omarchy` (62 reglas), entradas del menú Omarchy (214) y ajustes de Hyprland y escritorio (61).
- Creación de atajos de teclado (`bind`) con teclas y un destino: aplicación, tecla, una de 58 acciones de ventana o un comando permitido.
- Modificación de ajustes (`set`) con valores exactos, cambios relativos o restauración de valores por defecto.
- Configuración de programas de inicio de sesión (`start`).
- Preguntas de aclaración (`ask`) seleccionadas entre 27 frases fijas cuando falta un detalle.
- Derivación (`handoff`) con uno de 8 motivos cuando la petición queda fuera del alcance del modelo.
- Manejo de hasta tres cambios por petición, con una línea de respuesta por cambio.
- Copia fiable de nombres no vistos (nombres de paquetes Debian, por ejemplo) gracias a la reducción de vocabulario y a la gramática.
- No soporta tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Plugin de escritorio Omarchy: el caso de uso nativo. El binario `makase` construye el prompt con los temas y fuentes instalados, invoca el modelo y decodifica bajo gramática para producir la acción que el escritorio ejecuta.
- Configuración de atajos de teclado: el usuario escribe "super shift y abre youtube" y el modelo devuelve `{"bind":"SUPER + SHIFT + Y","label":"YouTube","webapp":"https://youtube.com"}`, que el gestor de ventanas aplica directamente.
- Ajuste de parámetros del sistema: instrucciones como "aumenta la velocidad del ratón un 50%" se traducen a `{"set":"input.sensitivity","to":"up 50%"}`, evitando que el usuario edite archivos de configuración de Hyprland a mano.
- Gestión de temas y fondos: "cambia el fondo a sunset.jpg" produce `["theme","bg","set","sunset.jpg"]`, con validación del nombre de archivo contra las palabras de la petición.
- Recordatorios rápidos: "recuérdame en 10 min llamar a mamá" se convierte en `["reminder","10","call mom"]`, con el mensaje restringido a una secuencia de palabras de la petición.
- Lanzamiento de aplicaciones al inicio: "inicia slack" genera `{"start":"slack"}`, integrable en el arranque de sesión del escritorio.
- Asistente de configuración para usuarios noveles: el modelo responde con `ask` cuando falta un detalle (por ejemplo, qué tema aplicar), guiando al usuario mediante preguntas fijas en lugar de fallar silenciosamente.
- Filtrado de peticiones fuera de alcance: ante solicitudes no soportadas, devuelve `handoff` con un motivo concreto, lo que permite al frontend mostrar un mensaje claro en lugar de una acción errónea.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos a través del binario real con gramática activada. Una fila cuenta solo si la respuesta completa coincide.

| Test | Filas | 343 MB | 535 MB | Notas |
|---|---|---|---|---|
| Quinto | 140 | 98,6% | 99,3% | Nunca usado en ajuste |
| Cuarto | 131 | 98,5% | 97,7% | Fallos orientaron una ronda de datos |
| Tercero | 114 | 94,7% | 95,6% | Fallos orientaron dos rondas |
| Segundo | 176 | 98,3% | 98,3% | Fallos orientaron tres rondas |
| Primero | 191 | 97,4% | 97,4% | Fallos orientaron cuatro rondas |
| Todos los cinco | 752 | 734 aciertos | 735 aciertos | |
| Nombres no vistos | 420 | 98,3% | 95,7% | Prueba de la reducción de vocabulario |
| Filas generadas retenidas | 600 | 99,3% | 99,3% | |

El autor advierte que los cuatro primeros tests manuales están sesgados al alza porque sus fallos se usaron para escribir datos de entrenamiento del mismo tipo de petición. El quinto test, con 140 filas, tiene un intervalo de confianza del 95% de aproximadamente 95% a 99,6%. La diferencia entre ambos modelos es de una fila sobre 752 peticiones, menor que la variación entre dos ejecuciones de entrenamiento sobre los mismos datos. En la prueba de nombres no vistos, el modelo de 535 MB estropea u omite el nombre en 6 filas; el de 343 MB, en ninguna.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo Q4_K_M de 343 MB se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier GPU con soporte llama.cpp puede acelerar la inferencia, pero el modelo está diseñado para CPU.
- Cabe en cualquier equipo consumer, incluidos sistemas con poca memoria; el peso del archivo es de 343 MB (535 MB en la variante sin reducción de vocabulario).
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el binario `makase` gestiona la descarga e inferencia. No se documentan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño y la ejecución en CPU sugieren latencias bajas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Makase 0.8B (343 MB) | 530.881.344 | No disponible | Apache 2.0 | Especializado en acciones de escritorio Omarchy |
| Qwen3.5-0.8B (base) | 530.881.344 | No disponible | No disponible | Modelo generalista de texto |
| Makase 0.8B (535 MB) | 530.881.344 | No disponible | Apache 2.0 | Variante sin reducción de vocabulario, conservada para comparación |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (asistentes de configuración de escritorio) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: responde únicamente con una a tres líneas de acción; cualquier otro tipo de petición recibe un `handoff`.
- Depende críticamente de la gramática de decodificación: sin ella puede escribir mal nombres que nunca ha visto. El autor lo advierte explícitamente.
- Solo soporta inglés.
- Limitado a tres cambios por petición; cuatro o más reciben el `handoff` "Makase makes up to three changes at a time".
- Alcance cerrado: únicamente cubre las 62 reglas de comando, 214 entradas de menú y 61 ajustes documentados; el resto queda fuera.
- Sesgo de evaluación: los cuatro primeros tests manuales están contaminados por el proceso de entrenamiento; el autor reconoce que sus puntuaciones son optimistas.
- Riesgo de confusión entre aplicación de escritorio y programa de terminal en nombres no vistos (7 fallos del modelo de 343 MB en la prueba de nombres no vistos).
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3.5-0.8B debe verificarse por separado.
- Para producción: requiere el binario `makase` o una implementación equivalente que construya el prompt exacto y aplique la gramática; el uso del GGUF de forma aislada degrada la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thecsguy/makase-GGUF
- Repositorio del proyecto Makase: https://github.com/itsthecsguy/makase
- Plugin de Omarchy: https://github.com/itsthecsguy/omarchy-makase
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
