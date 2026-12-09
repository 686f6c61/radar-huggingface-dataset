# paxalabs/paxa-poopeyasr-50m

## Resumen

Paxa PoopeyASR-50M es un modelo de reconocimiento automatico del habla (ASR) desarrollado por paxalabs, especializado en tailandes e ingles con soporte para cambio de codigo (code-switching) entre ambos idiomas. Con 50.531.787 parametros, esta disenado para transcripcion de voz a texto en entornos con recursos limitados, incluyendo inferencia en CPU y dispositivos on-device, lo que lo hace adecuado para aplicaciones en tiempo real donde el coste computacional es critico.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) y ha sido entrenado mediante destilacion de conocimiento (knowledge distillation), lo que le permite alcanzar un rendimiento competitivo con un numero de parametros muy reducido. Soporta funcionalidades avanzadas como marcas de tiempo a nivel de palabra (word timestamps), refuerzo de palabras clave (word boost / hotwords), streaming en tiempo real y generacion de subtitulos, capacidades poco habituales en modelos de este tamano.

La relevancia actual del modelo radica en su enfoque hacia el tailandes, un idioma con cobertura limitada en el ecosistema ASR open source, y en su capacidad de operar en CPU con un consumo de recursos minimo. La licencia CC-BY-SA 4.0 permite uso comercial con atribucion y compartir bajo la misma licencia, aunque el acceso al modelo esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) |
| Parametros totales | 50.531.787 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tailandes (th), ingles (en), cambio de codigo th-en, isan |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura CTC, un enfoque clasico para ASR que permite alineamiento directo entre senal acustica y secuencia de caracteres sin necesidad de un modelo de lenguaje externo en la decodificacion. Con 50,5 millones de parametros, se situa en la categoria de modelos ultraligeros, disenados para inferencia de baja latencia en CPU y dispositivos edge. El entrenamiento se realizo mediante destilacion de conocimiento, tecnica que permite a un modelo pequeno aprender de las representaciones de un modelo mayor, mejorando la precision sin incrementar el coste computacional.

El modelo esta optimizado para escenarios de cambio de codigo tailandes-ingles, un fenomeno frecuente en contextos urbanos de Tailandia, y tambien soporta isan (una variedad regional del tailandes). Incorpora capacidades de streaming para transcripcion en tiempo real y generacion de marcas de tiempo a nivel de palabra, lo que facilita la alineacion con subtitulos y la sincronizacion en aplicaciones de video. El refuerzo de palabras clave (word boost) permite sesgar la decodificacion hacia vocabulario especifico, util en dominios tecnicos o nombres propios. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Reconocimiento automatico del habla (ASR) para tailandes e ingles, con soporte de cambio de codigo entre ambos.
- Transcripcion de isan, variedad regional del tailandes.
- Generacion de marcas de tiempo a nivel de palabra (word timestamps).
- Refuerzo de palabras clave (word boost / hotwords) para sesgar la decodificacion hacia vocabulario especifico.
- Streaming en tiempo real para transcripcion continua.
- Generacion de subtitulos alineados temporalmente.
- Inferencia en CPU y dispositivos on-device.
- No se ha documentado soporte de tool calling ni capacidades de agente.
- No se ha documentado soporte de vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado automatico de video en tailandes: el modelo genera marcas de tiempo a nivel de palabra, lo que permite crear subtitulos sincronizados para plataformas de video, con soporte de streaming para emisiones en directo.
- Transcripcion de reuniones en entornos con microfono cercano: con un CER de 16,58 en reuniones con microfono cercano, es adecuado para actas automaticas en salas de conferencias donde la calidad de captura es buena.
- Atencion al cliente en tailandes: la transcripcion de llamadas en tiempo real permite alimentar sistemas de analisis de sentimiento o busqueda en registros de voz, con la ventaja de operar en CPU sin GPU dedicada.
- Aplicaciones moviles de dictado: al ser un modelo de 50M de parametros, cabe en dispositivos moviles y permite dictado offline en tailandes e ingles sin conexion a la nube.
- Transcripcion de contenido audiovisual con cambio de codigo: el soporte de code-switching th-en lo hace util para podcasts o programas donde los hablantes alternan entre tailandes e ingles.
- Sistemas de busqueda por voz en kioscos o terminales: la inferencia en CPU y el bajo consumo de recursos permiten desplegar reconocimiento de voz en hardware embebido para consultas puntuales.
- Generacion de actas para medios de comunicacion: la combinacion de streaming y word timestamps facilita la indexacion y busqueda de fragmentos en archivos de audio de programas de television (CER de 5,28 en TVSpeech).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Thai ASR Leaderboard (clips completos) | CER ponderado (indice) | 13,33 |
| Thai ASR Leaderboard (streaming) | CER ponderado (indice) | 13,84 |
| FLEURS Thai | CER | 7,27 |
| Isan | CER | 5,49 |
| TVSpeech | CER | 5,28 |
| GigaSpeech 2 Thai | CER | 10,29 |
| Reuniones, microfono cercano | CER | 16,58 |
| Reuniones, microfono lejano | CER | 45,45 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (50,5M de parametros); en la practica puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1060 o superior) puede acelerar la inferencia, aunque el modelo esta optimizado para CPU.
- Cabe en cualquier GPU consumer y en dispositivos moviles; el tamano del repo es de 0,4 GB.
- Opciones de despliegue: PyTorch nativo; no se ha documentado soporte explicito para vLLM, llama.cpp, Ollama o TGI (son frameworks orientados a modelos de lenguaje, no a ASR CTC).
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno orientado a streaming y CPU sugiere latencia baja, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La comparativa con alternativas ASR para tailandes (como modelos de OpenAI Whisper o variantes especializadas) no puede establecerse con datos verificables a partir de la informacion disponible.

## Limitaciones y advertencias

- El rendimiento degrada significativamente en reuniones con microfono lejano (CER de 45,45), por lo que no es adecuado para captura a distancia sin procesamiento adicional.
- El CER en el leaderboard tailandes (13,33) indica un margen de error no despreciable para produccion; se recomienda validacion en el dominio especifico antes de desplegar.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false); deben tomarse como orientativos.
- La licencia CC-BY-SA 4.0 exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- El acceso al modelo esta restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- No se ha documentado el comportamiento del modelo con acentos regionales distintos del isan ni con ruido de fondo intenso.
- Riesgo de alucinacion en la transcripcion de segmentos con silencio o ruido, comun en modelos CTC; se recomienda umbral de confianza.
- No se dispone de informacion sobre sesgos demograficos o de genero en el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paper de referencia (arXiv): https://arxiv.org/abs/2612.05198
