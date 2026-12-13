# youannoingme/falar-models

## Resumen

`falar-models` no es un modelo de lenguaje entrenado desde cero, sino un repositorio de artefactos derivados para el traductor offline pt-BR ↔ ru de la aplicación Falar (antes AgentTranslator). El autor, `youannoingme`, publica aquí formatos listos para despliegue: exportaciones ONNX int8 de los modelos Helsinki-NLP OPUS-MT `opus-mt-tc-big-pt-zle` y `-zle-pt`, voces Piper para síntesis de voz, corpus de frases extraídos de Tatoeba y codificadores cuantizados para NPU de Snapdragon y MediaTek.

El paquete resuelve un problema de ingeniería concreto: empaquetar un pipeline completo de traducción bidireccional portugués-ruso con voz, sin dependencia de servicios en la nube, en un formato que pueda consumirse desde una aplicación de escritorio o móvil. Incluye el tokenizador, los grafos ONNX con atención cruzada separada (`encoder_kv_model.onnx`, `decoder_with_past_model.onnx`) y un `manifest.json` que permite a la app y a la herramienta `tools/models_fetch.py` reconstruir el conjunto completo.

La relevancia es acotada pero clara para quien necesite un traductor pt-BR↔ru embebido: los pesos base son de OPUS-MT (arquitectura transformer seq2seq de Marian), con licencia CC-BY-4.0, y el repositorio añade la capa de empaquetado, cuantización y voces que falta en los repositorios originales. El tamaño del repo es de 8,3 GB, aunque buena parte corresponde a duplicados de formatos y a las voces TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian / OPUS-MT), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (optimum); QDQ w8a16 para NPU Snapdragon; A16W8 para NPU MediaTek |
| Idiomas soportados | pt (pt-BR), ru |
| Licencia | cc-by-4.0 (pesos OPUS-MT y codificador NVIDIA); CC0 (voces Piper); CC-BY 2.0 FR (Tatoeba); MIT (`nemo128.onnx`) |
| Formato de pesos | ONNX (`encoder_kv_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`, `encoder-npu.onnx`, `encoder-mtk.onnx`, `nemo128.onnx`), zip de voces Piper, TSV/JSON/TXT de corpus |

## Arquitectura y entrenamiento

Los modelos de traducción son los OPUS-MT `Helsinki-NLP/opus-mt-tc-big-pt-zle` y `Helsinki-NLP/opus-mt-tc-big-zle-pt`, basados en la arquitectura Marian (transformer encoder-decoder). El repositorio no entrena pesos nuevos: exporta los existentes a ONNX con `optimum` en int8 y añade una variante con la atención cruzada K/V separada del decodificador (`encoder_kv_model.onnx` + `decoder_with_past_model.onnx`), un patrón habitual para reutilizar la caché de atención cruzada entre pasos de decodificación y reducir coste de inferencia.

El resto de artefactos son derivados de terceros: las voces Piper `dmitri` (ru) y `faber` (pt) provienen de los tarballs de sherpa-onnx y se repaquetan en zip; `phrasebook_tatoeba.tsv` y `common_words.txt` se extraen de Tatoeba; y los codificadores NPU son el `nvidia/parakeet-tdt-0.6b-v3` cuantizado con Qualcomm AI Hub (QDQ w8a16) y con un esquema A16W8 para MediaTek. No se documentan datos de entrenamiento propios, número de tokens ni etapas de RLHF/DPO.

## Capacidades

- Traducción automática bidireccional pt-BR ↔ ru mediante modelos OPUS-MT.
- Exportación ONNX int8 optimizada para inferencia en CPU y para aceleradores NPU (Snapdragon, MediaTek).
- Pipeline de voz completo: reconocimiento (codificador Parakeet cuantizado + extracción de features NeMo) y síntesis (voces Piper dmitri y faber).
- Frasebook y diccionario de frecuencias para consulta offline y arranque del traductor.
- Ejecución totalmente offline, sin llamadas a servicios externos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking; es un pipeline de traducción y voz, no un LLM conversacional.
- Capacidades multilingües limitadas estrictamente a portugués y ruso.

## Casos de uso

