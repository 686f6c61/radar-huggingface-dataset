# sonixnguyen/cohere-transcribe-2.0-vi-accents-lora-v5a

## Resumen

Cohere Transcribe 2.0 — Vi-Accents LoRA v5a es un adaptador LoRA (PEFT) sobre el modelo de reconocimiento automático de voz Cohere Transcribe 2.0 (2B, de CohereLabs), desarrollado por el usuario sonixnguyen. Su objetivo es mejorar la transcripcion de ingles hablado con acento vietnamita (Vietnamese-accented English) sin reentrenar el modelo base, ajustando solo las capas de atencion y feed-forward del encoder y del decoder mediante LoRA de rango 16.

El adaptador se publica en Hugging Face con licencia Apache 2.0, formato safetensors y un peso de repositorio de aproximadamente 0,1 GB, y se integra en el ecosistema PEFT para cargarse sobre el checkpoint base `CohereLabs/cohere-transcribe-2.0`. Es relevante ahora porque introduce una mejora medible de WER (6,398 % frente a 8,459 % del modelo base) sin recurrir a TTS sintetico ni pseudo-etiquetado, usando solo datos publicos y aumento ligero de forma de onda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Cohere Transcribe 2.0; transformer encoder-decoder |
| Parametros totales | No disponible (repositorio de 0,1 GB; el modelo base se describe como 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en); foco en ingles con acento vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

Rank del LoRA: r=16, alpha=16, dropout=0.1.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Cohere Transcribe 2.0, un modelo de reconocimiento de voz de tipo transformer encoder-decoder. Las capas modificadas son la self-attention y los bloques feed_forward1/2 del encoder, asi como la self-attention, encoder-attention y MLP del decoder. Los alignment heads del decoder permanecen congelados y se mantiene un bloqueo en modo eval de BatchNorm1d durante todo el entrenamiento, lo que evita deriva de estadisticas internas.

El entrenamiento duró 1 epoca (396 actualizaciones) con learning rate 5e-5 en scheduler coseno y weight decay 0.05, sobre 4221 clips reales mas un 50 % de copias aumentadas. El aumento de datos fue puramente acustico: velocidades entre 0.9 y 1.1, ruido con SNR de 5 a 20 dB, reverberacion simulada (RIR) sintetica, cambios de ganancia y relleno de silencio. No se emplearon TTS sintetico, pseudo-etiquetas ni fine-tuning completo del modelo base.

## Capacidades

- Reconocimiento automatico de voz (ASR) sobre audio en ingles.
- Transcripcion verbatim de audio con acento vietnamita en ingles.
- Inferencia de un unico paso sobre el decoder del modelo base mediante adaptador PEFT cargado.
- Compatible con el ecosistema PEFT y librerias de Hugging Face `transformers` para su uso junto al modelo base.
- No gestiona tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de entrevistas y reuniones con hablantes vietnamitas en ingles: el adaptador reduce el WER frente al modelo base (6,398 % frente a 8,459 % en el test publico de 500 clips), lo que mejora la calidad de actas automaticas sobre ese perfil de hablante.
- Subtitulado y doblaje de video para comunidades vietnamitas que producen contenido en ingles: el LoRA permite generar transcripciones mas precisas sin necesitar datasets propios etiquetados.
- Atencion al cliente en centros de contacto con personal bilingue vietnamita-ingles: se integra como capa de ajuste sobre el motor ASR base para reducir correcciones manuales post-transcripcion.
- Evaluacion de modelos ASR en investigacion de acentos no nativos: el adaptador sirve como referencia reproducible con hiperparametros, datos y metricas publicadas (L2-ARCTIC, FLEURS, SAA, EdAcc C62).
- Sistemas de accesibilidad para oficinas de atencion administrativa con usuarios vietnamitas que hablan en ingles: la mejora en WER sobre acento acelera la emision de informes o actas.
- Canal de voz automatizado en aplicaciones moviles que atiendan a comunidades vietnamitas en paises anglofonos: el LoRA se despliega junto al modelo base en el mismo servidor de inferencia sin duplicar el coste de almacenamiento del checkpoint.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un test publico de 500 clips (normalizacion Whisper, transcripcion verbatim):

| Benchmark / conjunto | WER (%) |
|---|---|
| Test publico 500 clips (adaptador, strength 1.0) | 6.398 |
| Test publico 500 clips (adaptador, strength 0.75) | 6.54 |
| Test publico 500 clips (adaptador, strength 0.50) | 6.93 |
| Test publico 500 clips (version v4) | 6.613 |
| Test publico 500 clips (modelo base) | 8.459 |
| EdAcc C62 | 16.83 |
| L2-ARCTIC TLV | 5.52 |
| FLEURS | 3.38 |
| SAA | 5.56 |
| Spont | 9.56 |

## Requisitos de hardware

- Tamaño del repositorio del adaptador: aproximadamente 0,1 GB; los pesos del modelo base (2B parametros) deben descargarse aparte.
- VRAM estimada para inferencia en precision bf16 con el modelo base: del orden de 4 a 6 GB para 2B de parametros mas activaciones y buffer de audio. Cifra estimativa, no publicada en la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en bf16; H100, A100, RTX 4090 y similares quedan sobrados para lotes grandes.
- Cabe en GPU de consumo (RTX 3060 de 12 GB, RTX 4070 o superior) con carga en bf16.
- Despliegue: PEFT + `transformers` sobre el modelo base; se puede exportar a formatos de inferencia propios de ASR si el pipeline de despliegue lo permite. No se documenta compatibilidad verificada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WER (test 500 clips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 — Vi-Accents LoRA v5a | 2B (base) + adaptador LoRA | No disponible | 6.398 % | Apache 2.0 | Hugging Face, PEFT |
| Cohere Transcribe 2.0 (base) | 2B | No disponible | 8.459 % | No disponible en la informacion | Hugging Face |
| Vi-Accents LoRA v4 | 2B (base) + LoRA | No disponible | 6.613 % | Apache 2.0 (no especificado en el texto) | Hugging Face |

## Limitaciones y advertencias

- El adaptador solo esta entrenado para ingles; no cubre vietnamita nativo ni otros idiomas.
- Su dominio es acento vietnamita en ingles sobre datos publicos y aumento acustico; el rendimiento fuera de ese reparto de acentos y condiciones no esta verificado.
- El conjunto de test publico tiene solo 500 clips, por lo que las diferencias entre versiones (por ejemplo v5a frente a v4) son del orden de 0,2 puntos de WER y pueden no ser estadisticamente significativas en otros dominios.
- El entrenamiento se hizo con solo 1 epoca y 396 actualizaciones; otros dominios (ruido industrial, audio telefónico de baja tasa de muestreo, etc.) pueden degradar el WER.
- Se recomienda fijar el strength del LoRA a 1.0 segun las pruebas publicadas; valores menores empeoran el WER (0.75 a 6.54 %, 0.50 a 6.93 %).
- La licencia Apache 2.0 se aplica al adaptador; la licencia del modelo base no se explicita en la informacion disponible y debe verificarse antes de produccion.
- No se publican datos sobre sesgos ni sobre comportamiento en hablantes femeninos o masculinos por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sonixnguyen/cohere-transcribe-2.0-vi-accents-lora-v5a
- Modelo base en Hugging Face: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
