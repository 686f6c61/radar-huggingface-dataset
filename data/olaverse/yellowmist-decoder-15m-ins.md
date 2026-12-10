# olaverse/YellowMIST-Decoder-15M-INS

## Resumen

YellowMIST-Decoder-15M-INS es un modelo de lenguaje base de tipo decoder causal, extremadamente pequeno (15,1 millones de parametros), desarrollado por Olaverse y publicado bajo licencia Apache-2.0. Forma parte de la familia YellowMIST Decoder, un conjunto de modelos diminutos pensados para ser afinados y desplegados en dispositivos (on-device) en tareas de generacion corta: traduccion, autocompletado, sugerencia de siguiente palabra y reescritura de texto breve. Esta variante concreta cubre seis lenguas del sur de la India escritas en scripts indicos: kannada, malayalam, cingales, tamil, tulu y telugu.

El modelo emplea la arquitectura Dew en su preset `dew-1-hybrid`, una combinacion hibrida de capas Gated DeltaNet (memoria de tamano fijo que procesa el texto de izquierda a derecha) y capas de atencion clasica, con bloques feed-forward SwiGLU densos en cada capa. Cuenta con 6 capas, tamano oculto de 320 y una ventana de contexto de 512 tokens durante el entrenamiento. Incorpora un tokenizador BPE propio de 16.384 tokens con un token de etiqueta de idioma que precede a cada texto.

Su relevancia radica en su enfoque de eficiencia extrema: 61 MB en fp32, entrenado con 4,5 mil millones de tokens y disenado explicitamente para ejecutarse en hardware modesto. No es un modelo de chat ni de instrucciones, sino una base para afinar. Su interes tecnico esta en la combinacion de capas DeltaNet con atencion y en su cobertura de lenguas de bajos recursos, un nicho poco atendido por los modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew, preset `dew-1-hybrid`: 6 capas `GGAGGA` (4 Gated DeltaNet + 2 atencion), SwiGLU denso por capa |
| Parametros totales | 15.147.112 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor indica 61 MB en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | kan (kannada), mal (malayalam), sin (cingales), tam (tamil), tcy (tulu), tel (telugu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, paquete `dew`) |

## Arquitectura y entrenamiento

La arquitectura Dew en su preset `dew-1-hybrid` combina cuatro capas causales de Gated DeltaNet con dos capas de atencion, intercaladas segun el patron `GGAGGA`. Las capas Gated DeltaNet implementan una memoria de tamano fijo que lee el texto de izquierda a derecha, inspiradas en el trabajo de Yang, Kautz y Hatamizadeh "Gated Delta Networks: Improving Mamba2 with Delta Rule" (2024, arXiv:2412.06464). El entrenamiento utiliza los kernels de flash-linear-attention en GPU. Cada capa incorpora un bloque feed-forward SwiGLU denso. El tamano oculto es de 320 y la ventana de contexto de entrenamiento es de 512 tokens. El tokenizador es un BPE de 16.384 tokens entrenado sobre texto del grupo linguistico, con un token de etiqueta de idioma (`<|lang:xxx_Xxxx|>`) que ocupa la primera posicion de cada texto.

El entrenamiento sigue el objetivo clasico de prediccion del siguiente token sobre texto web y de chat del corpus YellowMIST, filtrado por licencia. Se utilizaron 4,5 mil millones de tokens en 68.230 pasos de 128 x 512 tokens. Las lenguas con menos recursos se repiten como maximo cuatro veces. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras fases de alineacion; se trata de un modelo base puro.

## Capacidades

- Generacion de texto autoregresiva (prediccion del siguiente token) en seis lenguas indicas del sur.
- Base para afinado en tareas de traduccion, autocompletado, sugerencia de siguiente palabra y reescritura de texto corto.
- Soporte multilingue limitado al grupo de scripts indicos del sur, con token de etiqueta de idioma por lengua.
- Sugerencia de siguiente palabra con umbral de confianza (tarea de "keystrokes saved" medida por el autor).
- No soporta tool calling ni function calling de forma nativa (modelo base sin instrucciones).
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- No dispone de capacidades de vision ni audio.
- No dispone de modo de razonamiento (thinking mode) explicito.

## Casos de uso

