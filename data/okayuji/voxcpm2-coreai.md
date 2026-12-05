# okayuji/voxcpm2-coreai

## Resumen

VoxCPM2 for Core AI es una conversión del modelo de síntesis de voz openbmb/VoxCPM2 al formato Core AI de Apple, publicada por el usuario okayuji. Su objetivo es ejecutar generación de voz de 48 kHz de forma local en un Mac con silicio de Apple, sin depender de servicios en la nube ni de conexión a internet. La conversión se distribuye en dos carpetas de pesos, FP32 y FP16, y se apoya en el runtime Swift y la app de demostración del repositorio coreai-samples.

El modelo hereda de VoxCPM2 la capacidad de diseño de voz por descripción textual: el usuario escribe una descripción entre paréntesis al inicio del texto (por ejemplo, "voz femenina joven, suave y tranquila") y el sistema sintetiza una voz sintética coherente con esa descripción, sin necesidad de una grabación de referencia. Está pensado para desarrolladores que exploran generación de voz local en macOS 27 con Core AI, no para iPhone ni para clonación de voz a partir de audio.

La relevancia actual reside en que demuestra que un modelo TTS de gran tamaño puede ejecutarse en hardware de consumo con latencias razonables: en un M5 Max, el FP16 genera un segundo de audio en 0,275 segundos, con un pico de memoria de proceso de unos 8,4 GB. La licencia Apache 2.0 facilita su integración en productos comerciales, aunque la conversión no implementa streaming ni clonación por referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base VoxCPM2 es un sistema TTS con componentes tslm, ralm, proj, locenc, dit y vae (difusión latente y tokenizador de texto) |
| Parametros totales | No disponible (tamano del repo: 14,0 GB; FP32: 9.349.325.520 bytes; FP16: 4.677.413.664 bytes) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Maximo 144 tokens de texto tras colapsar espacios y dividir tokens de caracteres chinos multi-caracter |
| Tipos de cuantizacion | FP32 y FP16 (carpetas separadas); en FP16, RMSNorm y la embedding temporal sinusoidal se calculan en 32 bits |
| Idiomas soportados | Japones (ja) e ingles (en); el modelo base podría soportar más, pero la conversión solo se verificó con estos dos |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI assets (seis componentes: tslm, ralm, proj, locenc, dit, vae), manifest.json, tokenizer.json, LICENSE y NOTICE |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base VoxCPM2 más allá de los nombres de sus seis componentes Core AI: tslm, ralm, proj, locenc, dit y vae. La presencia de un componente dit (probablemente Diffusion Transformer) y un vae sugiere un enfoque de difusión latente para la generación de audio, con un tokenizador de texto (tslm) y posiblemente un modelo de lenguaje autorregresivo (ralm). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a Core AI no reentrena el modelo: transforma los pesos originales de PyTorch a un formato ejecutable por el runtime Swift de Apple, con dos variantes de precisión. El autor documenta una verificación exhaustiva del FP32 contra la implementación original de PyTorch: 3.934 comparaciones sobre cinco frases con un error máximo de 0,001 respecto al valor de referencia máximo, y las 239 decisiones de parada coinciden. En la generación FP32 desde texto, tres de 239 parches se sustituyeron por el valor original bajo reglas documentadas antes de continuar la comparación. No se han publicado detalles sobre el proceso de entrenamiento del modelo base en esta información.

## Capacidades

- Generación de voz a partir de texto con salida de 48 kHz mono en Float32 WAV, con 7.680 muestras por parche y diez pasos de solver con guía 2.0.
- Diseño de voz por descripción textual: el usuario introduce una descripción entre paréntesis al inicio del texto y el modelo sintetiza una voz coherente con ella, sin audio de referencia.
- Soporte de japonés e inglés verificado en la conversión; el modelo base podría soportar más idiomas, pero no se ha validado.
- Generación local en macOS 27 sobre silicio de Apple mediante Core AI, sin conexión a internet ni servicios en la nube.
- Ejecución con runtime Swift y app de demostración con interfaz gráfica para descargar el modelo, introducir texto y generar voz.
- Verificación de integridad de los archivos mediante tamaño y SHA-256 en la app de demostración.
- No implementa clonación de voz a partir de una grabación de referencia, streaming de audio ni ejecución en iPhone.

## Casos de uso

