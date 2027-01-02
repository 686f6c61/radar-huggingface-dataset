# williamboy868/Drago-138M

## Resumen
Drago-138M es un modelo de lenguaje causal denso de 138.443.264 parámetros desarrollado por Williams Adusei (Niena Labs). Está diseñado como modelo base para continuación de texto en inglés y akan (twi), con una ventana de contexto de 2.048 tokens y un tokenizador BPE a nivel de byte de 40.960 entradas. Fue entrenado una sola vez (una semilla) sobre 3.000 millones de tokens en fp16 utilizando GPU gratuitas de Kaggle.

Su relevancia es limitada y de carácter principalmente experimental: se trata de una arquitectura transformer densa estándar (`twin138_dense`) orientada a la investigación en modelos pequeños para lenguas de bajos recursos como el akan, y como punto de partida para ajuste fino. El propio autor declara explícitamente en la model card que el modelo no cumple su definición preinscrita de "modelo funcional": falló la comprobación de generaciones rotas (W6) y la valoración de fluidez por hablantes nativos (W4) no llegó a contar.

Se publica bajo licencia Apache 2.0 y no está pensado para usuarios finales sin ajuste fino y pruebas de seguridad. Es un modelo base que continúa texto, no un asistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`twin138_dense`) |
| Parámetros totales | 138.443.264 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés, akan/twi (Asante y Akuapem); fante no probado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y fp16) |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso denominado `twin138_dense`, con 138.443.264 parámetros y sin mecanismos de mezcla de expertos. Emplea un tokenizador BPE a nivel de byte con 40.960 entradas y una ventana de contexto de 2.048 tokens. No requiere la librería `transformers`: la inferencia se realiza mediante el código propio del proyecto Drago (`drago_model`), que carga el checkpoint verificando el hash SHA-256 de los pesos.

El entrenamiento se realizó una única vez, con una sola semilla, sobre 3.000 millones de tokens en precisión fp16 en GPU gratuitas de Kaggle. No se menciona en la información disponible el uso de RLHF, DPO ni ningún otro método de alineación. El checkpoint publicado es el hito final en fp32, conforme a un protocolo preinscrito, y no el de menor pérdida en akan. Durante la última fase de decaimiento del learning rate la pérdida en twi limpio aumentó un 4,8 % y en fante etiquetado por fuente un 6,8 %, mientras caía la pérdida sobre texto de entrenamiento repetido, lo que el autor asocia a una lectura preinscrita de memorización en una única ejecución.

## Capacidades
- Continuación de texto en inglés y twi (Asante y Akuapem combinados), así como mezcla inglés-twi.
- Modelo base sin ajuste de instrucciones: no responde a preguntas como asistente, sino que continúa la secuencia de entrada.
- Etiquetas de registro `<|twi|>` y `<|twi-en|>` para solicitar twi puro o mezcla twi-inglés; según la model card, `<|twi-en|>` no produjo más inglés que `<|twi|>`, por lo que el control de mezcla no está demostrado.
- Tokenizador BPE de 40.960 entradas con 512 identificadores reservados de control (ids inferiores a 512).
- Capacidad multilingüe limitada a inglés y twi; el fante no está probado.
- No se evaluaron en este modelo base los identificadores reservados de chat y herramientas.
- Sin capacidades de razonamiento, código, matemáticas ni visión demostradas.

## Casos de uso
- Investigación en modelos pequeños para lenguas de bajos recursos: el modelo sirve como punto de partida controlado para estudiar el comportamiento de un transformer denso de 138 M de parámetros entrenado sobre 3.000 millones de tokens en inglés y akan, con registro de métricas preinscritas.
- Ajuste fino supervisado para continuación de texto en twi: al ser un modelo base con tokenizador específico para akan, puede usarse como inicialización para tareas posteriores de lenguaje natural en twi tras un ajuste con datos propios.
- Experimentos de continuación de texto en inglés-twi mezclado: adecuado para estudiar el cambio de registro mediante etiquetas `<|twi|>` y `<|twi-en|>`, aunque la model card advierte de que el control de mezcla no está demostrado.
- Estudio de memorización y regurgitación en modelos de bajos recursos: el autor señala que el modelo se ajustó estrechamente a texto akan puro repetido (currículo escolar, Wikipedia, transcripciones de voz y twi web), lo que lo convierte en objeto de estudio para sondas de regurgitación.
- Evaluación de protocolos de aceptación preinscritos: el modelo y su documentación ilustran un caso real de fallo en criterios W4 y W6, útil como referencia metodológica para diseño de evaluaciones de modelos pequeños.
- Prototipado de infraestructura de inferencia propia: el proyecto Drago permite integrar el modelo con un cargador que verifica el hash SHA-256 de los pesos y del tokenizador, sirviendo de base para pipelines de despliegue experimentales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares. Sí documenta resultados de sus propias comprobaciones preinscritas:

