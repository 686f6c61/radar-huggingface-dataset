# saostad/cohere-transcribe-2.0-fa

## Resumen

saostad/cohere-transcribe-2.0-fa es un ajuste fino (fine-tune) especializado en reconocimiento automatico del habla (ASR) para persa (farsi) del modelo CohereLabs/cohere-transcribe-2.0, desarrollado por el usuario saostad. El modelo parte de una arquitectura FastConformer (encoder) mas Transformer (decoder) con aproximadamente 2.147 millones de parametros totales, y se distribuye bajo licencia Apache 2.0.

El problema que resuelve es la transcripcion de audio en persa con precision competitiva: el modelo base de Cohere no estaba optimizado para farsi, y este fine-tune lo adapta con unas 134,2 horas de audio limpio transcrito por humanos, procedente de dos corpus (Neyshekar y Common Voice 26 Persian Clean), cubriendo mas de 3.900 hablantes y registros tanto formales como informales.

Su relevancia radica en que ofrece una alternativa abierta y ligera (2B de parametros, 7,2 GB en safetensors) para ASR en persa, con soporte nativo en transformers, compatibilidad con el tokenizer original (sin necesidad de redimensionar embeddings) y soporte dual de prompt (auto y `fa`). Ademas, el autor publica una variante Nano de 450M parametros y una libreria auxiliar para restaurar los medios espacios (ZWNJ) del persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Transformer (decoder) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; chunking automatico para audio largo con `language=None`) |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | persa (fa) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tune del CohereLabs/cohere-transcribe-2.0, que combina un encoder FastConformer con un decoder Transformer. Esta arquitectura es habitual en ASR moderno por su eficiencia en el procesamiento de audio largo y su capacidad de modelar dependencias acusticas y linguisticas. El autor mantiene el vocabulario original del tokenizer, que ya incluye el token `<|fa|>` preasignado y un fallback de bytes UTF-8, por lo que no fue necesario redimensionar los embeddings al adaptar el modelo al persa.

El entrenamiento se realizo sobre aproximadamente 134,2 horas de audio persa limpio y transcrito por humanos, con mas de 3.900 hablantes, combinando el dataset shekar-ai/Neyshekar (CC0-1.0, persa nativo formal e informal, con splits disjuntos por hablante) y pymmdrza/Common-Voice-Speech-26.0-Persian-Clean (Mozilla Common Voice v26.0 limpiado). El modelo se entreno con soporte dual de prompt: tanto `language=None` (token `<|unklang|>`) como `language="fa"` (token `<|fa|>`), lo que permite usar el chunking automatico de audio largo de transformers con `language=None` sin configuracion adicional. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR).

## Capacidades

- Reconocimiento automatico del habla (ASR) en persa (farsi), con salida de texto transcrito.
- Manejo de audio largo mediante chunking automatico cuando se usa `language=None` en transformers.
- Soporte de prompt dual: etiqueta de idioma automatica (`<|unklang|>`) o explicita (`<|fa|>`).
- Compatibilidad con el tokenizer original sin redimensionar embeddings (token `<|fa|>` preasignado y fallback de bytes UTF-8).
- Transcripcion de habla formal e informal (el corpus de entrenamiento incluye ambos registros).
- Capacidad de restaurar medios espacios (ZWNJ) del persa mediante post-procesado externo con la libreria `shekar` (no es una capacidad nativa del modelo).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y entrevistas en persa: el modelo puede procesar audio largo mediante el chunking automatico de transformers con `language=None`, lo que lo hace adecuado para actas y resumenes de conversaciones multi-hablante.
- Subtitulado automatico de contenido audiovisual en farsi: con un WER normalizado del 15,17 % en Common Voice 26, es util para generar subtitulos borrador que luego se revisan manualmente.
- Atencion al cliente por voz en persa: integrado en un pipeline de ASR mas NLU, permite transcribir llamadas y alimentar sistemas de analitica o enrutamiento.
- Investigacion linguistica y sociolinguistica: al cubrir registros formales e informales y mas de 3.900 hablantes, sirve para analisis de corpus orales y variacion dialectal.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en persa.
- Archivado y digitalizacion de material oral: transcripcion de archivos historicos o grabaciones de campo en farsi para su indexacion y busqueda.
- Preprocesado para pipelines de TTS o traduccion: la transcripcion en persa puede alimentar etapas posteriores de traduccion automatica o sintesis de voz.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset (split test) | Prompt | Norm WER | Norm CER | Raw WER |
|---|---|---|---|---|
| Neyshekar (test, speaker-disjoint) | auto | 6,59 % | 2,00 % | 30,11 % |
| Neyshekar (test, speaker-disjoint) | fa | 6,57 % | 1,98 % | 30,09 % |
| Common Voice 26 Persian Clean (test) | auto | 15,17 % | 3,72 % | 18,35 % |
| Common Voice 26 Persian Clean (test) | fa | 15,17 % | 3,72 % | 18,39 % |

