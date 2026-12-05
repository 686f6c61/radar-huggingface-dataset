# sebekblessing/wan22-qnn-8elite-gen5

## Resumen

Wan 2.2 TI2V-5B Turbo para QNN es una conversión móvil del modelo de generación de vídeo a partir de imagen (image-to-video) Wan2.2-TI2V-5B-Turbo, empaquetada como binarios de contexto QNN para la unidad neuronal Hexagon v81 del SoC Qualcomm Snapdragon 8 Elite Gen 5. El autor de la conversión es sebekblessing, mientras que el modelo original procede de quanhaol (destilación en 4 pasos sobre Wan-AI/Wan2.2-TI2V-5B). El objetivo es ejecutar generación de vídeo en un teléfono, sin GPU de sobremesa ni servidor, a partir de una imagen de 768x768 y un prompt de texto, produciendo clips de 17 fotogramas.

El modelo resuelve un problema concreto: llevar un modelo de difusión de vídeo de 5.680.910.336 parámetros (unos 5,7 mil millones) a un dispositivo móvil mediante cuantización a 8 bits y compilación para el acelerador Hexagon. No es un transformer de texto al uso, sino un pipeline de difusión con un codificador de texto umT5-XXL cuantizado a 4 bits ejecutado por llama.cpp en la CPU, un VAE de Wan 2.2 para codificar la imagen inicial y 30 bloques de dibujo (denoising) más un decodificador LightTAE.

Es relevante porque demuestra que la inferencia de vídeo generativo en hardware móvil de gama alta es viable con un presupuesto de descarga de 9,3 GB y una destilación de 4 pasos. La licencia es "other" (see-notice), con componentes Apache 2.0 (Wan 2.2 TI2V-5B, LightTAE y el lector umT5) y una versión Turbo cuya página no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente de vídeo (Wan 2.2 TI2V-5B) con codificador de texto umT5-XXL, VAE y decodificador LightTAE; compilada como binarios de contexto QNN para Hexagon v81 |
| Parametros totales | 5.680.910.336 (dato real de safetensors en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el codificador umT5 procesa el prompt; no se declara ventana de contexto) |
| Tipos de cuantizacion | Pesos de los bloques de dibujo a 8 bits; codificador de prompt umT5-XXL a 4 bits (GGUF de city96); compilación QNN con nivel de optimización 1 |
| Idiomas soportados | no disponible |
| Licencia | other (see-notice); componentes Apache 2.0, versión Turbo sin licencia declarada |
| Formato de pesos | GGUF (umt5_reader.gguf), binarios QNN (.bin), sigmas.txt, manifest.json |

## Arquitectura y entrenamiento

El pipeline es una difusión latente de vídeo derivada de Wan 2.2 TI2V-5B, destilada a 4 pasos en la variante Turbo. La inferencia se descompone en piezas separadas: un codificador de texto umT5-XXL de 4 bits (GGUF de city96, con un ajuste para que llama.cpp lea el prompt en ambos sentidos) que produce las claves y valores de los 30 bloques en `prep.bin`; un VAE encoder de Wan 2.2 (`enc.bin`) que codifica la imagen de inicio; `emb.bin` y `time.bin` que introducen los parches de imagen en el primer bloque y la señal temporal de cada paso; los 30 bloques de dibujo `w0.bin` a `w29.bin` con pesos de 8 bits; `head.bin` que proyecta las filas del último bloque a la dirección del paso; y el decodificador LightTAE (`dec.bin`) que emite cuatro fotogramas por llamada. `sigmas.txt` contiene los 8 niveles de ruido y `manifest.json` la lista de ficheros con tamaños y SHA-256.

Los pesos originales se convirtieron a ONNX, se cuantizaron a 8 bits y se compilaron para la unidad neuronal. El VAE encoder se reescribió para una sola imagen, con un resultado idéntico al original hasta 0,99998. La compilación usa nivel de optimización QNN 1 en lugar de 3 (las piezas de tiempo y preparación requieren nivel 3 en este chip), lo que acelera la construcción y aumenta el tamaño de los ficheros en torno a un quinto. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video): convierte una imagen de 768x768 en un clip de 17 fotogramas guiado por un prompt de texto.
- Destilación de 4 pasos: el muestreo se reduce a pocos pasos gracias a la variante Turbo.
- Codificación de texto multilingüe potencial vía umT5-XXL, aunque el autor no declara idiomas soportados.
- Ejecución en dispositivo móvil sobre la NPU Hexagon v81 (Snapdragon 8 Elite Gen 5), con el codificador de prompt en CPU mediante llama.cpp.
- No soporta tool calling ni function calling: es un modelo de difusión de vídeo, no un modelo de lenguaje conversacional.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM; el "multi-step" se refiere a los pasos de denoising.
- Solo image-to-video: no se declara generación texto-a-vídeo ni otras modalidades.

