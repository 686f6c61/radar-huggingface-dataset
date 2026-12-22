# yossy79/Koyori-TTS-Lite

## Resumen

Koyori-TTS Lite v2.0 es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por el usuario yossy79, pensado para generar audio hablado con una única voz sintética denominada Koyori. Se distribuye en formato ONNX y está optimizado para ejecutarse en CPU, tanto en aplicaciones de escritorio mediante Python como directamente en el navegador con ONNX Runtime Web, sin enviar el texto a ningún servidor.

La versión Lite reduce el modelo acústico a aproximadamente el 39 % del tamaño de la variante Large: unos 2,09 millones de parámetros frente a los 6,78 millones de Large, con archivos ONNX de 3,04 MB frente a 7,79 MB. El pipeline completo combina un analizador de lectura y acento en japonés (Mecari), un modelo acústico MR-Pulse con codificador y decodificador, y un sintetizador de forma de onda Pulse-DDSP que produce WAV mono a 24 kHz y 16 bits.

Su relevancia radica en que ofrece síntesis de voz japonesa de baja latencia (mediana de 20,29 ms por frase en un Ryzen 7 8840U, ratio de tiempo real de 147,4x) en un paquete muy pequeño, adecuado para avisos cortos repetidos, aplicaciones integradas y despliegue local sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS: analizador de lectura/acento Mecari + modelo acústico MR-Pulse (codificador y decodificador ONNX) + sintetizador de forma de onda Pulse-DDSP |
| Parametros totales | Aproximadamente 2,09 millones (solo modelo acústico) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; límite de entrada de 80 caracteres en la demo web |
| Tipos de cuantizacion | Cuantización parcial a INT8 en los pesos del modelo acústico |
| Idiomas soportados | Japonés (ja) |
| Licencia | Koyori Model License 2.0 y Koyori Voice Terms 1.0 (license: other) |
| Formato de pesos | ONNX (dos archivos: Lite-enc.onnx y Lite-dec.onnx; 3,04 MB en total) |

## Arquitectura y entrenamiento

El sistema se organiza en tres etapas. Primero, Mecari analiza el texto japonés y genera 18 características por fonema, incluyendo lectura y acento. Después, el modelo acústico MR-Pulse, compuesto por un codificador y un decodificador exportados a ONNX, predice la duración de los fonemas, la altura tonal (F0) y los valores de timbre. Finalmente, Pulse-DDSP combina componentes periódicos y ruido para sintetizar la forma de onda a 24 kHz.

Los pesos de Lite corresponden al paso 41.500 de entrenamiento y parte de ellos está cuantizada a INT8. Los datos de entrenamiento se generaron leyendo los textos del corpus ROHAN4600 con Irodori-TTS v5 Small; Koyori es un hablante sintético con semilla de diseño de voz 2081. En la versión 2.0.1 se añadió un suavizado del log-F0 con ventana gaussiana (σ = 32 ms) justo antes de la generación de la onda, sin cambiar los pesos del modelo, para reducir las fluctuaciones finas de tono.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con salida WAV mono de 24 kHz y 16 bits.
- Voz única predefinida (Koyori), con timbre fijo determinado por la semilla de diseño de voz 2081.
- Ejecución completamente local: la demo web sintetiza en el dispositivo y no envía el texto al servidor.
- Inferencia en CPU sin GPU, con soporte para Python (rueda específica de Windows x64 con C++ Pulse-DDSP y rueda genérica con WebAssembly) y para navegador mediante ONNX Runtime Web.
- Procesamiento por frases: se recomienda dividir textos largos por puntos, ya que la demo web limita la entrada a 80 caracteres.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Avisos y anuncios cortos repetidos: genera locuciones breves de forma rápida (mediana de 20,29 ms por frase) y con bajo consumo de recursos, ideal para sistemas de megafonía, ascensores o paneles informativos en japonés.
- Integración en aplicaciones de escritorio: el paquete Python permite llamar a `Koyori.synthesize()` y obtener un array float32 a 24 kHz, reutilizando la misma instancia para evitar inicializaciones repetidas.
- Aplicaciones web sin servidor de voz: la demo y la versión local con HTTP server ejecutan la síntesis en el navegador con ONNX Runtime Web, de modo que el texto del usuario nunca sale del dispositivo.
- Audiolibros y narración de textos cortos: al poder dividir el texto en frases y encadenar los WAV resultantes, sirve para leer párrafos o guiones de vídeo con la voz Koyori.
- Prototipado de videojuegos y contenidos interactivos: el tamaño reducido (3,04 MB de modelo acústico) facilita incluirlo en paquetes descargables y generar diálogos bajo demanda.
- Accesibilidad y lectura de interfaces: se puede usar para leer en voz alta mensajes de sistema o notificaciones en japonés dentro de aplicaciones de escritorio, sin depender de servicios en la nube.
- Generación de material de formación o documentación hablada: la licencia permite usar las voces generadas en obras terminadas con fines comerciales, siempre que no se redistribuya como material de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. El autor sí publica mediciones de velocidad en Windows x64 (Ryzen 7 8840U, CPU, Python 3.12, ONNX Runtime 1.32.0 con un hilo, Pulse-DDSP en C++) sobre 16 frases comunes, tras un calentamiento y seis repeticiones:

