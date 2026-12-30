# Thox-ai/ThoxLlama-3B

## Resumen

ThoxLlama-3B es un ajuste fino mediante LoRA de rango 16 sobre meta-llama/Llama-3.2-3B-Instruct, desarrollado por THOX.ai para su gama de dispositivos locales (ThoxMini, ThoxClip y ThoxKey). El modelo se distribuye como adaptador PEFT en safetensors junto con un GGUF cuantizado en Q4_K_M de 2,02 GB, convertible directamente a Ollama, y esta disenado para inferencia local-first en hardware modesto como el SoC Allwinner A733 con 12 GB de RAM.

El problema que resuelve es la ejecucion de un asistente conversacional con soporte de tool calling en dispositivos con recursos limitados, con respuestas cortas y un contexto configurado de 32.768 tokens en el paquete GGUF. La model card publica una evaluacion comparativa frente al modelo base con resultados mixtos: mejora la tasa de llamadas nativas a herramientas (94,5% frente a 87,7%) y reduce medianamente la longitud de las respuestas, pero empeora la precision en GSM8K (59,3% frente a 70,0%), MATH L1-4 (50,0% frente a 66,0%) y ARC-Challenge (65,3% frente a 70,0%). El autor recomienda explicitamente el modelo base para matematicas, razonamiento general y llamadas exactas a herramientas.

El repositorio acumula 513 descargas y 0 likes desde su publicacion en julio de 2026, con licencia llama3.2 heredada del modelo base. Solo declara ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), con adaptador LoRA de rango 16 sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo es de PEFT y no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el paquete Ollama/GGUF) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado, 2,02 GB); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License, heredada de meta-llama/Llama-3.2-3B-Instruct) |
| Formato de pesos | Safetensors (adaptador PEFT, 97 MB) y GGUF Q4_K_M (2,02 GB) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Biblioteca | PEFT (con conversion a GGUF para llama.cpp/Ollama) |
| Tamano del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

ThoxLlama-3B parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de Meta con atencion a escala por grupos (GQA), entrenado desde cero para generacion de texto. Sobre ese modelo se aplica un ajuste fino supervisado (SFT) con un adaptador LoRA de rango 16. El corpus de entrenamiento es propio de THOX: 1.565 ejemplos de instrucciones autorados por la compania, orientados a configurar el estilo de respuesta del asistente para la gama ThoxMini.

No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La innovacion principal del repositorio no es arquitectonica sino de empaquetado y despliegue: el adaptador y el GGUF cuantizado Q4_K_M se distribuyen en el mismo repositorio, y se publican mediciones de RAM pico en hardware concreto (5.980 MB en Allwinner A733 con 12 GB) y hashes SHA256 de cada fichero. El ajuste optimiza respuestas cortas (mediana de 7 tokens en ARC-Challenge frente a 62 del base), lo que reduce el coste de generacion en dispositivos con poca memoria y poco ancho de banda.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con contexto de hasta 32.768 tokens.
- Tool calling y function calling nativo: el modelo emite llamadas a herramientas el 94,5% de las veces que se le ofrecen, aunque el match exacto de argumentos se queda en el 29,5%.
- Estilo asistente conciso, con respuestas deliberadamente cortas respecto al modelo base.
- Razonamiento matematico y cientifico basico, aunque con precision inferior a la del modelo base.
- Ejecucion local en dispositivos embebidos mediante llama.cpp y Ollama.
- Capacidades multilingues: practicamente nulas; solo declara ingles.
- No dispone de vision, audio, modo thinking ni capacidades de agente complejas documentadas.

## Casos de uso

- Asistente de voz embebido en dispositivos ThoxClip/ThoxMini: el modelo cabe en 2,02 GB en Q4_K_M con un pico de RAM medido de 5.980 MB, lo que permite ejecutarlo sobre el SoC Allwinner A733 sin acelerador dedicado y mantener respuestas breves (mediana de 7 a 166 tokens), ideales para sintesis de voz posterior.
- Asistente conversacional en el hogar sobre Ollama: despliegue con `ollama run Thox-ai/thoxllama-3b` y un prompt de persona propio, valido para consultas cotidianas y de domotica con respuestas cortas.
- Ejecucion de comandos con herramientas sencillas (encender luces, temporizadores, consultas de estado) siempre que las funciones sean simples y el riesgo de argumentos imprecisos sea aceptable: la tasa de realizacion de llamada es del 94,5%, pero no debe usarse donde un argumento mal formado sea critico.
- Resumenes y respuestas rapidas en entornos offline o con requisitos de privacidad estrictos (local-first): al ejecutarse en local, los datos no salen del dispositivo.
- Prototipado de asistentes de voz o chat para aplicaciones embebidas que necesiten un modelo pequeno y con ventana de contexto larga (32.768 tokens) para mantener historiales extensos sin recortar.
- Evaluacion y comparacion de tecnicas de destilacion por LoRA en dispositivos: el repositorio sirve como referencia reproducible para medir el compromiso entre tasa de uso de herramientas y precision tras un SFT corto (1.565 ejemplos).

## Benchmarks y rendimiento

