# riddleswan/urdu-voice

## Resumen

Urdu voice es un paquete de dos ficheros ONNX para síntesis de voz (text-to-speech) en urdu, pensado para ejecutarse en el navegador. Lo publica el autor riddleswan como componente del motor de voz de su sitio web riddleswan.com y no es un modelo entrenado desde cero: es una reempaquetado en precisión mixta de dos modelos existentes, el sistema Matcha-TTS para urdu de AhsanTalal y el vocoder Vocos de 22 kHz de BSC-LT.

El repositorio contiene únicamente los pesos convertidos y el vocabulario del tokenizador, con un tamaño total de unos 0,1 GB, lo que lo hace adecuado para descarga ligera en clientes web. La modificación aplicada consiste en almacenar los tensores de pesos grandes como flotantes de 16 bits seguidos de una operación Cast a 32 bits, de modo que el cómputo sigue ejecutándose en precisión de 32 bits mientras se reduce el tamaño en disco.

Es relevante para desarrolladores que necesiten integrar TTS en urdu en aplicaciones web sin depender de servicios en la nube, ya que los dos ficheros ONNX pueden cargarse con ONNX Runtime Web. No obstante, se trata de un artefacto derivado de escasa difusión (cero descargas y cero likes en el momento de la consulta), por lo que conviene evaluar su calidad de forma empírica antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acústico no autorregresivo basado en flow matching condicionado por texto) + vocoder Vocos de 22 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | Pesos en fp16 con Cast a fp32 en tiempo de ejecución (precisión mixta de almacenamiento); no se documentan otras cuantizaciones |
| Idiomas soportados | Urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`matcha_tts.wfp16.onnx`, `vocos.wfp16.onnx`) más `vocab.json` |

## Arquitectura y entrenamiento

El modelo acústico es Matcha-TTS, una arquitectura de síntesis no autorregresiva que combina un encoder de texto con un decoder basado en flow matching (modelos de coincidencia de flujo condicional) para generar espectrogramas mel. Frente a los sistemas autorregresivos tipo Tacotron, este enfoque permite síntesis en paralelo y una latencia más baja y estable. El vocoder es Vocos en su variante universal de 22 kHz, un generador neuronal que convierte el espectrograma mel en forma de onda de audio.

Los datos de entrenamiento no están documentados en este repositorio, pero la model card atribuye el modelo original de AhsanTalal a un entrenamiento sobre el corpus UrduSpeech de humairawan, derivado a su vez del dataset Rasa de AI4Bharat, ambos bajo licencia CC BY 4.0. No se indica el número de horas de audio ni si hubo ajuste fino adicional. La única modificación técnica introducida por riddleswan es la conversión de los tensores de pesos grandes a fp16 con una operación Cast posterior a fp32, sin cambios en el grafo de cómputo ni en el comportamiento numérico esperado más allá del redondeo de los pesos.

## Capacidades

- Síntesis de voz a partir de texto en urdu, con salida de audio a 22 kHz mediante el vocoder Vocos.
- Ejecución en navegador mediante ONNX Runtime Web, al distribuirse como ficheros ONNX.
- Descarga reducida (aproximadamente 0,1 GB) gracias al almacenamiento de pesos en 16 bits.
- Generación de espectrogramas mel y waveform en un pipeline de dos etapas (modelo acústico y vocoder).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al urdu; no se documentan otros idiomas.

## Casos de uso