Advertencia del autor: en Neyshekar, el 64 % de los clips de test (1.372 de 2.149) comparten frase con el split de entrenamiento (aunque con hablantes distintos), por lo que la puntuacion es probablemente algo mejor que en frases nuevas y no se ha remedido sin ellas. La columna de baseline fue retirada porque provenia del modelo Nano de 450M, no del 2B original, que nunca se midio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 7,2 GB en safetensors; en fp16 se requieren aproximadamente 4,3 GB solo para pesos, mas overhead de activaciones y audio, por lo que se recomienda al menos 8-12 GB de VRAM.
- GPU recomendadas: A100, H100 o RTX 4090 para mayor throughput; tambien funciona en GPUs consumer con 12 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). El autor indica que el modelo de 2B es demasiado grande para ejecutarse en navegador; la demo web solo usa la variante Nano de 450M.
- Opciones de despliegue: transformers (con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`), ONNX (el repo incluye pesos ONNX), y potencialmente vLLM/TGI si soportan la arquitectura `cohere_asr_v2` (no confirmado en la informacion disponible). Requiere transformers desde `main` y Python 3.11+.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saostad/cohere-transcribe-2.0-fa | 2.147 M | no disponible | 6,59 % (Neyshekar) / 15,17 % (CV26) | Apache 2.0 | Hugging Face |
| saostad/cohere-transcribe-2.0-nano-fa | 450 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | no medido en persa | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos ASR en persa en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas externas no esta disponible.

## Limitaciones y advertencias

- El modelo solo soporta persa (fa); no es multilingue.
- El tokenizer base convierte los medios espacios (ZWNJ) en espacios regulares, por lo que la salida escribe `می دهد` en lugar de `می‌دهد`; se requiere post-procesado con la libreria `shekar` para restaurarlos (restaura el 89,9 % con 99,7 % de precision en Neyshekar).
- La puntuacion en Neyshekar esta inflada por solapamiento de frases entre train y test (64 % de clips de test comparten frase con entrenamiento); no se ha remedido sin ese solapamiento.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados o vocabulario especializado, dado el tamano limitado del corpus de entrenamiento (134,2 h).
- No se documentan sesgos especificos, pero el corpus procede de Common Voice y Neyshekar, lo que puede infrarepresentar ciertos dialectos o registros.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datasets de entrenamiento (Neyshekar es CC0-1.0; Common Voice tiene su propia licencia).
- Requiere transformers desde `main` (rama de desarrollo), lo que puede implicar inestabilidad en produccion; se recomienda fijar una version concreta.
- No hay demo en navegador para el modelo de 2B; la demo web solo ejecuta la variante Nano de 450M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saostad/cohere-transcribe-2.0-fa
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano 450M: https://huggingface.co/saostad/cohere-transcribe-2.0-nano-fa
- Demo en navegador (Nano): https://huggingface.co/spaces/saostad/cohere-transcribe-2.0-nano-fa
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Dataset Common Voice 26 Persian Clean: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
- Libreria shekar (post-procesado ZWNJ): https://pypi.org/project/shekar/
- Repositorio transformers: https://github.com/huggingface/transformers
