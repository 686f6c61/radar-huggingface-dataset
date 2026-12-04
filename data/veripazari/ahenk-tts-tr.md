# veripazari/ahenk-tts-tr

## Resumen

Ahenk-tts-tr es un adaptador LoRA para el modelo de síntesis de voz VoxCPM2 de OpenBMB, especializado en turco. Lo desarrolló originalmente ozgurguler y lo ha archivado la plataforma VeriPazarı para preservar la documentación original y acercarlo a la comunidad de IA turca. El adaptador añade 36,2 millones de parámetros sobre un modelo base de aproximadamente 2.000 millones y produce audio a 48 kHz con una única voz femenina diseñada (identificador f022), seis emociones etiquetables y risa.

La relevancia del modelo está en su enfoque: no clona una voz real, sino que sintetiza una voz artificial a partir de una descripción textual en inglés, y todos los datos de entrenamiento son voces generadas por IA. Esto lo sitúa en una categoría de "diseño de voz" (designed voice) que evita problemas de consentimiento y derechos de imagen, algo cada vez más exigido por la normativa europea de IA. El adaptador se distribuye como pesos LoRA sobre VoxCPM2 y requiere GPU para la inferencia.

El modelo está pensado para lectura expresiva en turco con control de emoción mediante instrucciones entre paréntesis, normalización de texto turco (trnorm) y limpieza de pausas posterior a la síntesis. Es un proyecto de nicho, con 24 descargas, orientado a demostrar que un adaptador pequeño puede dotar a un TTS multilingüe de una voz turca coherente y emocionalmente controlable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre VoxCPM2 (modelo base de síntesis de voz) |
| Parametros totales | ~2B (modelo base) + 36,2 M (adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 0,1 GB, pesos LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre VoxCPM2, un modelo de texto a voz del que la model card no detalla la arquitectura interna más allá de su naturaleza TTS. El componente entrenado es un LoRA de 36,2 M de parámetros que se aplica sobre el modelo base congelado; el checkpoint publicado corresponde al paso 500 (`voxcpm2-f022-s3tr/step_0000500`). La síntesis se realiza con 16 pasos de muestreo, cfg 2.0 y semilla 0 o 1, e incluye un front-end de normalización de texto turco (trnorm) y un post-procesado de limpieza de pausas (`pause_clean`).

Los datos de entrenamiento provienen de dos conjuntos publicados por cloud0day3: `alania-synthetic-speech-tr` (audio sintético en turco) y `alania-domain-text-tr` (texto de dominio). La model card insiste en que todas las voces de entrenamiento fueron generadas por IA y que la voz f022 se diseñó a partir de una descripción textual en inglés con VoxCPM2, sin grabaciones de personas reales. No se especifican el número de tokens, horas de audio ni si hubo ajuste por preferencias (RLHF/DPO).

## Capacidades

- Síntesis de voz en turco a 48 kHz con una voz femenina diseñada (f022).
- Control de emoción mediante instrucciones textuales entre paréntesis: alegre, tranquila, enfadada, triste, empática, sorprendida y risa.
- Normalización de texto turco (trnorm): expande números, monedas y expresiones como "99,99 TL" a su forma hablada.
- Diferenciación de entonación entre enunciado y pregunta (partícula "mı").
- Manejo de frases largas y textos no vistos en entrenamiento.
- Lectura plana sin instrucción de emoción.
- No se documentan tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Audiolibros y narración en turco: el control de emoción por instrucción permite alternar tono narrativo, diálogo enfadado o pasajes tristes sin cambiar de voz, manteniendo una identidad sonora única a lo largo del texto.
- Asistentes de voz para atención al cliente: la emoción "empática" y la "calma" encajan en respuestas de soporte; la normalización trnorm garantiza que precios, plazos y números de garantía se lean correctamente.
- Anuncios y avisos de transporte: frases como "Eskişehir'den İzmir'e otobüsle gittik" o avisos con cifras se sintetizan con entonación correcta y lectura clara de importes y fechas.
- Contenido para redes y vídeos cortos: la risa y las emociones marcadas permiten generar locuciones expresivas sin actor de doblaje, con la obligación de etiquetar el audio como generado por IA.
- Accesibilidad y lectura de pantalla: lectura de documentos y noticias en turco con pausas limpias y pronunciación normalizada de cifras y unidades.
- Prototipado de productos de voz: al ser un LoRA pequeño sobre un modelo base, sirve para validar interfaces de voz en turco antes de invertir en un modelo propio o en grabaciones profesionales.
- Investigación en TTS emocional: el checkpoint y el repositorio de medición permiten reproducir evaluaciones de inteligibilidad (word-perfect) y calidad (UTMOS) sobre frases reservadas.

## Benchmarks y rendimiento

La model card no publica una tabla numérica de benchmarks, pero sí resultados cualitativos de evaluación sobre clips de escucha:

| Prueba | Resultado reportado |
|---|---|
| Frase larga reservada (20 frases) | Sin errores de palabra y UTMOS más alto de las 20 |
| Par enunciado/pregunta ("garanti") | Sin errores de palabra, supera la comprobación de entonación |
| Lectura plana y cifras con trnorm | Seleccionada por oyentes en prueba ciega con 4 sistemas |
| Emociones (risa, alegre, calma, enfadada, triste, empática, sorprendida) | Seleccionada por oyentes entre 2 semillas |

No se han publicado resultados numéricos de MMLU, HumanEval, GSM8K ni métricas estándar de TTS (MOS, WER) en la información disponible.

## Requisitos de hardware

- Requiere GPU para la inferencia, según la model card; no se especifica VRAM mínima.
- Al tratarse de un modelo base de ~2B más un LoRA de 36,2 M, es previsible que quepa en GPU de consumo con cuantización, aunque no hay datos oficiales de VRAM ni de cuantizaciones soportadas.
- GPU recomendadas: no disponible en la documentación.
- Opciones de despliegue: la librería indicada es `voxcpm`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la síntesis usa 16 pasos con cfg 2.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ahenk-tts-tr | LoRA sobre VoxCPM2 | ~2B + 36,2 M | Turco | CC-BY-4.0 | Voz sintética diseñada, 6 emociones, 48 kHz |
| VoxCPM2 (base) | TTS | ~2B | Multilingüe | no disponible en la información | Modelo base sobre el que se monta el adaptador |
| Ahenk Cep | TTS (modelo pequeño) | no disponible | Turco | no disponible | Versión reducida del mismo proyecto, ejecutable en navegador |

No se dispone de datos de benchmarks comparativos con otros TTS turcos en la información proporcionada.

## Limitaciones y advertencias

- Una sola voz (f022) y un solo idioma (turco); no admite clonación de voces reales.
- La voz es completamente sintética y debe etiquetarse como generada por IA al compartir el audio (artículo 50 de la Ley europea de IA).
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de errores de pronunciación o entonación en textos fuera de dominio; la model card solo valida 20 frases reservadas.
- No hay información sobre sesgos acústicos, cobertura de acentos regionales turcos ni robustez ante ruido o texto mal formado.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar también la licencia del modelo base VoxCPM2 antes de desplegar en producción.
- Requiere GPU y el ecosistema `voxcpm`; no hay soporte documentado para runtimes de inferencia habituales.
- Proyecto de nicho con 24 descargas y sin likes; no hay garantía de mantenimiento ni de soporte.
- El repositorio es un archivo de VeriPazarı del trabajo original de ozgurguler; la fuente canónica es el repositorio original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/ahenk-tts-tr
- Repositorio original: https://huggingface.co/ozgurguler/ahenk-tts-tr
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Modelo pequeño Ahenk Cep: https://huggingface.co/ozgurguler/ahenk-cep-tr
- Código y banco de medición: https://github.com/ozguradmin/ahenk-turkish-tts
- Demo en navegador: https://ozguradmin.github.io/ahenk-turkish-tts/
- Dataset de audio sintético: https://huggingface.co/datasets/cloud0day3/alania-synthetic-speech-tr
- Dataset de texto de dominio: https://huggingface.co/datasets/cloud0day3/alania-domain-text-tr
- Plataforma VeriPazarı: https://veripazari.com.tr
