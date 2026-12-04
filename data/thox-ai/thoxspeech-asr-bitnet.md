# Thox-ai/ThoxSpeech-ASR-BitNet

## Resumen

ThoxSpeech-ASR-BitNet es una redistribucion literal (mirror) de un modelo de reconocimiento automatico del habla multilingue desarrollado originalmente por Microsoft, publicado bajo el identificador `microsoft/VibeVoice-ASR-BitNet`. El repositorio lo mantiene Thox-ai, que no ha reentrenado ni recuantizado los pesos: se limita a alojar los mismos ficheros GGUF para su uso en su stack de inferencia local en CPU (ThoxOS, MeshStack). El modelo combina una arquitectura de dos etapas: un tokenizador acustico (VAE encoder) cuantizado en I8_S y un decodificador de lenguaje cuantizado en I2_S con embeddings en Q6_K, lo que da un total de 1,58 GB.

El modelo resuelve transcripcion de voz a texto multilingue en escenarios donde no hay GPU disponible, apostando por inferencia exclusivamente en CPU y despliegue local-first. Su tamano compacto (1.777 millones de parametros) y su cuantizacion ternaria BitNet lo hacen apto para dispositivos de memoria limitada, desde 4 GB de RAM en adelante.

Es relevante ahora porque demuestra la viabilidad de ASR cuantizado de baja precision en hardware de consumo, con una calidad reportada de WER 2,41 en LibriSpeech-clean (medicion interna del redistribuidor) y soporte para siete idiomas. No obstante, al tratarse de un mirror, la autoria tecnica y cualquier garantia de calidad remiten al modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: tokenizador acustico VAE (encoder) + decodificador de lenguaje tipo transformer, cuantizacion BitNet ternaria |
| Parametros totales | 1.777.088.000 (1,78 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | I8_S (encoder), I2_S (decoder) con embeddings Q6_K |
| Idiomas soportados | en, zh, fr, it, ko, pt, vi |
| Licencia | MIT (© Microsoft Corporation, redistribuido por Thox-ai) |
| Formato de pesos | GGUF (ggml): `thoxspeech-lm-i2_s-embed-q6_k.gguf`, `thoxspeech-vae-encoder-i8_s.gguf` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos etapas. La primera es un tokenizador acustico basado en un encoder de tipo VAE cuantizado en I8_S (0,65 GB), que transforma la senal de audio en representaciones discretas. La segunda es un decodificador de lenguaje cuantizado en I2_S con la capa de embeddings en Q6_K (0,92 GB), que genera la transcripcion a partir de esas representaciones. La cuantizacion ternaria (BitNet) del decodificador es la innovacion tecnica central: reduce drasticamente el peso del modelo y permite inferencia en CPU sin GPU.

No se dispone de informacion detallada sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card indica que este repositorio es una redistribucion literal del modelo `microsoft/VibeVoice-ASR-BitNet` y que Thox no ha realizado entrenamiento adicional mas alla de lo descrito upstream. Cualquier detalle de entrenamiento debe consultarse en la model card original de Microsoft, no incluida en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en siete idiomas: ingles, chino, frances, italiano, coreano, portugues y vietnamita.
- Transcripcion de voz a texto en modo conversacional, segun la etiqueta `conversational` del repositorio.
- Inferencia exclusiva en CPU, sin necesidad de GPU, gracias a la cuantizacion ternaria BitNet.
- Despliegue local-first en dispositivos con memoria limitada (desde 4 GB de RAM).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio mas alla de la propia transcripcion.
- No se documenta un modo de razonamiento explicito (thinking mode).

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio en CPU y permite transcribir conversaciones sin enviar datos a la nube, lo que encaja en el enfoque local-first del stack THOX y en entornos con requisitos de privacidad.
- Subtitulado automatico de contenido audiovisual multilingue: con soporte para siete idiomas, puede generar subtitulos en ingles, chino, frances, italiano, coreano, portugues y vietnamita en un pipeline de postproduccion ejecutado en un portatil sin GPU.
- Asistentes de voz embebidos en dispositivos de consumo: su tamano de 1,58 GB y la inferencia en CPU lo hacen apto para integrarse en dispositivos con 4 GB de RAM (ThoxAir) para comandos de voz y transcripcion en tiempo casi real.
- Accesibilidad y dictado: transcripcion de dictado para usuarios con movilidad reducida en equipos de sobremesa o portatiles modestos, sin depender de servicios externos.
- Investigacion en ASR cuantizado: sirve como referencia reproducible para estudiar el impacto de la cuantizacion ternaria (I2_S) en la calidad de transcripcion frente a modelos en FP16.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al ejecutarse en CPU, permite escalar horizontalmente con contenedores baratos para transcribir grandes volumenes de grabaciones.
- Preprocesamiento de audio para pipelines de datos: transcripcion de corpus de audio en la fase de ingesta antes de alimentar modelos de lenguaje o sistemas de busqueda.

## Benchmarks y rendimiento

| Benchmark | Resultado | Fuente |
|---|---|---|
| LibriSpeech-clean (WER) | ~2,41 | Medicion interna de THOX |

La model card advierte que la precision se degrada en habla lejana (far-field) y con solapamiento de voces. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y al tratarse de un modelo ASR esos benchmarks no serian aplicables.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU. Memoria RAM necesaria: entorno a 2 GB para cargar ambos ficheros, con recomendacion de 4 GB o mas para margen de trabajo.
- GPU recomendadas: no se requieren ni se documentan; el runtime es ggml en CPU.
- Cabe en GPU de consumo: no aplica (no hay build GPU documentado). Cabe en dispositivos de consumo con 4 GB de RAM (ThoxAir), 12 GB (ThoxMini, ThoxClip) y 16 GB (ThoxUltra), segun la tabla de compatibilidad del autor.
- Opciones de despliegue: runtime ggml ASR especifico de VibeVoice/BitNet. Ollama y LM Studio no soportan estos ficheros debido a los tipos GGUF ternarios y no estandar. Descarga via `hf download Thox-ai/ThoxSpeech-ASR-BitNet --local-dir ./ThoxSpeech-ASR-BitNet`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxSpeech-ASR-BitNet | 1,78 B | no disponible | 7 | MIT | Mirror de Microsoft, CPU-only, GGUF ternario |
| Whisper (OpenAI) | 39 M – 1,55 B | 30 s de audio por ventana | ~99 | MIT | Referencia ASR multilingue, disponible en GGUF via whisper.cpp |
| VibeVoice-ASR-BitNet (upstream) | no disponible | no disponible | 7 | MIT | Modelo original de Microsoft del que este es mirror |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Errores de transcripcion esperados en audio ruidoso, de campo lejano o con voces solapadas; se recomienda verificar transcripciones importantes.
- Riesgo de alucinacion y sesgos heredados de los datos de entrenamiento upstream; Thox no aporta garantias de calidad mas alla de la medicion de WER indicada.
- Al ser una redistribucion literal, no hay reentrenamiento ni ajuste por parte de Thox; cualquier problema de calidad remite a Microsoft.
- No apto para decisiones de alto riesgo (medico, legal, financiero, seguridad) sin revision humana, ni para control desatendido de dispositivos fisicos sin paso de confirmacion.
- Ollama y LM Studio no soportan los ficheros GGUF ternarios; se requiere el runtime ggml especifico, lo que limita la portabilidad.
- La licencia MIT permite uso comercial, pero el aviso de copyright de Microsoft debe conservarse.
- No se documenta longitud de contexto, latencia ni throughput, lo que dificulta planificar despliegues en produccion con requisitos estrictos de tiempo real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxSpeech-ASR-BitNet
- Modelo base upstream: https://huggingface.co/microsoft/VibeVoice-ASR-BitNet
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catalogo de modelos THOX: https://www.thox.ai/models
- Sitio de THOX: https://www.thox.ai
