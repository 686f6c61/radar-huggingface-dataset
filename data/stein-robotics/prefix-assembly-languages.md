# stein-robotics/prefix-assembly-languages

## Resumen

`stein-robotics/prefix-assembly-languages` es un repositorio de investigación de Stein Robotics (firmado por Mike Fink) que contiene dos vocabularios aprendidos de *prefix-tuning* para SmolLM2-135M-Instruct. No es un modelo entrenado al uso: los ficheros solo almacenan parámetros de prefijo (claves y valores por capa de atención) y no se ha ajustado ningún peso de SmolLM2. El objetivo es estudiar la representación y ejecución de programas directamente en el espacio latente de atención del modelo base.

Las dos variantes implementan estructuras de programa distintas: "machine", una máquina de registros con acarreo y memoria indexada en la que el modelo escribe el contador de programa, y "controller", un conjunto de reglas de realimentación discreta en las que dos condiciones de entrada y una fuerza determinan la acción. Ambas se componen sumando vectores de campo a una base compartida mediante un ensamblador propio que convierte el programa en claves y valores en cada una de las 30 capas del transformer.

Es relevante ahora porque explora una vía alternativa al prompting y al fine-tuning para controlar modelos pequeños: inyectar programas estructurados en la atención con prefijos de unos pocos cientos de posiciones y 135 millones de parámetros congelados, con resultados verificables en tareas aritméticas (suma de diez dígitos y multiplicación de unidades).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prefix-tuning sobre transformer decoder (SmolLM2-135M-Instruct), 30 capas, 192 coordenadas por canal y capa |
| Parametros totales | No disponible (los ficheros contienen solo parámetros de prefijo; no se publica el recuento de tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (prefijos de 8 + 25 posiciones en controller y 8 + 32 en machine) |
| Tipos de cuantizacion | No disponible (tensores en safetensors; el modelo base admite las cuantizaciones habituales de SmolLM2) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (prefijos y JSON); el modelo base se distribuye aparte |
| Formato de pesos | `safetensors` (`controller.safetensors`, `machine.safetensors`) con configuración en `controller.json` y `machine.json` |

## Arquitectura y entrenamiento

El repositorio no entrena el modelo base: entrena dos vocabularios de prefijo que se añaden a las claves y valores de las 30 capas de SmolLM2-135M-Instruct (192 coordenadas por canal y capa). Los tensores se organizan como una base compartida B (1 × 2 × 30 × 192), posiciones de ejecución compartidas C (2 × 30 × 8 × 192), filas de primitivas nombradas E (15 o 66 filas según el vocabulario) y, solo en la máquina, direcciones A (32 × 2 × 30 × 192). Los valores se almacenan como desplazamientos en unidades de las escalas iniciales de clave y valor. En el controller, las filas de condición se aplican al canal de claves y las de acción al de valores; en la máquina se usan ambos canales y se suma la fila de dirección.

El entrenamiento se realizó con actualizaciones iterativas: 1.600 actualizaciones de máquina de registros y 1.200 de memoria hasta una etapa final de 700 pasos, y 1.000 actualizaciones para el controller, usando 24 páginas generadas por actualización. La versión publicada de la máquina corresponde a 3.500 actualizaciones; el ejemplo 7 × 3 del artículo emplea un checkpoint separado con 500 actualizaciones adicionales, ejemplos de ejecución más largos y un filtro de entrenamiento revisado, que no forma parte de esta release. Los prefijos están ligados a la revisión concreta del checkpoint base (`12fd25f77366fa6b3b4b768ec3050bf629380bac`), al tokenizador, al texto de inicialización y al formato de ejecución.

## Capacidades

- Ejecución de programas de máquina de registros con acarreo y memoria indexada: el modelo emite el contador de programa que determina la siguiente instrucción a buscar.
- Ejecución de reglas de control de realimentación discreta: dos condiciones de entrada y una fuerza seleccionan la regla aplicada.
- Aritmética estructurada: suma de diez dígitos con arrastre de estado generado cada ocho ciclos y multiplicación del dígito de las unidades en una única generación ininterrumpida.
- Composición de programas por suma de vectores de campo sobre una base compartida (ensamblador propio que genera claves y valores por capa).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no evaluado; el modelo base es de 135M y los prefijos están orientados a tareas estructuradas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Investigación en representación de programas: usar `machine.safetensors` como caso de estudio de cómo un transformer de 135M puede alojar un contador de programa en sus claves y valores de atención, sin modificar pesos.
- Enseñanza de arquitecturas de control: el vocabulario `controller` permite reproducir en CPU reglas de realimentación (condición, condición, fuerza) y comparar la ejecución simulada con la del modelo.
- Validación de pipelines de prefix-tuning: servir de referencia reproducible para medir el efecto de sumar desplazamientos de prefijo frente a fine-tuning completo en un modelo pequeño.
- Prototipado de intérpretes de bajo coste: ejecutar trazas aritméticas cortas (sumas de diez dígitos) en CPU con un modelo de 135M, útil en entornos sin GPU.
- Experimentos de robustez: la model card documenta pruebas del controller frente a programas deliberadamente desestabilizadores sobre 29.622 acciones simuladas, lo que permite reproducir análisis de fallos.
- Línea base para comparativas de control latente: contrastar la ejecución por prefijos con prompting en lenguaje natural o con checkpoints de intérpretes para listados de texto, que el artículo evalúa por separado.

## Benchmarks y rendimiento

| Prefijo | Tarea | Ejecución | Resultado |
|---|---|---|---|
| Machine publicado (3.500 actualizaciones) | Suma de diez dígitos | El arnés arrastra el estado generado cada ocho ciclos | 29 de 30 sumas correctas |
| Machine publicado | Multiplicación, dígito de las unidades | Una generación ininterrumpida | 10 de 20 trazas exactas |
| Machine extendido (checkpoint separado, fuera de la release) | Multiplicación, dígito de las unidades | Una generación ininterrumpida | 20 de 20 trazas exactas |
| Controller publicado | Reglas de realimentación discreta (simulación) | Simulación de referencia | Coincidencia en 29.622 acciones simuladas |

La prueba de multiplicación puntúa cada instrucción hasta la parada; el arnés fija los límites de generación con trazas de referencia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 135M parámetros; en fp16 ocupa del orden de 0,3 GB de pesos y en cuantización de 4 bits por debajo de 0,1 GB. Los prefijos añaden tensores de tamaño reducido (30 capas × 192 coordenadas × 2 canales, más filas de primitivas y direcciones).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4090) es sobrada. Los ejemplos oficiales se ejecutan con `--cpu`.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: los prefijos requieren el ensamblador y el código del repositorio de GitHub; no funcionan con un pipeline estándar de generación de texto de Hugging Face. El despliegue de los prefijos con vLLM, llama.cpp, Ollama o TGI no está soportado ni documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stein-robotics/prefix-assembly-languages | Base de 135M + prefijos | No disponible (8 + 25 / 8 + 32 posiciones de prefijo) | Prefix-tuning para ejecución de programas | Apache 2.0 | Hugging Face + GitHub |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | No disponible en la información proporcionada | Modelo instructivo generalista | No disponible en la información proporcionada | Hugging Face |
| Prefijos de intérpretes para listados de texto (artículo) | Base de 135M + prefijos | No disponible | Intérpretes separados entrenados para listados de texto | No disponible | No incluidos en esta release |

