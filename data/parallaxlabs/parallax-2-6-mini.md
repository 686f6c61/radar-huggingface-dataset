# parallaxlabs/parallax-2.6-mini

## Resumen

Parallax 2.6 Mini es un modelo multimodal de 4.205 millones de parametros desarrollado por Parallax Labs, construido sobre Qwen/Qwen3.5-4B. La model card lo describe como una evolucion de Parallax 2.5 Mini con post-entrenamiento adicional centrado en calidad conversacional, razonamiento, seguimiento de instrucciones e identidad del modelo. Emplea la arquitectura hibrida de Qwen3.5, que combina capas Gated DeltaNet con capas de atencion completa, lo que busca reducir costes de atencion manteniendo capacidad de contexto.

El modelo esta orientado a inferencia local eficiente en escritorio y dispositivos moviles, con cuantizaciones GGUF desde Q2_K hasta BF16. Se distribuye bajo licencia Apache 2.0 y admite entrada de texto e imagen (pipeline image-text-to-text). Su relevancia actual reside en ofrecer un modelo de ~4B con capacidades de razonamiento, codigo y vision, ejecutable en GPUs de consumo con velocidades superiores a 170 tokens por segundo en cuantizacion Q3_K_M segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + atencion completa (heredada de Qwen3.5) |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF desde Q2_K hasta BF16 |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Parallax 2.6 Mini parte de Qwen/Qwen3.5-4B, cuya arquitectura combina Gated DeltaNet con atencion completa. Este diseno hibrido sustituye parte de las capas de atencion clasica por mecanismos de estado recurrente lineales, reduciendo el coste computacional y de memoria en secuencias largas. El modelo mantiene la cabeza multimodal para tareas image-text-to-text.

El entrenamiento se realizo mediante LoRA en 16 bits con rango r=32 y alpha=64 sobre Parallax 2.5 Mini (a su vez derivado de Qwen3.5-4B). El proceso consta de dos pasadas de SFT: una primera pasada con 15.000 ejemplos curados durante 1 epoca y una segunda con 300 ejemplos personalizados de identidad y 400 ejemplos de replay durante 2 epocas, sumando un total de 15.700 ejemplos. No se menciona el uso de RLHF, DPO ni datos de entrenamiento adicionales fuera de las pasadas de SFT descritas. El autor indica que las comparativas cuantitativas frente a modelos Parallax anteriores estan pendientes de publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con enfasis en calidad conversacional.
- Razonamiento e instrucciones complejas, reforzados mediante post-entrenamiento adicional.
- Generacion de codigo y resolucion de problemas matematicos, segun las pasadas de SFT descritas.
- Capacidades de vision: el pipeline declarado es image-text-to-text, con etiqueta `vision`.
- Consistencia de identidad del modelo mejorada respecto a 2.5 Mini.
- Inferencia local eficiente en escritorio y moviles mediante cuantizaciones GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en escritorio: con 4,2B de parametros y cuantizaciones GGUF hasta Q2_K, el modelo puede ejecutarse en portatiles con GPU de consumo o incluso en CPU, gestionando conversaciones multi-turno sin depender de la nube.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede recibir capturas, diagramas o fotos y producir descripciones, resumenes o respuestas basadas en el contenido visual.
- Asistencia de programacion en IDE local: sus capacidades de codigo entrenadas en SFT permiten autocompletado, explicacion de fragmentos y generacion de funciones dentro de herramientas offline.
- Tutoria matematica y resolucion guiada de problemas: el refuerzo especifico en matematicas lo hace adecuado para explicar pasos intermedios en entornos educativos con baja latencia.
- Prototipado de aplicaciones multimodales en movil: la eficiencia de la arquitectura Gated DeltaNet y las cuantizaciones ligeras permiten integrar el modelo en apps Android o iOS para tareas de vision y texto.
- Evaluacion de agentes conversacionales en investigacion: su licencia Apache 2.0 y su tamano manejable permiten hacer fine-tuning adicional y experimentos de alineacion sin restricciones comerciales.
- Generacion aumentada por recuperacion (RAG) local: puede integrarse en pipelines con bases de conocimiento privadas, generando respuestas a partir de fragmentos recuperados en un entorno sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento ofrecido por el autor es una velocidad de generacion superior a 170 tokens por segundo en Q3_K_M sobre una RTX 5070. No se aportan cifras de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de 4,2B, las cuantizaciones GGUF Q2_K a Q4_K_M suelen ocupar entre 2 y 3 GB, Q5_K_M y Q6_K entre 3 y 4 GB, Q8_0 alrededor de 4,5 GB y BF16 en torno a 8,5 GB; estos valores son estimaciones basadas en el tamano de parametros, no datos publicados por el autor.
- GPU recomendadas: el autor reporta mas de 170 tokens/s en Q3_K_M con una RTX 5070.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas de VRAM para cuantizaciones bajas y medias; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama por la disponibilidad de GGUF; vLLM y TGI para safetensors, aunque no se documenta compatibilidad explicita. La etiqueta `endpoints_compatible` sugiere uso con endpoints compatibles con la API de OpenAI.
- Latencia y throughput: mas de 170 tokens/s en Q3_K_M sobre RTX 5070 (dato del autor). No hay mediciones para otras cuantizaciones ni hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Parallax 2.6 Mini | 4,2B | no disponible | Texto + imagen | Apache 2.0 | Hibrido Gated DeltaNet + atencion completa; SFT sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B | 4B (aprox.) | no disponible | Texto + imagen | no disponible en la informacion | Modelo base directo de Parallax 2.6 Mini |
| Parallax 2.5 Mini | no disponible | no disponible | Texto + imagen | no disponible en la informacion | Version anterior; base del entrenamiento LoRA de 2.6 Mini |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa fiable con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la model card, lo que impide planificar tareas que dependan de ventanas largas.
- Al ser un modelo de 4,2B, la tasa de alucinacion en tareas factuales puede ser significativa; conviene validar salidas en produccion.
- No se han publicado evaluaciones de sesgos ni de seguridad.
- El post-entrenamiento se basa en un conjunto de 15.700 ejemplos, relativamente pequeno; el ajuste fino de identidad puede introducir deriva respecto al modelo base en tareas fuera del dominio entrenado.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-4B puede tener sus propios terminos que conviene revisar antes de uso comercial.
- El autor indica que las comparativas cuantitativas con modelos anteriores estan pendientes, por lo que las mejoras declaradas no estan verificadas externamente.
- El rendimiento de 170 tokens/s solo esta reportado en Q3_K_M sobre RTX 5070; otras cuantizaciones y GPUs pueden comportarse de forma distinta.

## Enlaces

- Hugging Face: https://huggingface.co/parallaxlabs/parallax-2.6-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