- Traducción offline en aplicación de escritorio: la app consume `encoder_kv_model.onnx` y `decoder_with_past_model.onnx` para traducir texto pt-BR↔ru sin conexión, reutilizando la caché de atención cruzada entre pasos.
- Traducción en dispositivos móviles con NPU: los grafos `encoder-npu.onnx` y `encoder-mtk.onnx` permiten descargar el codificador a la NPU de Snapdragon o MediaTek y reducir consumo energético en traducción de voz en tiempo real.
- Interpretación de voz bidireccional: combinando el codificador Parakeet, los modelos de traducción y las voces Piper se construye un pipeline de habla a habla pt-BR↔ru íntegramente local.
- Asistencia a viajeros y equipos bilingües: el `phrasebook_tatoeba.tsv` y `phrasebook.json` sirven como base de frases frecuentes para consulta rápida sin modelo.
- Integración en herramientas de documentación: traducción por lotes de textos técnicos pt-BR↔ru con el modelo ONNX int8 en CPU, sin GPU.
- Empaquetado reproducible en CI: `manifest.json` y `tools/models_fetch.py` permiten reconstruir el conjunto exacto de artefactos en pipelines de build y verificar versiones.
- Investigación en cuantización: los esquemas QDQ w8a16 y A16W8 sirven como referencia para comparar precisión de traducción entre CPU int8 y NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser modelos ONNX int8 de traducción, se espera ejecución en CPU sin GPU dedicada.
- GPU recomendadas: no especificadas; el foco del repositorio es CPU y NPU (Snapdragon, MediaTek), no GPU de datacenter.
- GPU de consumo: no se documenta compatibilidad ni requisitos; el diseño apunta a inferencia en dispositivo.
- Despliegue: ONNX Runtime con los grafos `encoder_kv_model.onnx` / `decoder_with_past_model.onnx`; sherpa-onnx para las voces Piper; Qualcomm AI Hub para el grafo NPU Snapdragon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `falar-models` (este repo) | no disponible | no disponible | pt, ru | CC-BY-4.0 (pesos), CC0 (voces) | ONNX int8, zip, TSV |
| `Helsinki-NLP/opus-mt-tc-big-pt-zle` | no disponible | no disponible | pt, ru (familia zle) | CC-BY-4.0 | safetensors / PyTorch |
| `Helsinki-NLP/opus-mt-tc-big-zle-pt` | no disponible | no disponible | ru (familia zle), pt | CC-BY-4.0 | safetensors / PyTorch |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B (codificador ASR) | no disponible | multilingüe (ASR) | CC-BY-4.0 | NeMo / ONNX |

La diferencia principal frente a los repositorios originales es el empaquetado: cuantización int8, grafos con caché de atención cruzada separada, variantes NPU y voces TTS incluidas. En calidad de traducción no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: la calidad de traducción depende íntegramente de los modelos OPUS-MT de Helsinki-NLP y no se documenta evaluación propia.
- Cobertura lingüística restringida a pt-BR y ru; no hay soporte para otras lenguas ni para variantes de portugués europeo documentadas.
- Riesgo de alucinación y errores de traducción inherente a los modelos Marian, especialmente en terminología especializada y frases largas; no se reportan métricas BLEU/COMET.
- El repositorio mezcla licencias: CC-BY-4.0 para pesos y codificador, CC0 para voces Piper, CC-BY 2.0 FR para Tatoeba y MIT para `nemo128.onnx`; el uso comercial exige respetar la atribución de cada componente.
- El tamaño de 8,3 GB incluye duplicados de formatos y voces; conviene seleccionar los artefactos necesarios vía `manifest.json` en lugar de descargar el repo completo.
- Sin datos de benchmarks, latencia ni throughput; no se recomienda para producción sin validación propia de calidad y rendimiento.
- Las variantes NPU están atadas a hardware concreto (Snapdragon, MediaTek) y a versiones específicas de la app (desde 0.23.0).
- No dispone de tool calling, agentes ni razonamiento multi-paso; no debe presentarse como un LLM general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/youannoingme/falar-models
- Helsinki-NLP OPUS-MT pt→zle: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-pt-zle
- Helsinki-NLP OPUS-MT zle→pt: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zle-pt
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Features NeMo ONNX (istupakov): https://huggingface.co/istupakov/onnx-asr
- Tatoeba: https://tatoeba.org
- sherpa-onnx (voces Piper): https://github.com/k2-fsa/sherpa-onnx
- Optimum (exportación ONNX): https://github.com/huggingface/optimum
- Qualcomm AI Hub: https://aihub.qualcomm.com
