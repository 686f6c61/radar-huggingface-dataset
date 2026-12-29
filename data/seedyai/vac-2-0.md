# Seedyai/Vac-2.0

## Resumen

VAC 2.0 es un modelo de conversión de texto a voz (text-to-speech) de 9,91 millones de parámetros desarrollado por Seedyai y publicado bajo licencia Apache 2.0. Integra ocho voces en cuatro idiomas (inglés, hindi, español y francés) dentro de una única red neuronal que comparte todos los pesos y selecciona la identidad vocal mediante una pequeña tabla de estilos por índice (`voice_id` de 0 a 7).

El modelo se distribuye como un paquete de solo inferencia con dos grafos ONNX (fp32 de 44,2 MB e int8 de 10,8 MB), pesos de PyTorch recortados y una interfaz web local autocontenida basada en FastAPI. Su propuesta principal es la eficiencia: genera audio a 24 kHz a entre 4,4 y 5 veces tiempo real con ONNX Runtime sobre dos hilos de CPU, y entre 35 y 48 veces tiempo real en una GPU T4 con PyTorch en fp32.

Es relevante ahora por su relación calidad/tamaño: con menos de 10 millones de parámetros alcanza un UTMOS medio de 3,722 en evaluación completa, frente a 4,132 de Kokoro-82M (un modelo unas ocho veces mayor), y mantiene una similitud de hablante de 0,974 a 0,983 frente a ese mismo modelo de referencia. Está entrenado desde inicialización aleatoria, sin partir de un modelo preentrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de texto a voz en dos etapas (codificador de texto y decodificador de audio), estilo Kokoro, con tabla de estilos por voz; grafo ONNX único con filtro de fase integrado |
| Parametros totales | 9,91 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; la tarjeta no documenta longitud maxima de texto de entrada) |
| Tipos de cuantizacion | fp32 (44,2 MB) e int8 weight-only (10,8 MB); pesos PyTorch recortados en 17,0 MB y 22,9 MB |
| Idiomas soportados | Ingles, hindi, espanol y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos grafos) y PyTorch recortado (solo inferencia) |

Datos adicionales: frecuencia de muestreo de salida de 24 kHz; entradas del grafo ONNX `input_ids`, `speed` y `voice_id`; una unica salida de forma de onda; tamano del repositorio de 0,1 GB.

Tabla de voces incluidas:

| ID | Voz | Idioma | UTMOS (n=100) | WER |
|:--:|---|---|---:|---:|
| 0 | `af_heart` | Ingles (EE. UU., femenina) | 4,384 | 4,64% |
| 1 | `af_bella` | Ingles (EE. UU., femenina) | 3,987 | 4,70% |
| 2 | `am_echo` | Ingles (EE. UU., masculina) | 3,986 | 4,19% |
| 3 | `bm_george` | Ingles (Reino Unido, masculina) | 3,650 | 4,53% |
| 4 | `hf_beta` | Hindi (femenina) | 3,729 | 48,53% |
| 5 | `hm_omega` | Hindi (masculina) | 3,329 | 50,41% |
| 6 | `ef_dora` | Espanol (femenina) | 3,446 | 9,80% |
| 7 | `ff_siwis` | Frances (femenina) | 3,264 | 18,09% |

## Arquitectura y entrenamiento

La tarjeta describe VAC como un modelo compacto de texto a voz de 9,91 M de parámetros entrenado íntegramente desde inicialización aleatoria. La arquitectura sigue el diseño de Kokoro: una etapa de texto y un decodificador de audio que comparten los mismos pesos para las ocho voces, diferenciadas mediante una tabla de estilos por fila indexada por `voice_id`. El paquete de inferencia incluye un grafo ONNX con el filtro de fase (phase filter) ya integrado, de modo que la salida es directamente una forma de onda a 24 kHz sin postprocesado adicional.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del conjunto de datos, el uso de técnicas de alineamiento por preferencias (RLHF/DPO) ni mecanismos de decodificación especulativa. Sí consta que la identidad vocal se controla con un índice discreto y que el formato de entrega es exclusivamente de inferencia, sin código de entrenamiento.

## Capacidades

