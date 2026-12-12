# YukiHSun/whisper-tiny-minds14-en-US

## Resumen

Whisper Tiny en-US - Yuki Hamaguchi es un ajuste fino (fine-tuning) del modelo openai/whisper-tiny, especializado en reconocimiento automatico del habla (ASR) para conversaciones telefonicas en ingles estadounidense. Lo desarrolla YukiHSun, un autor individual, y se entrena sobre el subconjunto en-US del dataset MINDS-14 de PolyAI, un corpus de grabaciones de dominio bancario y de atencion al cliente.

El modelo parte de la arquitectura Whisper de OpenAI en su variante tiny, un transformer encoder-decoder con aproximadamente 37,7 millones de parametros. Su relevancia es acotada: se trata de un experimento de ajuste fino de bajo coste que demuestra como adaptar un modelo ASR generico a un dominio concreto (audio telefonico de baja calidad) con un presupuesto computacional minimo.

El resultado declarado por el autor es un WER de 0,3306 sobre el conjunto de evaluacion MINDS-14 en-US, un valor alto en terminos absolutos que refleja tanto la dificultad del dominio como las limitaciones del tamano tiny. No obstante, el ajuste ilustra el flujo completo de entrenamiento con la libreria transformers y el framework de Trainer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Libreria | transformers |
| Modelo base | openai/whisper-tiny |
| Dataset de entrenamiento | PolyAI/minds14 (subconjunto en-US) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su configuracion tiny: un encoder-decoder transformer con atencion multi-cabeza, entrenado originalmente por OpenAI sobre 680.000 horas de audio supervisado multilingue. La variante tiny es la mas pequena de la familia Whisper y esta pensada para inferencia en dispositivos con recursos limitados.

El ajuste fino se realizo sobre el subconjunto en-US del dataset MINDS-14, que contiene grabaciones de llamadas telefonicas en el ambito de servicios bancarios. El entrenamiento empleo los siguientes hiperparametros: learning rate de 1e-05, batch size de 16 (train y eval), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler constant_with_warmup con 50 pasos de calentamiento, semilla 42 y un total de 500 pasos de entrenamiento (aproximadamente 17,86 epocas). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Las versiones de framework fueron Transformers 4.57.6, PyTorch 2.15.0+cpu, Datasets 3.6.0 y Tokenizers 0.22.2.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles estadounidense, orientado a audio telefonico.
- Transcripcion de conversaciones de dominio bancario y atencion al cliente (dominio MINDS-14).
- Generacion de transcripciones a partir de audio de entrada mediante el pipeline `automatic-speech-recognition` de transformers.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingue limitada al subconjunto en-US; no se documentan otros idiomas.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente bancaria: el modelo esta ajustado especificamente sobre el dominio MINDS-14 en-US, por lo que es adecuado para transcribir grabaciones de call center con vocabulario financiero y condiciones acusticas telefonicas.
- Prototipado rapido de pipelines ASR: con 37,7 millones de parametros y 0,2 GB de pesos, permite validar extremo a extremo un flujo de transcripcion en CPU o GPU de gama baja antes de invertir en modelos mayores.
- Generacion de subtitulos en entornos con recursos limitados: su tamano reducido permite ejecucion en dispositivos edge o en contenedores con poca memoria.
- Investigacion sobre ajuste fino de ASR: sirve como referencia reproducible (hiperparametros, semilla y framework documentados) para estudiar el efecto del fine-tuning sobre modelos tiny.
- Evaluacion comparativa de dominios: util como linea base para medir la mejora que aporta el ajuste fino frente a whisper-tiny original en audio telefonico.
- Filtrado y minado de datos de audio: transcripcion masiva de grabaciones para tareas de etiquetado o busqueda, aceptando el mayor WER a cambio de bajo coste computacional.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| WER (MINDS-14 en-US) | 0,3306 |
| WER Ortho (MINDS-14 en-US) | 0,3442 |
| Loss de evaluacion | 0,6612 |

Evolucion durante el entrenamiento:

| Paso | Epoca | Training loss | Validation loss | WER Ortho | WER |
|---|---|---|---|---|---|
| 125 | 4,46 | 0,186 | 0,5765 | 0,3825 | 0,3477 |
| 250 | 8,93 | 0,0079 | 0,6612 | 0,3442 | 0,3306 |
| 375 | 13,39 | 0,0023 | 0,7207 | 0,3510 | 0,3406 |
| 500 | 17,86 | 0,0015 | 0,7309 | 0,3448 | 0,3359 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; menos de 500 MB en cuantizacion de 8 bits (estimacion a partir de los 37,7 millones de parametros).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos integrados.
- Opciones de despliegue: pipeline de transformers, vLLM (soporte ASR segun version), llama.cpp (soporte Whisper en versiones recientes), ONNX Runtime y endpoints de Hugging Face (el modelo esta marcado como endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano tiny sugiere inferencia en tiempo real en CPU para audio de 30 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | WER (MINDS-14 en-US) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YukiHSun/whisper-tiny-minds14-en-US | 37,7 M | en-US | 0,3306 (declarado) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 37,7 M | multilingue | no disponible | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74,4 M | multilingue | no disponible | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | multilingue | no disponible | Apache 2.0 | Hugging Face |

No se dispone de resultados de WER de los modelos base sobre MINDS-14 en-US en la informacion proporcionada, por lo que la comparacion cuantitativa directa no es posible.

## Limitaciones y advertencias

- WER elevado (0,3306) en terminos absolutos: aproximadamente una de cada tres palabras se transcribe incorrectamente en el conjunto de evaluacion.
- El modelo esta ajustado exclusivamente al subconjunto en-US de MINDS-14; su rendimiento fuera de ese dominio (audio limpio, otros acentos, otros idiomas) es incierto y probablemente peor.
- La model card original esta generada automaticamente y contiene secciones sin completar ("More information needed"), incluida la de usos previstos y limitaciones.
- El autor no documenta sesgos conocidos, riesgo de alucinacion ni evaluaciones fuera del conjunto de validacion.
- El WER declarado no esta verificado (verified: false en el model-index).
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el rendimiento en su dominio concreto.
- No apto para produccion sin una evaluacion previa sobre datos propios, dado el alto WER y la falta de documentacion sobre robustez.
- Al ser un ajuste con muy pocos pasos (500) y un dataset pequeno, existe riesgo de sobreajuste, coherente con la subida del validation loss a partir del paso 250.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YukiHSun/whisper-tiny-minds14-en-US
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
