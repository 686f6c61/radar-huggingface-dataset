# Ozeg/Quill-Qwen3-Game-AI-0.6B-v0.1.1

## Resumen

Quill-Qwen3-Game-AI-0.6B-v0.1.1 es un ajuste fino (fine-tune) del modelo Qwen3-0.6B de Alibaba Qwen, desarrollado por el autor independiente Ozeg. No es un modelo de propósito general: es una *command policy* (política de comandos) especializada en ficción interactiva de tipo parser, el género de aventuras textuales en la tradición de Zork e Inform. El modelo no genera diálogo ni narración; recibe un objetivo, la última observación del entorno y una lista de comandos legales, y devuelve un único comando del parser que el host valida antes de entregarlo al intérprete del juego.

La relevancia de este modelo es metodológica más que de rendimiento bruto. Forma parte de un proyecto mayor, gai-toolkit, que recoge trazas de juego, entrena LoRAs, empaqueta GGUFs y reproduce evaluaciones. El ajuste se entrenó con 75 transiciones de decisión extraídas de 20 escenarios de la aventura *Identity*, con 8 transiciones reservadas para validación. La etiqueta de cada transición proviene de una ruta guionizada verificada, no del propio modelo, lo que convierte el conjunto de datos en un mapa pequeño y controlado en lugar de una muestra representativa del dominio.

El modelo se distribuye exclusivamente en formato GGUF (seis cuantizaciones: F16, Q4_K_M, Q4_K_S, Q5_K_S, Q5_K_M y Q8_0) bajo licencia Apache-2.0 heredada del modelo base. Con 596.049.920 parámetros (aproximadamente 0,6 mil millones), está pensado para ejecutarse en hardware muy modesto, incluso en CPU, y su caso de uso declarado es actuar como cerebro de decisión en un bucle de juego con el intérprete aislado en el lado del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 596.049.920 (dato de safetensors) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q4_K_M, Q4_K_S, Q5_K_S, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | No disponible (la model card no lo declara; el entrenamiento se hizo sobre trazas en ingles de *Identity*) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (seis variantes); tamano del repo 3,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de aproximadamente 0,6 mil millones de parámetros. El autor no documenta en la model card cambios arquitectónicos sobre la base; el ajuste se presenta como un fine-tune orientado a una tarea de clasificación-selección restringida: dado un prompt con objetivo, observación y conjunto de comandos legales, el modelo emite exactamente un comando perteneciente a ese conjunto. La generación de habla o diálogo se desactivó explícitamente durante el entrenamiento, de modo que el modelo no produce texto conversacional ni voces de personajes.

El corpus de entrenamiento es deliberadamente pequeño: 20 escenarios de la aventura *Identity* recogidos y reproducidos, de los que se extrajeron 75 transiciones de decisión para entrenar la política y 8 para el conjunto de validación original. Las etiquetas proceden de una ruta guionizada verificada, no de anotación humana libre ni de destilación de un modelo mayor. El proyecto incluye además una puerta de consentimiento previa al juego: un modelo separado nombra la ontología, el escenario, el objetivo y la tarea, y solo una respuesta afirmativa clara abre la puerta; el silencio o una respuesta ambigua la mantienen cerrada. El consentimiento no otorga puntos ni forma parte del objetivo de entrenamiento. La model card indica que todo el trabajo fue autorado con OpenAI Codex.

## Capacidades

- Selección de comandos de parser: devuelve un único comando perteneciente a la lista de comandos legales suministrada en el prompt.
- Política de decisión en bucle de juego: procesa objetivo, última observación y lista de acciones para elegir la siguiente acción.
- Determinismo: en la evaluación con semillas frescas, dos ejecuciones desde el mismo estado produjeron las mismas acciones en las seis cuantizaciones probadas.
- Cumplimiento de restricciones léxicas: todas las acciones emitidas en la prueba de la nave espacial fueron legales según el conjunto suministrado.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con la infraestructura de inferencia de Hugging Face.
- No soporta (por diseño): generación de diálogo, narración, voces de personajes ni escritura de ficción.
- Tool calling / function calling: no documentado.
- Capacidades de agente multi-paso: limitadas al bucle de un solo paso propuesto por el host; no se documenta planificación autónoma.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Motor de decisión en aventuras de ficción interactiva: el modelo actúa como política de comandos dentro de un bucle donde el host valida el comando y el intérprete aplica el cambio de mundo. Es adecuado porque su salida está restringida al conjunto de comandos legales y se ha verificado determinismo en dos configuraciones de estado.
- Prototipado de agentes con acciones restringidas: sirve como banco de pruebas para arquitecturas donde el modelo solo puede elegir entre opciones enumeradas, con validación externa obligatoria. Su tamaño de 0,6B permite iterar rápido en local.
- Evaluación de metodologías de ajuste: el proyecto gai-toolkit documenta recogida de trazas, entrenamiento de LoRAs, empaquetado GGUF y reproducción de evaluaciones; Quill es un ejemplo reproducible de ese flujo con un conjunto de datos mínimo y controlado.
- Despliegue en hardware de gama baja: con cuantizaciones Q4_K_S o Q4_K_M, el modelo cabe en equipos sin GPU dedicada y puede ejecutarse en CPU mediante llama.cpp u Ollama, lo que lo hace útil para demos y entornos educativos.
- Investigación sobre puertas de consentimiento: el patrón de consentimiento previo al juego (ontología, escenario, objetivo y tarea) puede reutilizarse como componente de seguridad en otros agentes interactivos.
- Pruebas de regresión de intérpretes de ficción interactiva: al ser determinista y devolver comandos legales, puede emplearse para verificar que un intérprete acepta y ejecuta correctamente secuencias de comandos en escenarios controlados.
- Enseñanza de bases de modelos pequeños: como fine-tune de Qwen3-0.6B con licencia Apache-2.0 y pesos GGUF, es material didáctico para explicar ajuste fino, cuantización y evaluación acotada.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único resultado cuantitativo es la prueba de la nave espacial, con 12 evaluaciones de semillas frescas por formato:

