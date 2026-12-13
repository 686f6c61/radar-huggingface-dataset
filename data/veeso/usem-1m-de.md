# veeso/usem-1m-de

## Resumen

µSEM-1M-de es un modelo de embeddings estáticos en alemán diseñado específicamente para microcontroladores, desarrollado por el autor independiente veeso. Se trata de un modelo model2vec derivado por fine-tuning de minishlab/potion-multilingual-128M, que convierte texto en vectores de 64 dimensiones para que un dispositivo con recursos muy limitados pueda realizar coincidencia de comandos y búsqueda en manuales de forma totalmente offline. Su nombre hace referencia al número de pesos (1.024.000, resultado de 16.000 entradas de vocabulario por 64 valores), no al tamaño en bytes: el fichero empaquetado ocupa 1.327.656 bytes porque incluye además el vocabulario y una escala por fila.

El modelo está pensado para cinco áreas de aplicación: domótica, mantenimiento industrial, robótica, diagnóstico en el borde y configuración de dispositivos. No depende de ningún runtime ni librería en el dispositivo, y también puede cargarse en un ordenador mediante la librería model2vec de Python. Frente a los modelos generativos habituales, aquí el objetivo no es producir texto sino generar representaciones vectoriales compactas que permitan enrutar comandos hacia intenciones y recuperar pasajes de manuales.

La relevancia de este modelo radica en su extrema eficiencia: cabe en aproximadamente 1,4 MB de flash, usa cuantización INT8 con una escala por fila y procesa entradas de hasta 512 tokens. Es, por tanto, una pieza de infraestructura para sistemas embebidos que necesitan comprensión del lenguaje natural sin conexión y sin aceleradores de hardware. La licencia es MIT y el modelo se publica con un fichero empaquetado verificable mediante SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec, sin transformer en inferencia) |
| Parametros totales | 1.024.000 (16.000 entradas de vocabulario × 64 dimensiones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada máxima |
| Tipos de cuantizacion | INT8 con una escala por fila (fichero empaquetado); pesos safetensors en el repo |
| Idiomas soportados | Alemán (de) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), tokenizer.json (WordPiece), packed.bin (INT8 empaquetado para firmware) |

## Arquitectura y entrenamiento

µSEM-1M-de no es un transformer generativo sino un modelo de embeddings estáticos basado en model2vec. Cada token del vocabulario (16.000 entradas tokenizadas con WordPiece) tiene asociado un vector de 64 dimensiones, y la representación de una frase se obtiene combinando (típicamente promediando) los vectores de sus tokens, con normalización posterior según indica config.json. Al no ejecutar capas de atención ni matrices de proyección en tiempo de inferencia, el coste computacional es mínimo y las búsquedas en caliente no realizan ninguna reserva de memoria dinámica.

El modelo se obtiene por fine-tuning del modelo base minishlab/potion-multilingual-128M sobre el corpus veeso/usem-corpus-de, un conjunto de datos en alemán que es traducción del dataset original en inglés. El corpus cubre comandos de enrutamiento, comandos negativos, consultas sobre manuales y preguntas generales (SQuAD traducido). El autor advierte que el split de test fue revisado únicamente por una IA (Claude Opus 5.5) y no por un hablante nativo de alemán, y que la calidad procede de una sola ejecución de entrenamiento (una única semilla). No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de embeddings de frases en alemán: convierte texto en vectores normalizados de 64 valores.
- Enrutamiento de comandos (routing): clasifica comandos de usuario hacia intenciones predefinidas mediante comparación de vectores con prototipos.
- Detección de comandos negativos: el sistema puede identificar comandos que no encajan en ninguna intención, aunque con una tasa de error documentada.
- Búsqueda semántica en manuales: recuperación de pasajes relevantes (métrica Hit@3) sobre documentación técnica.
- Funcionamiento totalmente offline: no requiere red ni runtime tras la descarga y verificación del modelo.
- Ejecución en microcontroladores: el fichero packed.bin puede residir en flash o en una partición y leerse con un cargador propio en cualquier lenguaje.
- Carga en ordenador: compatible con la librería model2vec de Python mediante StaticModel.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un codificador de texto a vectores.

## Casos de uso

- Domótica por voz o texto en dispositivos empotrados: el modelo enruta comandos como encender una bomba o ajustar la temperatura hacia intenciones predefinidas comparando el vector del comando con prototipos almacenados en el firmware, sin conexión a la nube y con un consumo de heap de apenas 4 KB.
- Mantenimiento industrial con manuales offline: un técnico consulta un manual en un dispositivo portátil y el modelo recupera los tres pasajes más cercanos (Hit@3 del 57,69 % en el conjunto de test), suficiente para acotar la sección relevante antes de una lectura humana.
- Robótica de bajo consumo: interpretación de instrucciones cortas en alemán para seleccionar rutinas preprogramadas, aprovechando que la búsqueda en caliente tarda unos 659 µs en un ESP32-S3.
- Diagnóstico en el borde: clasificación de mensajes de error o síntomas descritos por el operario hacia categorías de diagnóstico predefinidas, con la advertencia de que los identificadores y nombres propios requieren ejemplos adicionales.
- Configuración de dispositivos: emparejamiento de frases de configuración escritas libremente con opciones del menú de ajustes, gracias a la similitud semántica entre el comando del usuario y los prototipos de cada opción.
- Búsqueda documental en aplicaciones de escritorio o servidor: al cargarse también con model2vec en Python, puede usarse para indexar y consultar documentación técnica en alemán en entornos sin GPU.
- Prototipado rápido de sistemas de intención: servir como línea base ligera para validar un diseño de enrutamiento antes de invertir en un modelo mayor, dado su tamaño de 1,4 MB y su licencia MIT.