- Síntesis de voz local para asistentes en macOS: el modelo permite generar respuestas habladas en japonés e inglés sin enviar texto a un servidor, con una latencia de 0,275 segundos por segundo de audio en FP16 sobre M5 Max, adecuada para interacciones conversacionales.
- Accesibilidad en aplicaciones de escritorio: integración en lectores de pantalla o herramientas de lectura en voz alta para usuarios con discapacidad visual, aprovechando la generación de 48 kHz y la posibilidad de describir la voz deseada para personalizar la experiencia.
- Prototipado de interfaces de voz: desarrolladores que necesitan generar locuciones de prueba con voces sintéticas descritas por texto, sin depender de grabaciones ni de servicios externos, con la ventaja de que el modelo se ejecuta íntegramente en el Mac.
- Generación de audio para contenidos multimedia: creación de voces en off para vídeos, pódcast o demostraciones de producto en japonés e inglés, con control sobre el timbre y el estilo mediante la descripción textual.
- Investigación en TTS sobre Core AI: estudio comparativo de precisión FP32 frente a FP16, análisis de latencia y memoria en hardware Apple, y validación de conversiones de modelos de difusión a Core AI, con registros de validación publicados.
- Educación y aprendizaje de idiomas: generación de frases de ejemplo en japonés e inglés con voces variadas descritas por el usuario, para practicar comprensión auditiva o pronunciación en un entorno local y privado.
- Pruebas de integración en pipelines de CI: uso del host Python o del runtime Swift para generar audio de referencia en tests automatizados, verificando que las salidas cumplen los criterios de parada y las tolerancias documentadas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento en hardware Apple M5 Max (Mac17,6, 128 GB RAM, macOS 27.2.1, Xcode 27.2, Core AI con especialización GPU, una petición a la vez, 2026-11-17). No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de voz) en la información disponible; el autor indica explícitamente que la calidad de escucha no ha sido puntuada.

| Metrica | FP32 | FP16 |
|---|---:|---:|
| Archivos | 22 | 22 |
| Bytes | 9.349.325.520 | 4.677.413.664 |
| Tiempo por parche | 69,9 ms | 44,0 ms |
| Tiempo por segundo de audio | 0,437 s | 0,275 s |
| Apertura + carga | 3,3 s + 3,1 s | 1,7 s + 1,1 s |
| Memoria de proceso en carga | ~16,5 GB | ~8,4 GB |
| Mediana de 15 generaciones (host Python) | 0,456 s por segundo de audio | 0,294 s por segundo de audio |

Un parche equivale a 0,16 segundos de audio. Los tiempos por parche son la mediana de cinco frases tras un calentamiento, en build release. En otras ejecuciones registradas, la primera generación FP16 tras abrir el modelo (incluyendo la carga) tardó 5,4 y 6,4 segundos para 2,4 segundos de audio. La memoria es el tamaño residente del proceso tras una generación, que volvió a ~0,2 GB tras liberar el modelo.

## Requisitos de hardware

- VRAM/memoria estimada: FP16 requiere unos 8,4 GB de memoria de proceso en carga; FP32 requiere unos 16,5 GB. Medido en un M5 Max con 128 GB de RAM.
- GPU recomendadas: Apple M5 Max (medido); no se especifican otros chips Apple, pero al ser Core AI con especialización GPU, se espera compatibilidad con silicio Apple reciente con macOS 27.
- Cabe en GPU de consumo: sí, en Mac con silicio de Apple; no se indica soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: runtime Swift de coreai-samples con app de demostración para macOS; host Python en el mismo Mac; descarga mediante Hugging Face CLI con el comando `hf download okayuji/voxcpm2-coreai --include "fp16/*" --local-dir ./VoxCPM2`.
- Latencia y throughput: 0,275 s por segundo de audio en FP16 y 0,437 s en FP32 (M5 Max, build release, una petición a la vez); primera generación FP16 tras carga entre 5,4 y 6,4 s para 2,4 s de audio.
- Requisitos de compilación: Xcode 27 y Rust/Cargo para construir la app de demostración.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base openbmb/VoxCPM2 sería la referencia natural, pero no se incluyen sus especificaciones ni las de alternativas TTS como XTTS, Bark o Piper en esta información. No disponible.

## Limitaciones y advertencias

- No implementa clonación de voz a partir de una grabación de referencia; solo diseño de voz por descripción textual.
- No implementa streaming de audio; la generación es por parches completos.
- No está pensado para iPhone; solo macOS 27 con silicio de Apple.
- Límite estricto de 144 tokens de texto tras el procesamiento; el texto más largo se rechaza, no se trunca.
- Solo se ha verificado con japonés e inglés; otros idiomas del modelo base no están validados en esta conversión.
- La calidad de escucha no ha sido puntuada; el mismo texto y semilla producen audio diferente en FP16 y FP32.
- La primera generación FP32 tras la especialización tarda más y no fue cronometrada en los registros.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero al ser un modelo TTS, puede generar prosodia o pronunciaciones incorrectas en textos ambiguos o fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE incluidos en cada carpeta.
- La app de demostración fija cada archivo por tamaño y SHA-256; modificar los pesos invalida la verificación.
- Requiere Xcode 27 y Rust/Cargo para compilar la demo, lo que añade complejidad al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okayuji/voxcpm2-coreai
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio coreai-samples: https://github.com/oka-yuji/coreai-samples
- Guía VoxCPM2 en coreai-samples: https://github.com/oka-yuji/coreai-samples/blob/main/docs/voxcpm2.md
- Registro de validación de la conversión: https://github.com/oka-yuji/coreai-samples/blob/main/docs/validation/voxcpm2-conversion-20261117.md
- Pull requests de referencia: #589, #590, #591, #592 y #594 en el repositorio coreai-samples
- Documentación de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
- Muestras de audio: https://huggingface.co/okayuji/voxcpm2-coreai/resolve/main/samples/voice-design-ja.wav y https://huggingface.co/okayuji/voxcpm2-coreai/resolve/main/samples/voice-design-en.wav
