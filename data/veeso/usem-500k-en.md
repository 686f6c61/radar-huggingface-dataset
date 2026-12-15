# veeso/usem-500k-en

## Resumen

µSEM-500K-en es un modelo de embeddings estáticos en inglés desarrollado por veeso, pensado para ejecutarse en microcontroladores con recursos muy limitados (el caso objetivo declarado es el ESP32-S3). Se trata de un modelo model2vec derivado por fine-tuning de `minishlab/potion-base-2M`, que convierte texto en vectores de 64 valores y permite hacer coincidencia de comandos y búsqueda en manuales de forma totalmente offline, sin runtime ni librerías en el dispositivo.

El nombre hace referencia al número de pesos, no a bytes: 512.000 pesos (8.000 entradas de vocabulario × 64 dimensiones). El fichero empaquetado ocupa 666.252 bytes en INT8 con una escala por fila, por lo que cabe en aproximadamente 700 KB de flash. Está orientado a cinco dominios concretos: domótica, mantenimiento industrial, robótica, diagnóstico en el borde y configuración de dispositivos.

Su relevancia radica en que demuestra que un modelo de embeddings útil para enrutado de intenciones y recuperación de pasajes puede caber y ejecutarse en un microcontrolador con latencias de milisegundo (búsqueda en caliente de 513 µs y turno completo de 2.942 µs en ESP32-S3), algo poco habitual en modelos de este tipo. No obstante, las métricas publicadas son modestas: la precisión de enrutado en test es del 19,63%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | model2vec (embeddings estáticos, sin transformer en inferencia) |
| Parametros totales | 512.000 (8.000 entradas × 64 dimensiones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada máxima |
| Tipos de cuantizacion | INT8 con una escala por fila (fichero empaquetado de 666.252 bytes) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo) y `packed.bin` (empaquetado para microcontrolador) |

## Arquitectura y entrenamiento

µSEM-500K-en es un modelo de embeddings estáticos basado en model2vec, obtenido por fine-tuning del modelo base `minishlab/potion-base-2M`. No emplea un transformer durante la inferencia: cada token se mapea a un vector de 64 dimensiones y la representación del texto se compone a partir de esos vectores, lo que elimina la necesidad de un runtime de deep learning en el dispositivo. El modelo se distribuye en INT8 con una escala por fila y un fichero `packed.bin` que incluye vocabulario, vectores y escalas en 666.252 bytes (SHA-256 `eed5b61a6e93deac013b5e0643e24f7cb08c43f1c31e884acc351134117397d8`).

El entrenamiento se realizó sobre el corpus `veeso/usem-corpus-en`, orientado a comandos y manuales de los cinco dominios mencionados. Las métricas publicadas provienen de los informes de experimentos #87 y #88 del proyecto (entrenamiento del primer modelo de embeddings centrado en ESP y búsqueda de dimensiones compactas que retienen calidad de búsqueda), evaluadas sobre los casos reservados del corpus. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Generación de embeddings estáticos de 64 dimensiones para texto en inglés, con entrada máxima de 512 tokens.
- Enrutado de comandos hacia intenciones predefinidas (routing accuracy del 19,63% en test con la política de decisión por defecto de esp-agent).
- Búsqueda de pasajes en manuales (Hit@3 del 63,35% en test).
- Coincidencia de comandos y búsqueda offline en microcontroladores, sin runtime ni librerías en el dispositivo.
- Ejecución en ESP32-S3 con 4.000 bytes de heap pico y 4.144 bytes de pila usados, y cero asignaciones en una búsqueda en caliente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo de embeddings, no un modelo generativo.
- Capacidad multilingüe limitada al inglés; el propio autor advierte que no es para inglés general.

## Casos de uso

- Enrutado de comandos en domótica: el modelo convierte una frase del usuario en un vector de 64 valores y lo compara con prototipos de intención almacenados en el dispositivo, permitiendo activar acciones locales sin conexión. Es adecuado porque el fichero empaquetado cabe en ~700 KB de flash y la búsqueda en caliente tarda 513 µs en ESP32-S3.
- Búsqueda en manuales de mantenimiento industrial en el borde: con un Hit@3 del 63,35% en test, el modelo recupera el pasaje relevante entre los tres más cercanos para consultas técnicas, lo que permite a un técnico consultar documentación offline desde un dispositivo empotrado.
- Diagnóstico en el borde: el modelo puede clasificar síntomas o mensajes de error contra un conjunto de prototipos de diagnóstico predefinidos, siempre que se añadan ejemplos reales de cada categoría y se valide el umbral de relevancia.
- Configuración de dispositivos por voz o texto: enrutado de instrucciones de configuración (cambiar parámetros, consultar estado) a intenciones concretas en un microcontrolador sin acceso a red.
- Robótica embebida: selección de comandos de alto nivel en un robot con recursos limitados, usando los vectores como entrada a una capa de decisión que exige confirmación antes de ejecutar acciones.
- Filtrado previo de consultas fuera de dominio: el modelo puede usarse como primera etapa para descartar preguntas que no encajan con ningún prototipo, aunque el autor advierte que el caso `off-topic` falla en placa y requiere un umbral de relevancia propio y pruebas específicas.
- Prototipado rápido en escritorio: al ser un modelo model2vec, también carga en un ordenador, lo que facilita desarrollar y depurar los prototipos de intención antes de desplegarlos en el microcontrolador.

## Benchmarks y rendimiento