- Lectura por voz de contenido web en urdu: el par de ficheros ONNX puede cargarse con ONNX Runtime Web para narrar artículos o textos en una página sin enviar datos a un servidor externo, lo que reduce latencia y preserva la privacidad del texto del usuario.
- Accesibilidad para hablantes de urdu: integración en lectores de pantalla o extensiones de navegador que necesiten convertir texto seleccionado en audio, aprovechando que el paquete es ligero y no requiere backend.
- Asistentes conversacionales en urdu: generación de respuestas habladas en aplicaciones de chat o atención al cliente donde el texto se produce en un LLM y la locución se delega a este TTS en el cliente.
- Aprendizaje de idiomas: reproducción de frases en urdu para ejercicios de pronunciación o dictado, con la ventaja de que el modelo puede ejecutarse localmente en el dispositivo del estudiante.
- Prototipado de interfaces de voz: evaluación rápida de un pipeline TTS en urdu en demos web o notebooks antes de comprometerse con un servicio de síntesis comercial.
- Generación de audio para contenido educativo o divulgativo en urdu: locución de guiones cortos en vídeos o presentaciones donde no se requiere una voz de alta expresividad pero sí una pronunciación inteligible.
- Pruebas de integración en aplicaciones offline: al ser ficheros ONNX sin dependencias de red, resultan útiles en entornos con conectividad limitada o restricciones de envío de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad (MOS, WER, MCD), latencia ni throughput, ni comparaciones con otros sistemas TTS en urdu.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) el modelo cabe holgadamente en memoria de cualquier GPU consumer, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; al ejecutarse en navegador mediante ONNX Runtime Web, puede funcionar con aceleración WebGPU o WebAssembly en CPU, sin GPU dedicada.
- Cabe en GPU consumer: sí, por el reducido tamaño de los pesos, aunque no se especifican modelos concretos ni requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (Web, con WebGPU o WASM), y en servidor cualquier runtime compatible con ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| riddleswan/urdu-voice | TTS Matcha-TTS + Vocos, pesos fp16 | Urdu | ONNX | Apache-2.0 | Hugging Face, 0 descargas |
| AhsanTalal/urdu-matcha-tts | TTS Matcha-TTS (modelo original) | Urdu | no disponible en la informacion | Apache-2.0 | Hugging Face |
| BSC-LT/vocos-mel-22khz | Vocoder Vocos 22 kHz (componente) | Independiente del idioma | ONNX | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros sistemas TTS en urdu comparables en la información proporcionada, por lo que la comparación se limita a aspectos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Artefacto derivado: no es un modelo entrenado por el autor, sino una conversión de pesos de terceros; los méritos y defectos de calidad heredan del modelo original de AhsanTalal.
- Sin métricas de calidad publicadas: no hay evaluaciones de inteligibilidad, naturalidad ni prosodia en urdu, por lo que la calidad real es desconocida.
- Riesgo de alucinación en TTS: como todo sistema de síntesis, puede producir pronunciaciones incorrectas, omisiones o artefactos ante texto con números, siglas, puntuación atípica o préstamos lingüísticos.
- Cobertura limitada al urdu: no se documenta soporte para otros idiomas ni para code-switching con inglés, habitual en el uso real del urdu.
- Sin datos de sesgos: no se documenta la composición demográfica del corpus UrduSpeech ni posibles sesgos de género, acento o registro.
- Licencia Apache-2.0 para los ficheros, pero los datos de entrenamiento subyacentes son CC BY 4.0 (UrduSpeech y Rasa), lo que conviene verificar si se redistribuye el modelo o se usa comercialmente.
- Escasa validación comunitaria: cero descargas y cero likes en el momento de la consulta, sin issues ni discusiones que permitan anticipar problemas de integración.
- Fecha de creación futura (2026-12-08) en los metadatos de Hugging Face, lo que sugiere que el repositorio puede ser reciente o que la fecha no es fiable; conviene revisar la versión antes de fijar una dependencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riddleswan/urdu-voice
- Modelo original Matcha-TTS para urdu: https://huggingface.co/AhsanTalal/urdu-matcha-tts
- Vocoder Vocos 22 kHz: https://huggingface.co/BSC-LT/vocos-mel-22khz
- Dataset UrduSpeech: https://huggingface.co/datasets/humairawan/UrduSpeech
- Dataset Rasa de AI4Bharat: https://huggingface.co/datasets/ai4bharat/Rasa
- Demostración en el sitio del autor: https://riddleswan.com/tools/text-to-speech
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