- Autocompletado en teclados moviles: dado que el modelo ocupa 61 MB en fp32 y predice el siguiente token, puede integrarse en teclados de Android o iOS para sugerir la siguiente palabra en tamil, telugu o malayalam, ahorrando pulsaciones (el autor mide entre 1,9 % y 4,1 % de pulsaciones ahorradas en la base sin afinar).
- Sugerencia de siguiente palabra en editores de texto: el modelo puede ejecutarse localmente y ofrecer completados en tiempo real sin conexion, adecuado para aplicaciones de escritura en lenguas indicas.
- Traduccion de frases cortas tras afinado: siguiendo la receta del autor (entrada, separador, salida, perdida solo en la salida), puede afinarse para traduccion entre lenguas del grupo o hacia el ingles en dispositivos sin GPU.
- Reescritura de textos breves: mensajes, notificaciones o SMS pueden reformularse localmente tras un afinado especifico, manteniendo la privacidad al no enviar datos a la nube.
- Prototipado e investigacion en lenguas de bajos recursos: sirve como base ligera para experimentar con tecnicas de afinado en tamil, kannada, malayalam, cingales, telugu y tulu, lenguas con poca cobertura en modelos grandes.
- Filtrado o clasificacion ligera de texto: tras afinado, puede emplearse para tareas de puntuacion o deteccion de texto mal formado en pipelines de bajo coste energetico.
- Educacion y accesibilidad: aplicaciones de aprendizaje de escritura indicas que ofrezcan sugerencias de palabras en tiempo real en dispositivos de gama baja.

## Benchmarks y rendimiento

El autor publica resultados de bits por caracter (bits per character, BPC) sobre documentos reservados de hosts web no vistos durante el entrenamiento, y de pulsaciones ahorradas (keystrokes saved) al final del entrenamiento. La mediana de BPC es de 1,512 sobre cinco lenguas.

| Idioma | bits por caracter | pulsaciones ahorradas % | tokens de entrenamiento |
|---|---|---|---|
| `tam_Taml` | 1,446 | 4,1 | 970M |
| `mal_Mlym` | 1,472 | 3,2 | 893M |
| `tel_Telu` | 1,512 | 2,0 | 863M |
| `kan_Knda` | 1,721 | 1,9 | 870M |
| `sin_Sinh` | 1,677 | 2,6 | 868M |
| `tcy_Knda` | – | – | 8M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que los bits por caracter comparan modelos dentro de un mismo idioma, no entre idiomas, porque los scripts difieren en la cantidad de informacion por caracter.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (61 MB de pesos mas activaciones y cache); en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en cualquier GPU consumer y en la mayoria de CPUs modernas.
- Opciones de despliegue: transformers con el paquete `dew` (incluido en el repo o via `pip install dew-lm`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (15M parametros) se espera latencia de milisegundos en CPU y GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria (modelos base multilingues de menos de 50M de parametros orientados a lenguas indicas). A continuacion se indican alternativas conceptuales, sin datos de rendimiento verificados:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| YellowMIST-Decoder-15M-INS | 15,1M | 512 | Apache-2.0 | Base, 6 lenguas indicas del sur, arquitectura hibrida DeltaNet/atencion |
| Modelos base tipo GPT-2 small | ~124M | 1024 | MIT | Mayor tamano, no especializado en lenguas indicas |
| Modelos multilingues pequenos tipo distilBERT (encoder) | ~66M | 512 | Apache-2.0 | No es decoder causal; no comparable en generacion |

No disponible para una comparativa cuantitativa rigurosa con datos de benchmarks.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat ni de instrucciones: requiere afinado para cualquier tarea practica.
- Con 15M de parametros compartidos entre seis lenguas, el conocimiento de las lenguas con mas texto en linea es mucho mayor que el de las pequenas; el autor recomienda afinar en una o dos lenguas para mejorar las de bajos recursos.
- El tulu (`tcy_Knda`) solo dispone de 8M tokens de entrenamiento y no tiene resultados de bits por caracter publicados.
- Riesgo de alucinacion y de generar texto incoherente, especialmente en las lenguas con menos datos y fuera de la ventana de 512 tokens.
- Ventana de contexto muy limitada (512 tokens): no apta para documentos largos ni conversaciones multi-turno extensas.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma nativa.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad del modelo en produccion sin afinado previo.
- No se documentan sesgos especificos, pero al entrenarse sobre texto web puede heredar sesgos de las fuentes; no hay evaluacion de sesgos publicada.
- El modelo depende del paquete `dew` para registrar la arquitectura en transformers; no es compatible directamente con ecosistemas que no lo incluyan.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-INS
- Repositorio de la arquitectura Dew: https://github.com/Olaverse-Labs/dew
- Paper de Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Paquete pip `dew-lm`: no disponible como enlace directo en la informacion proporcionada (instalable via `pip install dew-lm`)