## Benchmarks y rendimiento

Los datos publicados proceden de los casos reservados del corpus µSEM-Corpus-de (traducción del dataset inglés). El split de test contiene 436 comandos, 741 comandos negativos, 442 consultas de manual y 141 preguntas generales traducidas.

| Medida | Test | Validación |
|---|---:|---:|
| Precisión de enrutamiento (routing accuracy) | 16,06 % | 16,57 % |
| Hit@3 en manuales | 57,69 % | 52,88 % |
| Hit@3 general (traducido) | 32,62 % | 30,77 % |
| Acciones incorrectas (comandos negativos enrutados) | 14 de 741 | 10 de 752 |

Mediciones de firmware en una placa ESP32-S3 (revisión v0.2, 16 MB de flash, 240 MHz, PSRAM deshabilitada), con rustc 1.100.0-nightly y espflash 4.7.0 en perfil release:

| Medida | µSEM-1M-de |
|---|---:|
| Imagen de firmware | 1.551.760 bytes |
| Heap máximo | 4.056 de 73.744 bytes |
| Pila utilizada | 4.176 de 322.636 bytes |
| Búsqueda en caliente | 659 µs |
| Búsqueda en frío | 1.386 µs |
| Turno en caliente | 2.994 µs |
| Turno en frío | 2.020 µs |
| Reservas de memoria en búsqueda en caliente | 0 |
| Casos de búsqueda superados | 10 de 12 |
| Casos de turno superados | 12 de 12 |

Los casos de búsqueda fallidos en placa son motor-overheat y crash-diagnosis. La diferencia entre la imagen en placa y los vectores de reference.json es como máximo de 6,0e-08 por componente, dentro del límite de 1e-05.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo completo ocupa 1.327.656 bytes en formato INT8 empaquetado y puede residir en flash o en memoria del sistema.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU sin problema.
- ¿Cabe en GPU de consumo? Sí, en cualquier GPU de consumo, e incluso en microcontroladores como el ESP32-S3 (16 MB de flash, 240 MHz).
- Opciones de despliegue: firmware propio en Rust (ejemplo esp-agent), cualquier cargador que lea packed.bin, y la librería model2vec en Python mediante StaticModel.from_pretrained.
- Latencia y throughput: en ESP32-S3, búsqueda en caliente de 659 µs y en frío de 1.386 µs; turno en caliente de 2.994 µs y en frío de 2.020 µs. Sin datos de throughput en CPU o GPU.
- Gestión de memoria: 4.056 bytes de heap máximo y 4.176 bytes de pila en la placa de referencia; cero reservas dinámicas en búsqueda en caliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Orientación |
|---|---|---|---|---|---|
| µSEM-1M-de | 1.024.000 | 512 tokens | Alemán | MIT | Microcontroladores, embeddings INT8 |
| µSEM-500K-de | no disponible (aprox. mitad de pesos) | no disponible | Alemán | MIT | Microcontroladores, versión reducida del mismo autor |
| minishlab/potion-multilingual-128M | 128M (modelo base) | no disponible | Multilingüe | no disponible | Embeddings estáticos para ordenador |

La comparación con modelos de embeddings convencionales (por ejemplo, familia E5 o BGE) no está disponible en la información proporcionada; en cualquier caso, esos modelos requieren transformers y no caben en un microcontrolador. La alternativa directa documentada es µSEM-500K-de, pensada para presupuestos de flash aún más ajustados.

## Limitaciones y advertencias

- Precisión de enrutamiento muy baja: solo el 16,06 % de los comandos de test llegan a la intención correcta; el modelo no es fiable como clasificador de intenciones sin ejemplos adicionales por intención.
- Acciones incorrectas: 14 de 741 comandos negativos se enrutan a una intención, lo que puede provocar actuaciones no deseadas en sistemas de control.
- Fallos en placa: 2 de los 12 casos de búsqueda traducidos fallan en el ESP32-S3 (motor-overheat y crash-diagnosis).
- Datos traducidos y revisados por IA: los manuales son traducciones automáticas del inglés y el test fue revisado por Claude Opus 5.5, no por un hablante nativo de alemán; la calidad lingüística real puede diferir.
- Nombres e identificadores: el modelo tiene dificultades con nombres propios de dispositivos; hay que añadirlos como ejemplos explícitos.
- Una sola semilla de entrenamiento: no hay evidencia de robustez estadística de las métricas.
- Riesgo de mezcla de vectores: nunca reutilizar vectores almacenados o prototipos de otro modelo; un prototipo de la misma anchura puede aceptarse sin error y comparar vectores no relacionados. Hay que reembeber tras cada cambio de modelo o etiqueta.
- Cobertura lingüística limitada al alemán: no soporta otros idiomas.
- Contexto corto: 512 tokens de entrada máxima, insuficiente para documentos largos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-1m-de
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Dataset de entrenamiento: https://huggingface.co/datasets/veeso/usem-corpus-de
- Versión reducida: https://huggingface.co/veeso/usem-500k-de
- Sitio del proyecto: https://usem.veeso.dev/
- Logotipo: https://usem.veeso.dev/logotype-200.png
