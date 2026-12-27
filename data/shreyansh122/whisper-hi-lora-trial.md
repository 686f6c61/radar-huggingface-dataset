# Shreyansh122/whisper-hi-lora-trial

## Resumen
`whisper-hi-lora-trial` es un adaptador LoRA de PEFT que afina el modelo de reconocimiento automatico del habla `openai/whisper-small` de OpenAI. Lo publica el usuario `Shreyansh122` como experimento de ajuste fino; el nombre del repositorio sugiere un entrenamiento orientado al idioma hindi, aunque la model card no lo confirma y declara explicitamente que el conjunto de datos es desconocido.

El artefacto contiene unicamente los pesos del adaptador (repo de 0.0 GB), no un modelo completo: para usarlo hay que cargar la base `openai/whisper-small` y aplicar el adaptador mediante PEFT. El autor reporta una perdida de validacion de 0.4458 tras 200 pasos de entrenamiento con precision mixta.

Su relevancia es limitada fuera del propio experimento: no tiene descargas ni likes, no documenta el dataset, no publica benchmarks y no declara idiomas soportados. Resulta util unicamente como referencia de una configuracion de entrenamiento LoRA sobre Whisper con hiperparametros concretos, o como base reproducible para quien quiera repetir el procedimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder para ASR, multimodal audio-texto) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible el dato exacto del adaptador; Whisper-small base: 241 M (segun la ficha publica de openai/whisper-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa audio en ventanas de 30 s; no se documenta en la ficha) |
| Tipos de cuantizacion | No disponible (el repo solo contiene el adaptador en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); el modelo base se distribuye por separado en safetensors |

## Arquitectura y entrenamiento
El modelo base, `openai/whisper-small`, es un transformer encoder-decoder entrenado por OpenAI para transcripcion y traduccion de voz, con un encoder que procesa espectrogramas log-mel y un decoder autorregresivo de texto. Sobre ese backbone se ha entrenado un adaptador LoRA gestionado con PEFT 0.21.2, de forma que solo se actualiza un subconjunto de pesos de baja dimension y no el modelo completo.

La configuracion de entrenamiento documentada es la siguiente: learning rate de 0.001, tamano de lote de entrenamiento de 8 con 2 pasos de acumulacion de gradiente (lote efectivo de 16), seed 42, optimizador AdamW con implementacion fusionada de PyTorch (`betas=(0.9, 0.999)`, `epsilon=1e-8`), scheduler lineal con 20 pasos de calentamiento y un total de 200 pasos con precision mixta nativa (AMP). El conjunto de datos de entrenamiento no se identifica en ningun punto de la model card. La evolution reportada de la perdida es: 0.4879 en el paso 100 (epoca 3.127) con perdida de validacion de 0.4116, y 0.1206 en el paso 200 (epoca 6.254) con perdida de validacion de 0.4458, lo que indica sobreajuste respecto al minimo observado en el paso 100.

## Capacidades
- Reconocimiento automatico del habla (transcripcion de audio a texto) heredado de Whisper-small.
- Traduccion de voz a texto hacia ingles, en la medida en que lo soporte el modelo base.
- Ajuste fino de bajo coste: el adaptador es entrenable y aplicable con PEFT sobre la base sin modificar sus pesos.
- No se documenta soporte de tool calling, modo de razonamiento extendido, vision ni procesamiento de audio distinto del propio de ASR.
- Capacidades multilingues: no disponibles; el nombre del repo sugiere hindi, pero la ficha no lo acredita.

