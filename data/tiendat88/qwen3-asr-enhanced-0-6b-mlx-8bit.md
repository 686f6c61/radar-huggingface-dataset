# Tiendat88/Qwen3-ASR-Enhanced-0.6B-mlx-8bit

## Resumen
Qwen3-ASR-Enhanced-0.6B-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo de reconocimiento automatico del habla hynt/Qwen3-ASR-Enhanced-0.6B, realizada por el usuario Tiendat88 para ejecucion en chips Apple Silicon mediante la libreria mlx-audio. No es una conversion oficial del autor original, sino un trabajo de la comunidad, y esta orientada principalmente al reconocimiento de voz en vietnamita, aunque la model card declara soporte para 16 idiomas.

El modelo resuelve el problema de ejecutar un sistema ASR de calidad razonable en hardware de consumo con memoria unificada limitada: la cuantizacion reduce el tamano de 1,56 GB (16 bits) a 1,01 GB y la memoria pico de 3,0 GB a 2,4 GB, con un impacto minimo en la tasa de error de palabras (WER) sobre vietnamita.

Su relevancia reside en que demuestra que una cuantizacion cuidadosa (solo el decodificador de texto, manteniendo el codificador de audio en 16 bits) permite desplegar ASR multilingue en un Mac sin apenas degradacion medida, con intervalos de confianza que incluyen el cero en la mayoria de las comparaciones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR (codificador de audio + decodificador de texto); detalles internos no disponibles |
| Parametros totales | No disponible (la model card indica 0.6B en el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); el codificador de audio permanece en 16 bits |
| Idiomas soportados | vi, en, zh, ja, ko, th, id, hi, ar, ru, es, fr, de, pt, it, tr, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-audio |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base mas alla de identificarlo como qwen3_asr y senalar que consta de un codificador de audio y un decodificador de texto. En esta version cuantizada, unicamente se comprime a 8 bits el decodificador de texto; el codificador de audio se mantiene en 16 bits, decision que probablemente explica la escasa perdida de precision observada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo tecnicas de alineacion como RLHF o DPO. La cuantizacion se realizo con el ecosistema MLX y se distribuye para su uso con mlx-audio. La model card remite al repositorio del modelo base (hynt/Qwen3-ASR-Enhanced-0.6B) para los detalles de entrenamiento y los resultados del autor original.

## Capacidades
- Reconocimiento automatico del habla (transcripcion de audio a texto), tarea principal del modelo.
- Soporte declarado para 16 idiomas: vietnamita, ingles, chino, japones, coreano, tailandes, indonesio, hindi, arabe, ruso, espanol, frances, aleman, portugues, italiano y turco.
- Parametro de idioma explicito en la inferencia (`language="Vietnamese"` en el ejemplo).
- Ajuste de `repetition_penalty` (valor recomendado 1.05 en la evaluacion) para controlar repeticiones.
- Ejecucion nativa en Apple Silicon mediante mlx-audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni vision en la informacion disponible.

## Casos de uso
- Transcripcion local en Mac: desarrolladores que necesitan transcribir audio en vietnamita sin enviar datos a la nube pueden usar mlx-audio con este modelo en un ordenador con chip Apple, con 2,4 GB de memoria pico.
- Subtitulado y actas de reuniones: la reduccion de memoria (2,4 GB frente a 3,0 GB en 16 bits) facilita ejecutar transcripcion junto a otras aplicaciones en equipos de 16 GB de RAM unificada.
- Prototipado rapido de aplicaciones ASR: el script de uso es minimo (`load` + `generate`), lo que permite validar una idea de producto de voz en minutos sin infraestructura GPU.
- Asistentes de voz locales en vietnamita: el modelo esta optimizado para vietnamita segun la evaluacion de la model card (WER del 9,49 % en FLEURS vi y 9,80 % en Common Voice 17 vi), por lo que es adecuado para dictado y comandos de voz en ese idioma.
- Procesamiento de audio en entornos con privacidad estricta: al ejecutarse completamente en local en Apple Silicon, evita la transferencia de grabaciones a servicios externos.
- Evaluacion comparativa de cuantizaciones: investigadores que estudien el efecto de 8 bits frente a 6 y 16 bits en ASR pueden emplear este modelo y los resultados publicados (con intervalos bootstrap) como referencia reproducible.
- Aplicaciones multilingues exploratorias: aunque no se evaluo en idiomas distintos del vietnamita, la model card declara soporte para 16 idiomas, util para pruebas preliminares en espanol, ingles, frances, etc.

