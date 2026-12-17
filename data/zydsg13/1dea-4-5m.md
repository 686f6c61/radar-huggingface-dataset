# zydsg13/1dea-4.5M

## Resumen

1dea-4.5M es un sistema de síntesis de voz (text-to-speech)离线 de código abierto orientado a dispositivos Android de bajo coste. Lo mantiene el autor zydsg13 (bajo el nombre CodeName-Ultimatum) y deriva de la familia de modelos tiny-voca, adaptada específicamente para procesadores ARMv7 de 32 bits (`armeabi-v7a`) mediante cuantización de pesos y optimización de diccionarios de pronunciación. El modelo resuelve el problema de la síntesis de voz sin conexión y sin GPU en hardware muy limitado, como televisores, proyectores o asistentes de voz embebidos.

Cada voz se distribuye como un archivo SafeTensors independiente de unos 4,5 millones de parámetros y entre 5,07 y 5,09 MB de pesos (mayoritariamente INT8). El paquete completo de mandarín (motor compartido más paquete de idioma) ocupa 6,17 MB. Genera audio PCM16 mono a 24 kHz y soporta cinco idiomas: chino mandarín, inglés, japonés, ruso y portugués de Brasil.

Su relevancia actual radica en que demuestra que es posible ejecutar TTS neuronal de calidad aceptable en CPUs de 32 bits sin red ni acelerador, con un factor de tiempo real (RTF) mediano de 0,223 a 0,273 en un Allwinner H313 con tres hilos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de tiny-voca (arquitectura neuronal de síntesis de voz), adaptada a ARMv7 |
| Parametros totales | ~4,5 M por voz (4.532.875 a 4.545.547; la voz English Detail tiene 3.690.093) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de síntesis de voz, no de texto) |
| Tipos de cuantizacion | Pesos mayoritariamente INT8 en las cinco voces por defecto; English Detail en FP16 |
| Idiomas soportados | Chino mandarín (zh-CN), inglés (en-US), japonés (ja-JP), ruso (ru-RU), portugués de Brasil (pt-BR) |
| Licencia | No disponible en la información proporcionada |
| Formato de pesos | SafeTensors (un archivo por voz) |
| Frecuencia de muestreo | 24 kHz mono PCM16 |
| Plataforma objetivo | Android API 29+, solo ARM de 32 bits (armeabi-v7a) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en tiny-voca, una arquitectura neuronal ligera de síntesis de voz. Para esta adaptación se convirtieron y cuantizaron los pesos a ARMv7 y se optimizaron los diccionarios de pronunciación. Según la model card, no se realizó entrenamiento adicional para las voces por defecto: son adaptaciones directas de los modelos upstream de tiny-voca (mandarín, inglés y japonés). La voz English Detail es una excepción, ya que utiliza un generador de forma de onda más pequeño entrenado específicamente para este proyecto y almacena los pesos principalmente en FP16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de técnicas como RLHF o DPO, dado que se trata de modelos de síntesis de voz y la model card no detalla el proceso de entrenamiento upstream.

## Capacidades

- Síntesis de voz offline en cinco idiomas: chino mandarín, inglés (dos voces: femenina por defecto y masculina "Detail"), japonés, ruso y portugués de Brasil.
- Generación de audio a 24 kHz mono PCM16 sin necesidad de red ni GPU.
- Ejecución en CPUs ARMv7 de 32 bits (Android API 29+).
- Segmentación automática de texto largo en fronteras de frase para streaming de audio por bloques.
- Tiempo hasta el primer bloque de audio de 462 a 731 ms (mediana) con el modelo ya cargado.
- Factor de tiempo real (RTF) mediano entre 0,223 y 0,273 según el idioma.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto/visión, al ser un modelo puramente de síntesis de voz.

## Casos de uso

