# Soothsayer-CK/gigaam-multilingual-v2

## Resumen

GigaAM Multilingual v2 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Sber AI (publicado en el repositorio `ai-sage/GigaAM-Multilingual-v2`). Esta ficha corresponde a una redistribución cuantizada publicada por el usuario Soothsayer-CK para el proyecto Soothsayer Saga, que incluye versiones en GGUF y ONNX del modelo base. El modelo transcribe voz en ruso, rumano y diez lenguas del Cáucaso y Asia Central.

El modelo base tiene 776.083.099 parámetros (aproximadamente 776 millones) y se distribuye en este repositorio en dos formatos cuantizados: un GGUF Q8_0 de 0,83 GB y un ONNX int8 de 0,80 GB. El repo completo ocupa 1,6 GB. La relevancia de esta versión radica en que ofrece el modelo en formatos ligeros ejecutables en CPU, pensados para integrarse en aplicaciones de transcripción sin necesidad de GPU.

La versión ONNX fue exportada específicamente para CPU sin AVX2, con pesos redondeados a 7 bits por canal (algunas capas en 16 bits) y el preprocesado de audio integrado para aceptar entrada de 16 kHz. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR end-to-end; el GGUF se denomina "e2e-rnnt", lo que sugiere arquitectura RNN-T, no confirmado en la model card) |
| Parametros totales | 776.083.099 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0; ONNX int8 (pesos a 7 bits por canal, algunas capas en 16 bits) |
| Idiomas soportados | Ruso, rumano y diez lenguas del Caucaso y Asia Central |
| Licencia | MIT |
| Formato de pesos | GGUF y ONNX (con `tokens.txt` de 40 KB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la model card proporcionada. El nombre del fichero GGUF (`gigaam-multilingual-v2-e2e-rnnt-Q8_0.gguf`) sugiere un esquema end-to-end de tipo RNN-T (Recurrent Neural Network Transducer), habitual en modelos ASR, pero este dato no esta confirmado explicitamente en la documentacion disponible. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, lo cual es esperable en un modelo de reconocimiento del habla y no de generacion de texto.

La innovacion tecnica destacable de esta redistribucion es la exportacion a ONNX para CPU sin AVX2, con cuantizacion a 7 bits por canal y capas selectivas en 16 bits, ademas de integrar el preprocesado de audio para aceptar directamente audio a 16 kHz. El GGUF Q8_0 procede del proyecto handy-computer y se incluye sin modificaciones.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ruso, rumano y diez lenguas del Caucaso y Asia Central.
- Ejecucion en CPU mediante las versiones ONNX int8 y GGUF Q8_0.
- Acepta audio de 16 kHz en la version ONNX, con preprocesado de audio integrado.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento; es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en ruso: el modelo convierte audio de 16 kHz en texto directamente en CPU, lo que permite desplegarlo en servidores sin GPU para procesar grabaciones de forma por lotes.
- Subtitulado de video en lenguas del Caucaso y Asia Central: al cubrir diez lenguas de esas regiones, es adecuado para generar subtitulos en contenidos locales donde escasean modelos ASR especificos.
- Atencion al cliente con voz en ruso o rumano: integrado en un pipeline de telefonia, transcribe las llamadas en tiempo casi real mediante la version ONNX int8 en CPU.
- Archivado y busqueda de audio historico: con el GGUF Q8_0 se puede transcribir grandes volumenes de grabaciones en un portatil o servidor modesto, habilitando busqueda por texto sobre el archivo.
- Aplicaciones de escritorio sin AVX2: la exportacion ONNX especifica para CPU sin AVX2 permite ejecutar transcripcion en equipos antiguos o entornos virtualizados con instrucciones limitadas.
- Investigacion linguistica sobre lenguas minoritarias: el soporte de diez lenguas del Caucaso y Asia Central facilita la creacion de corpus transcritos y estudios comparativos en esas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en las versiones cuantizadas; el GGUF Q8_0 ocupa 0,83 GB y el ONNX int8 0,80 GB en disco, y estan pensados para ejecucion en CPU.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU, aunque podria ejecutarse en GPU si el runtime lo soporta (no documentado).
- Cabe en consumer GPU: si, en cualquier GPU con al menos 1 GB de memoria libre, aunque el caso de uso principal es CPU.
- Opciones de despliegue: runtime compatible con GGUF (por ejemplo llama.cpp u Ollama, segun el ecosistema del proyecto handy-computer) y runtime ONNX (ONNX Runtime) para la version int8.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 (esta version) | 776 M | no disponible | Ruso, rumano + 10 lenguas del Caucaso y Asia Central | MIT | GGUF, ONNX |
| ai-sage/GigaAM-Multilingual-v2 (original) | 776 M | no disponible | Los mismos | MIT | Pesos originales (no detallados) |
| Whisper (variantes small/medium) | 244 M - 769 M | no disponible | Multilingue amplio | MIT | safetensors, GGUF, ONNX |
| Vosk (modelos pequenos) | no disponible | no disponible | Multilingue | Apache 2.0 | ONNX, Kaldi |

La comparativa con Whisper es la mas directa por tamano (Whisper medium tiene 769 M, muy cercano a los 776 M de GigaAM). GigaAM Multilingual v2 se diferencia por su cobertura especifica de lenguas del Caucaso y Asia Central, mientras que Whisper cubre un conjunto mas amplio de idiomas pero con menor especializacion en esas regiones. La licencia MIT de GigaAM es permisiva para uso comercial. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de error por idioma.
- Al ser un modelo ASR, no genera texto libre ni razona; no debe usarse para tareas de generacion.
- La cobertura linguistica se limita a ruso, rumano y diez lenguas del Caucaso y Asia Central; no hay soporte documentado para castellano ni otras lenguas.
- Esta es una redistribucion no oficial: Sber AI no respalda esta copia, segun la propia model card.
- El GGUF Q8_0 procede de un tercero (handy-computer) y no se describe su proceso de cuantizacion en detalle.
- La version ONNX usa cuantizacion a 7 bits por canal con algunas capas en 16 bits, lo que puede introducir perdida de precision frente al modelo original.
- La licencia MIT permite uso comercial, pero conviene verificar el fichero `LICENSE` incluido en el repositorio.
- No se proporcionan datos de latencia ni de calidad de transcripcion (WER) para evaluar su idoneidad en produccion.

## Enlaces

- Repositorio de esta version: https://huggingface.co/Soothsayer-CK/gigaam-multilingual-v2
- Modelo base original (Sber AI): https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
