# Xylolabs/granite-speech-5.0-2b-GGUF

## Resumen

`Xylolabs/granite-speech-5.0-2b-GGUF` es una cuantizacion en formato GGUF del modelo `ibm-granite/granite-speech-5.0-2b` de IBM, un modelo compacto de voz y lenguaje disenado para reconocimiento automatico del habla (ASR) multilingue y traduccion automatica bidireccional del habla (AST) en ingles, frances, aleman, espanol, portugues y japones. El paquete ofrecido por Xylolabs incluye el modelo de lenguaje en seis tamanos GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M) y un codificador de audio cuantizado a Q8_0 de 515 MB, frente a los 1,16 GB del original.

El modelo base pesa 1.837.275.136 parametros y fue entrenado por IBM alineando de modalidad a un checkpoint intermedio de `granite-4.0-1b-base` con datos de audio y texto. Las cuantizaciones de Xylolabs emplean imatrix y valores de error de palabra (WER) cercanos al BF16 original sobre FLEURS, con una media KL que se mantiene baja hasta IQ4_XS. Es relevante porque permite desplegar un sistema de voz multilingue de 2B en GPUs de consumo de 8 GB con `llama-server` de llama.cpp, sin necesidad de infraestructura servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de voz-lenguaje (GLM/transformer) basado en `granite-4.0-1b-base` alineado con codificador de audio |
| Parametros totales | 1.837.275.136 (aprox. 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la ficha de cuantizacion menciona que Q8_0 cabe en 8 GB con contexto de 16K |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M; codificador de audio en Q8_0 |
| Idiomas soportados | Ingles, frances, aleman, espanol, portugues, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con codificador de audio empaquetado |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de voz-lenguaje: un codificador de audio que convierte la senal acustica en representaciones y un modelo de lenguaje autoregresivo (`granite-4.0-1b-base`) alineado a esas representaciones mediante entrenamiento de alineacion de modalidad. El repositorio original de IBM indica que el entrenamiento utilizo 390.000 horas de audio procedente de corpus publicos para ASR y AST, junto con conjuntos sinteticos para ASR en japones, ASR sesgado por palabras clave y traduccion del habla. No se indica el numero exacto de tokens de texto ni la composicion detallada del dataset.

No se detalla en la informacion disponible si se aplico RLHF o DPO. Respecto a mejoras sobre `granite-speech-4.1-2b`, el modelo mantiene el mismo recuento de parametros e incluye: mayor precision en ASR corto en ingles y mayor robustez frente a ruido, reverberacion y microfonos lejanos; soporte de prompting de identificacion de idioma de entrada para ASR multilingue; mejora en traduccion de habla conversacional y de formato largo; y ampliacion de la lista de palabras clave sesgadas hasta 2000 para ASR y AST multilingues sesgados por palabras clave. La cuantizacion de Xylolabs anade cuantizacion con imatrix y evalua la fidelidad del modelo de texto frente al BF16 mediante divergencia KL y tasa de acuerdo Top-1 sobre WikiText-2, chat y texto reservado.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en ingles, frances, aleman, espanol, portugues y japones.
- Traduccion automatica del habla (AST) bidireccional: de X a ingles y de ingles a X (CoVoST y FLEURS como referencias).
- Soporte de prompt de identificacion de idioma de entrada para ASR multilingue.
- ASR sesgado por palabras clave con listas de hasta 2000 terminos, aplicable tanto a ASR como a AST.
- Transcripcion de habla conversacional y de formato largo con mejoras respecto a la version 4.1.
- Transcripcion robusta en condiciones de ruido, reverberacion y microfono lejano.
- Generacion de texto conversacional a traves de la API de chat (`/v1/chat/completions` de llama-server) recibiendo audio como `input_audio`.
- Capacidad de seguir instrucciones en el prompt, como transcribir con puntuacion y mayusculas correctas.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones multilingues: el modelo procesa audio conversacional de formato largo y puede transcribir en los seis idiomas soportados, usando el prompt de identificacion de idioma para fijar la lengua de entrada.
- Traduccion de habla en atencion al cliente: con AST bidireccional, se puede transcribir y traducir llamadas de soporte en tiempo casi real, integrando la salida en el flujo de CRM.
- Subtitulado y generacion de actas: el modelo transcribe con puntuacion y mayusculas correctas mediante instrucciones en el prompt, util para pipelines de subtitulado automatizado.
- ASR sesgado por dominio con palabras clave: en entornos tecnicos (medicina, legal, ingenieria) se pueden cargar hasta 2000 terminos clave para mejorar el reconocimiento de jerga y nombres propios.
- Despliegue en dispositivos o estaciones de trabajo: la cuantizacion Q8_0 cabe en una GPU de 8 GB con contexto de 16K, lo que facilita correr ASR local sin enviar audio a la nube.
- Traduccion de contenido audiovisual en produccion: a traves de llama-server y la API de chat compatible con OpenAI, se pueden montar servicios de transcripcion y traduccion con poca infraestructura.
- Investigacion comparativa en cuantizacion: el repositorio publica curvas de KL y Top-1 por tamano de cuantizacion, util para estudiar el impacto de la cuantizacion en modelos de voz.

## Benchmarks y rendimiento

El repositorio informa de WER sobre 60 clips de prueba de FLEURS en ingles, aleman, frances, espanol y portugues, y CER sobre 60 clips en japones, todos con el codificador de audio Q8_0. El modelo BF16 con su codificador BF16 obtiene un 7,42 % de WER y un 6,50 % de CER en japones.

| Cuantizacion | Tamano | WER | CER japones | Media KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 1,96 GB | 7,21 % | 6,50 % | 0,0030 | 97,27 % |
| Xylolabs Q6_K | 1,51 GB | 7,23 % | 6,74 % | 0,0138 | 94,23 % |
| Xylolabs Q5_K_M | 1,32 GB | 7,25 % | 6,44 % | 0,0204 | 93,41 % |
| Xylolabs Q4_K_M | 1,14 GB | 7,19 % | 6,47 % | 0,0558 | 88,86 % |
| Xylolabs IQ4_XS | 1,05 GB | 7,34 % | 6,47 % | 0,0751 | 87,14 % |
| Xylolabs Q3_K_M | 0,95 GB | 7,53 % | 6,88 % | 0,2621 | 76,87 % |

La evaluacion KL y Top-1 compara el modelo de texto cuantizado con el BF16 sobre WikiText-2, chat y texto reservado. Hasta IQ4_XS las tasas de error se mantienen al nivel del BF16; Q3_K_M transcribe algo peor.

La model card de IBM evaluo el modelo en benchmarks de ASR en ingles del Open ASR Leaderboard (resultados oficiales a 21 de octubre de 2026), en ruido y reverberacion del FFASR Leaderboard (18 de octubre de 2026), en ASR multilingue sobre CommonVoice y en traduccion del habla X->En (CoVoST) y En->X (FLEURS); los resultados se presentan en graficos, sin cifras numericas en la informacion disponible. No se aportan datos numericos de MMLU, HumanEval ni GSM8K, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: Q8_0, 1,96 GB para el modelo de lenguaje mas 515 MB del codificador de audio Q8_0; se ha indicado que Q8_0 cabe en una GPU de 8 GB con contexto de 16K. Las cuantizaciones IQ4_XS y Q3_K_M, con 1,05 GB y 0,95 GB respectivamente, podrian ejecutarse en GPUs de 4-6 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3080, A10, L4) deberia poder alojar Q8_0; GPUs mayores como A100 o H100 no son necesarias.
- Cabe en GPU de consumo: si, al menos desde 8 GB para Q8_0 y previsiblemente desde 6 GB para cuantizaciones inferiores.
- Opciones de despliegue: `llama.cpp` mediante `llama-server -hf Xylolabs/granite-speech-5.0-2b-GGUF:Q4_K_M`, que descarga el codificador de audio junto con el modelo. La API expone `/v1/chat/completions` recibiendo audio como `input_audio`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-speech-5.0-2b (BF16, IBM) | 1.837.275.136 | no disponible | Apache-2.0 | Hugging Face (`ibm-granite/granite-speech-5.0-2b`) |
| granite-speech-4.1-2b (IBM) | no disponible | no disponible | no disponible | Hugging Face (`ibm-granite/granite-speech-4.1-2b`) |
| Xylolabs granite-speech-5.0-2b-GGUF | 1.837.275.136 | 16K segun nota de hardware para Q8_0 | Apache-2.0 | Hugging Face (`Xylolabs/granite-speech-5.0-2b-GGUF`) |

