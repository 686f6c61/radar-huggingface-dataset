# Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.2

## Resumen
kuih-tts-yiklun-rojak-1mb-fast-0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX de menos de 1 MB de peso, publicado por Suarify. Usa la misma voz y pesos que la versión 1 MB v0.2, pero es aproximadamente el doble de rápido en un solo hilo de CPU mediante simplificaciones del cálculo de síntesis (fórmula cerrada en lugar de 96 ondas senoidales y una transformada de Fourier de dos pasos). Genera audio mono a 24 kHz.

El modelo está orientado al "rojak" malasio: inglés local, malayo y mandarín, incluyendo mezclas de esos idiomas en una misma frase. Su relevancia radica en su tamaño extremadamente reducido y su velocidad (76x tiempo real en un hilo de CPU según el autor), lo que lo hace adecuado para despliegues embebidos, navegador o entornos sin GPU.

La arquitectura completa no está detallada en la información disponible; la model card indica que consta de una parte de sonido de 0,57 M pesos y una parte de texto de 0,52 M pesos, con pesos empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto), desempaquetados una vez al cargar el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada; dos componentes (sonido y texto) con pesos empaquetados, pensada para inferencia en ONNX |
| Parametros totales | Aprox. 1,09 M (0,57 M en sonido + 0,52 M en texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Empaquetado a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto) |
| Idiomas soportados | en, ms, zh (inglés local malasio, malayo, mandarín y mezclas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un archivo de 992 KB) |

## Arquitectura y entrenamiento
La model card describe dos partes: una parte de sonido (0,57 M pesos) que partió de Yogesh 1 MB y se transfirió a esta voz con unas 600 líneas leídas por el modelo de 9 MB; y una parte de texto (0,52 M pesos) que aprendió de 5.000 líneas la temporización, tono y características del modelo de 9 MB. Los pesos se empaquetan a 8 bits para el sonido y mayoritariamente a 4 bits para el texto.

La versión "Fast" reduce la aritmética del cálculo de sonido: sustituye 96 ondas senoidales por una fórmula cerrada e implementa una transformada de Fourier en dos pasos. No se indica en la información disponible el número total de tokens, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades
- Síntesis de voz a 24 kHz, canal mono, con control de velocidad, tono (en semitonos) y rango de movimiento tonal mediante parámetros de entrada.
- Generación a partir de IDs de vocabulario Kokoro v1.1 producidos por el frontal incluido (`frontend/`), con dependencias misaki 0.9.4, jieba y pypinyin para el procesado de texto.
- Soporte de inglés local malasio, malayo y mandarín, además de frases mixtas (rojak) que alternan idiomas.
- Inferencia sobre ONNX Runtime, con ejecución en CPU; el autor indica velocidad de 76x tiempo real en un solo hilo.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso
- Anuncios y avisos en comercios malasios: el modelo admite frases mezcladas en inglés local, malayo y mandarín, ideales para mensajes que cambian de idioma en una misma locución sin cambiar de motor.
- Atención al cliente automatizada en texto a voz: las frases de ejemplo de la model card (por ejemplo, "Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu?") encajan con saludos y respuestas de IVR en malayo.
- Integración en navegador o aplicaciones web: con menos de 1 MB y formato ONNX, el modelo puede descargarse y ejecutarse en cliente sin GPU ni acceso a red durante la inferencia.
- Sistemas embebidos y dispositivos IoT: la velocidad de 76x tiempo real en un hilo de CPU permite generar avisos o alarmas locales con hardware modesto (por ejemplo, Raspberry Pi o equivalentes).
- Generación de avisos de logística y reparto: el ejemplo "Eh boss, the parcel already reach or not ah?" ilustra el registro coloquial malasio necesario para notificaciones de entrega.
- Doblaje y locuciones para contenido audiovisual corto: con control de tono, rango y velocidad, se pueden ajustar locuciones para clips o presentaciones con mezcla de mandarín e inglés.
- Prototipado y pruebas de accesibilidad: por su tamaño y licencia Apache-2.0 se puede incorporar en demos y pruebas de lectores de pantalla sin costes de infraestructura.

