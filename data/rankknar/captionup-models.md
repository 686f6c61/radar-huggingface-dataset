# rankknar/captionup-models

## Resumen

`captionup-models` es un repositorio de modelos de reconocimiento automático del habla (ASR) empaquetados por el usuario rankknar para la aplicación CaptionUp. No es un modelo entrenado desde cero, sino una colección de cinco ficheros binarios derivados de modelos ASR existentes (Koyal, IndicConformer, Whisper y una variante Hinglish de Whisper) convertidos a un formato compacto orientado a dispositivos móviles y alineados con el formato ggml.

El repositorio cubre tres idiomas: hindi, inglés e hinglish (mezcla hindi-inglés). Cada fichero tiene su propia licencia de origen, documentada en un fichero `LICENSES.md` aparte, y la aplicación verifica cada fichero antes de usarlo, por lo que el autor advierte explícitamente de que no se renombren ni sustituyan.

Su relevancia es acotada: no aporta innovación arquitectónica ni resultados de benchmarks, y su interés principal es como ejemplo de empaquetado de modelos ASR cuantizados para despliegue móvil con múltiples licencias agregadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelos subyacentes de tipo encoder-decoder / Conformer, según origen) |
| Parámetros totales | No disponible de forma agregada; el modelo base Koyal se referencia como 120M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Redondeo a 5 u 8 bits según fichero; los ficheros ingleses son ggml q5_1 |
| Idiomas soportados | Hindi (`hi`), inglés (`en`), hinglish |
| Licencia | `other` / `see-each-file`: CC BY 4.0 (hindi-koyal), MIT (hindi-ai4bharat), Apache 2.0 (hinglish-oriserve), MIT (english-fast, english-accurate) |
| Formato de pesos | Formato ggml (ficheros `.bin`) |

Ficheros incluidos:

| Fichero | Modelo de origen | Autor original | Licencia |
|---|---|---|---|
| `hindi-koyal.bin` | koyal-hi-120m-1.0 | Adalat AI | CC BY 4.0 |
| `hindi-ai4bharat.bin` | IndicConformer (export ONNX) | AI4Bharat, IIT Madras | MIT |
| `hinglish-oriserve.bin` | Whisper-Hindi2Hinglish-Swift | Oriserve | Apache 2.0 |
| `english-fast.bin` | Whisper base (ggml-base-q5_1.bin) | OpenAI / autores de ggml | MIT |
| `english-accurate.bin` | Whisper small (ggml-small-q5_1.bin) | OpenAI / autores de ggml | MIT |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio. Los ficheros ingleses son copias exactas de `ggml-base-q5_1.bin` y `ggml-small-q5_1.bin` de whisper.cpp, únicamente renombrados. Para el resto, el autor indica que los números de cada modelo se redondearon a 5 u 8 bits y los ficheros se reescribieron en formato ggml.

No se proporcionan datos sobre tokens de entrenamiento, composición del dataset, ni procesos de RLHF o DPO, ya que corresponden a los modelos originales y no se documentan en esta model card. Tampoco se describen innovaciones técnicas propias: la única transformación documentada es la cuantización y el reempaquetado a ggml.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en hindi, inglés e hinglish.
- Ejecución en dispositivos móviles gracias al formato ggml y a la cuantización a 5 u 8 bits.
- Dos niveles de precisión en inglés: `english-fast.bin` (Whisper base) y `english-accurate.bin` (Whisper small).
- Verificación de integridad por parte de la aplicación CaptionUp antes de cargar cada fichero.
- No se documentan capacidades de traducción, diarización, marcas de tiempo, tool calling ni agentes.

## Casos de uso

- Subtitulado en tiempo real en la app CaptionUp: los ficheros en formato ggml permiten transcribir audio en el propio teléfono sin depender de la nube, gracias a la cuantización a 5 u 8 bits.
- Transcripción de audio en hindi: `hindi-koyal.bin` (derivado de un modelo de 120M) o `hindi-ai4bharat.bin` (IndicConformer) cubren escenarios de dictado o subtitulado en hindi.
- Reconocimiento de habla hinglish: `hinglish-oriserve.bin` está pensado para audio donde se mezclan hindi e inglés, un caso habitual en conversaciones informales en la India.
- Elección entre velocidad y precisión en inglés: la app puede usar `english-fast.bin` (Whisper base) para transcripción rápida y `english-accurate.bin` (Whisper small) cuando prima la exactitud.
- Integración en pipelines de accesibilidad: transcripción local de audio para generar subtítulos en aplicaciones de accesibilidad sin enviar datos a servidores externos.
- Empaquetado y distribución de modelos ASR con licencias múltiples: el repositorio sirve como referencia para agregar modelos de distintos orígenes con sus licencias documentadas en un único `LICENSES.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 0,5 GB, repartido entre los cinco ficheros `.bin`.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los modelos de origen (Whisper base/small, Koyal 120M) el consumo es bajo y apto para dispositivos móviles.
- GPU recomendadas: no disponibles; el formato ggml está orientado a CPU y a ejecución en móvil.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño reducido de los modelos, aunque no se aportan cifras concretas.
- Opciones de despliegue: formato ggml compatible con el ecosistema whisper.cpp; no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| captionup-models | No disponible (agregado); Koyal 120M como referencia | No disponible | hi, en, hinglish | see-each-file (CC BY 4.0, MIT, Apache 2.0) | Hugging Face |
| Whisper base / small (OpenAI) | 74M / 244M | No disponible en la ficha | Multilingüe | MIT | Hugging Face, whisper.cpp |
| IndicConformer (AI4Bharat) | No disponible | No disponible | Hindi y otras lenguas índicas | MIT | Hugging Face |
| Koyal hi-120m-1.0 (Adalat AI) | 120M | No disponible | Hindi | CC BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- El repositorio no entrena modelos propios: cualquier limitación de los modelos de origen (sesgos, alucinaciones en transcripción, cobertura lingüística) se hereda.
- Los autores originales no han revisado ni respaldado estas versiones cuantizadas.
- La licencia es `other` / `see-each-file`: cada fichero tiene condiciones distintas y el uso comercial debe comprobarse fichero a fichero en `LICENSES.md`.
- El autor advierte de que no se renombren ni sustituyan los ficheros, porque la app verifica cada uno antes de cargarlo.
- No hay datos de benchmarks, latencia ni consumo, por lo que el rendimiento real no está cuantificado.
- Cobertura lingüística limitada a hindi, inglés e hinglish; no se documentan otros idiomas.
- El redondeo a 5 u 8 bits puede degradar la precisión respecto a los modelos originales en precisión completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rankknar/captionup-models
- Licencias por fichero: https://huggingface.co/rankknar/captionup-models/blob/main/LICENSES.md
- Koyal hi-120m-1.0 (Adalat AI): https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
- Export ONNX de IndicConformer (AI4Bharat): https://huggingface.co/OpenVoiceOS-Model-Exports/ai4bharat-indicconformer-hi-onnx
- Whisper-Hindi2Hinglish-Swift (Oriserve): https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Swift
- whisper.cpp (ggerganov): https://huggingface.co/ggerganov/whisper.cpp
