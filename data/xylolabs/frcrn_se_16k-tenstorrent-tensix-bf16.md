# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K de Alibaba SGLab, empaquetada en bfloat16 para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante la pila TTNN y tt-metal. El modelo original es una red convolucional recurrente de refinamiento de espectro (FRCRN) orientada a supresión de ruido en audio de 16 kHz, que opera sobre el espectro complejo normalizado y devuelve una máscara compleja.

La relevancia de esta publicación es de infraestructura más que algorítmica: permite desplegar un modelo de speech enhancement en hardware NPU de Tenstorrent sin pasar por GPU, con pesos ya plegados y verificados numéricamente frente al checkpoint original. El repositorio ocupa 0,05 GB en la carpeta `bf16/`, lo que sitúa el modelo en la categoría de modelos pequeños de audio, aptos para inferencia en tiempo real en el borde.

No se trata de un modelo de lenguaje: no tiene ventana de contexto textual, no genera texto ni soporta tool calling. Su interfaz es audio-a-audio a nivel de espectrograma, y la implementación consumidora debe aportar el enmarcado, la normalización, la aplicación de la máscara y la síntesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (red convolucional recurrente de refinamiento espectral) sobre espectro complejo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; entrada es espectro complejo `[1, 2, 321, 51]`) |
| Tipos de cuantizacion | bfloat16 (BF16); el repo incluye únicamente la carpeta `bf16/` |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`bf16/model.safetensors`) |
| Modelo base | alibabasglab/FRCRN_SE_16K |
| Relacion con el modelo base | quantized (pesos plegados y almacenados en BF16) |
| Hardware objetivo | Tenstorrent Tensix NPU (Wormhole, Blackhole), pila TTNN / tt-metal |
| Frecuencia de muestreo | 16 kHz |
| Configuracion de analisis | FFT de 640 puntos, hop de 320 muestras |
| Entrada | espectro complejo normalizado `[1, 2, 321, 51]` (real/imag) |
| Salida | máscara compleja `tanh(u1) + tanh(u2)` en el mismo layout real/imag |
| Tamano del repo | 0,05 GB (carpeta `bf16/`) |
| Descargas | 36 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base FRCRN_SE_16K emplea una arquitectura FRCRN: un codificador convolucional que reduce la resolución espectral, un núcleo recurrente que modela dependencias temporales a lo largo de la secuencia de tramas y un decodificador convolucional que reconstruye la máscara de refinamiento. La salida no es audio directamente, sino una máscara compleja calculada como `tanh(u1) + tanh(u2)` sobre las dos ramas de salida, que la implementación consumidora multiplica por el espectro de entrada antes de la síntesis.

Esta versión de Xylolabs no reentrena el modelo: pliega los pesos del checkpoint original y los almacena en BF16 para su uso en Tensix. La model card reporta una comparación numérica frente al modelo original en CPU: SNR de máscara y de espectro mejorado de 27,87 / 39,12 dB sobre espectros normalizados retenidos, y 17,46 / 17,66 dB sobre espectros sintéticos. No se documentan detalles del dataset de entrenamiento original, número de tokens de audio, ni si hubo etapas de ajuste fino con criterios perceptuales.

No hay innovaciones de decodificación (decodificación especulativa, atención lineal, etc.) porque el modelo no es autorregresivo ni basado en transformer. La innovación de esta release es de despliegue: pesos plegados, formato BF16 y compatibilidad con tt-metal.

## Capacidades

- Supresión de ruido y mejora de voz en audio de 16 kHz a nivel de espectrograma.
- Estimación de máscara compleja (parte real e imaginaria) sobre espectro normalizado.
- Procesamiento de audio en tiempo real o por lotes, siempre que el consumidor gestione el enmarcado (FFT de 640 puntos, hop de 320).
- Ejecución en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües en el sentido textual; el procesamiento es independiente del idioma del habla.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- **Llamadas VoIP y videoconferencia**: el modelo limpia la señal de micrófono antes de codificarla, con un coste computacional bajo (0,05 GB de pesos) que permite ejecutarlo en el borde o en servidores de medios sin GPU dedicada.
- **Preprocesado para ASR**: aplicar la máscara estimada antes de enviar el audio a un sistema de reconocimiento de voz reduce la tasa de error en entornos ruidosos; el modelo actúa como etapa de front-end independiente del motor ASR.
- **Grabación en dispositivos IoT y wearables**: al caber en NPU de bajo consumo como Tensix, se puede integrar en dispositivos de captura de audio que filtran ruido ambiental antes de almacenar o transmitir.
- **Atención al cliente con audio pregrabado**: limpieza por lotes de grabaciones de call center antes de su transcripción y análisis, aprovechando que el modelo procesa espectros de forma determinista y sin coste de contexto.
- **Producción de podcast y contenido**: reducción de ruido de fondo en pistas de voz grabadas en entornos domésticos, con control total sobre el enmarcado y la reconstrucción al ser una librería de pesos y no un pipeline cerrado.
- **Evaluación de hardware Tenstorrent**: el repositorio sirve como caso de prueba para validar la pila TTNN y tt-metal con un modelo de audio pequeño y con métricas numéricas de referencia publicadas (27,87 / 39,12 dB en espectros retenidos).
- **Prototipado de pipelines de audio**: al exponer los tensores en safetensors, se puede inspeccionar y modificar el flujo (normalización, aplicación de máscara, síntesis) sin depender de un framework de inferencia concreto.

