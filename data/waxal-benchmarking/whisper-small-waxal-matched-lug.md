# waxal-benchmarking/whisper-small-waxal-matched-lug

## Resumen

whisper-small-waxal-matched-lug es un ajuste fino de openai/whisper-small (241,7 millones de parámetros) sobre el idioma luganda, desarrollado por el equipo waxal-benchmarking en el marco del WAXAL ASR Benchmark (arXiv:2606.02375), un estudio comparativo de modelos de reconocimiento automático del habla para 19 lenguas africanas. No es un modelo de produccion: es una ablacion de investigacion disenada para aislar el efecto de entrenar con un unico idioma frente a entrenar con los otros 18, usando exactamente la misma receta que el modelo leave-one-out whisper-small-waxal-loo-lug.

El modelo resuelve una pregunta metodologica concreta: si el ajuste fino monolingue con pocos datos supera o no al entrenamiento multilingue cuando se controla la receta. El resultado es negativo y revelador: el modelo monolingue obtiene un WER de 283,0 en el split de test de luganda, frente a 86,4 del modelo leave-one-out y 21,6 del modelo Whisper-Small por idioma publicado. La causa es una deriva de idioma: el luganda no es un idioma nativo de Whisper y la receta decodifica sin token de idioma, por lo que el detector interno cae con frecuencia en ingles.

Su relevancia es, por tanto, documental y metodologica: evidencia empirica de que 5.455 utterances de entrenamiento no bastan para sobrescribir el prior de idioma de Whisper, y de que el fallo no es sobreajuste (un reentrenamiento con mas pasos lo empeora). Para uso real de ASR en luganda, el autor remite explicitamente a whisper-small-waxal-lug.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino de openai/whisper-small |
| Parametros totales | 241.734.912 (244 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos; limite de 448 tokens en las etiquetas de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | lug (luganda); el modelo base soporta multilingue, pero este ajuste esta especializado en luganda |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se parte de openai/whisper-small, un transformer encoder-decoder con atencion estandar, preentrenado por OpenAI sobre audio debilmente supervisado y disenado para transcripcion multilingue. El ajuste fino cubre todas las utterances de luganda del split de entrenamiento de google/WaxalNLP, a 16 kHz mono, con transcripciones normalizadas en NFC, minusculas, sin puntuacion y con diacriticos preservados. Las etiquetas que superan el limite de 448 tokens de Whisper se truncan. No se menciona uso de RLHF, DPO ni ninguna innovacion de decodificacion.

Los hiperparametros son: 4.000 pasos, AdamW con learning rate 1e-5 y 200 pasos de warmup, batch de 16, precision fp16, hardware de una NVIDIA H200. Lo critico de la receta es que no se usa token de idioma, igual que en el modelo leave-one-out, para que la comparacion sea limpia. El conjunto de entrenamiento ronda las 5.455 utterances de luganda, frente a las aproximadamente 54.000 que ve el modelo de 18 idiomas. Una variante reentrenada a 1.400 pasos (equiparada en epocas a los experimentos de ewe y fula) empeoro el comportamiento, lo que descarta el sobreajuste como causa del fallo.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en luganda, con entrada de audio de 16 kHz mono.
- Salida de transcripcion en minusculas y sin puntuacion, segun la normalizacion aplicada en entrenamiento.
- Capacidad multilingue heredada del modelo base, aunque degradada por el ajuste monolingue y no fiable en esta configuracion.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni uso como agente.
- No dispone de modo thinking, vision ni audio generativo: es exclusivamente ASR.
- Deteccion de idioma interna de Whisper presente, pero con deriva documentada hacia el ingles en este ajuste.

## Casos de uso

- Investigacion en ablaciones de ASR multilingue: sirve como punto de control para medir el efecto de entrenar con un solo idioma frente a 18 bajo receta identica, replicando el diseno del WAXAL ASR Benchmark.
- Analisis de deriva de idioma en Whisper: util para estudiar por que el detector de idioma cae en ingles cuando no se proporciona token y el idioma no esta en el preentrenamiento.
- Desarrollo de corpus y herramientas para comunidades de habla luganda: puede usarse como generador de transcripciones aproximadas en tareas de anotacion asistida, siempre con revision humana por su elevado WER.
- Evaluacion comparativa de estrategias de ajuste fino: permite contrastar recetas (pasos, datos, token de idioma) midiendo WER y CER con jiwer sobre el split de test de WAXAL.
- Docencia y divulgacion sobre riesgos de modelos de bajo recurso: ilustra de forma cuantitativa el fallo por datos insuficientes (5.455 utterances) y la salida repetitiva.
- No recomendado para atencion al cliente, transcripcion en produccion ni entornos de alto riesgo: el propio autor lo excluye y remite a whisper-small-waxal-lug para uso real en luganda.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de luganda de WAXAL (638 utterances), decodificacion greedy, WER y CER con jiwer sobre texto normalizado en NFC, minusculas y con diacriticos.

| Configuracion | WER | CER |
|---|---|---|
| Leave-Luganda-out (18 idiomas, misma receta) | 86,4 | 32,0 |
| Este modelo (solo luganda, misma receta) | 283,0 | 158,0 |
| Whisper-Small por idioma publicado (receta del benchmark) | 21,6 | no disponible |

Desglose del fallo: 124 de 638 utterances de test se convierten en ingles con salida repetitiva mas de tres veces la longitud de referencia, lo que empuja el WER por encima de 100. Sobre las utterances restantes el WER es de 112,6. El reentrenamiento a 1.400 pasos agrava el problema (192 de 638 con salida desbocada, WER 373,6). El modelo de 18 idiomas, con unas 54.000 utterances y sin token de idioma, no muestra este fallo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB en fp16 (244 M de parametros) mas el overhead de activaciones y buffers de audio; con cuantizacion a 8 bits cabria por debajo de 1 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor entreno en una NVIDIA H200, pero la inferencia no requiere hardware de gama alta. A100, H100 o RTX 4090 son sobredimensionadas para este tamano.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 o incluso CPU para lotes pequenos.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration y WhisperProcessor), y por compatibilidad con el modelo base, tambien ecosistemas como faster-whisper o whisper.cpp si se convierten los pesos, aunque no se publican conversiones oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera procesamiento en tiempo real o mas rapido en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER luganda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-waxal-matched-lug (este) | 244 M | 30 s | 283,0 | cc-by-4.0 | Hugging Face |
| whisper-small-waxal-loo-lug | 244 M | 30 s | 86,4 | no disponible en la ficha | Hugging Face |
| whisper-small-waxal-lug | 244 M | 30 s | 21,6 | no disponible en la ficha | Hugging Face |
| openai/whisper-small (base) | 244 M | 30 s | no evaluado en luganda en esta informacion | MIT (modelo base) | Hugging Face |