| Comprobación | Resultado | Estado |
|---|---|---|
| W6 (generaciones rotas) | 14 de 140 continuaciones rotas (límite 7), principalmente por bucles de repetición, en ambos idiomas | Fallada |
| W4 (fluidez por hablantes nativos) | 21 de 40 juicios aceptables, por debajo del umbral; el evaluador solo aceptó 14 de 20 controles humanos y la concordancia inter-evaluador fue baja | No contabilizada |
| Pérdida en akan mantenido | Subió un 4,8 % en twi limpio y un 6,8 % en fante etiquetado por fuente durante el decaimiento final del learning rate | Degradación tardía |
| Sonda de copia literal | 0 de 140 continuaciones cumplieron el criterio de copia | Sin exclusión de recuerdo más corto |
| Contaminación en GSM8K | Puntuación de pertenencia 0,5999 (intervalo del 95 %: 0,5794 a 0,6236), que incluye el umbral 0,60 | Inconcluyente |

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB solo para pesos (138,4 M × 4 bytes), más el estado de la caché KV para 2.048 tokens, que depende del número de capas y cabezas (no detallado en la información disponible).
- VRAM estimada en fp16: aproximadamente 0,28 GB de pesos, más la caché KV.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en GPU gratuitas de Kaggle, lo que indica que el modelo cabe holgadamente en GPU de consumo.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090); también en CPU.
- Opciones de despliegue: el modelo requiere el código propio del proyecto Drago (`pip install git+https://github.com/Williamboy868/Drago`) junto con `torch`, `safetensors` y `tokenizers`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la model card marca `inference: false` en los metadatos, por lo que no se ofrece inferencia gestionada en el Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de referencia de alternativas.

## Limitaciones y advertencias
- Bucles de repetición: bajo la decodificación registrada (temperatura 0,7, top-p 0,9, sin penalización), 14 de 140 continuaciones se rompieron, principalmente por repetición, en ambos idiomas; el modelo falla la comprobación W6.
- Fluidez nativa no demostrada: la evaluación W4 no es concluyente por baja concordancia del evaluador y porque los controles humanos obtuvieron solo 14 de 20 aceptaciones; las continuaciones del modelo recibieron 21 de 40 juicios aceptables.
- Degradación tardía en akan: la pérdida en twi limpio subió un 4,8 % y en fante un 6,8 % al final del entrenamiento; se publica el checkpoint final, no el de menor pérdida en akan.
- Riesgo de copia literal: el modelo se ajustó estrechamente a texto akan puro repetido (currículo escolar, Wikipedia, transcripciones de voz y twi web); aunque 0 de 140 continuaciones cumplieron el criterio de copia, no se excluye recuerdo literal más corto y falta una sonda de regurgitación.
- Registro religioso: buena parte del texto akan web es religioso y aproximadamente la mitad del texto de evaluación completa en akan proviene de sitios religiosos; cabe esperar formulaciones religiosas en salidas en twi.
- Contaminación inconcluyente: la comprobación conductual no pudo evaluar inglés; en GSM8K la puntuación de pertenencia (0,5999; intervalo 0,5794-0,6236) incluye el umbral 0,60.
- Sin ajuste de seguridad ni red-teaming: nunca se probó con indicaciones adversarias o dañinas; las salidas pueden ser falsas u ofensivas, incluidas afirmaciones falsas sobre personas, organizaciones y partidos políticos reales.
- Datos personales: se sustituyeron correos, direcciones IP y teléfonos ghaneses y números con prefijo "+" por marcadores (`<EMAIL>`, `<PHONE>`, `<IP>`), que el modelo a veces escribe; no se filtraron nombres, direcciones postales, números de identidad ni otros formatos de teléfono, y las salidas muestreadas contienen teléfonos, direcciones y URLs.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso por usuarios finales sin ajuste fino y pruebas de seguridad, así como preguntas fácticas, usos médicos, legales o financieros de alto riesgo, traducción y cualquier uso que dependa de soporte de fante.
- Idiomas: el fante no está probado; la mezcla controlada con `<|twi-en|>` no está demostrada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/williamboy868/Drago-138M
- Repositorio de código Drago: https://github.com/Williamboy868/Drago
- Paper referenciado en los metadatos (arXiv:2502.02737): https://arxiv.org/abs/2502.02737