Evaluacion estandar de THOX con el modelo Ollama Q4_K_M, 150 elementos por conjunto, ollama 0.40.26, sin modo thinking y semilla por item (medicion del 29-12-2026).

| Prueba | Base (Llama-3.2-3B-Instruct) | ThoxLlama-3B |
|---|---|---|
| Precision GSM8K | 70,0% | 59,3% |
| Precision MATH niveles 1-4 | 66,0% | 50,0% |
| Precision ARC-Challenge | 70,0% | 65,3% |
| Llamadas a herramientas: llamada nativa realizada | 87,7% | 94,5% |
| Llamadas a herramientas: coincidencia exacta | 37,7% | 29,5% |
| No llamar cuando ninguna herramienta aplica | 52,0% | 33,0% |
| Mediana de tokens de respuesta en GSM8K | 161 | 103 |
| Mediana de tokens de respuesta en MATH | 240 | 166 |
| Mediana de tokens de respuesta en ARC | 62 | 7 |

El propio autor senala que el modelo rinde por debajo del base en GSM8K, MATH, ARC-Challenge, coincidencia exacta de llamadas y capacidad de abstenerse de llamar cuando no hay herramienta aplicable. No hay resultados publicados del control de hechos propios de THOX.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,02 GB de fichero en Q4_K_M; pico de RAM medido de 5.980 MB con contexto de 32.768 tokens.
- El adaptador PEFT en safetensors pesa 97 MB y requiere el modelo base Llama-3.2-3B-Instruct completo para cargarse, por lo que el coste real de despliegue es el del modelo base en bf16/fp16 (unos 6-8 GB en GPU) salvo que se use la conversion GGUF.
- GPU recomendadas: no se publican datos de latencia o throughput en GPU. Cualquier GPU consumidora con 4-6 GB de VRAM puede cargar el GGUF Q4_K_M; para bf16 completo se necesitan al menos 8 GB.
- Despliegue: Ollama (probado con 0.40.26), llama.cpp, o cualquier runtime compatible con GGUF; para PEFT, bibliotecas Hugging Face con el modelo base.
- Hardware medido: Apple M4 Pro Mac para la evaluacion; Allwinner A733 con 12 GB de RAM para el dispositivo ThoxMini/ThoxClip; host PC con 8 GB asumidos para ThoxKey.
- Latencia y throughput: no disponibles de forma numerica; solo se documenta que las respuestas son mas cortas que en el modelo base, lo que reduce el tiempo de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Valor diferencial |
|---|---|---|---|---|
| ThoxLlama-3B | 3B (base) + LoRA r16 | 32.768 | llama3.2 | Asistente conciso para dispositivos THOX; peor precision pero mas llamadas a herramientas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K en el modelo original | llama3.2 | Mejor GSM8K (70%), MATH (66%) y ARC (70%); todo el contexto original |
| ThoxMini-Phi4Mini | No disponible | No disponible | No disponible | Flagshio de THOX para el mismo nivel, segun la model card |

El modelo base gana en razonamiento y abstención; ThoxLlama-3B solo mejora en la tasa de emision de llamadas a herramientas y en brevedad de las respuestas. No hay datos publicados para comparar con otros ajustes comunitarios.

## Limitaciones y advertencias

- Rinde por debajo del modelo base en GSM8K (-10,7 puntos), MATH (-16 puntos) y ARC-Challenge (-4,7 puntos); no se recomienda para matematicas ni razonamiento general.
- Tasa de abstención en llamadas a herramientas muy baja: solo se abstiene el 33% de las veces cuando ninguna herramienta aplica, frente al 52% del base, lo que aumenta el riesgo de invocar funciones inapropiadas.
- Coincidencia exacta de llamadas a herramientas del 29,5%: los argumentos generados suelen ser incorrectos, aunque la llamada se realice.
- Entrenamiento sobre solo 1.565 ejemplos: riesgo de sobreajuste al estilo de THOX y de olvido de capacidades del modelo base.
- Solo soporta ingles; cualquier consulta en castellano u otros idiomas degrada el comportamiento.
- La licencia llama3.2 impone restricciones de uso comercial (incluido el requisito de licencia y la politica de uso aceptable de Meta); cualquier uso en produccion debe revisarse.
- Los resultados de la evaluacion se basan en conjuntos de 150 elementos con margen de error de ±4 puntos (y ±7 en conjuntos de 50), por lo que las diferencias pequenas deben tratarse como empates.
- El recuento de parametros del repositorio no esta verificado y corresponde al adaptador, no al modelo completo.
- No hay mediciones de latencia, throughput ni seguridad (toxicidad, sesgo) publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxLlama-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paquete Ollama: `ollama run Thox-ai/thoxllama-3b`
- Imagen de cabecera: https://huggingface.co/Thox-ai/ThoxLlama-3B/resolve/main/hero-thoxmini.png
- Graficas de evaluacion: https://huggingface.co/Thox-ai/ThoxLlama-3B/resolve/main/assets/thoxllama-3b-accuracy.svg, .../thoxllama-3b-tools.svg, .../thoxllama-3b-tokens.svg, .../thoxllama-3b-stack.svg, .../devices.svg
