# Suarify/kuih-tts-yana-rojak-1mb-fast-0.1

## Resumen

Yana · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) publicado por Suarify en formato ONNX, con un grafo de solo 987.449 bytes y salida mono a 24 kHz. Su objetivo es generar habla para texto mixto en ingles, malayo, mandarin y variedades criollas como Singlish y Manglish, con un peso de red minimo que permite ejecutarlo en entornos con recursos muy limitados.

El modelo deriva de Suarify/kuih-tts-yana-rojak-1mb-v0.1. La variante Fast 0.1 conserva los pesos del hablante, sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. La numeracion de la version Fast es independiente de la version de entrenamiento.

Su relevancia actual reside en el compromiso entre tamano y despliegue: al ser un grafo ONNX de menos de 1 MB, es candidato a ejecutarse en navegador, dispositivos embebidos o CPU sin GPU dedicada. La licencia Apache-2.0 permite uso comercial, con la salvedad de ciertos recursos auxiliares de pronunciacion y lexicos con licencias upstream distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en el modelo Suarify/kuih-tts-yana-rojak-1mb-v0.1, grafo ONNX optimizado (banco armonico sustituido por suma en forma cerrada) |
| Parametros totales | No disponible de forma explicita; el fichero ONNX ocupa 987.449 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo autoregresivo de lenguaje en el sentido habitual) |
| Tipos de cuantizacion | No disponible; el paquete se distribuye como grafo ONNX ya compilado |
| Idiomas soportados | Ingles (en), malayo (ms), mandarin (zh), Singlish, Manglish y texto mixto |
| Licencia | Apache-2.0 (con excepciones upstream en lexicos y recursos de pronunciacion) |
| Formato de pesos | ONNX (`kuih-tts-yana-rojak-1mb-fast-0.1.onnx`); requiere assets adicionales de runtime y pronunciacion |

## Arquitectura y entrenamiento

El modelo es una variante optimizada para inferencia de Suarify/kuih-tts-yana-rojak-1mb-v0.1, orientada a sintesis de voz sobre texto mixto de ingles, malayo, mandarin, Singlish y Manglish. La optimizacion Fast 0.1 no reentrena el modelo: mantiene los pesos del hablante y modifica el grafo de sintesis. En concreto, reemplaza el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento entre tramas y simplifica la interpolacion del limitador de salida.

No se dispone de datos publicos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de tecnicas de ajuste como RLHF o DPO. El runtime y los recursos de pronunciacion (entre ellos un modelo de spaCy, `en_core_web_sm`, y lexicos de origen externo) se distribuyen aparte del fichero ONNX y requieren almacenamiento adicional.

## Capacidades

- Sintesis de voz (text-to-speech) a 24 kHz mono desde el grafo ONNX.
- Procesamiento de texto mixto en ingles, malayo, mandarin, Singlish y Manglish.
- Control de prosodia en tiempo de sintesis: tono en semitonos (`--pitch`), rango de movimiento de tono (`--range`) y velocidad (`--speed`).
- Ejecucion local mediante el script `synth.py` del repositorio.
- Demo en navegador con soporte de streaming gestionado de forma independiente al script local.
- No se documentan capacidades de vision, audio de entrada, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- **Avisos y mensajes breves en aplicaciones moviles o web**: el peso de 987.449 bytes permite empaquetar el grafo ONNX en una app o pagina sin penalizar el tamano de descarga, generando locuciones cortas en ingles, malayo o mandarin.
- **Sintesis en dispositivos embebidos y edge computing**: al no requerir GPU dedicada ni runtime pesado, es viable en Raspberry Pi o dispositivos IoT que necesiten reproducir mensajes dinamicos en lugar de clips pregrabados.
- **Prototipado de interfaz conversacional multilingue en Malasia y Singapur**: el soporte de Singlish y Manglish permite generar avisos con registro local ("Already close meh? Can wait lah.") para pruebas de usabilidad y validacion con usuarios.
- **Locucion de contenido en texto mixto**: articulos o dialogos que alternan ingles, malayo y mandarin pueden sintetizarse en una sola pasada sin cambiar de motor de voz.
- **Accesibilidad en aplicaciones de lectura**: conversion de notificaciones y avisos del sistema a voz para usuarios con discapacidad visual, con control de velocidad y tono para adaptar la locucion.
- **Generacion de audio para pruebas automatizadas**: el repositorio incluye `validation.json` y comprobaciones de sintesis, lo que facilita usar el modelo como fixture de pruebas de regresion en pipelines de audio.
- **Doblaje rapido de contenidos internos**: generacion de pistas de voz provisionales para videos corporativos o demos antes de pasar a locucion profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La validacion documentada se limita a 60 comprobaciones de sintesis que produjeron salidas finitas, no silenciosas y por debajo de fondo de escala; segun el autor, estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptual ni velocidad especifica por dispositivo.

## Requisitos de hardware

- **VRAM**: no disponible de forma explicita. El grafo ONNX pesa 987.449 bytes, por lo que la inferencia puede ejecutarse en CPU; el consumo dependera del runtime ONNX y de los assets adicionales de pronunciacion.
- **GPU recomendadas**: no se especifican. Por el tamano del grafo, no se requiere GPU; cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada si se opta por aceleracion ONNX Runtime.
- **GPU consumer**: si, cabe en cualquier GPU consumer e incluso en CPU sin aceleracion dedicada.
- **Opciones de despliegue**: ONNX Runtime por linea de comandos con `synth.py`; demo en navegador incluida en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS ONNX).
- **Latencia y throughput**: no disponibles. El autor advierte que las comprobaciones realizadas no establecen velocidad especifica por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Suarify/kuih-tts-yana-rojak-1mb-fast-0.1 | Grafo ONNX de 987.449 bytes | en, ms, zh, Singlish, Manglish | Apache-2.0 (con excepciones upstream) | ONNX | Version optimizada del modelo base v0.1 |
| Suarify/kuih-tts-yana-rojak-1mb-v0.1 | Modelo base del que deriva | en, ms, zh, Singlish, Manglish | No disponible en la informacion proporcionada | No disponible | Fuente de los pesos del hablante |
| Otras alternativas TTS del mismo tamano | No disponible | No disponible | No disponible | No disponible | No se dispone de referencias comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La validacion publicada cubre solo 60 comprobaciones de sintesis (salida finita, no silenciosa y bajo fondo de escala); no acredita precision de pronunciacion ni equivalencia perceptual con el modelo base.
- No hay datos de sesgos, cobertura dialectal fina ni calidad subjetiva (MOS) en la informacion disponible.
- No se documentan limites de longitud de texto de entrada ni de contexto.
- El uso comercial esta permitido por Apache-2.0, pero algunos recursos auxiliares (lexicos de Wiktionary o hokkien con CC BY-SA 4.0, fuentes cantonenses con CC BY 4.0) tienen condiciones distintas; deben revisarse `LICENSE` y `NOTICE` en el repositorio GitHub.
- La distribucion se ofrece "AS IS", sin garantia ni responsabilidad por parte de Suarify.
- El runtime y los assets de pronunciacion requieren almacenamiento adicional al del fichero ONNX; no basta con descargar el grafo aislado.
- La demo en navegador gestiona el streaming por una via separada del script local, por lo que el comportamiento puede diferir entre ambos entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.1/tree/da7dee69b554ce8c8ce858bb26c1da5d50dcf7d4
- Repositorio GitHub: https://github.com/suarify/kuih-tts
