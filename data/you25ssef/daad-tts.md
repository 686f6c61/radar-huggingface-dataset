# you25ssef/Daad-TTS

## Resumen

Daad (ضاد) TTS es un modelo de síntesis de voz (text-to-speech) para árabe estándar moderno (MSA) desarrollado por el usuario you25ssef y publicado bajo licencia Apache 2.0. Toma texto árabe plano, con o sin diacríticos, y genera audio mono a 24 kHz. Su nombre proviene de "la lengua de Dad", denominación clásica del árabe.

El sistema combina un modelo acústico Matcha-TTS basado en flow matching (OT-CFM) de 20,9 millones de parámetros con un vocoder Vocos de 24 kHz preentrenado de 13,5 millones de parámetros, que se usa tal cual. Incorpora además un front-end completo que normaliza cifras y puntuación, añade diacríticos mediante CATT y convierte el texto a fonemas con reglas específicas del MSA.

Es relevante porque cubre un hueco poco atendido: TTS ligero y rápido para árabe estándar moderno con tres voces, capaz de ejecutarse en CPU y en GPU de consumo. Según la model card, alcanza aproximadamente 40 veces tiempo real en una RTX 3060 y unas 12 veces en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (OT-CFM flow matching): encoder Transformer con RoPE, predictor de duración y decodificador U-Net 1-D; vocoder Vocos 24 kHz |
| Parámetros totales | 20.918.025 (modelo acústico); 13,5 M adicionales en el vocoder Vocos |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de texto con duración variable) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (árabe estándar moderno, MSA) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo acústico sigue el diseño Matcha-TTS con flow matching condicional por óptimo transporte (OT-CFM). El encoder de texto consta de un prenet convolucional seguido de 6 bloques Transformer con RoPE, 192 canales, 2 cabezas y FFN de 768. El predictor de duración usa 2 capas convolucionales de 256 canales y Monotonic Alignment Search durante el entrenamiento. El decodificador es una U-Net 1-D con bloques Transformer, 256 canales y activaciones SnakeBeta, resuelto con un solver ODE de Euler. La condición de hablante se implementa con embeddings de 64 dimensiones para 3 voces que condicionan encoder y decodificador.

El front-end incluye normalizador (dígitos a palabras árabes, decimales, porcentajes, puntuación y tatweel), diacritizador CATT (Apache 2.0, se omite si la entrada ya tiene al menos un 60 % de diacríticos) y un fonemizador basado en reglas para MSA con 48 símbolos (letras solares y lunares, hamzat al-wasl, shadda, tanwin, formas de pausa, taa marbuta y un pequeño léxico). El vocoder es Vocos 24 kHz preentrenado de charactr, usado sin modificar. No se detallan en la información disponible el volumen de tokens de audio, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en árabe estándar moderno a 24 kHz mono.
- Acepta texto plano sin diacríticos y añade automáticamente los diacríticos faltantes.
- Normalización de números cardinales, decimales y porcentajes a palabras árabes.
- Tres voces predefinidas: `voice_01` (por defecto, la de mayor puntuación de naturalidad según la model card), `voice_02` y `voice_03`.
- Control de pasos de inferencia (por defecto 10), temperatura (0,667) y velocidad de habla mediante `length-scale` (1,0 por defecto; valores mayores ralentizan).
- Respeta texto ya completamente diacritizado para controlar la lectura exacta.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Audiolibros y contenido editorial en árabe: el modelo convierte texto plano con números y puntuación a voz a 24 kHz, y el normalizador integrado evita preprocesar cifras manualmente.
- Accesibilidad y lectores de pantalla: la síntesis en CPU a unas 12 veces tiempo real permite integrarlo en equipos sin GPU para leer documentos árabes.
- Atención al cliente automatizada en árabe: se puede conectar a una cadena texto-a-voz para responder por teléfono o chat de voz con tres voces diferenciadas por departamento.
- Generación de avisos y notificaciones: anuncios de recuentos, porcentajes y alertas (por ejemplo, "las ventas subieron un 15 %") gracias a la normalización de números y porcentajes.
- Educación del árabe: el etiquetado de voces y el control de diacríticos permiten generar material de pronunciación con lectura exacta cuando el texto está vocalizado.
- Prototipado de asistentes en Android o sistemas embebidos: los 20,9 M parámetros del modelo acústico y la inferencia en CPU facilitan pruebas en entornos limitados.
- Investigación y evaluación de TTS árabe: licencia Apache 2.0 y pesos abiertos en safetensors permiten usarlo como línea base reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. La model card sí aporta una métrica de error de caracteres (CER) sobre 6 frases de muestra:

| Condición | CER |
|---|---|
| Texto plano, `diacritize=True` | 1,2 % |
| Texto plano, `diacritize=False` | 10,0 % |
| Texto completamente diacritizado | 1,2 % en ambos casos |

## Requisitos de hardware

- Modelo acústico de 20,9 M parámetros más vocoder de 13,5 M; el tamaño total del repositorio es de 0,1 GB, por lo que la memoria de pesos es mínima.
- Cabe en cualquier GPU de consumo; la model card menciona una RTX 3060 como referencia, donde alcanza unas 40 veces tiempo real.
- Funciona en CPU a aproximadamente 12 veces tiempo real, según el autor.
- Opciones de despliegue: PyTorch con los scripts `inference.py` incluidos, cuaderno de Google Colab, y descarga mediante `huggingface_hub`. No se indican integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Cobertura exclusiva del árabe estándar moderno (MSA); no se indica soporte para dialectos árabes coloquiales.
- Con `diacritize=False` sobre texto sin vocalizar, las vocales cortas se pierden y la pronunciación es incorrecta (CER del 10,0 % frente al 1,2 % con diacritização automática).
- La naturalidad y el control de la entonación dependen de 3 voces fijas; no se documenta clonación de voz.
- No se publican detalles del dataset de entrenamiento ni de sesgos, por lo que el riesgo de naturalidad desigual entre contextos debe evaluarse manualmente.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; el vocoder Vocos debe verificar su licencia propia en el repositorio original.
- El diacritizador CATT es Apache 2.0 y se omite cuando la entrada ya está vocalizada al menos al 60 %, por lo que entradas parcialmente vocalizadas pueden no ser corregidas.
- No hay benchmarks estandarizados ni comparaciones oficiales con otros TTS árabes.

## Enlaces

- Hugging Face: https://huggingface.co/you25ssef/Daad-TTS
- Cuaderno Colab: https://huggingface.co/you25ssef/Daad-TTS/blob/main/Daad_TTS_Colab.ipynb
- Vocos 24 kHz: https://huggingface.co/charactr/vocos-mel-24khz
- Diacritizador CATT: https://github.com/abjadai/catt
- Muestras de audio: https://huggingface.co/you25ssef/Daad-TTS/resolve/main/samples/voice_01_s1.wav (y sucesivas `voice_01_s2`–`s6`, `voice_02_s2`, `voice_02_s5`, `voice_03_s3`, `voice_03_s6`)
