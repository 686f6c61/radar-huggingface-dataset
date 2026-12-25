# NikitHamal/sakhiya-laya-bi

## Resumen

Sakhiya Laya Bilingual es un modelo de síntesis de voz (text-to-speech) compacto y bilingüe para nepalí (`ne`) e inglés (`en`), desarrollado por Nikit Hamal. Emplea una arquitectura de codificador-decodificador neuronal propietaria denominada Sakhiya Laya, combinada con un sintetizador fuente-filtro ligero llamado `LayaSF`, que convierte fonemas y parámetros prosódicos en audio a 24 kHz en mono.

El modelo destaca por su tamaño extremadamente reducido: 4,5 millones de parámetros, con pesos cuantizados a 4,95 MB en ONNX INT8 y 4,62 MB en GGUF Q8_0. Esta compacidad permite ejecutar inferencia en CPU con fines de despliegue en dispositivos con recursos limitados, algo poco habitual en TTS neuronal. Además, soporta conmutación de código (code-switching) nepalí-inglés, un caso frecuente en hablantes bilingües de Nepal.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva con atribución para aplicaciones de accesibilidad yatención al cliente en nepalí, un idioma con escasa cobertura en el ecosistema TTS open source. La versión publicada en el Hub es de tipo "preview" y el modelo se encuentra en estado inicial de publicación (19 descargas, 0 valoraciones positivas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador fuente-filtro `LayaSF` |
| Parámetros totales | 4.555.181 (4,5 M) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (ONNX) y Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) e inglés (`en`), con conmutación de código |
| Licencia | Sakhiya Preview Model License v1.0 (uso personal, educativo, investigación y comercial con atribución) |
| Formato de pesos | ONNX (INT8) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

Sakhiya Laya Bilingual se compone de dos módulos principales. En primer lugar, un codificador de fonemas y prosodia bilingüe que procesa la entrada textual mediante una tabla de símbolos fonéticos definida en `config.json`. En segundo lugar, un decodificador de parámetros acústicos que transforma la representación del codificador en parámetros de control para el sintetizador `LayaSF`, un generador fuente-filtro de procesamiento digital de señal que sintetiza la forma de onda final a 24.000 Hz en mono.

El modelo está separado en dos archivos ONNX (codificador de 1,95 MB y decodificador de 3,01 MB, ambos INT8) y un paquete GGUF nativo cuantizado a Q8_0 de 4,62 MB. No se proporcionan en la model card datos sobre el volumen de tokens de entrenamiento, la composición del corpus, la existencia de refuerzo con retroalimentación humana o ajuste por preferencias directo, ni si se ha aplicado alguna técnica de destilación o compresión más allá de la cuantización a 8 bits.

## Capacidades

- Síntesis de voz en nepalí (`ne`) e inglés (`en`), incluidas frases mezcladas con conmutación de código nepalí-inglés.
- Generación de audio a 24 kHz en mono con parámetros de síntesis fuente-filtro.
- Procesamiento de texto a audio mediante tabla de fonemas y parámetros DSP configurables.
- Ejecución en CPU gracias a su tamaño reducido (4,5 M de parámetros).
- Distribución en dos formatos: ONNX (INT8) para ONNX Runtime y GGUF (Q8_0) para el runtime nativo del proyecto.
- No se documentan capacidades de control de emociones, clonación de voz, soporte de SSML ni estilos prosódicos avanzados.

## Casos de uso

