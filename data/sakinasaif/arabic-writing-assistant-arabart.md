# SakinaSaif/Arabic-Writing-Assistant-AraBART

## Resumen

Arabic Writing Assistant es un modelo de corrección ortográfica y gramatical para árabe desarrollado por SakinaSaif como proyecto de la asignatura de procesamiento de lenguaje natural. Se construye mediante ajuste fino (fine-tuning) del modelo AraBART de moussaKam, una arquitectura seq2seq de tipo encoder-decoder derivada de mBART, con 139.271.506 parámetros y un vocabulario de 50.002 tokens.

El modelo recibe una frase en árabe potencialmente errónea y devuelve una versión corregida intentando preservar el significado original. Aborda errores típicos como confusión entre hamzas y alif, ta marbuta y ha, alif maqsura y ya, repetición o omisión de letras, permutación de caracteres, discordancia entre demostrativos y sustantivos, y errores gramaticales de caso.

Su relevancia radica en que la corrección automática del árabe es una tarea difícil por la riqueza morfológica y ortográfica del idioma; este modelo ofrece una referencia pequeña (0,6 GB de repositorio) y desplegable en GPU de consumo, aunque de alcance académico y con ventana de contexto muy limitada (128 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (MBartForConditionalGeneration, base AraBART) |
| Parametros totales | 139.271.506 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors; admite cuantizacion generica via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | Arabe (ar) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Vocabulario | 50.002 tokens |
| Marco y libreria | PyTorch, Hugging Face Transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder transformer (MBartForConditionalGeneration) partiendo de moussaKam/AraBART. El codificador convierte el texto árabe tokenizado en representaciones contextuales y el decodificador genera de manera autorregresiva la secuencia corregida hasta el token de fin de secuencia. La longitud máxima de secuencia es de 128 tokens, lo que restringe el trabajo a frases o párrafos cortos.

El entrenamiento consistió en ajuste fino supervisado sobre pares (texto con errores, texto correcto). Los textos originales proceden de la Wikipedia árabe (versión 20231101.ar) del dataset wikimedia/wikipedia, sobre los que se generaron errores lingüísticos sintéticos de forma sistemática. Para evaluación adicional se separaron 125 ejemplos del dataset nael4ik/arabic-grammar-clean-dataset, excluidos del entrenamiento. El procesamiento de datos se realizó en Google Colab y el entrenamiento en Kaggle con una GPU NVIDIA Tesla T4. No se documenta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto en árabe orientada a corrección ortográfica y gramatical.
- Corrección de errores de ortografía en hamzas, alif, ta marbuta/ha, alif maqsura/ya, repetición, omisión y permutación de letras.
- Corrección de algunas discordancias gramaticales como demostrativo-nombre y errores de caso.
- Preservación de frases ya correctas en los ejemplos publicados por el autor.
- Procesamiento seq2seq: entrada de frase y salida de frase corregida.
- No soporta tool calling, ni modo agente, ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni modo thinking.
- Capacidad multilingüe limitada al árabe.

## Casos de uso

- Revisión de correos y mensajes en árabe: el modelo corrige errores ortográficos frecuentes en frases cortas, adecuado porque su ventana de 128 tokens cubre comunicaciones breves y su ajuste se orientó a errores de escritura comunes.
- Corrección de artículos breves o piezas de contenido editorial: se usaría por párrafos, enviando cada párrafo al modelo para normalizar hamzas y ta marbuta antes de la publicación.
- Herramienta integrada en el espacio de demostración SakinaSaif/Arabic-Writing-Assistant: el modelo alimenta una interfaz interactiva de escritura asistida enfocada a usuarios no expertos en normas ortográficas del árabe.
- Apoyo a estudiantes en tareas de redacción en árabe: el modelo señala y corrige errores como "الى" frente a "إلى" o "الجامعه" frente a "الجامعة", útil en entornos educativos con frases cortas.
- Preprocesado para pipelines de NLP en árabe: normalizar texto ruidoso (tuits, comentarios, formularios) para mejorar la calidad de analizadores morfológicos o clasificadores posteriores que asumen ortografía estándar.
- Prototipado e investigación académica en corrección gramatical árabe: al partir de AraBART y documentarse el esquema de generación sintética de errores, sirve como línea base reproducible para experimentos con modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente ejemplos cualitativos de corrección y de preservación de frases correctas, sin métricas cuantitativas (BLEU, GLEU, exact match u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en fp16 (139 M de parámetros), aproximadamente 0,3 GB en int8 y menos de 0,3 GB en int4; la sobrecarga de tokenizadores y activaciones es mínima.
- GPUs recomendadas: funciona sin problema en cualquier GPU de consumo; incluso el entrenamiento se realizó en una NVIDIA Tesla T4 de 16 GB, por lo que H100, A100, RTX 4090, RTX 3090 o RTX 4060 son holgados.
- Cabe en consumer GPU: sí, en cualquier tarjeta con 2 GB de VRAM o más, e incluso en CPU para inferencia con latencias bajas dado el tamaño reducido.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text2text-generation), vLLM y TGI son compatibles con modelos seq2seq aunque menos habituales; llama.cpp y Ollama no contemplan este formato estándar sin conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño del modelo se esperan despliegues de seguridad en GPU de consumo con baja latencia, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakinaSaif/Arabic-Writing-Assistant-AraBART | 139 M | 128 tokens | Correccion ortografica y gramatical arabe | No disponible | Hub de Hugging Face |
| moussaKam/AraBART | 139 M | 1024 tokens (aprox. segun documentacion del modelo base) | Modelo base seq2seq arabe | No disponible en la informacion | Hub de Hugging Face |
| moussaKam/AraGPT2 / modelos arabes tipo GPT | No disponible | No disponible | Generacion de texto arabe | No disponible | Hub de Hugging Face |

La comparativa cuantitativa con alternativas de la misma tarea no está disponible en la información proporcionada. Como referencia directa, AraBART es el modelo base de este fine-tuning y conserva arquitectura y tamaño; la diferencia principal es el ajuste específico para corrección, aunque con una ventana de contexto muy reducida (128 tokens frente a las secuencias más largas que admite el modelo base en su entrenamiento original).

## Limitaciones y advertencias

- Ventana de contexto de 128 tokens: solo procesa frases o párrafos muy cortos; textos largos deben trocearse y pueden perder cohesión entre fragmentos.
- Entrenamiento con errores sintéticos: el modelo está ajustado sobre errores generados automáticamente a partir de Wikipedia, por lo que puede no generalizar bien a errores reales de usuarios, dialectos o registros informales.
- Riesgo de sobrecorrección: el autor menciona explícitamente las "modificaciones innecesarias de frases correctas" como uno de los problemas abordados; el modelo puede alterar frases válidas pese a los ejemplos publicados de preservación.
- Riesgo de alucinación: como todo seq2seq, puede generar formas no presentes en la entrada o cambiar el significado original.
- Sesgos: no se documentan análisis de sesgo lingüístico, dialectal o de género en los datos de entrenamiento.
- Licencia no disponible: al no estar especificada la licencia del modelo, no hay autorización explícita para uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Marco académico: es un proyecto de asignatura de NLP con 90 descargas y 1 like; no hay garantías de mantenimiento, soporte ni estabilidad del endpoint.
- Modelo mono-idioma (árabe): no aplica a castellano ni a otros idiomas; los tokens de otros alfabetos podrían degradar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/Arabic-Writing-Assistant-AraBART
- Demo (Space): https://huggingface.co/spaces/SakinaSaif/Arabic-Writing-Assistant
- Modelo base AraBART: https://huggingface.co/moussaKam/AraBART
- Dataset de entrenamiento (Wikipedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluación adicional: https://huggingface.co/datasets/nael4ik/arabic-grammar-clean-dataset