| Metrica | Large | Lite |
|---|---:|---:|
| Parametros del modelo acustico | ~6,78 M | ~2,09 M |
| Tamano ONNX (2 archivos) | 7,79 MB | 3,04 MB |
| Carga inicial demo web (aprox.) | ~36,7 MB | ~32,0 MB |
| Tiempo de generacion (mediana) | 22,84 ms | 20,29 ms |
| Tiempo de generacion (P95) | 31,64 ms | 26,36 ms |
| Ratio de tiempo real | 129,2x | 147,4x |

Estas cifras incluyen el análisis de lectura y la generación de onda, pero excluyen la descarga, la inicialización y el guardado del WAV. Los valores pueden variar en navegador u otros entornos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo acústico ocupa 3,04 MB en disco y la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; el diseño está orientado a CPU y navegador.
- Compatibilidad con GPU de consumo: irrelevante, ya que no necesita GPU.
- Entorno de referencia medido: Ryzen 7 8840U, Windows x64, Python 3.12, ONNX Runtime 1.32.0 (un hilo de cálculo) y Pulse-DDSP en C++.
- Opciones de despliegue: paquete Python `koyori_tts` (rueda `win_amd64` con C++ o rueda genérica con WebAssembly), servidor HTTP local con ONNX Runtime Web en Edge o Chrome, y la demo web de Hugging Face Spaces con Koyori Runtime.
- Latencia y throughput: mediana de 20,29 ms y P95 de 26,36 ms por frase en el entorno de referencia; ratio de tiempo real de 147,4x.
- Requisitos de software: Python 3.10 o superior en 64 bits para la ruta Python; Linux y macOS no están verificados.

## Comparativa con modelos similares

| Modelo | Parametros (acustico) | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koyori-TTS Lite v2.0 | ~2,09 M | Entrada de 80 caracteres en demo web | Mediana 20,29 ms; 147,4x tiempo real (CPU) | Koyori Model License 2.0 + Voice Terms 1.0 | ONNX en Hugging Face; ruedas Python |
| Koyori-TTS Large v2.0 | ~6,78 M | Entrada de 80 caracteres en demo web | Mediana 22,84 ms; 129,2x tiempo real (CPU) | Koyori Model License 2.0 + Voice Terms 1.0 | ONNX en Hugging Face; ruedas Python |
| Irodori-TTS v5 Small | No disponible | No disponible | No disponible | No disponible | Hugging Face (usado como generador del corpus de entrenamiento) |

La comparación con otros modelos TTS japoneses de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües.
- Una única voz (Koyori); no se documenta clonación ni selección de hablantes.
- Errores de lectura en nombres propios y números; el autor recomienda sustituirlos por hiragana, y advierte de que el acento y las pausas pueden no coincidir con lo esperado.
- La síntesis puede detenerse en frases largas; la demo web limita a 80 caracteres y conviene dividir por puntos.
- Riesgo de alucinación no aplicable en el sentido de texto, pero sí de prosodia incorrecta o pronunciación defectuosa en entradas ambiguas.
- La licencia permite uso comercial de las obras generadas (vídeo, juegos, narración), pero prohíbe distribuir o vender el audio como material de voz y permite que terceros reutilicen el timbre de Koyori; también prohíbe suplantación y fraude.
- La redistribución, modificación o venta del modelo exige incluir la Koyori Model License 2.0, los Koyori Voice Terms 1.0 y los avisos de terceros, e indicar los cambios.
- La ruta Python con C++ solo está disponible para Windows x64; Linux y macOS no están verificados.
- El suavizado de F0 de la versión 2.0.1 cambia la salida respecto a 2.0.0 sin modificar los pesos; hay que usar la rueda 2.0.1 para reproducir los resultados actuales.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yossy79/Koyori-TTS-Lite
- Modelo Large: https://huggingface.co/yossy79/Koyori-TTS-Large
- Demo web (Space): https://huggingface.co/spaces/yossy79/Koyori-TTS
- Licencia del modelo: https://huggingface.co/yossy79/Koyori-TTS-Lite/blob/main/LICENSE-model.md
- Términos de voz: https://huggingface.co/yossy79/Koyori-TTS-Lite/blob/main/speakers/koyori/NOTICE.md
- Condiciones de código y librerías: https://huggingface.co/yossy79/Koyori-TTS-Lite/blob/main/LICENSING.md
- Avisos de terceros: https://huggingface.co/yossy79/Koyori-TTS-Lite/blob/main/THIRD_PARTY_NOTICES.md
- Corpus ROHAN4600: https://github.com/mmorise/rohan4600
- Irodori-TTS v5 Small: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Muestra de audio: https://huggingface.co/yossy79/Koyori-TTS-Lite/resolve/main/samples/koyori.wav
- Textos de benchmark: https://huggingface.co/yossy79/Koyori-TTS-Lite/blob/main/benchmarks/texts.txt
- Tiempos medidos: https://huggingface.co/yossy79/Koyori-TTS-Lite/blob/main/benchmarks/times.csv
- Código fuente Python y C++: https://huggingface.co/yossy79/Koyori-TTS-Lite/resolve/main/python/koyori_tts-2.0.1-source.zip
