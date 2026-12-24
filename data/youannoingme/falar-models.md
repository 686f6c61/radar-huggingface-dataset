# youannoingme/falar-models

## Resumen

`falar-models` es un repositorio de artefactos derivados del traductor sin conexión Falar (anteriormente AgentTranslator) para el par de idiomas portugués de Brasil y ruso. No contiene pesos propios: agrupa exportaciones ONNX int8 del modelo de traducción Helsinki-NLP opus-mt-tc-big-pt-zle y su inverso zle-pt, junto con voces Piper para síntesis de voz, un cuaderno de frases extraído de Tatoeba y encoders de reconocimiento automático del habla cuantizados para NPU de Snapdragon y MediaTek.

El propósito del repositorio es servir de distribución empaquetada para la aplicación Falar, que descarga sus modelos mediante un `manifest.json` y un script `tools/models_fetch.py`. Con 15 GB de tamaño total, incluye formatos listos para inferencia en dispositivos móviles, no un modelo entrenado desde cero.

Su relevancia actual es de tipo operativo: documenta versiones concretas (0.23.0 para el cambio a `encoder_kv_model.onnx` y `decoder_with_past_model.onnx`, 0.38.0 para el abandono de las voces Piper en favor del TTS del teléfono) y las licencias heterogéneas de cada componente, un aspecto crítico para cualquiera que quiera reutilizar los artefactos fuera de la aplicación original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT, familia Helsinki-NLP `opus-mt-tc-big`) exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX int8 (exportación con `optimum`); encoder para NPU en QDQ w8a16 (Qualcomm) y A16W8 (MediaTek) |
| Idiomas soportados | portugués de Brasil (pt) y ruso (ru) |
| Licencia | CC-BY-4.0 (con componentes adicionales bajo CC0, CC-BY 2.0 FR, MIT y GPL-3.0 en datos derivados) |
| Formato de pesos | ONNX (`encoder_kv_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`, `encoder-npu.onnx`, `encoder-mtk.onnx`, grafos QNN `.onnx` y `.bin`), ZIP (voces Piper), TSV, TXT, JSON |

## Arquitectura y entrenamiento

El componente de traducción es una exportación ONNX int8 de los modelos `Helsinki-NLP/opus-mt-tc-big-pt-zle` y `Helsinki-NLP/opus-mt-tc-big-zle-pt`, ambos transformer encoder-decoder de traducción neuronal autoría de Helsinki-NLP dentro del proyecto OPUS-MT. La exportación se realizó con `optimum`, generando el conjunto de grafos que permite decodificar con caché de clave-valor; a partir de la versión 0.23.0 de la aplicación se usa `encoder_kv_model.onnx`, que integra el codificador con las K/V de la atención cruzada extraídas de `decoder_model.onnx`, junto con `decoder_with_past_model.onnx` para la decodificación incremental.

El resto del repositorio no es entrenamiento propio sino reempaquetado de artefactos de terceros: las voces Piper `dmitri` y `faber` provienen de tarros de `sherpa-onnx` y se usan solo hasta la versión 0.38.0; ambas están ajustadas a partir de `en_US-lessac`, y el corpus Lessac (Blizzard 2013) tiene restricción de uso exclusivamente investigador. El corpus de frases y el diccionario de frecuencias (`phrasebook_tatoeba.tsv`, `common_words.txt`) proceden de Tatoeba. Los encoders para NPU derivan de `nvidia/parakeet-tdt-0.6b-v3`, cuantizados mediante Qualcomm AI Hub y MediaTek, con los extractores de características NeMo (`nemo128.onnx`) de `istupakov/onnx-asr`.

## Capacidades