- Atención al cliente en nepalí: el modelo permite generar respuestas habladas en nepalí desde un sistema IVR o chatbot, con la ventaja de ejecutarse en CPU y no requerir GPU, lo que abarata el despliegue en centros de llamadas con recursos limitados.
- Lectura de textos para accesibilidad: aplicaciones de lectura de pantalla para usuarios invidentes en nepalí pueden integrar el modelo como motor TTS local, aprovechando sus 4,62 MB para incluirlo en la propia aplicación sin descargas adicionales.
- Contenido educativo bilingüe: generación de audiolibros o materiales didácticos donde aparecen frases en nepalí mezcladas con términos técnicos en inglés, gracias al soporte de conmutación de código.
- Asistentes de voz en dispositivos embebidos: su tamaño en INT8 ONNX permite desplegar TTS en placas como Raspberry Pi u otros sistemas ARM de bajo consumo, integrando el modelo en un asistente local.
- Prototipado de interfaces de voz en investigación: investigadores en procesado de habla pueden usar el modelo como línea base ligera bilingüe o como componente de argumento en estudios sobre síntesis fuente-filtro.
- Generación de avisos y notificaciones habladas: anuncios automáticos en transporte público, hospitales o comercios locales que alternan mensajes en nepalí e inglés, con inferencia local y sin coste por petición.
- Herramientas de doblaje o locución de bajo coste: generación de borradores narrativos en inglés o nepalí para vídeos explicativos antes de una locución humana definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de los formatos. El modelo pesa 4,95 MB en ONNX INT8 y 4,62 MB en GGUF Q8_0, por lo que el consumo reside principalmente en buffers de cómputo y en la síntesis de audio.
- GPU recomendadas: no son necesarias. El modelo está pensado para ejecutarse en CPU. Si se usa GPU, cualquier tarjeta consumer moderna (RTX 3060 o superior) es más que suficiente.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo e incluso en GPUs integradas y CPU. El propio autor indica que el modelo es utilizable en CPU.
- Opciones de despliegue: ONNX Runtime (para los archivos `laya_enc.int8.onnx` y `laya_dec.int8.onnx`), o el runtime nativo del proyecto para `model.q8_0.gguf`. La integración se documenta en `INTEGRATION.md` del repositorio GitHub. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La síntesis fuente-filtro a 24 kHz y con 4,5 M de parámetros sugiere baja latencia en CPU, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya Laya Bilingual | 4,5 M | No disponible | ne, en | Sakhiya Preview Model License 1.0 | Hub de Hugging Face y GitHub |
| Piper (proyecto similar de TTS en CPU) | ~15-65 M por voz | No aplica | Multiidioma | MIT | GitHub y Hugging Face |
| Coqui XTTS-v2 | ~470 M | No disponible | 17 idiomas (nepalí no confirmado) | Coqui Public Model License | Hugging Face y GitHub |
| MMS-TTS (Meta) | ~36 M | No disponible | Más de 1.000 idiomas (nepalí disponible) | CC-BY-NC 4.0 | Hugging Face |

La comparativa muestra que Sakhiya Laya Bilingual es el modelo más pequeño de la tabla, lo que le da una ventaja clara en despliegue en CPU y dispositivos embebidos. Su limitación principal es la escasa documentación pública sobre benchmarks y la ausencia de datos de habilidades fuera del bilingüismo nepalí-inglés. Piper y MMS-TTS ofrecen más idiomas y mayor comunidad, mientras que XTTS-v2 apuesta por clonación de voz y mayor sofisticación prosódica a cambio de mayor tamaño y una licencia más restrictiva.

## Limitaciones y advertencias

- Modelo en estado preview: la model card lo etiqueta explícitamente como vista previa, por lo que la calidad y la estabilidad no están garantizadas para producción.
- Sin benchmarks publicados: no hay evaluación objetiva de inteligibilidad, naturalidad (MOS) ni rendimiento frente a modelos de referencia.
- Cobertura lingüística limitada: solo nepalí e inglés. No se documenta comportamiento en otros idiomas ni en dialectos regionales del nepalí.
- Riesgo de alucinación y errores de pronunciación: al ser un modelo TTS pequeño, es probable que cometa errores en nombres propios, siglas y terminología técnica en inglés o nepalí, aunque no se documenta hasta qué punto.
- Licencia con restricciones: la Sakhiya Preview Model License v1.0 permite uso comercial con atribución obligatoria ("Voice by Sakhiya" más enlace a https://github.com/NikitHamal/Sakhiya), pero prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con las salidas o con los pesos, y suplantar identidades. Cualquier uso comercial debe revisar el texto íntegro de la licencia en el repositorio.
- Atribución obligatoria: cualquier producto derivado debe mostrar la atribución indicada, lo que puede afectar a la integración en aplicaciones cerradas o interfaces sin espacio para créditos.
- Dependencia de documentación del repositorio: la tabla de fonemas y los parámetros DSP residen en `config.json`, y la guía de integración está en GitHub; sin ellos el modelo no es funcional por sí solo desde el Hub.
- Sin datos sobre sesgos: no se informa de sesgos de voz, género o acento en los datos de entrenamiento.
- Riesgo de mantenimiento: el proyecto tiene pocas descargas y ningún "me gusta" en el Hub, y depende de un único autor, con el riesgo de mantenimiento que ello implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya-bi
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de modelos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