La comparativa con sistemas ASR/AST dedicados y otros modelos de voz-lenguaje se realizo por IBM en terminos de WER en CommonVoice y BLEU en CoVoST/FLEURS, pero los resultados figuran solo en graficos y no en cifras que se puedan tabular en esta ficha. No se dispone de datos numericos de esos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible. Al tratarse de un modelo entrenado sobre corpus publicos, es esperable que herede sesgos de esos datos.
- Riesgo de alucinacion: los modelos de voz-lenguaje pueden generar transcripciones plausibles pero incorrectas, especialmente en audio ruidoso o de baja calidad.
- La evaluacion de la cuantizacion se realizo sobre 60 clips por idioma, por lo que diferencias de decimas de punto estan dentro del margen de resolucion de la muestra.
- Q3_K_M presenta una fidelidad notablemente menor (media KL 0,2621 y Top-1 76,87 %) y transcribe peor que el BF16; se recomienda Q8_0 o Q4_K_M para produccion.
- Limitacion de contexto: la nota de hardware indica 16K para Q8_0; no se certifica un contexto mayor en la informacion disponible.
- Solo seis idiomas soportados: fuera de ingles, frances, aleman, espanol, portugues y japones el rendimiento no esta validado.
- Licencia Apache-2.0: uso comercial permitido, coincidiendo con el modelo base; revisar el archivo `NOTICE` del repositorio.
- El codificador de audio se incluye cuantizado a Q8_0 (515 MB); si el sistema requiere BF16 en el codificador, debe verificar el impacto en calidad.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, por lo que no es adecuado para flujos agenticos complejos sin capas externas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-speech-5.0-2b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-2b
- Modelo predecesor: https://huggingface.co/ibm-granite/granite-speech-4.1-2b
- Modelo de lenguaje base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-speech-5.0-2b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- FFASR Leaderboard: https://huggingface.co/spaces/treble-technologies/ffasr
- Papers referenciados en tags: arXiv 2310.02943, 2505.08699, 2603.11243, 2604.12398, 2604.22817, 2604.11269, 2603.08397 (los enlaces directos no estaban en la informacion proporcionada)
