# zydsg13/1dea-4.5M

## Resumen

1dea-4.5M es un modelo de síntesis de voz (text-to-speech) ultraligero desarrollado por zydsg13 (mantenido por CodeName-Ultimatum), diseñado para ejecutarse de forma completamente offline en dispositivos Android de bajo coste con CPU ARMv7 de 32 bits y NEON. Cada voz se distribuye como un paquete independiente de unos 4,5 millones de parámetros y entre 5,07 y 5,09 MB de pesos, con audio de salida a 24 kHz mono PCM16 y sin necesidad de GPU ni conexión de red.

El modelo cubre cinco idiomas (chino mandarín, inglés, japonés, ruso y portugués brasileño) y está pensado para escenarios embebidos como avisos de TV, menús de proyector y asistentes de voz. La arquitectura se basa en una adaptación de tiny-voca para ARMv7 con pesos cuantizados y diccionarios optimizados; la voz inglesa "Detail" es una variante masculina separada de 3,7M parámetros con un generador de forma de onda propio.

Su relevancia radica en que demuestra que la síntesis de voz de calidad razonable puede caber en menos de 10 MB y ejecutarse en tiempo real en hardware muy limitado, lo que lo hace útil para fabricantes de dispositivos IoT y aplicaciones Android que necesitan TTS sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptación de tiny-voca para ARMv7 (red neuronal de síntesis de voz; detalles internos no disponibles) |
| Parametros totales | ~4,5M por voz (4.532.875–4.545.547 en las voces por defecto; 3.690.093 en la voz inglesa Detail) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de síntesis de voz, no de texto) |
| Tipos de cuantizacion | Principalmente INT8 en las cinco voces por defecto; FP16 en la voz inglesa Detail |
| Idiomas soportados | Chino mandarín (zh-CN), inglés (en-US), japonés (ja-JP), ruso (ru-RU), portugués brasileño (pt-BR) |
| Licencia | Por componente (licenses-by-component); código SDK original con uso comercial libre con atribución y avisos |
| Formato de pesos | SafeTensors (un archivo por voz) |

## Arquitectura y entrenamiento

La información disponible indica que las voces estándar adaptan el proyecto tiny-voca para ARMv7, empleando pesos cuantizados y diccionarios optimizados para reducir el consumo de memoria y CPU. La voz inglesa "Detail" utiliza un generador de forma de onda más pequeño, entrenado específicamente para este proyecto, y se almacena mayoritariamente en FP16. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

El diseño está orientado a la inferencia en CPU de 32 bits con NEON: cada voz ocupa alrededor de 5 MB, el motor compartido y el paquete de idioma chino suman 6,17 MB en total, y la síntesis se realiza con tres hilos de CPU. El texto largo se divide en límites de frase para mantener la latencia de primer bloque por debajo del segundo en el hardware probado (Allwinner H313).

## Capacidades

- Síntesis de voz offline en cinco idiomas: chino mandarín, inglés, japonés, ruso y portugués brasileño.
- Audio de salida a 24 kHz mono PCM16.
- Voces femeninas por defecto para los cinco idiomas; inglés dispone además de una voz masculina ("Detail").
- Control de velocidad de habla ajustable por el usuario.
- Ejecución en Android API 29+ sobre ARMv7 de 32 bits con NEON, sin GPU ni red.
- División automática de texto largo en límites de frase para streaming por bloques.
- Paquetes de voz de tamaño reducido (5–9 MB) con carga en tiempo de ejecución.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Avisos de voz en televisores y decodificadores: el modelo permite anunciar estados de conexión (por ejemplo, emparejamiento Bluetooth) con síntesis local en menos de 0,3 veces el tiempo real, sin depender de servicios en la nube ni de conectividad.
- Menús y guías habladas en proyectores: con paquetes de voz de ~5 MB y latencia de primer bloque de 462–731 ms, es viable leer opciones de menú y mensajes de estado en dispositivos con poca memoria.
- Asistentes de voz embebidos en Android de gama baja: la compatibilidad con ARMv7 y la ausencia de requisitos de GPU permiten integrar TTS en dispositivos con SoC como el Allwinner H313.
- Aplicaciones de accesibilidad: lectura de notificaciones, mensajes y controles de interfaz en cinco idiomas para usuarios con discapacidad visual en terminales antiguos.
- Automatización del hogar e IoT: anuncios locales de eventos (puertas, sensores, alarmas) en dispositivos con conectividad intermitente, donde la síntesis offline evita fallos por caída de red.
- Kioscos y señalización digital: mensajes pregrabados dinámicamente en varios idiomas para pantallas informativas en comercios o transporte, con control de velocidad para adaptarse al contexto.
- Prototipado de interfaces conversacionales: gracias al espacio web de demostración y al SDK de Android, se puede evaluar la calidad de las seis voces antes de integrarlas en un producto.

