# Zeyad89/kamip2026-selftraining-arabic-tts

## Resumen

Repositorio de modelos de síntesis de voz (TTS) en árabe dialectal desarrollados por Z. Asayed, H. Elsafty, F. Aldabbas, D. Berghaus y R. Sifa para el artículo "Text-Only Self-Training for Arabic Dialect Speech Synthesis: Where an ASR Verifier Helps and Where It Cannot", presentado en el workshop KAMIP 2026 (IEEE BigData 2026, paper S49205). El repositorio agrupa varios checkpoints obtenidos mediante fine-tuning de modelos base existentes (OmniVoice, VoiceTut-TTS y Habibi-TTS) sobre datos generados por autoentrenamiento parcialmente supervisado.

El método propone entrenar TTS en dialectos árabes sin grabaciones reales: el modelo base lee transcripciones de texto dialectal y produce cuatro tomas por frase; Whisper-large-v3 selecciona la toma con el menor error de carácter (CER) siempre que sea igual o inferior a 0,15; finalmente el modelo se ajusta con esas tomas autogeneradas. El repositorio es relevante para investigadores en TTS de bajos recursos y dialectos árabes, pero no está listo para producción: las descargas y los likes son cero, la subida está en progreso y los datos de entrenamiento retenidos no se pueden redistribuir.

No se proporcionan en la información disponible datos sobre arquitectura concreta, número de parámetros ni longitud de contexto de cada checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tunes de OmniVoice, VoiceTut-TTS y Habibi-TTS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe y dialectos árabes (según las etiquetas del repositorio); lista de idiomas no disponible |
| Licencia | "other" con nombre "see-per-model-section": Apache 2.0 para los modelos basados en OmniVoice y VoiceTut; CC BY-NC-SA 4.0 (no comercial) para los basados en Habibi |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

Los modelos son fine-tunes de tres bases distintas: `k2-fsa/OmniVoice` (código Apache 2.0), `mohammedaly22/VoiceTut-TTS` (Apache 2.0) y `SWivid/Habibi-TTS` (CC BY-NC-SA 4.0). La arquitectura interna de cada checkpoint no se detalla en la información disponible.

El procedimiento de entrenamiento descrito es de autoentrenamiento solo con texto: el modelo base recibe transcripciones dialectales, genera cuatro tomas por frase, un verificador ASR (Whisper-large-v3) conserva la toma con menor CER si este es como máximo 0,15, y el modelo se ajusta sobre esas tomas conservadas. No se emplea voz grabada durante el entrenamiento. El autor indica que los modelos figuran como "original" (el checkpoint evaluado en el artículo) o "retrained" (reconstruido posteriormente con las mismas tomas y ajustes, con cifras que pueden variar ligeramente respecto al artículo). No se especifica número de tokens, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe dialectal a partir de texto.
- Generación de múltiples tomas por frase (cuatro en el flujo de entrenamiento).
- Verificación automática de calidad mediante Whisper-large-v3 y umbral de CER de 0,15.
- Fine-tuning sobre datos autogenerados sin grabaciones reales.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Investigación en TTS de bajos recursos: sirve como referencia reproducible del método de autoentrenamiento con verificador ASR para dialectos sin grabaciones etiquetadas, ya que el artículo describe el flujo completo y los resultados del experimento.
- Estudio comparativo de modelos base para TTS árabe: permite contrastar el comportamiento de OmniVoice, VoiceTut-TTS y Habibi-TTS antes y después del fine-tuning sobre las mismas tomas conservadas.
- Análisis de dialectos árabes: el repositorio está etiquetado con "dialects" y las transcripciones empleadas provienen de corpus dialectales (MGB-3, Saudi Podcasts ASR, TuniFra, Omnilingual ASR), por lo que puede emplearse en experimentos de cobertura dialectal, siempre que se respete el uso solo de investigación.
- Evaluación de verificadores ASR para filtrar datos sintéticos: el flujo con Whisper-large-v3 y umbral CER de 0,15 es un punto de partida concreto para experimentar con umbrales alternativos o modelos verificadores distintos.
- Experimentos de destilación de habla sintética: al no usar voz grabada, los checkpoints permiten estudiar cuánto conocimiento dialectal se transfiere a partir de solo texto mediante tomas autogeneradas conservadas.
- Pruebas de licenciamiento en pipelines de TTS: el repositorio diferencia modelos Apache 2.0 (OmniVoice, VoiceTut) y CC BY-NC-SA 4.0 (Habibi), lo que permite validar flujos de gestión de licencias antes de integrar checkpoints en entornos de investigación restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo asociado (KAMIP 2026, paper S49205) menciona la existencia de resultados, pero las cifras no aparecen en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible.
- Latencia y throughput estimados: no disponible.
- Nota: los checkpoints se suben por carpetas y la propia model card indica que la subida está en progreso, por lo que no hay artefactos verificables para estimar requisitos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| kamip2026-selftraining-arabic-tts (este repositorio) | Fine-tunes de TTS por autoentrenamiento | Árabe dialectal | Mixta: Apache 2.0 / CC BY-NC-SA 4.0 según base | Repositorio con 0 descargas y subida en progreso |
| `k2-fsa/OmniVoice` | Modelo base de TTS | no disponible | Código Apache 2.0 | Público en Hugging Face |
| `mohammedaly22/VoiceTut-TTS` | Modelo base de TTS | no disponible | Apache 2.0 | Público en Hugging Face |
| `SWivid/Habibi-TTS` | Modelo base de TTS | no disponible | CC BY-NC-SA 4.0 (no comercial) | Público en Hugging Face |

No se dispone de datos de rendimiento para comparar numéricamente los checkpoints con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación; no se permite suplantar a personas reales.
- Los modelos basados en Habibi-TTS heredan la licencia CC BY-NC-SA 4.0, por lo que no admiten uso comercial.
- El repositorio no incluye las tomas de entrenamiento conservadas, porque provienen de corpus cuyas licencias no permiten redistribución o no declaran licencia (copia en Hugging Face de MGB-3, Saudi Podcasts ASR, TuniFra y el corpus Omnilingual ASR).
- El repositorio no forma parte de la tesis de diacritic-fusion; es material de un artículo independiente.
- La subida de los checkpoints está en progreso; puede haber carpetas incompletas o checkpoints marcados como "original" frente a "retrained" con cifras distintas a las del artículo.
- El directorio `kamip2026_selftraining/` del repositorio de GitHub indicado es privado, por lo que no es posible reproducir inmediatamente el código ni los resultados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Cobertura lingüística exacta: no disponible; la lista de idiomas no está declarada y los dialectos cubiertos dependen de los corpus de transcripción empleados.
- No se especifican requisitos de hardware, formatos de pesos ni métricas objetivas; antes de cualquier integración en producción conviene obtener el artículo y el material de apoyo.

## Enlaces

- Hugging Face: https://huggingface.co/Zeyad89/kamip2026-selftraining-arabic-tts
- Repositorio de código (privado según la model card): `Zeyad-01/diacritic-fusion-adapter`, carpeta `kamip2026_selftraining/`
- Modelo base OmniVoice: `k2-fsa/OmniVoice`
- Modelo base VoiceTut-TTS: `mohammedaly22/VoiceTut-TTS`
- Modelo base Habibi-TTS: `SWivid/Habibi-TTS`
- Artículo: Z. Asayed, H. Elsafty, F. Aldabbas, D. Berghaus, R. Sifa. "Text-Only Self-Training for Arabic Dialect Speech Synthesis: Where an ASR Verifier Helps and Where It Cannot." KAMIP 2026 workshop, IEEE BigData 2026 (paper S49205)
