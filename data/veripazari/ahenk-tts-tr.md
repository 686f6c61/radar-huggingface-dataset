# veripazari/ahenk-tts-tr

## Resumen

Ahenk es un adaptador LoRA para síntesis de voz (text-to-speech) en turco, construido sobre el modelo base VoxCPM2 de OpenBMB. Lo desarrolla originalmente ozgurguler y lo archiva y redistribuye VeriPazarı bajo licencia CC-BY-4.0. El modelo genera una única voz femenina sintética diseñada por descripción textual (identificada como f022), no clonada de ninguna persona real, y añade control emocional mediante instrucciones en lenguaje natural.

El adaptador añade 36,2 millones de parámetros sobre un modelo base de aproximadamente 2.000 millones, y produce audio a 48 kHz. Incorpora seis emociones (alegre, enfadada, triste, tranquila, sorprendida, empática) más una expresión de risa, además de un front-end de normalización de texto turco (trnorm) que expande números, monedas y fechas a su forma hablada.

Es relevante porque cubre un hueco concreto: TTS turco de alta calidad con control emocional fino y voz sintética declarada, empaquetado como adaptador ligero (repo de 0,1 GB) que se monta sobre el modelo base. La licencia permisiva y la trazabilidad de que la voz es artificial lo hacen apto para despliegues comerciales sujetos a las obligaciones de etiquetado de la normativa europea de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre VoxCPM2 (modelo base de TTS de OpenBMB) |
| Parametros totales | ~2B (modelo base) + 36,2 M (adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; libreria voxcpm) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de 36,2 millones de parámetros acoplado a VoxCPM2, el modelo base de síntesis de voz de OpenBMB de aproximadamente 2.000 millones de parámetros. La voz f022 se diseñó a partir de una descripción textual en inglés mediante el propio VoxCPM2, es decir, no procede de grabaciones de una persona real. Todo el material de entrenamiento (voz y texto de dominio) es sintético, generado por IA, y proviene de los conjuntos de datos `cloud0day3/alania-synthetic-speech-tr` y `cloud0day3/alania-domain-text-tr`.

El entrenamiento se realizó con el checkpoint publicado `voxcpm2-f022-s3tr/step_0000500`. La síntesis de referencia usa 16 pasos de decodificación, CFG de 2,0, semillas 0 o 1, el front-end de normalización de texto turco (trnorm) y un post-procesado de pausas (`pause_clean`). No se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz en turco a 48 kHz con una única voz femenina sintética (f022).
- Control emocional mediante instrucciones en lenguaje natural: alegre, enfadada, triste, tranquila, sorprendida y empática.
- Expresión de risa integrada en el habla (por ejemplo, hablando mientras se ríe).
- Normalización de texto turco (trnorm): expansión de números, monedas, fechas y unidades a su forma hablada (por ejemplo, "99,99 TL" se convierte en "doksan dokuz lira doksan dokuz kuruş").
- Entonación diferenciada para enunciados y preguntas con partícula "mı".
- Manejo de frases largas, incluidas oraciones no vistas en entrenamiento.
- Post-procesado opcional de limpieza de pausas (`pause_clean`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de texto a voz.

## Casos de uso

- Audiolibros y narración en turco: el modelo mantiene una voz consistente a lo largo de textos largos y permite modular el tono por emoción según el pasaje, con normalización automática de cifras y fechas.
- Asistentes de voz y atención al cliente: la voz empática y la capacidad de alternar entre tono tranquilo y enfadado permiten respuestas más naturales en sistemas IVR o chatbots telefónicos en turco.
- Locución para vídeo y publicidad: el control emocional (alegre, sorprendida) y la risa integrada facilitan doblajes expresivos sin necesidad de un actor de voz.
- Accesibilidad y lectura de pantalla: la salida a 48 kHz y la expansión correcta de números y monedas mejoran la comprensión en lectores de pantalla para personas con discapacidad visual.
- Contenido educativo y e-learning: la entonación de preguntas con "mı" y la lectura pausada permiten generar materiales didácticos con preguntas y respuestas diferenciadas.
- Prototipado rápido de productos de voz: al ser un adaptador de 0,1 GB sobre VoxCPM2, se puede integrar en pipelines existentes del modelo base sin reentrenar desde cero.
- Generación de avisos y notificaciones automáticas: la normalización de importes y fechas hace viable la locución de mensajes transaccionales (facturas, recordatorios) sin revisión manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones subjetivas (pruebas de escucha a ciegas con un oyente nativo y comparación entre cuatro sistemas) y una métrica automática UTMOS empleada para seleccionar el mejor clip en 20 frases reservadas, pero no se aportan valores numéricos de UTMOS ni de otras métricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un modelo base de ~2B parámetros más un adaptador de 36,2 M, se requiere GPU. El autor indica explícitamente que el modelo necesita GPU.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el requisito de GPU está confirmado, pero no se especifica qué modelos concretos son suficientes.
- Opciones de despliegue: librería `voxcpm`; se menciona una demo en navegador del modelo pequeño Ahenk Cep, no de este adaptador.
- Latencia y throughput: no disponible. La configuración de referencia usa 16 pasos de decodificación y CFG 2,0, parámetros que influyen directamente en la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ahenk (este modelo) | ~2B + 36,2 M LoRA | no disponible | turco | CC-BY-4.0 | Voz sintética f022, 6 emociones, 48 kHz |
| VoxCPM2 (base) | ~2B | no disponible | no disponible | no disponible | Modelo base de OpenBMB sobre el que se monta el adaptador |
| Ahenk Cep | no disponible | no disponible | turco | no disponible | Versión pequeña del mismo proyecto, ejecutable en navegador |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Ahenk con alternativas de TTS turco de otros proveedores.

## Limitaciones y advertencias

- Una sola voz: el adaptador solo genera la voz femenina f022; no permite clonar otras voces ni elegir hablante.
- Solo turco: no está entrenado para otros idiomas.
- Voz sintética: f022 se diseñó por descripción textual y no corresponde a ninguna persona real; al compartir el audio generado debe indicarse que es artificial (artículo 50 de la Ley de IA de la UE).
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir pronunciaciones erróneas o entonaciones extrañas en textos fuera de dominio, aunque la model card reporta buen comportamiento en frases largas reservadas.
- Dependencia del modelo base: requiere descargar y ejecutar VoxCPM2 además del adaptador; el rendimiento final depende de la versión del modelo base y de la configuración de decodificación (pasos, CFG, semilla).
- Requiere GPU: no es viable en CPU para uso en producción según la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que citar al autor original (ozgurguler) y respetar las condiciones de la licencia.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser una voz diseñada, los sesgos de género o prosodia quedan fijados por la descripción textual utilizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/ahenk-tts-tr
- Modelo original: https://huggingface.co/ozgurguler/ahenk-tts-tr
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Modelo pequeño Ahenk Cep: https://huggingface.co/ozgurguler/ahenk-cep-tr
- Código y banco de pruebas: https://github.com/ozguradmin/ahenk-turkish-tts
- Demo en navegador: https://ozguradmin.github.io/ahenk-turkish-tts/
- Dataset de voz sintética: https://huggingface.co/datasets/cloud0day3/alania-synthetic-speech-tr
- Dataset de texto de dominio: https://huggingface.co/datasets/cloud0day3/alania-domain-text-tr
- Plataforma del compilador: https://veripazari.com.tr
