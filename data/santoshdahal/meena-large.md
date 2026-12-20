# santoshdahal/meena-large

## Resumen

Meena Large es un modelo de síntesis de voz (text-to-speech) para nepalí desarrollado por Santosh Dahal. Su rasgo diferencial es que todo el sistema se empaqueta en un único fichero ONNX de 355 MB que convierte texto en audio sin necesidad de fonemizador, dependencias del sistema ni GPU, funcionando en una sola hebra de CPU a 0,08× tiempo real. El modelo forma parte de una familia de dos tamaños (Meena Small, 90 MB, y Meena Large, 355 MB) que comparten la misma voz.

La arquitectura concreta no se detalla en la model card: se describe únicamente la interfaz de inferencia (entrada `text` como códigos Unicode en int64, entrada `scales` de tres valores float32 y salida `audio` mono a 22.050 Hz). El modelo acepta hasta 500 caracteres por llamada y está orientado a despliegues ligeros: servidores pequeños, teléfonos, agentes de voz y entornos sin aceleración hardware.

Es relevante porque cubre un hueco poco atendido: TTS de calidad razonable para nepalí con licencia CC BY 4.0 que permite uso comercial, ejecutable en CPU y portable a Node.js, navegador, C#, Java, Rust y C++ mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de un solo fichero; no se especifica el tipo de red) |
| Parametros totales | no disponible (tamano del fichero ONNX: 355 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; limite de 500 caracteres por llamada |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero `meena-large.onnx`) |
| Idiomas soportados | nepalí (devanagari) y inglés; mezcla nepalí-inglés dentro de una frase |
| Licencia | CC BY 4.0 (uso comercial permitido con atribución) |
| Formato de pesos | ONNX (`meena-large.onnx`) |
| Frecuencia de muestreo de salida | 22.050 Hz, mono, float32 en rango aproximado −1 a 1 |
| Entradas | `text` (int64 `[chars]`, puntos de código Unicode NFC), `scales` (float32 `[3]`: variación, longitud, variación de ritmo; valores normales 0.333, 1.16, 0.8) |
| Velocidad | 0,08× tiempo real en 1 hebra de CPU (Large); 0,04× en Small |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo: no indica si es un transformer, un modelo acústico con vocoder integrado, un modelo basado en difusión o una arquitectura híbrida. Tampoco se especifican el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o si se emplearon técnicas de ajuste como RLHF o DPO. Lo único que se describe es la interfaz de inferencia: el modelo recibe una secuencia de puntos de código Unicode y un vector de tres escalas de control prosódico, y devuelve una señal de audio mono a 22.050 Hz.

La innovación técnica destacable es de empaquetado y despliegue más que de modelado: todo el pipeline (incluida la conversión de texto a representación interna, sin fonemizador externo) está contenido en un único grafo ONNX. Esto permite ejecutar el modelo con solo ONNX Runtime, sin paquetes del sistema, y portarlo a Node.js, onnxruntime-web, C#, Java, Rust y C++. El script `meena.py` añade utilidades prácticas: conversión de un parámetro de velocidad legible (0,8 a 1,3) al valor de longitud adecuado, troceado por frases para textos largos, streaming oración a oración y un servidor HTTP con endpoints `GET /speak` y `POST /speak`.

## Capacidades