## Benchmarks y rendimiento

Los datos publicados corresponden a pruebas en un Allwinner H313 con Android de 32 bits (API 29) y tres hilos de CPU, con los modelos ya cargados:

| Voz | Entradas | RTF mediano | Primer bloque mediano |
|---|---:|---:|---:|
| Mandarín | 22 | 0,223 | 462 ms |
| Inglés (EE. UU.) | 32 | 0,247 | 521 ms |
| Japonés | 22 | 0,273 | 693 ms |
| Ruso | 22 | 0,244 | 571 ms |
| Portugués brasileño | 22 | 0,256 | 731 ms |

El RTF (real-time factor) indica que la síntesis tarda entre 0,223 y 0,273 segundos por cada segundo de audio generado. No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es exclusivamente en CPU.
- Memoria: cada voz ocupa 5,07–5,09 MB en las voces por defecto y 7,46 MB en la voz inglesa Detail; el motor compartido y el paquete de chino mandarín suman 6,17 MB.
- GPU recomendadas: no se requiere GPU; el modelo está diseñado para CPU ARMv7 de 32 bits con NEON (`armeabi-v7a`).
- Compatibilidad con GPU de consumo: no aplica; no hay soporte GPU documentado.
- Sistema operativo: Android API 29 o superior.
- Opciones de despliegue: SDK de Android incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS).
- Latencia y throughput: RTF mediano de 0,223–0,273 y primer bloque de 462–731 ms en Allwinner H313 con tres hilos de CPU.
- Hardware de referencia probado: Allwinner H313.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos TTS en la información disponible. Como referencia estructural, los modelos TTS ligeros para dispositivos embebidos suelen medirse en tamaño de pesos, latencia de primer bloque y RTF, pero no hay datos de terceros en la documentación proporcionada para establecer una comparación rigurosa.

## Limitaciones y advertencias

- La licencia es "licenses-by-component": el código SDK original permite uso comercial libre con atribución y avisos, pero los pesos y componentes upstream tienen licencias propias que deben revisarse en NOTICES.md antes de su uso comercial.
- Solo hay una voz por idioma en las voces por defecto (femenina), salvo en inglés, que añade una voz masculina; no hay control de estilo emocional ni de prosodia más allá de la velocidad.
- El modelo no acepta texto como entrada de un LLM ni tiene ventana de contexto: es exclusivamente un sintetizador de voz.
- La calidad y naturalidad no están cuantificadas con métricas objetivas (MOS, WER) en la información disponible.
- El rendimiento medido corresponde a un hardware concreto (Allwinner H313, tres hilos); en dispositivos más lentos la latencia de primer bloque puede superar el segundo.
- No se documentan sesgos lingüísticos ni de género en las voces más allá de la disponibilidad de una única voz femenina por idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- La fecha de creación indicada (2026-12-17) es posterior a la redacción habitual de fichas; conviene verificar la vigencia de los enlaces y pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zydsg13/1dea-4.5M
- Demostración en el navegador: https://huggingface.co/spaces/zydsg13/1dea
- README en chino: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/README_zh.md
- SDK de Android: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/android/README.md
- Licencia del SDK: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/android/LICENSE.md
- Avisos de licencias upstream: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/NOTICES.md
- Formato de tensores: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/weights/FORMAT.md
- Proyecto de ejemplo Android: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/examples/README.md
- Benchmarks de memoria y carga: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/benchmarks/README.md
- Notas de versión: https://huggingface.co/zydsg13/1dea-4.5M/blob/main/CHANGELOG.md
- Pesos por voz: https://huggingface.co/zydsg13/1dea-4.5M/tree/main/weights