## Benchmarks y rendimiento

La model card solo publica comparaciones numéricas frente al modelo original en CPU, no benchmarks estándar de speech enhancement (PESQ, STOI, SI-SDR) ni comparativas con otros modelos.

| Metrica | Valor |
|---|---|
| SNR de máscara / espectro mejorado, espectros normalizados retenidos (vs. original en CPU) | 27,87 / 39,12 dB |
| SNR de máscara / espectro mejorado, espectros sintéticos (vs. original en CPU) | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks estandar (PESQ, STOI, SI-SDR, MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica en el sentido habitual; los pesos ocupan 0,05 GB en BF16. En GPU convencional, la inferencia cabría en cualquier GPU con más de 1 GB de memoria, incluidas integradas.
- **GPU recomendadas**: no es el objetivo del repositorio; el hardware previsto son NPU Tenstorrent Tensix (Wormhole, Blackhole). Para ejecución en CPU/GPU sería necesario portar los pesos desde el formato Tensix al framework correspondiente.
- **Consumer GPU**: sí cabría en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) si se convierte el checkpoint, dado el tamaño reducido.
- **Opciones de despliegue**: TTNN y tt-metal sobre Tenstorrent; la model card indica que la implementación consumidora debe aportar enmarcado, normalización, aplicación de máscara y síntesis. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de audio de este tipo).
- **Latencia y throughput**: no disponibles. La ventana de análisis (FFT 640, hop 320 a 16 kHz) implica tramas de 40 ms con solapamiento del 50 %, pero no se publican cifras de latencia en Tensix.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16 | Mejora de voz (FRCRN) en BF16 para Tensix | no disponible (repo 0,05 GB) | Espectro complejo `[1, 2, 321, 51]`, 16 kHz | Apache-2.0 | Hugging Face, 36 descargas |
| alibabasglab/FRCRN_SE_16K | Mejora de voz (FRCRN) original | no disponible | Espectro complejo, 16 kHz | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos de supresión de ruido (p. ej. Demucs, DeepFilterNet) | Mejora de voz / separación | no disponible en la información proporcionada | Audio 16-48 kHz | variable | Hugging Face / GitHub |

La comparativa con alternativas concretas no está disponible en la información proporcionada; los únicos datos contrastables son los del modelo base, del que esta release es una conversión cuantizada a BF16 para Tensix.

## Limitaciones y advertencias

- **No es un modelo de lenguaje**: no genera texto, no razona y no soporta tool calling; cualquier ficha que lo trate como LLM sería incorrecta.
- **Dependencia de la implementación consumidora**: el repositorio solo contiene pesos; sin el código de enmarcado, normalización, aplicación de máscara y síntesis, el modelo no produce audio utilizable.
- **Específico de hardware**: los pesos están plegados para Tensix; usarlos en GPU o CPU requiere conversión y validación adicional.
- **Riesgo de artefactos de audio**: como todo modelo de máscara espectral, puede introducir distorsión o atenuación excesiva en segmentos con voz débil o ruido no estacionario; no se publican métricas perceptuales (PESQ, STOI) que cuantifiquen este riesgo.
- **Sesgos**: no disponibles; el modelo base no documenta sesgos por idioma, acento o tipo de ruido en la información proporcionada.
- **Licencia**: Apache-2.0 permite uso comercial, pero el `NOTICE` debe conservarse y se debe citar el repositorio original `alibabasglab/FRCRN_SE_16K`.
- **Marca**: proyecto comunitario independiente; no está afiliado ni respaldado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- **Cambio de nombre**: el 27 de noviembre de 2026 el repositorio se renombró desde `FRCRN_SE_16K-Tenstorrent-Tensix-BF16` a `FRCRN_SE_16K-Tenstorrent-Tensix`; los enlaces antiguos pueden fallar.
- **Advertencia de conteo de parámetros**: el recuento de parámetros del repositorio no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/frcrn_se_16k-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio de conversión (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
