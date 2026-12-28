# stein-robotics/prefix-assembly-languages

## Resumen

`stein-robotics/prefix-assembly-languages` es un repositorio de investigación publicado por Stein Robotics (Mike Fink) que contiene dos vocabularios de *prefix-tuning* aprendidos para SmolLM2-135M-Instruct. No se trata de un modelo entrenado de forma convencional: no se ha ajustado ninguno de los pesos del modelo base, sino que se han aprendido parámetros de prefijo (claves y valores por capa de atención) que codifican un lenguaje de ensamblador y un controlador de reglas discretas. Un ensamblador propio traduce el programa a claves y valores en cada capa.

El primero de los prefijos, `machine`, implementa una máquina de registros con acarreo y memoria indexada (32 instrucciones más 8 posiciones compartidas); el segundo, `controller`, implementa reglas de retroalimentación discreta (25 reglas más 8 posiciones compartidas). Ambos compilan sumando los vectores de los campos nombrados a una base compartida, lo que permite construir programas mediante aritmética de vectores en lugar de texto generado.

La relevancia de este lanzamiento es metodológica: demuestra que un modelo de lenguaje de 135 millones de parámetros puede ejecutar programas estructurados cuando se le inyectan representaciones de programa en forma de prefijos de atención, sin modificar sus pesos. El repositorio se actualizó el 27 de diciembre de 2026 con un segundo estudio (`atari/`) que extiende la técnica a SmolVLM-256M-Instruct para jugar a Freeway, Pong y Skiing desde la pantalla del juego. Es material orientado a investigación sobre representación y ejecución de programas, no un modelo listo para producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Prefix-tuning sobre transformer (SmolLM2-135M-Instruct) y SmolVLM-256M-Instruct; 30 capas con 192 coordenadas por canal (clave y valor) |
| Parámetros totales | No disponible (los archivos contienen únicamente parámetros de prefijo, no pesos del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (tensores safetensors en unidades de las escalas iniciales de clave y valor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (prefijos) + `json` (configuración y orden del vocabulario) |

Tamaño del repositorio: 0,1 GB. Tensores descritos: `B` (1 × 2 × 30 × 192, base compartida), `C` (2 × 30 × 8 × 192, posiciones compartidas de ejecución), `E` (15 o 66 × 2 × 30 × 192, filas de primitivas nombradas) y `A` (32 × 2 × 30 × 192, direcciones de máquina).

## Arquitectura y entrenamiento

La técnica es *prefix-tuning* puro sobre SmolLM2-135M-Instruct (revisión del checkpoint `12fd25f77366fa6b3b4b768ec3050bf629380bac`). En lugar de texto, el programa se representa como una suma de vectores: una base compartida (`B`), posiciones de ejecución compartidas (`C`) y filas por primitiva (`E`), más una fila de dirección (`A`) en el caso de la máquina. Los prefijos se inyectan como claves y valores en las 30 capas de atención, usando las escalas derivadas del modelo y los arrays iniciales de la implementación asociada. Para el controlador, las filas de condiciones se enmascaran a claves y las de acciones a valores; para la máquina se incluyen ambos canales y se añade la fila de dirección.

El entrenamiento se realizó por actualizaciones iterativas sobre páginas generadas: 1.600 actualizaciones de máquina de registros y 1.200 de memoria, con 1.000 actualizaciones para el controlador; cada actualización usó 24 páginas generadas. El prefijo `machine` liberado acumula 3.500 actualizaciones totales. El prefijo `controller` se validó frente a la referencia sobre 29.622 acciones simuladas, incluyendo programas deliberadamente desestabilizadores. Los prefijos son específicos del checkpoint, tokenizador, texto de inicialización y formato de ejecución, y deben usarse por separado (controlador y máquina no se combinan).

## Capacidades

- Ejecución de programas de ensamblador sobre una máquina de registros con acarreo y memoria indexada (32 instrucciones, 8 posiciones compartidas).
- Evaluación de reglas de control de retroalimentación discreta (25 reglas, 8 posiciones compartidas), con lecturas actuales que seleccionan la regla.
- Compilación de programas mediante aritmética de vectores en el espacio de prefijos, sin generación de texto intermedia.
- Suma de diez dígitos con estado generado reenviado cada ocho ciclos (29 de 30 sumas correctas en el prefijo liberado).
- Trazas completas de multiplicación de la cifra de unidades en una generación ininterrumpida (10 de 20 trazas exactas en el prefijo liberado; 20 de 20 en una máquina extendida entrenada con 500 actualizaciones adicionales, fuera de esta versión).
- Extensión multimodal en la carpeta `atari/`: un único conjunto de vectores permite a SmolVLM-256M-Instruct ejecutar programas para Freeway, Pong y Skiing a partir de la pantalla del juego.
- No soporta *tool calling*, agentes generales ni capacidades multilingües de propósito general; no es un modelo de chat.

## Casos de uso

- Investigación en representación de programas: el repositorio permite reproducir y extender el experimento de compilar programas de ensamblador a prefijos de atención, midiendo cuánta estructura puede inyectarse en un transformer de 135M sin tocar sus pesos.
- Estudio de controladores simbólicos embebidos en LLM: sirve para comparar controladores entrenados por prefijos frente a intérpretes entrenados para listados de texto en tareas de simulación con reglas discrecionales.
- Banco de pruebas de aritmética de vectores: la suma y multiplicación de dígitos con trazas completas es un banco reproducible para evaluar la fidelidad de ejecución de una máquina de registros.
- Base para *neuro-symbolic agents*: el prefijo `machine` puede servir como sustrato de ejecución de instrucciones dentro de un sistema mayor que decida qué programa ensamblar, siempre que se respete la dependencia del checkpoint fijo.
- Extensión a visión y videojuegos: la carpeta `atari/` demuestra un caso concreto de ejecución de programas desde imágenes, útil para investigar control de políticas a partir de píxeles con modelos pequeños.
- Docencia y reproducción: al publicar los tensores, JSON, ejemplos y evidencias (`evidence/one_page_m2.json`, `evidence/prog_op_1.json`), permite reproducir las cifras del artículo y analizar el formato de los prefijos en un curso de investigación.
- Auditoría de evaluación: las evidencias de resultados permiten verificar qué checkpoint produjo cada cifra y detectar diferencias entre el prefijo liberado y el extendido.

## Benchmarks y rendimiento

| Prefijo | Tarea | Modo de ejecución | Resultado |
|---|---|---|---|
| Máquina liberada | Suma de diez dígitos | El arnés reenvía el estado generado cada ocho ciclos | 29 de 30 sumas correctas |
| Máquina liberada | Multiplicación, cifra de unidades | Una generación ininterrumpida | 10 de 20 trazas exactas |
| Máquina extendida (fuera de esta versión) | Multiplicación, cifra de unidades | Una generación ininterrumpida | 20 de 20 trazas exactas |

El controlador liberado coincidió con la referencia en 29.622 acciones simuladas. La prueba de multiplicación puntúa cada instrucción hasta el halt y el arnés fija los límites de generación con trazas de referencia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- Modelo base: SmolLM2-135M-Instruct, lo que sitúa la inferencia en el orden de cientos de megabytes y permite ejecutarla en CPU; la carpeta `atari/` usa SmolVLM-256M-Instruct.
- VRAM estimada: no disponible en la documentación; por el tamaño del base (135M y 256M de parámetros) es viable en GPU de consumo e incluso en CPU, como indican los ejemplos con `--cpu`.
- GPU recomendadas: no especificadas; cualquier GPU de consumo reciente es suficiente para el modelo base, aunque el cuello de botella real es el ensamblador de prefijos.
- Despliegue: la model card advierte de que cargar el modelo base con una pipeline estándar de generación de texto no aplica los prefijos. Es necesario usar el ensamblador propio y la implementación de referencia del repositorio de GitHub (`Stein-Robotics/prefix-assembly-languages`). No se mencionan compatibilidades con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: los prefijos están atados al checkpoint, tokenizador, texto de inicialización y formato de ejecución, por lo que un cambio de revisión del base invalida el prefijo.

## Comparativa con modelos similares

| Modelo o enfoque | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prefix assembly languages (este repositorio) | Prefijos sobre 135M (SmolLM2) y 256M (SmolVLM, Atari) | No disponible | 29/30 sumas de diez dígitos; 10/20 trazas exactas de multiplicación | Apache 2.0 | Público en Hugging Face y GitHub |
| SmolLM2-135M-Instruct (base) | 135M | No disponible | No ejecuta programas de ensamblador sin el prefijo | Apache 2.0 | Hugging Face |
| SmolVLM-256M-Instruct (base) | 256M | No disponible | No apropiado por sí solo para este formato de programa | Apache 2.0 | Hugging Face |
| Intérpretes separados por texto del artículo | No disponible | No disponible | Evaluados en el paper para listados de texto | No disponible | No disponible en este release |

No hay alternativas directamente comparables publicadas en este repositorio; los bases del mismo tamaño son los únicos modelos contrastables, y no resuelven la tarea de ejecución de programas sin los prefijos.

## Limitaciones y advertencias

- Los resultados son de desarrollo para tareas estructuradas: combinaciones de primitivas no vistas y trazas más largas pueden fallar.
- El prefijo liberado de máquina no es el checkpoint extendido que logra 20/20 en multiplicación; esa mejora está fuera de esta versión.
- Los controladores solo se evaluaron en simulación; no se ha evaluado el sistema como controlador para razonamiento abstracto.
- El ensamblador es específico: no se puede usar con `AutoModelForCausalLM` y generación de texto estándar; requiere la implementación asociada.
- Los prefijos son invariantes al checkpoint, tokenizador, texto de inicialización y formato de ejecución; cualquier cambio invalida el prefijo.
- Controlador y máquina no se usan juntos; están concebidos como dos vocabularios separados.
- Las instrucciones de categorías de palabras, scripts dependientes de estado y experimentos de visión del artículo usan vocabularios distintos a los publicados aquí.
- Riesgo de sesgo: al ser un modelo derivado de SmolLM2 con datos en inglés y un uso estrictamente simbólico, no se han publicado evaluaciones de sesgo ni de robustez fuera de las tareas descritas.
- La licencia Apache 2.0 permite uso comercial de los prefijos y su configuración; el modelo base también es Apache 2.0, pero el análisis de uso comercial de los programas ensamblados corresponde al usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stein-robotics/prefix-assembly-languages
- Carpeta Atari: https://huggingface.co/stein-robotics/prefix-assembly-languages/tree/main/atari
- README de Atari: https://huggingface.co/stein-robotics/prefix-assembly-languages/blob/main/atari/README.md
- Artículo Prefix Assembly Languages: https://steinrobotics.no/research/prefix-assembly/
- Artículo One Prefix Assembly Language for Three Atari Games: https://steinrobotics.no/research/pal-atari/
- Repositorio de GitHub con instalación y ejemplos: https://github.com/Stein-Robotics/prefix-assembly-languages
- Evidencia del prefijo liberado: https://github.com/Stein-Robotics/prefix-assembly-languages/blob/main/evidence/one_page_m2.json
- Evidencia del prefijo extendido: https://github.com/Stein-Robotics/prefix-assembly-languages/blob/main/evidence/prog_op_1.json
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo base SmolVLM-256M-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
