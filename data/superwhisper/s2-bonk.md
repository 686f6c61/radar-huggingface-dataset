# superwhisper/s2-bonk

## Resumen

S2-Bonk es un detector de efectos vocales y bocetos musicales a nivel de trama desarrollado por Superwhisper. Su funcion es puntuar tramas de audio de 40 ms (25 Hz) para identificar vocalizaciones no linguisticas interpretadas por el usuario, como whooshes, explosiones, lasers, tarareos, silbidos, beatboxing, melodias, pops y zumbidos, ignorando el habla ordinaria, las onomatopeyas pronunciadas como palabras, los ruidos corporales y el audio ambiental.

El repositorio agrupa tres variantes: dos cabezas ligeras (0,94 M y 3,30 M de parametros) que se acoplan a las salidas del encoder de Cohere Transcribe 2.0 y su version Nano, y un modelo independiente de 1,98 B de parametros que consume audio crudo a 16 kHz. La relevancia actual reside en su enfoque de despliegue local y multiplataforma: ofrece pesos en Safetensors, ONNX, CoreML y MLX, con cuantizaciones de 4 y 8 bits que reducen el modelo independiente de 3,96 GB en BF16 a 1,09 GB.

La licencia es Apache 2.0, lo que facilita su integracion comercial, y el caso de uso principal es la dictacion y la produccion de audio asistida por voz en aplicaciones de escritorio y moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de eventos de audio a nivel de trama; cabeza ConvNeXt-1D (nano-head), cabeza BiGRU + TCN dilatada (2b-head) y modelo independiente de 1,98 B con encoder de audio |
| Parametros totales | 0,94 M (`s2-bonk-nano-head`), 3,30 M (`s2-bonk-2b-head`), 1,98 B (`s2-bonk-2b`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; procesa tramas de 40 ms a 25 Hz y la version CoreML admite de 1 a 256 tramas de encoder |
| Tipos de cuantizacion | FP32, FP16, BF16, 8-bit y 4-bit (ONNX `MatMulNBits` y MLX) |
| Idiomas soportados | No disponible (el modelo detecta eventos acusticos, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX, CoreML (MLPackage) y MLX |

## Arquitectura y entrenamiento

El modelo opera como un clasificador de eventos sonoros con resolucion temporal de 40 ms. Las dos cabezas auxiliares reutilizan las salidas del encoder de Cohere Transcribe 2.0 sin anadir pesos de encoder: la variante nano emplea una ConvNeXt-1D pura, sin BiGRU, pensada para el Neural Engine de Apple, mientras que la variante 2b combina una BiGRU con una TCN dilatada. El modelo independiente `s2-bonk-2b` integra su propio encoder y acepta audio de 16 kHz directamente.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realiza sobre xQc-Bench, un conjunto de test reservado de 203 clips con 142 eventos de SFX vocal, 0,553 horas de habla limpia como negativos y 27 trampas de onomatopeyas pronunciadas, con un `merge_gap_sec` de 0,50. El repositorio incluye scripts de carga independientes (`s2_bonk.py` para PyTorch y `s2_bonk_mlx.py` para Apple Silicon) y un decodificador de spans.

## Capacidades

- Deteccion de efectos vocales no linguisticos: whooshes, explosiones, lasers, tarareos, silbidos, beatboxing, melodias, pops y zumbidos.
- Discriminacion frente a habla ordinaria, onomatopeyas pronunciadas como palabras, ruidos corporales y audio ambiental.
- Puntuacion a nivel de trama a 25 Hz con decodificacion de spans temporales.
- Ejecucion multiplataforma en Linux, Windows, macOS, CUDA, DirectML y CPU.
- Aceleracion opcional con CoreML y el Neural Engine en dispositivos Apple, y con MLX en Apple Silicon.
- Integracion como complemento sobre Cohere Transcribe 2.0 y 2.0 Nano sin cargar un encoder adicional.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento; es exclusivamente un clasificador de audio.

## Casos de uso

- Dictado con efectos de sonido: la aplicacion transcribe voz con Cohere Transcribe y usa `s2-bonk-nano-head` o `s2-bonk-2b-head` para insertar marcas de SFX vocal en la transcripcion, aprovechando que comparten encoder y no duplican memoria.
- Edicion de audio y postproduccion: el modelo independiente detecta whooshes y explosiones en una pista de 16 kHz y genera marcas temporales para sincronizar efectos o cortes.
- Creacion de contenido para streaming: con 5,4 falsos positivos por hora en xQc-Bench, `s2-bonk-2b` puede etiquetar momentos de beatboxing o imitaciones vocales en grabaciones largas para su posterior montaje.
- Accesibilidad y control por voz: la deteccion de silbidos y pops permite disparar comandos o alertas en aplicaciones de escritorio sin depender de reconocimiento de habla.
- Filtrado de ruido no deseado: al ignorar ruidos corporales y audio ambiental, el detector sirve para separar vocalizaciones intencionadas de sonidos accidentales en grabaciones de campo.
- Clasificacion en dispositivos moviles: la variante CoreML de 1,9 MB cabe en el Neural Engine y permite detectar eventos en tiempo real en iPhone o Mac sin conexion.
- Investigacion en analisis acustico: el decodificador de spans y las puntuaciones por trama facilitan estudios sobre vocalizaciones no linguisticas y onomatopeyas.

## Benchmarks y rendimiento

Resultados publicados en xQc-Bench (203 clips, 142 eventos de SFX vocal, 0,553 horas de habla negativa, 27 trampas de onomatopeyas, `merge_gap_sec = 0.50`):

| Modelo | Event Recall | Falsos positivos / h | Event F1 | Frame AP | Trampas verbales | Recall interno |
|---|---|---|---|---|---|---|
| `s2-bonk-2b` | 78,2 % (111 / 142) | 5,4 (3) | 0,816 | 0,865 | 0 / 27 | 82,7 % |
| `s2-bonk-2b-head` | 77,5 % (110 / 142) | 9,0 (5) | 0,815 | 0,877 | 1 / 27 | 83,7 % |
| `s2-bonk-nano-head` | 72,5 % (103 / 142) | 7,2 (4) | 0,789 | 0,855 | 0 / 27 | 80,6 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- `s2-bonk-nano-head`: 1,9 MB en FP16; cabe en cualquier CPU, GPU o Neural Engine, incluidos dispositivos moviles.
- `s2-bonk-2b-head`: 6,6 MB en FP16; requisitos practicamente despreciables una vez cargado el encoder de Cohere Transcribe 2.0.
- `s2-bonk-2b` independiente: 3,96 GB en BF16/FP16, 2,09 GB en ONNX 8-bit, 1,09 GB en ONNX 4-bit, 2,12 GB en MLX 8-bit y 1,14 GB en MLX 4-bit.
- Cabe en GPU de consumo como RTX 4090 o RTX 3090 con la version de 4 u 8 bits; en BF16 requiere al menos 4 GB de VRAM libre.
- Despliegue mediante ONNX Runtime (con `MatMulNBits` para 4 y 8 bits), PyTorch, MLX en Apple Silicon y CoreML en el Neural Engine.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card solo compara las tres variantes internas de S2-Bonk entre si; no incluye referencias a detectores de eventos sonoros alternativos como YAMNet, PANNs o AST.

## Limitaciones y advertencias

- La evaluacion se limita a un unico conjunto de test (xQc-Bench) de 203 clips y 0,553 horas de habla negativa; el rendimiento fuera de ese dominio no esta documentado.
- El modelo independiente presenta 5,4 falsos positivos por hora, lo que puede ser excesivo en aplicaciones de monitorizacion continua.
- La variante `s2-bonk-2b-head` comete un falso positivo en 1 de las 27 trampas de onomatopeyas pronunciadas.
- No se documentan sesgos acusticos por idioma, acento, genero o tipo de microfono.
- No se especifica el proceso de entrenamiento ni la composicion del dataset, lo que dificulta evaluar riesgos de generalizacion.
- El repositorio completo ocupa 14,4 GB; la model card advierte de descargar solo el archivo necesario.
- La licencia Apache 2.0 permite uso comercial, pero el archivo NOTICE debe revisarse para conocer atribuciones adicionales.
- Al ser un clasificador de audio, no debe usarse para tareas de transcripcion, generacion de texto ni comprension semantica.

## Enlaces

- Hugging Face: https://huggingface.co/superwhisper/s2-bonk
- Modelo base de referencia para las cabezas: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano de referencia: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
