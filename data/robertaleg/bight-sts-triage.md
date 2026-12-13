# robertaleg/bight-sts-triage

## Resumen

`robertaleg/bight-sts-triage` es un repositorio de modelos ONNX exportados que componen el motor de una aplicación Android de investigación de triaje por voz (speech-to-speech) offline, orientada a los idiomas oromo y árabe. No se trata de un modelo único entrenado desde cero, sino de un paquete de cuatro componentes: un sistema de reconocimiento automático del habla (ASR), un modelo de traducción automática (MT) y dos sintetizadores de voz (TTS). El autor es `robertaleg` y el repositorio se publicó en diciembre de 2026.

El problema que aborda es la construcción de un pipeline completo de voz a voz que funcione sin conexión en un dispositivo Android, algo relevante en contextos de baja conectividad o con requisitos de privacidad. El repositorio agrupa exportaciones ONNX de modelos preexistentes, algunos cuantizados a int8 y otros reducidos a fp16, para facilitar su despliegue en el dispositivo.

Es importante subrayar que el autor declara explícitamente que no es un dispositivo médico y que no implica el respaldo de los autores originales de los modelos. Cada componente conserva la licencia de su modelo de origen, y dos de ellos (el modelo de traducción y los dos TTS) están bajo CC-BY-NC-4.0, lo que restringe su uso a fines no comerciales. El tamaño del repositorio es de 3,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos ONNX: ASR basado en `facebook/w2v-bert-2.0` (a través de `badrex/Ethio-ASR-oromo`), MT `facebook/nllb-200-distilled-600M`, TTS `facebook/mms-tts-orm` y `facebook/mms-tts-ara` |
| Parámetros totales | no disponible (depende de cada componente; el MT es de 600M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (algunos componentes) y fp16 (pesos reducidos de precisión) |
| Idiomas soportados | oromo y árabe (según la model card) |
| Licencia | other; componentes individuales bajo CC-BY-4.0 y CC-BY-NC-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: exporta a ONNX modelos ya existentes y, en algunos casos, aplica cuantización int8 o reduce la precisión a fp16 para su despliegue en Android. El componente ASR parte de `badrex/Ethio-ASR-oromo`, cuyo modelo base es `facebook/w2v-bert-2.0`, una arquitectura de representación de voz auto-supervisada. El componente de traducción es `facebook/nllb-200-distilled-600M`, un modelo de traducción multilingüe destilado de 600 millones de parámetros. Los dos sintetizadores de voz son `facebook/mms-tts-orm` y `facebook/mms-tts-ara`, del proyecto MMS (Massively Multilingual Speech) de Meta.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO, ya que el repositorio se limita a la conversión de formato y a la reducción de precisión de los pesos. La innovación técnica principal es la integración de un pipeline completo de voz a voz en formato ONNX apto para ejecución offline en Android, combinando ASR, traducción y TTS.

## Capacidades

- Reconocimiento automático del habla (ASR) para oromo.
- Traducción automática mediante NLLB-200 destilado (600M), con cobertura multilingüe del modelo original.
- Síntesis de voz (TTS) para oromo y árabe.
- Pipeline completo de voz a voz: entrada de audio, transcripción, traducción y salida de audio.
- Ejecución offline en dispositivo Android mediante ONNX.
- Soporte de cuantización int8 y fp16 para reducir requisitos de memoria.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Triaje por voz en entornos sin conectividad: la aplicación puede capturar audio del usuario, transcribirlo con el ASR de oromo y traducirlo con NLLB para su procesamiento local, sin depender de servicios en la nube.
- Investigación de campo en zonas con baja cobertura: el pipeline offline permite recoger y procesar entrevistas en oromo y árabe en dispositivos Android, evitando la transmisión de datos sensibles.
- Prototipos de asistencia sanitaria en contextos rurales: el autor lo enmarca como prototipo de investigación de triaje, útil para explorar flujos de voz a voz en lenguas de bajos recursos, siempre con las advertencias de que no es un dispositivo médico.
- Evaluación de modelos ONNX en Android: sirve como referencia para desarrolladores que quieran medir el rendimiento de ASR, MT y TTS cuantizados en hardware móvil.
- Traducción de voz bidireccional en escenarios de atención al público: combinando ASR, NLLB y TTS para facilitar la comunicación entre hablantes de oromo o árabe y otros idiomas.
- Investigación lingüística en lenguas de bajos recursos: permite generar y transcribir audio en oromo y árabe para corpus y estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio está orientado a ejecución en Android mediante ONNX, no a GPU de servidor.
- GPU recomendadas: no disponible; el destino principal es hardware móvil con aceleración ONNX.
- ¿Cabe en GPU consumer? No disponible; el despliegue previsto es en dispositivo Android.
- Opciones de despliegue: ONNX Runtime en Android; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `robertaleg/bight-sts-triage` | Pipeline ASR+MT+TTS | no disponible (MT 600M) | oromo, árabe | other (CC-BY-4.0 y CC-BY-NC-4.0 por componente) | ONNX |
| `facebook/nllb-200-distilled-600M` | Traducción | 600M | multilingüe | CC-BY-NC-4.0 | safetensors/PyTorch |
| `facebook/mms-tts-orm` | TTS | no disponible | oromo | CC-BY-NC-4.0 | PyTorch |
| `facebook/w2v-bert-2.0` | ASR base | no disponible | multilingüe | no disponible en la información | PyTorch |

## Limitaciones y advertencias

- El autor declara explícitamente que no es un dispositivo médico; no debe usarse para diagnóstico ni decisiones clínicas.
- Dos componentes (MT y ambos TTS) están bajo CC-BY-NC-4.0, por lo que su uso comercial está prohibido.
- El componente ASR está bajo CC-BY-4.0, que permite uso comercial con atribución, pero el pipeline completo queda condicionado por las licencias NC.
- No se documentan sesgos conocidos, pero los modelos subyacentes (NLLB, MMS, w2v-bert) pueden heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación en la traducción y en la síntesis de voz, especialmente en lenguas de bajos recursos como el oromo.
- La cobertura lingüística se limita a oromo y árabe según la model card; no se especifican otras lenguas.
- No se proporcionan datos de benchmarks, latencia ni requisitos de memoria, lo que dificulta evaluar su rendimiento en producción.
- El repositorio es un prototipo de investigación sin descargas ni likes, lo que sugiere poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/robertaleg/bight-sts-triage
- Modelo ASR original: https://huggingface.co/badrex/Ethio-ASR-oromo
- Modelo base ASR: https://huggingface.co/facebook/w2v-bert-2.0
- Modelo MT: https://huggingface.co/facebook/nllb-200-distilled-600M
- TTS oromo: https://huggingface.co/facebook/mms-tts-orm
- TTS árabe: https://huggingface.co/facebook/mms-tts-ara
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