| Formato | Resultado | Comandos legales | Determinismo |
|---|---|---|---|
| F16 | 12/12 | Sí | Sí |
| Q4_K_M | 12/12 | Sí | Sí |
| Q4_K_S | 12/12 | Sí | Sí |
| Q5_K_S | 12/12 | Sí | Sí |
| Q5_K_M | 12/12 | Sí | Sí |
| Q8_0 | 12/12 | Sí | Sí |

El propio autor advierte que las 12 semillas solo produjeron dos observaciones iniciales distintas, una por cada grupo de inicio de ruta reservado. El resultado demuestra repetibilidad en dos configuraciones de estado, no generalización amplia. Las demás cuantizaciones se omitieron cuando la puerta de consentimiento no se resolvió o el modelo no alcanzó el objetivo. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,6B parámetros, F16 requiere aproximadamente 1,2 GB solo para pesos; Q8_0 en torno a 0,7 GB; Q4_K_M y Q4_K_S alrededor de 0,4-0,5 GB. Estas cifras son estimaciones por tamaño de pesos y no incluyen caché KV ni overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura. Para lotes grandes o baja latencia, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2 GB de VRAM en F16, y en CPU en cuantizaciones Q4 y Q5.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; la etiqueta `endpoints_compatible` indica compatibilidad con los endpoints de Hugging Face. vLLM y TGI no se documentan para este artefacto GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos a decenas de milisegundos por token en hardware consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Quill es un fine-tune de tarea muy específica (política de comandos de ficción interactiva) y no existen en la información alternativa con el mismo propósito. Como referencia de categoría, se compara con su modelo base:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Quill-Qwen3-Game-AI-0.6B-v0.1.1 | 596 M | No disponible | Política de comandos de ficción interactiva | Apache-2.0 | GGUF |
| Qwen3-0.6B (base) | ~600 M | No disponible en esta ficha | Generación de texto general | Apache-2.0 | Safetensors y otros |
| Alternativas de ficción interactiva | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Generalización muy limitada: el entrenamiento usó 75 transiciones de una sola aventura (*Identity*) y la evaluación cubrió solo dos configuraciones de estado inicial. El autor declara explícitamente que el modelo no ha jugado a Zork ni ha demostrado validez en toda la ficción interactiva.
- Riesgo de alucinación de comandos: aunque el host valida que el comando pertenezca al conjunto legal, el modelo puede proponer comandos inválidos o ineficaces en escenarios no vistos; la validación externa es obligatoria.
- Sin capacidades conversacionales: la generación de habla y diálogo se desactivó; no debe usarse para narrar, describir escenas ni encarnar personajes.
- Idiomas no documentados: la model card no declara idiomas soportados; las trazas de entrenamiento están en inglés, por lo que el comportamiento en castellano es incierto.
- Datos de entrenamiento no redistribuidos: la historia *Identity* y las trazas no se incluyen, y el autor advierte de que se deben comprobar los derechos aplicables antes de redistribuir o construir sobre el fine-tune.
- Licencia del logotipo separada: la fuente Airstrike Regular de Iconian Fonts tiene términos no comerciales y una petición de emailware; el archivo de fuente no se incluye. La licencia Apache-2.0 cubre el artefacto del modelo, no necesariamente los elementos gráficos.
- Restricciones de uso comercial: el artefacto del modelo es Apache-2.0 según la model card, pero la procedencia de los datos de entrenamiento (*Identity*) puede imponer condiciones adicionales que el autor no detalla.
- Sesgos: no documentados en la información proporcionada.
- Puerta de consentimiento: el propio autor señala que algunas cuantizaciones se descartaron por no resolverse la puerta de consentimiento, lo que indica un comportamiento dependiente del prompt que puede afectar a la fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ozeg/Quill-Qwen3-Game-AI-0.6B-v0.1.1
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Resumen de evaluación del autor: EVALUATION-SUMMARY.md (referenciado en la model card)
- Archivo de Zork del MIT (1977): https://github.com/MITDDC/zork
- Graham Nelson sobre la historia de Inform: https://ganelson.github.io/inform-website/talks/2018/06/09/london.html
- Referencia de Inform 6: https://www.inform-fiction.org/
- Breve historia de la ficción interactiva: https://inform-fiction.ifarchive.org/manual/html/s46.html
- Iconian Fonts: https://www.iconian.com/
