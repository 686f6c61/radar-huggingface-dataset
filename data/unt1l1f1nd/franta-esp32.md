# Unt1l1f1nd/franta-esp32

## Resumen

Franta es un modelo de lenguaje extremadamente pequeno (4 millones de parametros) disenado para ejecutarse directamente sobre un microcontrolador ESP32-S3, sin conexion a la nube. Lo desarrolla Unt1l1f1nd como parte del proyecto "AI in your hand", un entorno de experimentacion con modelos de lenguaje en chips de bajo coste (en torno a 10 dolares). El modelo vive dentro de un pequeno robot con ruedas: el usuario escribe una frase y el modelo genera un programa corto que el propio chip interpreta para hacer que el coche se mueva, pite, salude o escriba en su pantalla.

La relevancia del proyecto es conceptual y practica: demuestra que un transformer diminuto puede resolver una tarea concreta de generacion de codigo (texto a programa) en hardware con recursos ínfimos, sin GPU ni servidor. Existen dos variantes, checo (`cs/`) e ingles (`en/`), siendo la checa la mas pulida segun el autor; la inglesa acierta 45 de 60 frases de validacion retenidas.

El modelo incorpora una innovacion curiosa: ademas de tokens de texto, acepta nueve entradas no verbales (estados como `angry`, `caution`, `tired`) que se suman como numeros al flujo residual del transformer, de modo que la misma frase puede producir un programa distinto segun el estado emocional simulado del robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tiny language model; detalles de capas y dimension no disponibles) |
| Parametros totales | 4 millones (4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (orientado a ejecucion on-device en ESP32-S3) |
| Idiomas soportados | checo (cs), ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB; se menciona un checkpoint `franta.pt` para la variante inglesa) |

## Arquitectura y entrenamiento

Franta es un transformer de 4 millones de parametros pensado para inferencia en un ESP32-S3. La model card no detalla el numero de capas, dimension del modelo, cabezas de atencion ni la longitud de contexto, por lo que esos datos figuran como no disponibles. La innovacion arquitectonica destacada es la inyeccion de nueve entradas no verbales (estados como `angry`, `caution`, `tired`) que se suman como valores numericos al flujo residual del modelo, permitiendo condicionar la generacion sin usar tokens de texto.

El entrenamiento se orienta a una tarea muy acotada: mapear una frase en lenguaje natural a un programa corto ejecutable por el robot (por ejemplo, `move(60, 0, 0)`, `while distance() > 10:`, `wait(20)`, `stop()`). No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La variante inglesa incluye un checkpoint de entrenamiento (`franta.pt`) pensado para reentrenar o ensenar nuevas habilidades al modelo.

## Capacidades

- Generacion de texto a programa: traduce instrucciones en lenguaje natural a pequenos scripts ejecutables por el robot.
- Generacion de texto breve: responde a preguntas simples con frases muy cortas (por ejemplo, "oni jsou velci.").
- Condicionamiento por estados no verbales: nueve entradas numericas (`angry`, `caution`, `tired`, etc.) modifican la salida del modelo.
- Ejecucion on-device: inferencia integra en el microcontrolador ESP32-S3, sin nube.
- Multilinguee limitado: checo e ingles, en variantes separadas.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Robot educativo de bajo coste: el modelo permite que un coche robot ejecute ordenes en lenguaje natural sobre un chip de 10 dolares, ideal para talleres y docencia en sistemas embebidos.
- Demostracion de IA on-device: sirve para ilustrar inferencia de un transformer sin GPU ni conectividad, util en charlas y material divulgativo.
- Prototipado de interfaces voz/texto a accion: base para experimentar con pipelines que convierten instrucciones en comandos de actuadores.
- Investigacion en modelos ultra pequenos: plataforma para estudiar cuantizacion extrema, poda y entrenamiento de transformers de pocos millones de parametros.
- Control de estado afectivo simulado: las nueve entradas no verbales permiten explorar como condicionar la conducta de un robot segun su "estado" sin cambiar el texto de entrada.
- Reentrenamiento y extension: el checkpoint `franta.pt` de la variante inglesa permite ensenar nuevas habilidades o adaptar el modelo a otros dominios de comandos.
- Educacion en generacion de codigo: ejemplo tangible de un modelo texto-a-programa en un entorno fisico y observable.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es cualitativa: la variante inglesa acierta 45 de 60 frases de validacion retenidas (75 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Frases de validacion retenidas correctas (variante inglesa) | 45 de 60 (75 %) |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no disponible |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en un microcontrolador ESP32-S3, no en GPU.
- Hardware objetivo: placa ESP32-S3 (chip de bajo coste, en torno a 10 dolares).
- GPU recomendadas: no aplica para inferencia; para reentrenamiento no se especifican requisitos.
- Compatibilidad con GPU de consumo: no aplica al despliegue objetivo (on-device).
- Despliegue: runtime `slvDev/esp32-ai` (MIT); flasheo mediante `SPEAK=cs ./flash.sh` (checo) o `./flash.sh` (ingles) y comunicacion con `python talk.py`, segun el repositorio `esp32-robot`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada. A continuacion se contrastan caracteristicas estructurales con alternativas conocidas de la categoria de modelos diminutos on-device; los datos de rendimiento de Franta no estan publicados, por lo que la comparacion es solo estructural.

| Modelo | Parametros | Contexto | Licencia | Despliegue objetivo |
|---|---|---|---|---|
| Franta (Unt1l1f1nd) | 4M | no disponible | MIT | ESP32-S3 on-device |
| TinyStories-style models | ~1M-10M | variable | variable | CPU/microcontrolador |
| Modelos LLM de borde (p. ej. sub-1B) | 100M-1B | varios miles de tokens | variable | movil/edge |
| Modelos en la nube de referencia | miles de millones | decenas de miles de tokens | propietaria | servidor |

La comparacion de rendimiento con alternativas concretas figura como no disponible.

## Limitaciones y advertencias

- Capacidad muy restringida: 4M de parametros y entrenamiento para una tarea acotada (texto a programa del robot); no es un modelo de proposito general.
- Riesgo de alucinacion y de generar programas invalidos o inseguros para el hardware.
- Idiomas limitados a checo e ingles; el castellano no esta soportado.
- Longitud de contexto y detalles de arquitectura no documentados, lo que dificulta evaluar su robustez.
- La variante checa es la mas madura; la inglesa solo alcanza 45/60 en validacion.
- Sin datos publicados de benchmarks, sesgos ni evaluaciones de seguridad.
- Uso comercial permitido por licencia MIT, pero sin garantias de calidad ni soporte; verificar el comportamiento del robot en entornos fisicos reales.
- Depende de hardware y runtime especificos (ESP32-S3 y `slvDev/esp32-ai`); la portabilidad a otras plataformas no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Unt1l1f1nd/franta-esp32
- Proyecto "AI in your hand": https://moudrkat.github.io/ai-in-your-hand/
- Repositorio del robot ESP32: https://github.com/moudrkat/esp32-robot
- Runtime de inferencia en ESP32: https://github.com/slvDev/esp32-ai
- Foto del robot: https://moudrkat.github.io/ai-in-your-hand/assets/photos/franta-front.jpg
