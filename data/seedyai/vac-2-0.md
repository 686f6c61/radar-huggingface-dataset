# Seedyai/Vac-2.0

## Resumen

VAC 2.0 es un modelo de sintesis de voz (text-to-speech) multilingue y compacto desarrollado por Seedyai, con 9,91 millones de parametros y capacidad para generar audio en ocho voces distribuidas en cuatro idiomas: ingles, hindi, espanol y frances. El problema que resuelve es la generacion de voz de calidad razonable en entornos con recursos muy limitados: el grafo ONNX en fp32 ocupa 44,2 MB y la version int8 apenas 10,8 MB, lo que permite ejecutarlo en CPU a velocidades superiores al tiempo real.

El modelo destaca por su relacion calidad-tamano: obtiene una puntuacion UTMOS media de 3,722 en evaluacion de pipeline completo y una similitud de hablante (coseno x-vector frente a Kokoro-82M) de 0,974-0,983, con una tasa de error de palabra en ingles del 4,19-4,70%. Se distribuye como bundle de solo inferencia con dos grafos ONNX, pesos PyTorch recortados, configuracion legible por maquina y una demo web local autocontenida.

Es relevante ahora porque demuestra que es posible obtener TTS multilingue con 8 voces en un modelo de menos de 10 millones de parametros, entrenado desde inicializacion aleatoria, con licencia Apache 2.0, lo que facilita su integracion en aplicaciones embebidas, dispositivos de bajo consumo y pipelines de generacion de audio a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para TTS con tabla de estilos por voz (voice_id); detalles internos no disponibles |
| Parametros totales | 9,91 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | fp32 (44,2 MB) e int8 weight-only (10,8 MB) |
| Idiomas soportados | Ingles (EE. UU. y Reino Unido), hindi, espanol y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo de inferencia) y PyTorch recortado (17,0 MB + 22,9 MB) |

## Arquitectura y entrenamiento

VAC 2.0 es un modelo de sintesis de voz de 9,91 millones de parametros entrenado integramente desde inicializacion aleatoria. Las ocho voces (`af_heart`, `af_bella`, `am_echo`, `bm_george`, `hf_beta`, `hm_omega`, `ef_dora`, `ff_siwis`) comparten una unica red neuronal y se seleccionan mediante una tabla de estilos por voz indexada por `voice_id` (ids 0 a 7). La salida es una forma de onda a 24 kHz y el grafo ONNX incluye el filtro de fase "locked33".

La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO. La evaluacion publicada indica que el modelo esta destilado o alineado respecto a Kokoro-82M, ya que las metricas de similitud de hablante se comparan directamente contra ese modelo (coseno x-vector de 0,974-0,983). Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz multilingue en ingles, hindi, espanol y frances con ocho voces diferenciadas por genero y variante regional (ingles estadounidense y britanico).
- Generacion de audio a 24 kHz con control de velocidad mediante el parametro de entrada `speed`.
- Inferencia en CPU y GPU mediante ONNX Runtime y PyTorch.
- Generacion de clip completo y reproduccion en streaming por fragmentos en la demo incluida (FastAPI con interfaz HTML/CSS/JS).
- Entrada simplificada en ONNX: tres entradas (`input_ids`, `speed`, `voice_id`) y una salida de forma de onda.
- Soporte de cuantizacion int8 weight-only con metricas perceptuales practicamente identicas a fp32.
- Capacidad de ejecucion en tiempo real: aproximadamente 4,4-5x tiempo real en CPU con 2 hilos y 35-48x en una T4 con torch fp32 (batch 1).
- No se documentan capacidades de clonacion de voz, tool calling, agentes ni razonamiento multimodal.

## Casos de uso

- Lectura de articulos y boletines en aplicaciones moviles: el modelo puede convertir texto a voz en ingles o espanol con un consumo de memoria inferior a 50 MB en fp32, adecuado para apps donde el tamano del APK es critico.
- Asistentes de voz embebidos en dispositivos IoT: la velocidad de 4,4-5x tiempo real en CPU con solo 2 hilos permite generar respuestas habladas sin GPU dedicada.
- Accesibilidad para personas con discapacidad visual: la generacion de voz en cuatro idiomas permite narrar contenido de interfaces y documentos en entornos de escritorio con CPU.
- Aplicaciones educativas de idiomas: las ocho voces con variantes de ingles estadounidense y britanico, espanol, frances e hindi permiten practicar pronunciacion y comprension auditiva con una sola integracion.
- Generacion de audio para videos y podcasts a escala: la cuantizacion int8 de 10,8 MB y la velocidad de inferencia permiten procesar lotes grandes en servidores sin GPU, reduciendo costes de infraestructura.
- Prototipado rapido de interfaces conversacionales: la demo local FastAPI con streaming por fragmentos facilita integrar TTS en prototipos web sin depender de servicios externos.
- Sistemas de aviso y notificacion en tiempo real: la latencia baja en CPU y el streaming permiten emitir avisos hablados inmediatos en aplicaciones de telemetria o seguridad.

