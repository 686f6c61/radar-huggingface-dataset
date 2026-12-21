# Suarify/kecil-tts-1m-michael

## Resumen

kecil-tts-1m-michael v2 es un modelo de sintesis de voz (text-to-speech) en formato ONNX, desarrollado por Suarify, que genera una voz masculina sintetica en malayo de Malasia (bahasa Melayu). El modelo esta disenado para ejecutarse en el navegador mediante transformers.js y en Node.js a traves del paquete npm `@suarify/kecil-tts-1m`, con un peso cuantizado de apenas 990.289 bytes (menos de 1 MB), lo que lo convierte en una opcion extremadamente ligera para sintesis de voz offline.

El modelo deriva de `Suarify/kecil-tts-michael-v0.3.1` y utiliza una red convolucional compacta en INT8 que sustituye cuatro bloques acusticos del modelo docente (de 1,5 MB), conservando su temporizacion, tono, generador de forma de onda y enfasis consonante. No requiere grabacion de referencia, vector de hablante ni modelo docente en inferencia. Su relevancia actual radica en su tamano minimo y su capacidad de funcionar completamente offline una vez descargado, lo que lo hace adecuado para aplicaciones web y dispositivos con recursos muy limitados.

La entrada del modelo son IDs de fonemas (`input_ids` int64) y un parametro de velocidad (`speed` float32), y produce una forma de onda mono a 24 kHz en float32. El frontend linguistico (conversion de texto a fonemas) es compartido y queda fuera del presupuesto del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional compacta INT8 (decoder sobre estados ocultos del modelo docente) |
| Parametros totales | No disponible (peso cuantizado de 990.289 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por secuencia de IDs de fonemas) |
| Tipos de cuantizacion | INT8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo de Malasia (ms) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (cuantizado) |
| Frecuencia de salida | 24 kHz mono float32 |
| Entradas | `input_ids` int64 [1, tokens], `speed` float32 [1] |
| SHA-256 | `4fc686510ec277dd73d79fa3dc8f80d17f46d21c69237443a722d90ecbce42c1` |

## Arquitectura y entrenamiento

El modelo es un decoder acustico compacto basado en una red convolucional cuantizada a INT8 que reemplaza cuatro bloques acusticos del modelo docente `kecil-tts-michael-v0.3.1` (de 1,5 MB). Fue entrenado sobre los estados ocultos del modelo Michael de 1,5 MB, reteniendo su temporizacion, tono, generador de forma de onda y enfasis consonante. La voz utiliza el ajuste de consonante fuerte "C (1.6)" integrado directamente en el grafo de la voz, sin necesidad de grabacion de referencia, vector de hablante ni modelo docente durante la inferencia.

El presupuesto de tamano del modelo excluye el frontend compartido y el runtime. El frontend linguistico (Kecil) convierte texto malayo a IDs de fonemas, con estres desactivado, "r" preservada, diptongos con glide y "a" final, y requiere un cero al inicio y otro al final de la secuencia de IDs. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo de Malasia con voz masculina sintetica.
- Generacion de forma de onda mono a 24 kHz en float32.
- Control de velocidad mediante el parametro `speed`.
- Ejecucion offline una vez descargado el modelo.
- Ejecucion en navegador via transformers.js y en Node.js via paquete npm.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente al malayo (ms).

## Casos de uso

- Aplicaciones web de accesibilidad: el modelo puede integrarse via transformers.js para leer en voz alta contenido en malayo directamente en el navegador, sin conexion a servidores externos, gracias a su peso inferior a 1 MB.
- Asistentes de voz offline en dispositivos embebidos: su tamano minimo permite desplegarlo en dispositivos con memoria muy limitada para generar respuestas habladas en malayo sin depender de la nube.
- Sistemas de anuncios y avisos automatizados: puede generar mensajes de voz para transporte publico, comercios o servicios de atencion en malayo, con control de velocidad para adaptar la locucion.
- Prototipado rapido de interfaces conversacionales: el paquete npm permite generar audio en pocas lineas de JavaScript, adecuado para validar experiencias de voz en malayo antes de invertir en modelos mayores.
- Educacion y aprendizaje de idiomas: puede generar frases de ejemplo en malayo para aplicaciones de aprendizaje, con la ventaja de funcionar offline en entornos sin conectividad.
- Sistemas de telefonia y atencion al cliente: puede generar mensajes pregrabados dinamicos (saludos, avisos de seguridad, confirmaciones) en malayo, aunque el autor advierte de revisar por oido nombres, palabras en ingles y cantidades.
- Demos y pruebas de concepto de TTS en navegador: el modelo incluye una demo de cuatro voces en Hugging Face Spaces y una demo en GitHub Pages, lo que facilita su evaluacion rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para el peso del modelo; el consumo real dependera del runtime (transformers.js, ONNX Runtime) y del frontend linguistico.
- GPU recomendadas: no requiere GPU; esta disenado para ejecucion en CPU, navegador y dispositivos embebidos.
- Cabe en cualquier GPU consumer y en CPU sin aceleracion dedicada.
- Opciones de despliegue: transformers.js (navegador), paquete npm `@suarify/kecil-tts-1m` (Node.js), ONNX Runtime, y el loader Python `kecil_tts` (`KecilTTS.from_pretrained`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables directamente en la informacion proporcionada. Como referencia estructural, el modelo docente `Suarify/kecil-tts-michael-v0.3.1` (1,5 MB) es la alternativa natural dentro de la misma familia, y el repositorio `suarify/kecil-tts-js` ofrece voces originales de 8 MB.

| Modelo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kecil-tts-1m-michael v2 | 990.289 bytes (INT8) | No disponible | CC BY 4.0 | Hugging Face, npm, GitHub |
| kecil-tts-michael-v0.3.1 (docente) | 1,5 MB | No disponible | No disponible | Hugging Face |
| Voces originales kecil-tts-js | 8 MB | No disponible | No disponible | GitHub |

## Limitaciones y advertencias

- Es una voz sintetica: el autor exige divulgar que la voz es sintetica cuando se utilice.
- Riesgo de errores en nombres propios, palabras en ingles y cantidades; el autor recomienda revisarlos por oido.
- Limitacion idiomatica: solo soporta malayo de Malasia (ms); no hay soporte multilingue.
- La entrada requiere IDs de fonemas generados por el frontend Kecil con configuracion especifica (estres desactivado, "r" preservada, diptongos con glide, "a" final, cero al inicio y al final); un frontend incorrecto degradara la salida.
- El presupuesto de tamano excluye el frontend compartido y el runtime, por lo que el consumo total en produccion sera mayor que el peso del modelo.
- Licencia CC BY 4.0: permite uso comercial con atribucion; consultar NOTICE y LICENSE del repositorio para los terminos exactos.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- La version anterior permanece disponible para reproducibilidad; es necesario refrescar la cache o seleccionar la revision v2 para obtener la version actual.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-michael
- Modelo base: https://huggingface.co/Suarify/kecil-tts-michael-v0.3.1
- Version anterior: https://huggingface.co/Suarify/kecil-tts-1m-michael/tree/fa137ea4a7054c0bc35e3bd18d259f54389f5d39
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js
