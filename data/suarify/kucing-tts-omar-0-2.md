# Suarify/kucing-tts-omar-0.2

## Resumen

Kucing TTS: Omar es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado como un único archivo ONNX cuantizado de 8,46 MB. Forma parte de la serie Kucing TTS, donde cada voz se distribuye como un archivo independiente que puede ejecutarse tanto en navegador (WebGPU o WASM) como en Node.js o Python sobre un solo hilo de CPU mediante ONNX Runtime. El modelo está orientado a una voz masculina concreta ("Omar") y emplea un decodificador compacto de tipo source-filter junto con un front-end G2P basado en reglas para el malayo.

Su relevancia radica en el despliegue: con unos 7,9 millones de pesos en int8 y un repositorio de unos 8,7 MB, permite integrar TTS en entornos con recursos muy limitados, incluidos clientes web sin backend dedicado. El modelo se publica bajo licencia Apache 2.0 y está etiquetado únicamente para el idioma malayo (`ms`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto source-filter con front-end G2P basado en reglas (no se detalla la topologia interna) |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8, contados del archivo ONNX publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; el texto largo se trocea en fragmentos) |
| Tipos de cuantizacion | int8 (pesos) con constantes fp16 y bases DFT generadas |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8.456.811 bytes / 8,46 MB) |

## Arquitectura y entrenamiento

El modelo es un decodificador compacto de tipo source-filter para voz en malayo, con un front-end de texto a fonemas (G2P) basado en reglas propio del proyecto. Cada voz de la serie Kucing TTS se empaqueta como un único archivo ONNX con pesos int8, constantes fp16 y bases DFT generadas, lo que reduce el tamaño del repositorio a unos 8,7 MB incluyendo G2P, configuración y código de inferencia.

No se han publicado en la información disponible datos sobre el corpus de entrenamiento, el número de tokens o muestras, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La versión 0.2 introduce un grafo compatible con WebGPU (sin operaciones float64 y con límites de slice int64 acotados), manteniendo los pesos sin cambios respecto a la versión 0.1.

## Capacidades

- Síntesis de voz masculina en malayo a partir de texto, con salida en float32 a 24 kHz.
- Ejecución en navegador mediante WebGPU o WASM, y en Node.js o Python sobre un solo hilo de CPU con ONNX Runtime.
- Integración mediante API Python (`Kucing.from_pretrained`) y paquete JavaScript (`@suarify/kucing-tts`).
- Troceado automático de texto largo en fragmentos para la síntesis.
- No se documentan capacidades de clonación de voz, control de estilo, emoción, tool calling ni razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Lectura de avisos y notificaciones en aplicaciones web en malayo: el modelo puede ejecutarse íntegramente en el navegador vía WASM o WebGPU, sin enviar texto a un servidor, gracias a su tamaño de 8,46 MB.
- Asistentes de voz embebidos en dispositivos con CPU limitada: con aproximadamente 24 veces tiempo real en un hilo de CPU, es viable en Raspberry Pi o dispositivos IoT para respuestas habladas cortas.
- Accesibilidad en sitios web malayos: integración mediante el paquete `@suarify/kucing-tts` para leer contenido seleccionado por el usuario con la voz Omar.
- Generación de audiolibros o contenidos narrados en malayo por lotes: el troceado automático permite procesar textos largos, aunque el ritmo puede variar entre fragmentos.
- Pruebas y prototipos de interfaces conversacionales en malayo: el bajo coste de despliegue (un archivo ONNX y código de inferencia) facilita iterar en entornos de desarrollo sin GPU.
- Sistemas de megafonía o anuncios automatizados en comercios y transporte de Malasia: la latencia baja en CPU permite generar mensajes breves bajo demanda.
- Evaluación comparativa de voces TTS sintéticas en investigación: al ser un modelo pequeño y de licencia Apache 2.0, sirve como línea base reproducible para estudios de calidad percibida.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con Whisper large-v3 sobre 40 frases malayas reservadas, solo para la voz Omar:

| Metrica | Valor |
|---|---|
| CER medio | 16,78 % |
| CER mediana | 12,60 % |
| Velocidad en CPU (1 hilo, ONNX Runtime) | Aproximadamente 24x tiempo real |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real |
| UTMOS | No medido |
| Test de escucha humano | No medido |

Notas del autor: la métrica es CER, no WER; la transcripción con Whisper es un proxy imperfecto de la escucha humana y tiende a transcribir peor las voces masculinas graves, por lo que recomienda la escucha como criterio principal de calidad. Las cifras de velocidad se midieron sobre el modelo "Elena", no de forma independiente para cada voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el modelo es de 8,46 MB en int8, por lo que la memoria necesaria es mínima (no se publica cifra exacta).
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU y para WebGPU en navegador.
- Cabe en cualquier GPU consumer y en CPU de un solo hilo; no requiere acelerador dedicado.
- Opciones de despliegue: ONNX Runtime en Python y Node.js, navegador con WebGPU o WASM, paquete `@suarify/kucing-tts`.
- Latencia y throughput estimados: aproximadamente 24x tiempo real en un hilo de CPU y 4,4x en navegador con WASM (medido sobre la voz Elena).

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos TTS en malayo ni datos de modelos alternativos de la misma categoría. Como referencia de categoría, los sistemas TTS neuronales habituales (por ejemplo, Piper o Coqui TTS) suelen distribuirse en formatos ONNX con tamaños de decenas a cientos de megabytes; el dato concreto de comparación para malayo no está disponible.

## Limitaciones y advertencias

- Calidad no de estudio: el autor indica explícitamente que el modelo no alcanza calidad de estudio.
- Pronunciación: nombres propios, siglas y préstamos del inglés pueden pronunciarse mal debido al G2P basado en reglas.
- No hay puntuación publicada de code-switching (mezcla de idiomas).
- El troceado de texto largo puede alterar el ritmo de la locución.
- Sesgos: no se documentan sesgos específicos, pero la voz es una única voz masculina en malayo, sin variedad de acentos ni estilos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la síntesis puede producir pronunciaciones incorrectas en entradas fuera de dominio.
- Licencia Apache 2.0: permite uso comercial con atribución según los términos del archivo `LICENSE` y `NOTICE` del repositorio.
- El autor solicita indicar que la voz es sintética cuando se utilice.
- El modelo se etiqueta solo para malayo (`ms`); no hay soporte documentado de otros idiomas.
- La métrica de calidad disponible (CER con Whisper) es un proxy imperfecto y no sustituye una evaluación de escucha humana.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-omar-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