- Síntesis de voz en nepalí escrito en devanagari, incluido el danda (।) y puntuación común.
- Mezcla de nepalí e inglés dentro de una misma frase, cada idioma en su propio alfabeto (por ejemplo, «तपाईंको order confirm भयो»).
- Frases completas en inglés, con menor precisión que en nepalí.
- Lectura de números según el alfabeto: los dígitos devanagari se leen en nepalí (२०२६ → «दुई हजार छब्बीस») y los dígitos occidentales en inglés (2026 → «two thousand twenty six»).
- Control de velocidad mediante el parámetro `scales` (rango práctico 0,8 a 1,3 en `meena.py`).
- Streaming por frases mediante `tts.sentences()`, con fragmentos float32 a 22.050 Hz.
- Modo servidor HTTP para integrarlo como backend de un agente de voz.
- Portabilidad multiplataforma y multilingüe de implementación vía ONNX Runtime (Python, Node.js, navegador, C#, Java, Rust, C++).
- No soporta tool calling, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un modelo TTS.

## Casos de uso

- Atención al cliente en nepalí: el modelo puede generar respuestas habladas para un agente de voz desplegado en CPU, con el servidor HTTP (`--serve`) recibiendo el texto de la respuesta y devolviendo un WAV listo para reproducir.
- Avisos de entrega y logística: frases mixtas nepalí-inglés como «तपाईंको order confirm भयो» se sintetizan correctamente gracias al soporte de mezcla de idiomas dentro de la misma oración.
- Recordatorios de citas y notificaciones transaccionales: con 0,08× tiempo real en una hebra de CPU, un servidor modesto puede generar cientos de avisos cortos por minuto sin GPU.
- Lectura de saldos y mensajes bancarios: el modelo lee cifras en nepalí si se escriben en dígitos devanagari, lo que permite generar mensajes de voz financieros localizados.
- Integración en aplicaciones de navegador o móviles: al ser un único ONNX, puede ejecutarse con onnxruntime-web o en Node.js sin infraestructura de servidor de TTS.
- Sistemas de accesibilidad y lectura de contenido: conversión de texto nepalí a audio para lectores de pantalla o kioscos, con streaming por frases para reducir la latencia percibida en textos largos.
- Prototipado de agentes de voz: el modo servidor y el troceado automático por frases permiten conectar el modelo a un pipeline de ASR + LLM + TTS sin escribir infraestructura adicional.

## Benchmarks y rendimiento

Evaluación sobre 60 frases retenidas no usadas en la construcción del modelo (20 en nepalí, 20 mixtas, 20 en inglés):

| Metrica | Meena Small | Meena Large |
|---|---|---|
| Naturalidad UTMOS (1–5, mayor es mejor): nepalí / mixto / inglés | 3,97 / 3,96 / 4,28 | 3,92 / 3,96 / 4,26 |
| Tasa de error de caracteres de una transcripción ASR, nepalí | 3,8 % | 3,2 % |
| Velocidad en 1 hebra de CPU (menor es más rápido) | 0,04× tiempo real | 0,08× tiempo real |
| Tamano del fichero | 90 MB | 355 MB |

No se han publicado resultados de benchmarks comparativos frente a otros sistemas TTS en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- Memoria: el fichero de pesos ocupa 355 MB; el consumo total de RAM depende del runtime y del tamaño de la entrada (máximo 500 caracteres por llamada).
- GPU: no requerida ni documentada como opción; la model card no menciona aceleración por GPU.
- CPU: funciona en una sola hebra a 0,08× tiempo real, es decir, aproximadamente 12,5 segundos de cómputo por cada segundo de audio generado.
- Despliegue: ONNX Runtime en Python (`meena.py`), Node.js (`onnxruntime-node`), navegador (`onnxruntime-web`), C#, Java, Rust y C++. El script incluye un servidor HTTP (`--serve`, `--port`, `--host`).
- Latencia y throughput: no se publican cifras de latencia por petición; el único dato disponible es la velocidad de 0,08× tiempo real en una hebra de CPU. El streaming por frases (`tts.sentences()`) permite empezar a reproducir antes de completar textos largos.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meena Large | 355 MB (ONNX) | nepalí, inglés | CPU, ONNX Runtime | CC BY 4.0 | Hugging Face (`santoshdahal/meena-large`) |
| Meena Small | 90 MB (ONNX) | nepalí, inglés | CPU, ONNX Runtime | CC BY 4.0 | Hugging Face (`santoshdahal/meena-small`) |
| Otros sistemas TTS para nepalí | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información proporcionada es Meena Small, de la misma familia y con la misma voz: ofrece 0,04× tiempo real y 90 MB a cambio de una tasa de error de caracteres ligeramente peor en nepalí (3,8 % frente a 3,2 %) y una naturalidad UTMOS muy similar. No se dispone de datos de otros modelos TTS comparables.

## Limitaciones y advertencias

- No soporta nepalí romanizado: el texto en alfabeto latino se lee como inglés («mero naam» se pronuncia como letras inglesas).
- Las cadenas largas de dígitos se leen mal, como números de teléfono o de cuenta de más de siete dígitos; hay que agruparlos («९८४१ २३४ ५६७») o escribirlos con palabras.
- Las abreviaturas y símbolos se leen tal cual están escritos; deben desarrollarse según la pronunciación deseada.
- Una sola voz y un solo estilo de habla: no se puede controlar la emoción.
- El inglés se sintetiza con menor precisión que el nepalí.
- Límite de 500 caracteres por llamada; los textos más largos deben trocearse por frases y concatenar el audio.
- Riesgo de uso indebido: es una voz sintética que no pertenece a ninguna persona real; la model card desaconseja su uso para suplantación, engaño sobre el origen sintético, fraude, acoso o desinformación, y recomienda avisar a los oyentes de que escuchan voz sintética.
- Licencia CC BY 4.0: el uso comercial es libre, pero exige atribución («Meena by Santosh Dahal» con enlace a la página del modelo) en documentación, página «about» o créditos de la aplicación.
- No se documentan sesgos conocidos ni datos sobre alucinación (no aplica en el sentido habitual de un LLM, aunque sí puede haber errores de pronunciación en entradas fuera de distribución).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/santoshdahal/meena-large
- Modelo hermano Meena Small: https://huggingface.co/santoshdahal/meena-small
- Script de inferencia: https://huggingface.co/santoshdahal/meena-large/resolve/main/meena.py
- Fichero de pesos: https://huggingface.co/santoshdahal/meena-large/resolve/main/meena-large.onnx
- Ejemplos de audio: https://huggingface.co/santoshdahal/meena-large/resolve/main/samples/greeting.mp3 (y `delivery.mp3`, `appointment.mp3`, `balance.mp3`, `english.mp3` en la misma carpeta)
- Contacto del autor: https://www.suntos.com.np/#contact
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