No se dispone de otros modelos comparables de la misma categoría (prefix-tuning para ejecución de programas) en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros contienen solo parámetros de prefijo: cargar el modelo base con un pipeline estándar de generación de texto no aplica los prefijos y produce resultados sin sentido para estas tareas.
- Los prefijos están ligados a la revisión exacta del checkpoint base (`12fd25f77366fa6b3b4b768ec3050bf629380bac`), al tokenizador, al texto de inicialización y al formato de ejecución; cambios en cualquiera de ellos invalidan el comportamiento.
- Controller y machine se usan por separado; no son intercambiables.
- Los resultados son de desarrollo para tareas estructuradas: combinaciones de primitivas no vistas y trazas más largas pueden fallar.
- Las instrucciones de categorías de palabras, los scripts dependientes de estado y los experimentos de visión del artículo usan vocabularios separados que no están en esta release.
- Ninguno de los prefijos publicados se ha evaluado como controller para razonamiento abstracto; los controllers se evaluaron únicamente en simulación.
- El Controller solo se ha validado en simulación, no en ejecución sobre el modelo en producción.
- El checkpoint "extended machine" que logra 20 de 20 en multiplicación no está incluido en esta release.
- El riesgo de alucinación en trazas largas es inherente al modelo base de 135M; no hay datos publicados de tasas de error fuera de las tareas descritas.
- Ámbito idiomático limitado al inglés.
- Licencia Apache 2.0 para prefijos y JSON; el modelo base se distribuye por separado y sus términos deben verificarse aparte.

## Enlaces

- Hugging Face: https://huggingface.co/stein-robotics/prefix-assembly-languages
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio GitHub (instrucciones de ejecución y ejemplos): https://github.com/Stein-Robotics/prefix-assembly-languages
- Evidencia del machine publicado: https://github.com/Stein-Robotics/prefix-assembly-languages/blob/main/evidence/one_page_m2.json
- Evidencia del machine extendido: https://github.com/Stein-Robotics/prefix-assembly-languages/blob/main/evidence/prog_op_1.json
- Licencia: https://huggingface.co/stein-robotics/prefix-assembly-languages/blob/main/LICENSE
- Artículo *Prefix Assembly Languages* (Mike Fink, Stein Robotics): no disponible como enlace directo en la información proporcionada