- Avisos de televisores y proyectores: el modelo está pensado para menús y prompts de dispositivos de consumo con CPU ARMv7, donde el bajo consumo de memoria (5 MB por voz) y la ausencia de red permiten integrar anuncios de voz en firmware con recursos muy limitados.
- Asistentes de voz embebidos sin conexión: en dispositivos IoT o electrodomésticos con Android antiguo, el modelo puede leer respuestas y notificaciones localmente sin depender de servicios en la nube, con RTF inferior a 0,3.
- Anuncios de conectividad Bluetooth: la model card muestra ejemplos reales de frases como "Your Bluetooth speaker is connected" en los cinco idiomas, un caso típico de confirmación de estado en altavoces y auriculares inteligentes.
- Lectura de notificaciones y accesibilidad: en aplicaciones Android de accesibilidad, el modelo puede convertir texto en voz para usuarios con discapacidad visual, funcionando incluso sin conectividad.
- Sistemas de megafonía o información en transporte público: con RTF de ~0,25 y audio de 24 kHz, es viable generar avisos pregrabados dinámicamente en terminales de bajo coste.
- Kioscos interactivos multilingües: al soportar cinco idiomas con paquetes de ~5 MB, se pueden instalar varias voces en un mismo dispositivo para atender usuarios en distintos idiomas sin descargar nada en tiempo de ejecución.

## Benchmarks y rendimiento

Resultados medidos en un Allwinner H313 con tres hilos de CPU, Android de 32 bits (API 29), con el modelo ya cargado:

| Voz | Entradas | RTF mediano | Primer bloque (mediana) |
|---|---:|---:|---:|
| Mandarín | 22 | 0,223 | 462 ms |
| Inglés US | 32 | 0,247 | 521 ms |
| Japonés | 22 | 0,273 | 693 ms |
| Ruso | 22 | 0,244 | 571 ms |
| Portugués de Brasil | 22 | 0,256 | 731 ms |

El RTF se define como el tiempo de síntesis dividido por la duración del audio. El tiempo hasta el primer bloque excluye la carga del modelo, el búfer de reproducción y la latencia del altavoz. No se han publicado resultados de benchmarks adicionales (como MOS o comparativas con otros sistemas TTS) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- Memoria: aproximadamente 5 MB de pesos por voz (INT8) más el motor compartido; el paquete completo de mandarín ocupa 6,17 MB.
- CPU objetivo: ARMv7 de 32 bits (`armeabi-v7a`), Android API 29 o superior. Las mediciones se realizaron en un Allwinner H313 con tres hilos.
- GPU recomendadas: no disponible; no se requiere GPU.
- Compatibilidad con GPU de consumo: no aplica, ya que el modelo no está pensado para GPU.
- Opciones de despliegue: SDK de Android incluido en el repositorio (`android/README.md`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: RTF mediano de 0,223 a 0,273 y primer bloque de 462 a 731 ms en el hardware de referencia.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos TTS en la información disponible. Como referencia estructural, el modelo deriva de tiny-voca, cuyos modelos upstream (mandarín, inglés y japonés) están disponibles en Hugging Face, pero no se ofrecen datos comparativos de parámetros, contexto ni rendimiento frente a alternativas como Piper, Coqui TTS o sistemas TTS de Android.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible consultar `NOTICES.md` en el repositorio antes de integrarlo en producción.
- Solo es compatible con Android API 29+ y ARM de 32 bits (`armeabi-v7a`); no funciona en ARM64, x86 ni en otros sistemas operativos sin adaptación.
- Las cinco voces por defecto son femeninas; solo el inglés dispone de una voz masculina ("Detail"), que además usa un motor distinto y pesos en FP16.
- No se ha realizado entrenamiento adicional en las voces por defecto: son adaptaciones de modelos upstream, lo que puede limitar la naturalidad o la cobertura de casos lingüísticos complejos.
- Los benchmarks se midieron en un único dispositivo (Allwinner H313 con tres hilos); el rendimiento en otros SoC puede variar.
- Al ser un modelo de síntesis de voz, no tiene capacidades de razonamiento, tool calling ni comprensión de texto; su única función es convertir texto en audio.
- No se dispone de datos sobre sesgos, calidad subjetiva (MOS) ni comportamiento en textos largos o con caracteres fuera del conjunto soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zydsg13/1dea-4.5M
- README en chino: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/README_zh.md
- SDK de Android: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/android/README.md
- Formato de tensores: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/weights/FORMAT.md
- Fuentes y licencias: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/NOTICES.md
- Resultados por voz (CSV): https://huggingface.co/zydsg13/1dea-4.5M/blob/main/assets/female-results.csv
- Proyecto tiny-voca: https://github.com/n4ze3m/tiny-voca
- Modelo upstream mandarín: https://huggingface.co/AllenReder/tiny-voca-chinese
- Modelo upstream inglés: https://huggingface.co/oddadmix/tiny-voca-english
- Modelo upstream japonés: https://huggingface.co/gachimoto/tiny-voca