## Benchmarks y rendimiento
WER (%) sobre 300 fragmentos de test en vietnamita elegidos aleatoriamente; menor es mejor.

| Version | Tamano | FLEURS vi | Common Voice 17 vi | Memoria pico |
|---|---|---|---|---|
| 16 bits (MLX sin cuantizar) | 1,56 GB | 9,42 | 10,07 | 3,0 GB |
| 8 bits (este modelo) | 1,01 GB | 9,49 | 9,80 | 2,4 GB |
| 6 bits | 857 MB | 9,42 | 9,30 | 2,3 GB |

Diferencia de WER frente a 16 bits (IC 95 %, bootstrap apareado):

| Version | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8 bits | -0,15 a +0,29 | -0,68 a +0,09 |
| 6 bits | -0,40 a +0,39 | -1,53 a -0,05 |

Metodologia: decodificacion greedy, `repetition_penalty=1.05`, `language="Vietnamese"`, sin puntuacion, en minusculas y con normalizacion de la posicion de los tonos (hoa/hoa). Las diferencias de formato numerico (cifras frente a palabras) cuentan como errores.

## Requisitos de hardware
- VRAM/memoria pico estimada: 2,4 GB segun la medicion de la model card (frente a 3,0 GB en 16 bits y 2,3 GB en 6 bits).
- Tamano de pesos: 1,01 GB en disco.
- GPU recomendadas: exclusivamente Apple Silicon (chips M-series), ya que el formato MLX esta disenado para GPUs integradas de Apple. No es ejecutable directamente en GPU NVIDIA o AMD con este formato.
- Cabe en cualquier Mac con Apple Silicon y al menos 16 GB de memoria unificada; con 8 GB puede funcionar, aunque la model card no ofrece datos al respecto.
- Opciones de despliegue: mlx-audio (`pip install mlx-audio`) con Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Tamano | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Tiendat88/Qwen3-ASR-Enhanced-0.6B-mlx-8bit (este) | 0.6B (segun nombre del base) | 1,01 GB | No disponible | apache-2.0 | Disponible, formato MLX |
| Tiendat88/Qwen3-ASR-Enhanced-0.6B-mlx-6bit | 0.6B | 857 MB | No disponible | apache-2.0 | Disponible, formato MLX |
| hynt/Qwen3-ASR-Enhanced-0.6B | 0.6B | No disponible | No disponible | apache-2.0 | Modelo base original |

No se han facilitado otros modelos comparables de la misma categoria (ASR multilingue) en la informacion disponible.

## Limitaciones y advertencias
- No evaluado en audio largo, con ruido ni en idiomas distintos del vietnamita, segun la model card; el soporte multilingue esta declarado pero no verificado.
- Es una conversion de la comunidad (Tiendat88) no afiliada al autor original; la calidad del proceso de cuantizacion depende de dicho usuario.
- El modelo funciona exclusivamente en el ecosistema MLX/Apple Silicon; no es portable a GPU CUDA sin reconversion.
- La normalizacion de la evaluacion elimina puntuacion y normaliza tonos, por lo que el WER reportado no refleja el rendimiento en tareas que requieran salida con puntuacion y mayusculas.
- Riesgo de alucinacion o repeticiones inherente a los modelos generativos de ASR; el uso de `repetition_penalty=1.05` se documenta como mitigacion en la evaluacion.
- No se dispone de datos sobre sesgos linguisticos o dialectales en vietnamita.
- Licencia apache-2.0 permisiva para uso comercial, pero al tratarse de una cuantizacion derivada conviene verificar la licencia y condiciones del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tiendat88/Qwen3-ASR-Enhanced-0.6B-mlx-8bit
- Modelo base: https://huggingface.co/hynt/Qwen3-ASR-Enhanced-0.6B
- Version 6 bits: https://huggingface.co/Tiendat88/Qwen3-ASR-Enhanced-0.6B-mlx-6bit
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