## Benchmarks y rendimiento
Los datos de la model card son evaluaciones propias sobre 90 líneas no vistas (20 inglés local, 20 malayo, 20 mandarín, 15 inglés + malayo, 15 mandarín + inglés):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1.46 | 1.46 | 1.64 | 1.40 |
| Error de caracteres en reconocimiento (media) | 7.9% | 8.7% | 6.5% | 9.3% |
| Error de caracteres, solo mandarín | 16.3% | 17.5% | 12.2% | 19.3% |
| Error de caracteres, solo inglés local | 6.2% | 6.6% | 5.4% | 7.7% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 76x tiempo real | 27x | 20x | no ejecutado |
| Tamano de archivo | 992 KB | 985 KB | 9.3 MB | 986 KB |

El autor advierte de que UTMOS mide calidad de sonido y no acento o tonos, y que las puntuaciones dependen de las líneas de prueba; solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware
- VRAM: no aplica inferencia en GPU; el modelo funciona con ONNX Runtime en CPU. El archivo de pesos ocupa 992 KB, por lo que la memoria necesaria en RAM es del orden de pocos megabytes, aunque no se publica la cifra exacta.
- GPU recomendadas: no disponibles ni necesarias; el diseño apunta a ejecución en CPU.
- GPU de consumo: no procede; el autor reporta 76x tiempo real en un hilo de CPU sobre un Ryzen 7 7730U.
- Opciones de despliegue: ONNX Runtime con dependencias `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS).
- Latencia y throughput: 76x tiempo real en un hilo de CPU (Ryzen 7 7730U); la velocidad en navegador no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Calidad / velocidad |
|---|---|---|---|---|---|
| kuih-tts-yiklun-rojak-1mb-fast-0.2 | Aprox. 1,09 M | en, ms, zh | Apache-2.0 | ONNX | UTMOS 1.46; 7.9% CER medio; 76x RT CPU |
| cuih-tts-yiklun-rojak-1mb-v0.2 | Aprox. 1,09 M | en, ms, zh | Apache-2.0 | ONNX | UTMOS 1.46; 8.7% CER medio; 27x RT CPU |
| cuih-tts-yiklun-rojak-9mb-v0.1 | No disponible | en, ms, zh | Apache-2.0 | No disponible | UTMOS 1.64; 6.5% CER medio; 20x RT CPU |
| cuih-tts-yogesh-rojak-1mb-v0.2 | No disponible | en, ms, zh | Apache-2.0 | ONNX (según la card) | No disponible |

Las comparativas con modelos de terceros no están disponibles en la información proporcionada; las alternativas listadas son del mismo autor y familia.

## Limitaciones y advertencias
- Las líneas en mandarín son menos claras que en el modelo de 9 MB (16.3% frente a 12.2% de error de caracteres).
- El UTMOS es bajo para esta voz (1.46 sobre 5); el autor señala que también lo es en el modelo de 9 MB.
- No hay soporte para tamil.
- Algunas frases de argot o jerga pueden sintetizarse de forma incorrecta.
- Existe riesgo de alucinación no evaluado; la model card no reporta pruebas de robustez ante entradas adversas.
- La licencia Apache-2.0 permite uso comercial y no comercial, salvo donde una licencia upstream esté declarada en el frontmatter; los términos y créditos completos están en el repositorio `suarify/kuih-tts` (`LICENSE` y `NOTICE`).
- El modelo se proporciona "AS IS" sin garantías ni responsabilidad del autor.
- La longitud de contexto y los detalles arquitectónicos completos no están disponibles en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.2
- Modelo de referencia 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Modelo de referencia 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-9mb-v0.1
- Modelo base Yogesh 1 MB: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (y siguientes `01.wav` a `10.wav` en el mismo directorio)
