# rahulshah63/voiceledger-models

## Resumen

VoiceLedger speech models es una coleccion de conversiones a formato GGML para `whisper.cpp` de dos modelos de reconocimiento automatico del habla (ASR) basados en la familia Whisper de OpenAI, orientados al nepalí y al codigo mixto nepalí-ingles. El repositorio lo publica el usuario `rahulshah63` bajo el identificador `rahulshah63/voiceledger-models` y no aporta pesos nuevos: unicamente realiza la conversion de formato y la cuantizacion de los pesos originales de terceros.

Incluye dos artefactos: `nepali-small-q5_1.bin`, derivado de `Dragneel/whisper-small-nepali` (licencia Apache 2.0), y `nepali-turbo-q5_0.bin`, derivado de `ailabpvtltd/whisper-large-v3-turbo-nepali-english-codemix-asr` de AI Lab Pvt. Ltd. (licencia CC BY-NC 4.0, solo uso no comercial). El repositorio ocupa aproximadamente 0,8 GB y esta pensado para inferencia local de bajo consumo mediante `whisper.cpp`.

Su relevancia radica en que facilita el despliegue en CPU de ASR para nepalí y para habla con mezcla de codigo nepalí-ingles, un escenario poco cubierto por los modelos Whisper estandar, empaquetando los pesos en cuantizaciones q5_1 y q5_0 listas para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (conversion GGML para `whisper.cpp`) |
| Parametros totales | no disponible (dos variantes: `small` y `large-v3-turbo`; cifras exactas no publicadas en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no confirmado en la model card) |
| Tipos de cuantizacion | q5_1 (`nepali-small-q5_1.bin`) y q5_0 (`nepali-turbo-q5_0.bin`) |
| Idiomas soportados | nepalí (ne), ingles (en); la variante turbo soporta codigo mixto nepalí-ingles |
| Licencia | Mixta: Apache 2.0 para la variante `small`; CC BY-NC 4.0 (solo uso no comercial) para la variante `turbo` |
| Formato de pesos | GGML (`.bin`) para `whisper.cpp` |

## Arquitectura y entrenamiento

Los dos artefactos son conversiones a GGML de modelos Whisper de terceros. Whisper es un transformer encoder-decoder entrenado para transcripcion y traduccion de voz; la model card no detalla el entrenamiento de las variantes originales, solo indica que los pesos no se han modificado salvo en la conversion de formato y la cuantizacion.

La variante `small` procede de `Dragneel/whisper-small-nepali` y la variante `turbo` de `ailabpvtltd/whisper-large-v3-turbo-nepali-english-codemix-asr`, desarrollada por AI Lab Pvt. Ltd. para reconocimiento de habla con mezcla de codigo nepalí-ingles. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo ajuste fino con RLHF/DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion q5_1/q5_0 para reducir el tamano de los pesos y permitir su ejecucion en CPU con `whisper.cpp`.

## Capacidades

- Reconocimiento automatico del habla (ASR) para nepalí.
- Reconocimiento de habla con codigo mixto nepalí-ingles en la variante `turbo`.
- Transcripcion con el runtime `whisper.cpp`, optimizado para CPU y dispositivos de bajo consumo.
- Cuantizacion q5_1 y q5_0 que reduce el tamano y el uso de memoria respecto a los pesos originales.
- No se documenta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- Capacidades multilingues limitadas a nepalí e ingles segun los tags del repositorio.

## Casos de uso

- Transcripcion de audio en nepalí en aplicaciones de notas de voz: la variante `small` cuantizada a q5_1 puede ejecutarse en CPU con `whisper.cpp` y generar transcripciones de grabaciones cortas sin depender de la nube.
- Subtitulado de contenido audiovisual nepalí: la variante `turbo` con soporte de codigo mixto nepalí-ingles es adecuada para videos donde los hablantes alternan ambos idiomas.
- Atencion al cliente en nepalí: integracion de la transcripcion en pipelines de call center para convertir llamadas en texto antes de un analisis posterior.
- Dictado por voz en aplicaciones de escritorio o moviles: el formato GGML y las cuantizaciones q5 permiten desplegar el modelo localmente en dispositivos con recursos limitados.
- Investigacion linguistica y creacion de corpus: transcripcion masiva de grabaciones en nepalí para construir datasets anotados.
- Prototipado de asistentes de voz bilingues nepalí-ingles: la variante `turbo` cubre el escenario de habla con mezcla de codigo, frecuente en contextos urbanos de Nepal.
- Evaluacion comparativa de ASR de bajo recurso: util como linea base reproducible en `whisper.cpp` frente a otros modelos Whisper ajustados al nepalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser GGML para `whisper.cpp` la inferencia puede ejecutarse en CPU sin GPU. El repositorio completo ocupa 0,8 GB, por lo que cada archivo cuantizado es sustancialmente menor.
- GPU recomendadas: no disponibles; al ser modelos Whisper `small` y `large-v3-turbo` cuantizados, pueden ejecutarse en GPU consumer (por ejemplo RTX 3060 o superiores) mediante backends compatibles, aunque no se documenta.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, dado el tamano de los archivos cuantizados; no se aportan cifras exactas.
- Opciones de despliegue: `whisper.cpp` (formato nativo del repositorio). No se documenta compatibilidad con vLLM, TGI, Ollama u otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoiceLedger `nepali-small-q5_1` | no disponible (base `small`) | no disponible | ne, en | Apache 2.0 | GGML |
| VoiceLedger `nepali-turbo-q5_0` | no disponible (base `large-v3-turbo`) | no disponible | ne, en (codigo mixto) | CC BY-NC 4.0 | GGML |
| `Dragneel/whisper-small-nepali` | no disponible (base `small`) | no disponible | ne | Apache 2.0 | safetensors (formato original) |
| `ailabpvtltd/whisper-large-v3-turbo-nepali-english-codemix-asr` | no disponible (base `large-v3-turbo`) | no disponible | ne, en (codigo mixto) | CC BY-NC 4.0 | safetensors (formato original) |

Los modelos comparables directos son los pesos originales de los que derivan estas conversiones; la diferencia principal es el formato (GGML frente a safetensors) y la cuantizacion, que facilita la ejecucion en CPU con `whisper.cpp`.

## Limitaciones y advertencias

- La variante `turbo` tiene licencia CC BY-NC 4.0: prohibido su uso comercial sin autorizacion del titular de los pesos originales (AI Lab Pvt. Ltd.).
- La licencia del repositorio es mixta y remite a la model card; es necesario verificar la licencia de cada archivo antes de reutilizarlo.
- Los modelos solo cubren nepalí e ingles; su rendimiento en otros idiomas no esta documentado.
- Al ser conversiones cuantizadas (q5_1, q5_0), puede haber una perdida de precision respecto a los pesos originales en float; no se cuantifica dicha perdida.
- No se han publicado benchmarks que permitan estimar la tasa de error (WER) en nepalí ni en codigo mixto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se documenta el proceso de entrenamiento de los modelos originales, por lo que no se conocen sesgos especificos ni la composicion del dataset.
- El riesgo de alucinacion en transcripcion (texto inventado en segmentos con ruido o silencio) es inherente a Whisper y no se ha evaluado en estas conversiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rahulshah63/voiceledger-models
- Modelo original de la variante `small`: https://huggingface.co/Dragneel/whisper-small-nepali
- Modelo original de la variante `turbo`: https://huggingface.co/ailabpvtltd/whisper-large-v3-turbo-nepali-english-codemix-asr
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