## Benchmarks y rendimiento

Evaluacion de pipeline completo (texto VAC + decodificador VAC, torch fp32, 100 frases retenidas por voz):

| Voz | Idioma | UTMOS VAC | UTMOS Kokoro-82M | WER | Coseno de hablante |
|---|---|---:|---:|---:|---:|
| `af_heart` | Ingles EE. UU. femenino | 4,384 | 4,507 | 4,64% | 0,9814 |
| `af_bella` | Ingles EE. UU. femenino | 3,987 | 4,372 | 4,70% | 0,9756 |
| `am_echo` | Ingles EE. UU. masculino | 3,986 | 4,396 | 4,19% | 0,9826 |
| `bm_george` | Ingles Reino Unido masculino | 3,650 | 4,205 | 4,53% | 0,9813 |
| `hf_beta` | Hindi femenino | 3,729 | 4,274 | 48,53% | 0,9789 |
| `hm_omega` | Hindi masculino | 3,329 | 4,099 | 50,41% | 0,9785 |
| `ef_dora` | Espanol femenino | 3,446 | 3,594 | 9,80% | 0,9810 |
| `ff_siwis` | Frances femenino | 3,264 | 3,611 | 18,09% | 0,9742 |
| Media | — | 3,722 | 4,132 | 18,11% | 0,979 |

Resultados con ONNX Runtime en CPU (2 hilos, n=50 frases retenidas por voz):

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
| Media | 3,654 | 3,650 | 17,0% | 17,4% | — | — |

Notas de medicion: el WER se calcula con Whisper-base para ingles, espanol y frances, y Whisper-small para hindi. El WER del hindi esta dominado por la tasa de error de Whisper-small sobre devanagari (47,9-48,8% para el propio Kokoro-82M de referencia). La similitud de hablante se mide como coseno x-vector con WavLM-base-plus-sv frente a Kokoro-82M.

## Requisitos de hardware

- VRAM estimada: el modelo no requiere GPU; cabe en CPU con 44,2 MB (fp32) o 10,8 MB (int8) de pesos. En cuatro, es de ~35-48x tiempo real (batch 1).
- GPU recomendadas: no se publican requisitos especificos; la evaluacion mencionada incluye una T4 con torch fp32.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU con 2 hilos, por lo que el requisito de hardware es minimo.
- Opciones de despliegue: ONNX Runtime (recomendado, con grafos fp32 e int8), PyTorch (pesos recortados), demo FastAPI local incluida en el repositorio. No se mencionan vLLM, llama.cpp (no aplica a TTS), Ollama ni TGI.
- Latencia y throughput: ~4,4-5x tiempo real en CPU con 2 hilos (ONNX Runtime) y ~35-48x tiempo real en T4 con torch fp32 a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Voces / idiomas | UTMOS medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAC 2.0 (Seedyai) | 9,91 M | 8 voces / 4 idiomas | 3,722 | Apache 2.0 | ONNX + PyTorch, demo web |
| Kokoro-82M | 82 M | usada como referencia de 8 voces / 4 idiomas en la evaluacion | 4,132 | No disponible en la informacion | No disponible en la informacion |

La model card unicamente compara contra Kokoro-82M, que sirve como referencia de evaluacion; no se aportan datos de otros modelos comparables. En terminos de relacion calidad-tamano, VAC 2.0 logra metricas de similitud de hablante de 0,974-0,983 con un modelo aproximadamente 8 veces menor en parametros, a cambio de un UTMOS medio inferior (3,722 frente a 4,132).

## Limitaciones y advertencias

- La calidad subjetiva (UTMOS 3,722 de media) es inferior a la de Kokoro-82M (4,132); las voces en hindi (3,329-3,729), espanol (3,446) y frances (3,264) obtienen peores puntuaciones que las inglesas (3,650-4,384).
- Las tasas de error de palabra en hindi son muy elevadas (48-50%) y en frances (18%), aunque el WER de hindi esta parcialmente distorsionado por el evaluador Whisper-small sobre devanagari.
- La cuantizacion int8, aunque conserva las metricas perceptuales, puede provocar derivas de longitud de salida de hasta ~100 ms en un subconjunto de entradas, lo que debe tenerse en cuenta en sincronizacion audio-texto.
- El modelo es exclusivamente de inferencia: no se incluyen pesos de entrenamiento completos ni codigo de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft; no obstante, no se documentan clausulas adicionales para voces concretas.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de contexto por ser un modelo TTS.
- Existen 77 descargas y 4 me gusta en el repositorio, lo que indica una adopcion incipiente; la documentacion no cubre todos los detalles de arquitectura ni de datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Seedyai/Vac-2.0
- Demo en vivo en Hugging Face Spaces: https://huggingface.co/spaces/Seedyai/Vac-2.0-demo
- No se han encontrado papers, blogs ni repositorios adicionales en la busqueda web.