## Casos de uso
- Reproduccion de experimentos LoRA sobre ASR: usar este adaptador como plantilla de hiperparametros (lr 0.001, 200 pasos, lote efectivo 16) para afinar `whisper-small` en un idioma concreto y comparar curvas de perdida.
- Evaluacion comparativa de adaptadores: cargar el adaptador y medir la perdida y el WER sobre un conjunto de validacion para comprobar si el ajuste fino de 200 pasos supone una mejora real o solo sobreajuste.
- Prototipado rapido de transcripcion en hindi (hipotesis): si el entrenamiento era en hindi, el adaptador podria servir para un piloto de transcripcion en ese idioma, pero sin metricas que lo respalden no es apto para produccion.
- Docencia y formación en PEFT: ejemplo real de un repo con adaptador LoRA y configuracion completa de entrenamiento para explicar como se aplica un adaptador a un transformer encoder-decoder.
- Base para ajuste adicional: continuar el entrenamiento con mas datos y evaluacion especifica (WER por idioma) a partir de los pesos actuales, dado que el adaptador no supera claramente el minimo de validacion registrado.
- Integracion en pipelines de experimentation: usar el formato safetensors de PEFT para cargar y descargar el adaptador en entornos de investigacion sin necesidad de duplicar el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico reportado por el autor es la perdida de evaluacion en el conjunto de validacion: 0.4116 en el paso 100 y 0.4458 en el paso 200. El campo `model-index` del repositorio aparece con la lista de resultados vacia (`results: []`).

## Requisitos de hardware
- VRAM: no disponible el dato del adaptador; Whisper-small (241 M parametros) en fp16 requiere del orden de 1-2 GB de VRAM para inferencia y algo mas para procesar audio de 30 s, aunque este valor no lo aporta la ficha.
- GPU: cualquier GPU consumer moderna (RTX 3090, RTX 4090) o aceleradora de datacenter (A100, H100) es sobrada para Whisper-small; para entrenamiento LoRA con lote efectivo 16 y AMP, una GPU consumer de 8 GB en adelante deberia ser suficiente para la base, aunque no se documenta.
- Cabe en GPU consumer: si, el modelo base es pequeno (241 M); el adaptador anade un numero minimo de parametros.
- Despliegue: carga mediante `transformers` + `peft` (es la unica via documentada por el autor). No hay indica de soporte de llama.cpp, Ollama o TGI, que no aplican a Whisper en su forma estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Resultados publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shreyansh122/whisper-hi-lora-trial (adaptador sobre Whisper-small) | Adaptador sobre 241 M | No disponible | Perdida de validacion 0.4458 | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-small (base) | 241 M | Ventanas de audio de 30 s | Benchmarks oficiales en la ficha de OpenAI | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | Ventanas de audio de 30 s | Benchmarks oficiales en la ficha de OpenAI | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | Ventanas de audio de 30 s | Benchmarks oficiales en la ficha de OpenAI | Apache 2.0 | Hugging Face |

El adaptador no aporta un rendimiento acreditado frente a la base; la comparacion solo puede hacerse por configuracion de entrenamiento y por el dato de perdida, no por WER ni por otras metricas.

## Limitaciones y advertencias
- Los datos de entrenamiento son desconocidos; la model card lo declara explicitamente ("fine-tuned ... on an unknown dataset"), lo que impide auditar sesgos, cobertura linguistica y licencias del dataset.
- La perdida de validacion empeora entre el paso 100 (0.4116) y el paso 200 (0.4458) mientras la de entrenamiento cae de 0.4879 a 0.1206: hay sobreajuste evidente en las ultimas iteraciones.
- No hay benchmarks, ni WER, ni evaluacion por idioma; el adaptador no esta validado para uso en produccion.
- El nombre sugiere entrenamiento en hindi pero los idiomas soportados figure como "no disponibles"; no asumir cobertura de hindi sin verificacion.
- El repositorio esta vacio de contenido pesado (0.0 GB): contiene el adaptador, no el modelo completo; es obligatorio descargar `openai/whisper-small` y aplicar PEFT.
- La licencia Apache 2.0 aplica al adaptador; el uso debe cumplir tambien las condiciones del modelo base.
- No se documenta el riesgo de alucinacion propio de Whisper (inserciones repetitivas en audio ruidoso o silencioso), pero hereda el comportamiento del modelo base.
- Repo con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-27): no hay evidencia de uso ni de validacion por terceros.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/Shreyansh122/whisper-hi-lora-trial
- Modelo base: https://huggingface.co/openai/whisper-small
- Libreria PEFT: https://huggingface.co/docs/peft
- Resultados declarados por el autor en la model card (model-index vacio): seccion "Benchmarks y rendimiento" de este documento