Métricas de calidad sobre los casos reservados de `veeso/usem-corpus-en` (test: 438 comandos, 745 comandos negativos, 442 consultas de manual y 141 preguntas generales; validación: 523, 767, 278 y 182 respectivamente):

| Medida | Test | Validación |
|---|---:|---:|
| Routing accuracy | 19,63% | 18,74% |
| Hit@3 en manuales | 63,35% | 62,23% |
| Hit@3 en inglés general | 50,35% | 53,85% |
| Acciones incorrectas | 11 de 745 | 8 de 767 |

Mediciones de firmware en una placa ESP32-S3 (revisión v0.2, 16 MB de flash, 240 MHz, PSRAM deshabilitada), con rustc 1.100.0-nightly, espup esp 1.100.0.0 y espflash 4.7.0 en perfil release:

| Medida | µSEM-500K-en |
|---|---:|
| Imagen de firmware | 890.272 bytes |
| Heap pico | 4.000 de 73.744 bytes |
| Pila usada | 4.144 de 322.636 bytes |
| Búsqueda en caliente | 513 µs |
| Búsqueda en frío | 1.072 µs |
| Turno en caliente | 2.942 µs |
| Turno en frío | 2.022 µs |
| Asignaciones en búsqueda en caliente | 0 |
| Casos de búsqueda superados | 10 de 12 |
| Casos de turno superados | 12 de 12 |

Los casos de búsqueda fallidos en placa son `motor-overheat` y `off-topic`. La diferencia máxima entre la imagen en placa y los vectores de `reference.json` es de 8,9e-08 por componente, dentro del límite de 1e-05.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo empaquetado ocupa 666.252 bytes (~0,64 MB) y puede residir en flash o en RAM según el despliegue.
- GPU recomendadas: no disponibles; el modelo no está pensado para GPU. En escritorio funciona en CPU mediante la librería model2vec.
- Cabe en microcontroladores: sí, el caso objetivo es ESP32-S3 (16 MB de flash, 240 MHz) con un firmware de 890.272 bytes y 4.000 bytes de heap pico.
- Opciones de despliegue: librería `model2vec` en Python para escritorio; fichero `packed.bin` con implementación propia en el microcontrolador (el ejemplo de referencia es `esp-agent`). No constan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: búsqueda en caliente de 513 µs y en frío de 1.072 µs; turno en caliente de 2.942 µs y en frío de 2.022 µs en ESP32-S3, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| µSEM-500K-en | 512.000 (8.000 × 64) | 512 tokens | Routing 19,63%, Hit@3 manuales 63,35% (test) | MIT | Hugging Face, fichero empaquetado de 666.252 bytes |
| µSEM-1M-en (veeso) | no disponible en la información | no disponible | El autor indica puntuaciones superiores en todas las medidas | no disponible en la información | Hugging Face, ~1,3 MB |
| minishlab/potion-base-2M | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |

El autor recomienda elegir µSEM-500K-en cuando el modelo deba caber en unos 700 KB de flash, y µSEM-1M-en cuando se puedan dedicar 1,3 MB, ya que su model card muestra puntuaciones superiores en todas las medidas. No se dispone de datos detallados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El enrutado es bajo: solo el 19,63% de los comandos de test llegan a la intención correcta, y 11 de 745 comandos negativos se envían a una intención de todos modos.
- El inglés general es débil: Hit@3 de 50,35% en test y 53,85% en validación. El modelo no está pensado para texto en inglés general.
- Responde al caso de búsqueda `off-topic`: en placa, una pregunta fuera del manual obtiene respuesta cuando debería no obtenerla. El firmware que deba rechazar estas preguntas necesita su propio umbral de relevancia y una prueba específica.
- El caso de búsqueda `motor-overheat` falla la comprobación de ranking en placa.
- Nombres e identificadores son difíciles: el enrutado de comandos con nombres no vistos en entrenamiento es del 6% y con identificadores del 5%. Hay que añadir los nombres reales como ejemplos.
- Una sola semilla y una sola placa: la calidad proviene de una única ejecución de entrenamiento y las cifras de placa de un único ESP32-S3 y una única sesión.
- Nunca reutilizar vectores almacenados ni prototipos de otro modelo: un prototipo de la misma anchura puede aceptarse sin error y comparar vectores no relacionados. Hay que volver a generar los embeddings tras cada cambio de modelo o etiqueta.
- No es apto para acciones sin confirmación: un comando enrutado a la intención equivocada no debe ejecutar nada inseguro por sí solo.
- Licencia MIT, permisiva para uso comercial, pero sin garantías de calidad para dominios fuera de los cinco previstos.
- Solo inglés; no hay soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-500k-en
- Modelo µSEM-1M-en: https://huggingface.co/veeso/usem-1m-en
- Dataset µSEM-Corpus-en: https://huggingface.co/datasets/veeso/usem-corpus-en/tree/443c3f8499c4aa95400f0bb449a14103ffb9d14c
- Modelo base: https://huggingface.co/minishlab/potion-base-2M
- Informe de experimento #88: https://usem.veeso.dev/experiments/2026-12-11-train-the-first-esp-focused-embedding-model-starting-from-potion-2m.html
- Informe de experimento #87: https://usem.veeso.dev/experiments/2026-12-12-find-compact-embedding-dimensions-that-retain-useful-search-quality.html
- Sitio del proyecto: https://usem.veeso.dev/
