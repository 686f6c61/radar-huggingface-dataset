# Suarify/kuih-tts-yvonne-singlish-9mb-v0.1

## Resumen del modelo

`kuih-tts-yvonne-singlish-9mb-v0.1` es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify que genera una voz femenina en Singlish (ingles de Singapur). Se distribuye como un unico fichero ONNX de 9,3 MB en cuantizacion int8, con salida de audio mono a 24 kHz, y esta disenado para ejecutarse en CPU sin necesidad de GPU.

El modelo se ha obtenido mediante destilacion: VoxCPM2 (de openbmb) clono una voz de referencia sobre 2.000 lineas de ingles de Singapur, un filtro basado en Scicom Tiny-Malaysian-STT depuro los clips y despues se entreno un modelo estudiante pequeno en dos fases (etapa de texto y etapa adversarial de audio). Su relevancia radica en que cubre una variante linguistica poco representada en TTS open source (Singlish) con un coste computacional minimo, lo que permite desplegarlo en entornos sin acelerador.

La interfaz de inferencia expone cuatro entradas: `input_ids` (int64, vocabulario Kokoro v1.1), `speed`, `pitch` (en semitonos) y `range` (control de la amplitud prosodica). El modelo es de enero de 2026 y su licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo neuronal de TTS (estudiante destilado de VoxCPM2); arquitectura interna no detallada, se infiere relacionada con Kokoro v1.1 por el vocabulario de entrada |
| Parametros totales | No disponible (el fichero ONNX int8 ocupa 9,3 MB, por lo que el modelo es de escala muy pequena) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No aplica (TTS; no se especifica limite de longitud de texto de entrada) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | en (Singlish / Singapore English), ms (malayo) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible. Por la interfaz de entrada (`input_ids` con el vocabulario de Kokoro v1.1 y frontend propio en `frontend/`) y por el resultado publicado, el modelo es un TTS condicionado por ids de texto que produce audio de 24 kHz. Se ejecuta con `onnxruntime` y las dependencias declaradas incluyen `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`.

El proceso de entrenamiento reportado es: VoxCPM2 clono una voz de referencia sobre 2.000 lineas de Singlish, Scicom Tiny-Malaysian-STT filtro los clips resultantes, y un modelo estudiante pequeno se entreno con esos datos en una etapa de texto seguida de una etapa adversarial de sonido. No se indican el numero de tokens ni el tamano exacto del dataset final tras el filtrado, ni si se aplicaron RLHF o DPO (en TTS no procede de forma directa).

## Capacidades

- Sintesis de voz femenina en Singlish a partir de texto.
- Control de velocidad (`speed`: 1 normal, valores > 1 aceleran la locucion).
- Control de tono (`pitch`, en semitonos) y de variacion prosodica (`range`: 0,5 plano, 1 normal, 1,5 mas expresivo).
- Salida mono a 24 kHz a traves de ONNX Runtime.
- Ejecucion en CPU (sin necesidad de GPU).
- Soporte limitado de malayo y mandariny: se menciona que frases cortas fueron inteligibles en comprobaciones puntuales, pero no se entreno ni evaluo con benchmark para ello.
- No soporta otros idiomas como tamil.
- No se indican capacidades de tool calling, agentes, vision, ni modo de razonamiento (no aplica a TTS).

## Casos de uso

- IVR y mensajes de atencion al cliente en Singapur: automatizacion de respuestas telefonicas o notificaciones con acento y prosodia locales, gracias a la fidelidad en frases cotidianas Singlish.
- Locucion de notificaciones transaccionales: recordatorios de pago, confirmaciones de citas y avisos de envio, en un fichero de 9,3 MB ejecutable en servidores CPU sin GPUs dedicadas.
- Prototipado rapido de asistentes de voz: integracion en pipelines ONNX Runtime con baja huella de memoria para demos y pruebas en portatiles.
- Aplicaciones de educacion y accesibilidad: lectura de textos para usuarios con dificultades visuales, con control de velocidad y tono para adaptar la diccion.
- Sistemas embebidos y edge: dado el tamano reducido y la ejecucion en CPU, apto para dispositivos con presupuesto de memoria bajo.
- Generacion de voces para contenidos multimedia locales: videos, podcast o anuncios que requieran una voz femenina con acento singapurense, respetando la licencia Apache-2.0 para uso comercial.
- Localizacion de contenidos en malayo: para frases cortas y avisos simples, con la advertencia de que el modelo no se ha disenado ni medido para `ms`.

## Benchmarks y rendimiento

Sobre 120 lineas no usadas en entrenamiento:

| Metrica | Yvonne v1 (este modelo) | VoxCPM2 teacher (56 lineas) |
|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,27 | 3,86 |
| Scicom STT character error, mediana | 0,09 | 0,05 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere VRAM significativa; el fichero ONNX int8 ocupa 9,3 MB, por lo que la inferencia se ejecuta en RAM de CPU con un consumo muy bajo.
- GPU recomendadas: no aplica para uso normal; el modelo esta pensado para CPU. Cualquier GPU con soporte ONNX Runtime funcionaria, pero no aporta beneficio documentado.
- Cabe en cualquier equipo consumer: portatiles, Raspberry Pi o dispositivos embebidos con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (declarado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponible; no se publican tiempos por segundo de audio.
- Dependencias de ejecucion: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kuih-tts-yvonne-singlish-9mb-v0.1 (Suarify) | TTS ONNX int8 | 9,3 MB | Singlish (en), ms parcial | Apache-2.0 | UTMOS22 3,27; CER mediana 0,09 |
| VoxCPM2 (openbmb) | TTS (profesor) | No disponible | No disponible | No disponible | UTMOS22 3,86; CER mediana 0,05 sobre 56 lineas |
| Scicom-intl/Tiny-Malaysian-STT-Transducer | STT (filtro/verificador, no TTS) | No disponible | No disponible | No disponible | Usado solo para filtrar clips |
| Kokoro (referencia por vocabulario) | TTS | No disponible | No disponible | No disponible | Solo se comparte el vocabulario v1.1 de frontend |

No se han encontrado otros modelos comparables directamente en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en Singlish; el malayo solo se comprobo puntualmente en frases cortas y no se evaluo.
- No soporta tamil.
- Algunas jergas o expresiones coloquiales pueden pronunciarse incorrectamente (se cita el ejemplo "wah siao").
- La marca `language: en, ms` de la frontmatter no debe interpretarse como soporte fiable de malayo; el propio autor lo califica como no entrenado ni medido.
- Riesgo de artefactos prosodicos o pronunciacion incorrecta en nombres propios, siglas o expresiones no vistas en el dataset; no hay benchmark publicado fuera de las 120 lineas de evaluacion.
- Aunque la licencia declarada es Apache-2.0, el autor remite a las licencias upstream de las fuentes (VoxCPM2 y Scicom STT) para los terminos completos; conviene revisar `LICENSE` y `NOTICE` en el repositorio GitHub antes de uso comercial.
- El modelo no es un fichero de nivel produccion para idiomas distintos del Singlish; para despliegues multiidioma se debe combinar con otros motores.
- Repo ligero (tamano reportado 0,0 GB, no corresponde al fichero de 9,3 MB mostrado en la model card) y sin descargas ni likes en el momento de la consulta; la madurez del ecosistema es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.1/resolve/main/samples/01.wav (y `01.wav` a `10.wav`)
- Profesor (fuente de audio): `openbmb/VoxCPM2`
- Filtro STT: `Scicom-intl/Tiny-Malaysian-STT-Transducer`