- Síntesis de voz en inglés (variantes de EE. UU. y Reino Unido), hindi, español y francés con ocho voces predefinidas.
- Control de velocidad de habla mediante la entrada `speed` del grafo ONNX.
- Generación de audio a 24 kHz en una sola pasada, con salida de forma de onda directa (filtro de fase integrado).
- Streaming por fragmentos (chunked streaming) con reproducción en vivo en la interfaz web incluida.
- Ejecución en CPU y en GPU; cuantización int8 con calidad perceptiva equivalente a fp32.
- No está documentado soporte de tool calling, agentes, razonamiento multimodal ni voicing por clonación a partir de audio de referencia.

## Casos de uso

- Atención al cliente automatizada: las respuestas textuales de un bot pueden convertirse a voz en inglés, español, francés o hindi con una latencia baja (entre 4 y 5 veces tiempo real en CPU con dos hilos), lo que permite servir prompts cortos en tiempo casi interactivo sin GPU dedicada.
- Lectura de contenidos en aplicaciones móviles o de escritorio: con un grafo int8 de 10,8 MB, el modelo cabe en el almacenamiento y en la memoria de un dispositivo embebido y ofrece una voz natural para noticias, artículos o avisos locales.
- Accesibilidad en entornos sin conexión: al ejecutarse íntegramente en CPU con ONNX Runtime, sirve para lectura de pantalla y avisos parlantes en entornos con requisitos de privacidad o sin acceso a la nube.
- Generación de locuciones para vídeo o podcasts de forma local: permite crear pistas de voz en los cuatro idiomas para prototipos, tutoriales o material didáctico sin depender de servicios externos de TTS.
- Sistemas de anuncios en establecimientos o transporte público: los anuncios en español o inglés pueden generarse al vuelo o precachearse, con control de velocidad para ajustar la duración de cada mensaje.
- Evaluación comparativa de modelos TTS: sirve como punto de partida ligero en investigaciones sobre destilación y cuantización, al ofrecer métricas de referencia (UTMOS, WER, similitud de hablante) frente a Kokoro-82M.
- Integración en pipelines de CI o scripts de generación de contenido: al cargarse como grafo ONNX con tres entradas y una salida, encaja en flujos automatizados de producción de audio sin infraestructura GPU.

## Benchmarks y rendimiento

Evaluación completa con el lado de texto y el decodificador de VAC en PyTorch fp32, 100 frases reservadas por voz. El WER se calculó con Whisper-base para inglés, español y francés, y con Whisper-small para hindi; la similitud de hablante es coseno de vectores x de WavLM-base-plus-sv frente a Kokoro-82M.

| Voz | UTMOS VAC | UTMOS Kokoro-82M | WER | Similitud de hablante |
|---|---:|---:|---:|---:|
| `af_heart` | 4,384 | 4,507 | 4,64% | 0,9814 |
| `af_bella` | 3,987 | 4,372 | 4,70% | 0,9756 |
| `am_echo` | 3,986 | 4,396 | 4,19% | 0,9826 |
| `bm_george` | 3,650 | 4,205 | 4,53% | 0,9813 |
| `hf_beta` | 3,729 | 4,274 | 48,53% | 0,9789 |
| `hm_omega` | 3,329 | 4,099 | 50,41% | 0,9785 |
| `ef_dora` | 3,446 | 3,594 | 9,80% | 0,9810 |
| `ff_siwis` | 3,264 | 3,611 | 18,09% | 0,9742 |
| Media | 3,722 | 4,132 | 18,11% | 0,979 |

Resultados con ONNX Runtime en CPU con dos hilos, 50 frases reservadas por voz:

| Voz | UTMOS fp32 | UTMOS int8 | WER fp32 | WER int8 | Velocidad fp32 | Velocidad int8 |
|---|---:|---:|---:|---:|---:|---:|
| `af_heart` | 4,355 | 4,351 | 3,7% | 3,3% | 4,8x | 4,4x |
| `af_bella` | 3,983 | 3,993 | 3,6% | 3,6% | 4,8x | 4,7x |
| `am_echo` | 3,825 | 3,833 | 4,0% | 4,0% | 4,6x | 4,6x |
| `bm_george` | 3,565 | 3,592 | 4,2% | 4,2% | 4,5x | 4,6x |
| `hf_beta` | 3,702 | 3,702 | 46,0% | 47,3% | 5,0x | 4,9x |
| `hm_omega` | 3,192 | 3,159 | 48,1% | 48,3% | 5,0x | 4,9x |
| `ef_dora` | 3,281 | 3,262 | 9,1% | 9,6% | 4,9x | 5,0x |
| `ff_siwis` | 3,327 | 3,307 | 17,4% | 18,9% | 5,0x | 4,7x |
| Media | 3,654 | 3,650 | 17,0% | 17,4% | No disponible | No disponible |