- Traducción automática bidireccional pt-BR ↔ ru en modo offline mediante los grafos ONNX int8.
- Decodificación con caché K/V precomputada para reducir el coste de generación autoregresiva.
- Síntesis de voz para ruso y portugués mediante las voces Piper `dmitri` y `faber` (solo en versiones anteriores a 0.38.0).
- Reconocimiento automático del habla acelerado por NPU en chips Snapdragon y MediaTek mediante los encoders cuantizados.
- Fraseología de apoyo para el traductor: cuaderno de frases multilingüe y diccionario de frecuencias extraídos de Tatoeba.
- Gestión de artefactos mediante manifiesto (`manifest.json`) para descarga selectiva de modelos por dispositivo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Traducción offline en móvil entre portugués de Brasil y ruso: los grafos ONNX int8 permiten ejecutar la inferencia sin red, con un coste de memoria reducido respecto a los pesos en punto flotante, ideal para conversaciones de viaje sin conectividad.
- Integración en pipelines de accesibilidad con traducción y voz: combinando los archivos `mt/*` con los ZIP de Piper (`tts_ru.zip`, `tts_pt.zip`) se puede leer en voz alta la traducción generada en versiones anteriores a 0.38.0.
- Transcripción de voz en dispositivos con NPU: el encoder `npu/encoder-npu.onnx` y el extractor `nemo128.onnx` permiten ejecutar ASR sobre Snapdragon o MediaTek con cuantización QDQ w8a16 o A16W8.
- Emparejamiento de grafos QNN específicos por SoC: `npu/qnn-<versión QNN>/qnn-<soc>.onnx` y su `.bin` permiten desplegar el encoder en el NPU nativo del chip sin compilación en el dispositivo.
- Construcción de un glosario o cuaderno de frases para una app de traducción: `phrasebook_tatoeba.tsv` y `common_words.txt` sirven como corpus inicial y diccionario de frecuencias.
- Replicación del despliegue de Falar en otros proyectos: `manifest.json` y `tools/models_fetch.py` documentan cómo ensamblar el conjunto completo desde los repositorios de origen.
- Evaluación comparativa de exportaciones OPUS-MT en int8: los grafos `mt/*` permiten medir latencia y calidad del par pt-zle frente a los pesos originales sin reexportar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 15 GB en disco y los grafos ONNX int8 de `mt/*` están pensados para inferencia en CPU y NPU móvil.
- GPU recomendadas: no disponibles; el paquete está orientado a dispositivos con NPU Snapdragon o MediaTek y a ejecución en CPU.
- Cabe en GPU de consumo: no disponible como dato explícito; la cuantización int8 y el tamaño de los grafos individuales lo hacen plausible en GPU de consumo, pero no se proporciona cifra de memoria.
- Opciones de despliegue: `optimum`/ONNX Runtime para los grafos `mt/*`; `sherpa-onnx` para las voces Piper; Qualcomm AI Hub y MediaTek NPU para los encoders `npu/*`; carga selectiva mediante `tools/models_fetch.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| falar-models | no disponible | no disponible | pt-BR, ru | CC-BY-4.0 (y componentes con otras licencias) | ONNX int8, ZIP, TSV, JSON | Hugging Face (`youannoingme/falar-models`) |
| Helsinki-NLP/opus-mt-tc-big-pt-zle | no disponible | no disponible | pt, zle | CC-BY-4.0 | safetensors/PyTorch y exportaciones ONNX | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-zle-pt | no disponible | no disponible | zle, pt | CC-BY-4.0 | safetensors/PyTorch y exportaciones ONNX | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | multilingüe (ASR) | CC-BY-4.0 | NeMo / ONNX | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos propios: la calidad de traducción depende íntegramente de los modelos OPUS-MT de Helsinki-NLP y sus limitaciones.
- Riesgo de alucinación en traducción neuronal: sin datos de evaluación en el repositorio, no hay garantía de fidelidad en dominios especializados.
- Las voces Piper `dmitri` y `faber` están ajustadas sobre `en_US-lessac`, cuyo corpus (Blizzard 2013) está restringido a uso investigador; además incluyen datos de eSpeak NG bajo GPL-3.0, lo que impone obligaciones de licencia adicionales.
- Los encoders NPU y los grafos QNN solo funcionan en chips Snapdragon o MediaTek compatibles con la versión de QNN correspondiente; en otros dispositivos hay que usar el encoder genérico.
- La licencia global del repositorio es CC-BY-4.0, pero cada artefacto arrastra su propia licencia (CC0, CC-BY 2.0 FR, MIT, GPL-3.0), por lo que el uso comercial requiere revisar componente por componente.
- La app cambió el mecanismo de voz en la versión 0.38.0: los ZIP de Piper quedan obsoletos para versiones posteriores.
- Solo se cubre el par pt-BR ↔ ru; no hay soporte para otras variantes de portugués ni para traducción a otros idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/youannoingme/falar-models
- Modelo base de traducción pt-zle: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-pt-zle
- Modelo base de traducción zle-pt: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zle-pt
- Modelo base de ASR: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Características NeMo ONNX: https://huggingface.co/istupakov/onnx-asr
- Corpus Tatoeba: https://tatoeba.org