## Casos de uso

- Generación de clips cortos en el propio teléfono: la app Anima (github.com/adiirfan/anima-android) usa estos ficheros para animar una foto con un prompt, sin conexión a servidores, aprovechando la NPU Hexagon v81.
- Prototipado de efectos de movimiento para redes sociales: un clip de 17 fotogramas a 768x768 sirve como base para animaciones breves o loops que luego se editan en el dispositivo.
- Demostración de inferencia generativa en móvil: útil para investigadores que quieran medir el rendimiento real de un modelo de difusión de vídeo de 5,7 mil millones de parámetros en hardware móvil.
- Animación de fotogramas clave en flujos de previsualización: convertir un still en un movimiento preliminar antes de un render de mayor calidad en servidor.
- Evaluación de pipelines de cuantización QNN: los scripts en `build/` permiten reproducir la conversión desde los pesos originales y comparar niveles de optimización.
- Aplicaciones educativas o de investigación sobre difusión de vídeo: el desglose en ficheros (codificador, bloques, decodificador) facilita inspeccionar cada etapa del pipeline.
- Pruebas de integración de llama.cpp en Android: el lector de prompt umT5 en 4 bits se ejecuta en la CPU y puede reutilizarse en otras apps que necesiten codificación de texto en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU de sobremesa; el modelo está pensado para la NPU Hexagon v81 y la CPU del Snapdragon 8 Elite Gen 5. La descarga completa ocupa unos 9,3 GB.
- GPU recomendadas: no disponible para GPU; el hardware objetivo es el Snapdragon 8 Elite Gen 5 (Hexagon v81). Para el Snapdragon 8 Elite (Hexagon v79) existe la variante wan22-qnn-8elite.
- ¿Cabe en GPU de consumo? No se declara soporte para GPU de consumo; los binarios QNN son específicos del acelerador Hexagon.
- Opciones de despliegue: app Anima para Android (copia manual de los ficheros listados en manifest.json en la carpeta de modelos); llama.cpp para el lector umT5; scripts de construcción en `build/` del repositorio. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wan22-qnn-8elite-gen5 (este) | 5.680.910.336 | no disponible | Snapdragon 8 Elite Gen 5 (Hexagon v81) | other (see-notice) | Hugging Face, 252 descargas |
| wan22-qnn-8elite | no disponible | no disponible | Snapdragon 8 Elite (Hexagon v79) | no disponible | Hugging Face |
| quanhaol/Wan2.2-TI2V-5B-Turbo (base) | no disponible | no disponible | Servidor/GPU | no declarada | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B (original) | no disponible | no disponible | Servidor/GPU | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo se ejecuta en Hexagon v81 (Snapdragon 8 Elite Gen 5); para Hexagon v79 hay que usar la variante wan22-qnn-8elite.
- Solo image-to-video: no genera vídeo desde texto ni otras modalidades.
- Los clips pueden diferir ligeramente de los del modelo original debido a la cuantización y a los cambios en el VAE encoder y el lector de prompt.
- La app Anima no descarga automáticamente este conjunto Gen 5; hay que copiar manualmente los ficheros de manifest.json.
- Licencia "other" (see-notice): la versión Turbo no declara licencia, lo que introduce incertidumbre para uso comercial; conviene revisar el fichero NOTICE antes de desplegar.
- Riesgo de sesgos y alucinaciones visuales no documentado en la información disponible; al ser un modelo de difusión, puede generar movimientos incoherentes con el prompt.
- Idiomas soportados no declarados; el comportamiento multilingüe del codificador umT5 no está verificado por el autor.
- La compilación con nivel de optimización QNN 1 produce ficheros aproximadamente un quinto más grandes que con nivel 3, lo que afecta al espacio de almacenamiento en el dispositivo.
- No hay benchmarks publicados, por lo que no se puede comparar su calidad objetivamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/sebekblessing/wan22-qnn-8elite-gen5
- Fichero NOTICE: https://huggingface.co/sebekblessing/wan22-qnn-8elite-gen5/blob/main/NOTICE
- Guía de construcción: build/README.md en el repositorio
- Modelo base Turbo: https://huggingface.co/quanhaol/Wan2.2-TI2V-5B-Turbo
- Modelo original: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Variante para Snapdragon 8 Elite: https://huggingface.co/sebekblessing/wan22-qnn-8elite
- App Anima: https://github.com/adiirfan/anima-android