Los tres modelos WAXAL comparten arquitectura y receta; la unica diferencia es el conjunto de idiomas de entrenamiento, lo que convierte esta comparativa en una ablacion controlada. El modelo leave-one-out y el modelo por idioma publicado superan ampliamente a este ajuste monolingue.

## Limitaciones y advertencias

- Deriva de idioma severa: 124 de 638 utterances de test se transcriben en ingles con salida repetitiva, lo que invalida el modelo para transcripcion fiable en luganda.
- WER de 283,0 y CER de 158,0: tasas muy por encima de cualquier umbral de produccion.
- No es la version recomendada por el autor; para luganda debe usarse whisper-small-waxal-lug.
- El fallo no es sobreajuste: mas pasos de entrenamiento lo empeoran (WER 373,6 a 1.400 pasos).
- Datos de entrenamiento limitados (5.455 utterances), insuficientes para sobrescribir el prior de idioma de Whisper.
- El luganda no es idioma nativo de Whisper y la receta decodifica sin token de idioma, lo que favorece la deteccion erronea.
- Riesgo de alucinacion y repeticion en la salida, especialmente en audio con ruido o acentos no representados.
- Sesgos derivados del corpus WAXAL: dominio, hablantes y condiciones de grabacion limitados.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero el autor prohibe usos no consentidos (vigilancia, grabacion encubierta, clonacion de voz e impersonacion).
- No apto para entornos de alto riesgo (salud, legal, emergencias) sin validacion adicional en el dominio objetivo.
- No se publican variantes cuantizadas ni conversiones a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waxal-benchmarking/whisper-small-waxal-matched-lug
- Modelo leave-one-out de referencia: https://huggingface.co/waxal-benchmarking/whisper-small-waxal-loo-lug
- Modelo recomendado para luganda: https://huggingface.co/waxal-benchmarking/whisper-small-waxal-lug
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/google/WaxalNLP
- Paper del benchmark: https://arxiv.org/abs/2606.02375
- Lynguallabs: https://lynguallabs.org/
- Open Token: https://opentoken.global/
- CMU Africa: https://www.africa.engineering.cmu.edu/