Rendimiento adicional declarado: entre 35 y 48 veces tiempo real con PyTorch fp32 en una T4 con tamaño de lote 1. La similitud de hablante frente a Kokoro-82M es de 0,978 a 0,985 tanto en fp32 como en int8.

## Requisitos de hardware

- Memoria: el grafo fp32 ocupa 44,2 MB y el int8 10,8 MB, de modo que el modelo cabe en cualquier dispositivo moderno, incluidos móviles de gama media y sistemas embebidos.
- GPU recomendadas: una T4 ya permite 35 a 48 veces tiempo real en PyTorch fp32 con lote 1; no se documentan cifras para A100, H100 ni RTX 4090.
- GPU de consumo: cabe sin problema en cualquier tarjeta de consumo actual (por debajo de 0,5 GB de VRAM contando activaciones), aunque no se publican medidas específicas por tarjeta.
- Despliegue: ONNX Runtime (opción documentada y medida) y PyTorch con los módulos de solo inferencia incluidos; también se ofrece una demo local con FastAPI y una interfaz web. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 4,4 a 5,0 veces tiempo real en CPU con dos hilos en ambos tipos de precisión, y 35 a 48 veces tiempo real en T4 con fp32 y lote 1.
- En int8 weight-only la duración de la salida puede desviarse hasta unos 100 ms en algunos casos, sin cambios en las métricas perceptivas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas y voces | UTMOS medio | WER medio | Licencia | Formato |
|---|---:|---|---:|---:|---|---|
| VAC 2.0 | 9,91 M | 4 idiomas, 8 voces | 3,722 | 18,11% | Apache 2.0 | ONNX y PyTorch |
| Kokoro-82M | 82 M | Referencia usada en la evaluacion (ingles, hindi, espanol, frances) | 4,132 | No disponible de forma agregada | Apache 2.0 (no indicado en la fuente) | No disponible |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

VAC 2.0 se compara directamente con Kokoro-82M, su modelo de referencia: es unas ocho veces más pequeño y obtiene un UTMOS medio 0,41 puntos inferior, pero mantiene una similitud de hablante de 0,974 a 0,983 y un WER en inglés prácticamente idéntico (4,19 a 4,70%). En hindi, el WER de ambos modelos en la evaluación no es fiable porque el propio Whisper-small comete entre el 47,9% y el 48,8% de errores sobre Devanagari; la comparación válida es la diferencia entre estudiantes y profesor.

## Limitaciones y advertencias

- Hindi con WER muy alto (entre 48% y 50%): la evaluación está contaminada por los errores de Whisper-small en Devanagari, pero no hay evidencia de una calidad de síntesis en hindi equiparable a la del inglés.
- El WER en español (9,80%) y en francés (18,09%) es sustancialmente peor que en inglés (4,19 a 4,70%), lo que indica menor robustez fuera del inglés.
- Las métricas UTMOS de todas las voces quedan por debajo de Kokoro-82M, con una brecha apreciable en `hm_omega` (3,329 frente a 4,099).
- Riesgo de alucinación y errores de pronunciación no cuantificados; en un sistema TTS el riesgo se manifiesta como omisiones o distorsiones del texto, no como texto inventado.
- La cuantización int8 puede alterar la duración de la salida hasta unos 100 ms en un subconjunto de entradas; no es apta para sincronización estricta de audio.
- No se documentan sesgos por género o acento ni la longitud máxima de texto por petición.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias y los datos de entrenamiento subyacentes del modelo de referencia Kokoro, de los que la tarjeta no da detalle.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta y se publicó el mismo día de esta ficha: no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Seedyai/Vac-2.0
- Demo en vivo (Space): https://huggingface.co/spaces/Seedyai/Vac-2.0-demo
