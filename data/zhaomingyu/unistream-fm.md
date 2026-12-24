# zhaomingyu/unistream-fm

## Resumen

UniStream-FM es un codec neuronal de audio universal en tiempo real desarrollado por el usuario zhaomingyu, presentado como una contribución a Interspeech 2026. Su propuesta central es unificar el procesado de voz, música y sonido ambiental en un único modelo causal capaz de operar en streaming full-duplex a 48 kHz, algo que habitualmente requiere codecs especializados por dominio.

La innovación técnica principal es MAMoE-RVQ, un cuantizador de residuos vectoriales (RVQ) que incorpora enrutamiento de mezcla de expertos sensible a la modalidad: según el tipo de audio detectado, selecciona expertos y codebooks distintos. Se combina con flow matching condicional causal con 1, 2 o 4 pasos de inferencia, lo que permite ajustar el compromiso entre calidad y latencia.

El repositorio pesa 28,8 GB y contiene código de entrenamiento e inferencia (PyTorch), configuración y scripts, pero no se han publicado pesos preentrenados en formato safetensors ni GGUF, ni resultados de benchmarks en la información disponible. El modelo está entrenado sobre LibriLight (voz), MTG-Jamendo (música) y FSD50K (audio ambiental), con LibriSpeech como conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal con encoder y decoder CNN causales, cuantizador MAMoE-RVQ (8 capas Split RVQ: 1 semántica + 7 acústicas MoE) y flow matching condicional causal |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE en el cuantizador, pero sin cifra de parámetros activos publicada) |
| Longitud de contexto | no disponible (audio en streaming; tasa de trama de 150 Hz con stride 320 a 48 kHz) |
| Tipos de cuantizacion | RVQ de 8 capas con codebooks de 1024 entradas y 4 expertos; cuantizaciones de pesos del modelo (FP16/BF16/INT8/GGUF) no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (solo checkpoints PyTorch .pt generados por el propio entrenamiento) |

## Arquitectura y entrenamiento

UniStream-FM sigue un esquema de autoencoder neural de audio. El encoder y el decoder son redes convolucionales causales, lo que garantiza que la reconstrucción en cada instante dependa exclusivamente de muestras pasadas y presentes, requisito para inferencia en streaming sin look-ahead. La compresión pasa por un cuantizador Split RVQ de 8 capas: la primera es semántica y las siete restantes son acústicas y emplean MAMoE-RVQ, donde un router de mezcla de expertos asigna cada trama a uno de cuatro expertos con codebooks de 1024 entradas según la modalidad del audio (voz, música o ambiente).

La generación de la señal latente recurre a flow matching condicional causal con 1, 2 o 4 pasos de integración, reduciendo el coste iterativo frente a procesos de difusión de decenas de pasos. El entrenamiento se hizo en BF16 con precisión mixta y DDP (un nodo de 8 GPU o 4 nodos y 32 GPU según los scripts). Los datos son LibriLight (577 a 60 000 horas de voz, dominio público), MTG-Jamendo (~2 000 horas de música, CC y CC-NC), FSD50K (~100 horas de audio ambiental, CC-BY) y LibriSpeech (~100 horas) para evaluación. La ficha no detalla el número total de tokens de audio, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Compresión y reconstrucción de audio a 48 kHz en streaming causal, con trama de 150 Hz (stride 320).
- Procesado unificado de voz, música y audio ambiental en un solo modelo mediante el enrutamiento MAMoE-RVQ.
- Modo full-duplex en tiempo real y soporte de inferencia por pasos configurables (1, 2 o 4) en el flow matching.
- Extracción de tokens latentes de 8 capas (1 semántica y 7 acústicas) apta para pipelines de compresión y generación de audio.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo: es un modelo de dominio audio.

## Casos de uso

- Codecs de baja tasa de bits para llamadas VoIP: el flujo causal y la resolución de trama de 150 Hz permiten codificar voz en el cliente con latencia de milisegundos, y el experto semántico de MAMoE-RVQ reduce artefactos en voz frente a codecs genéricos.
- Plataformas de streaming musical: el modelo trata música de forma nativa sin cambiar de codec, con la opción de 4 pasos de flow matching para máxima calidad o 1 paso en escenarios con ancho de banda limitado.
- Asistentes de voz en tiempo real: al ser full-duplex y causal, puede integrarse en bucles de conversación manos libres donde la latencia extremo a extremo debe mantenerse baja, evitando buffers de look-ahead.
- Indexación y búsqueda multimodal de audio: los tokens de la capa semántica sirven como representación compacta para búsqueda por similitud en catálogos de podcasts, música y archivos ambientales.
- Monitorización acústica en entornos industriales o urbanos: la modalidad ambiental cubre ruido de fondo con FSD50K, y los tokens cuantizados permiten transmisión y archivo de largas grabaciones a bajo coste.
- Plataformas de contenido UGC: un único codec reduce costes de almacenamiento y transcodificación, al no requerir caminos separados para contenido musical y hablado de un creador.
- Generación de audio condicionada en investigación: el flow matching con distintos pasos sirve como base para modelos generativos de audio que necesitan representaciones latentes causales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no se publica el número de parámetros del encoder, decoder ni cuantizador, por lo que no puede estimarse. El repo de 28,8 GB corresponde principalmente a código y checkpoints de entrenamiento, no a pesos finales del modelo.
- GPU recomendadas: el autor proporciona scripts para entrenamiento en 8 GPU en un nodo y en 4 nodos con 32 GPU; en inferencia no se especifica hardware.
- GPU consumer: no determinable a partir de los datos disponibles.
- Despliegue: los scripts de inferencia son PyTorch puro (`inference.py` con `--mode reconstruct` y `--steps`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuración de 1 paso de flow matching cuantifica parcialmente el coste pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia de muestreo | Tren de cuantizadores | Modo streaming | Licencia | Pesos publicados |
|---|---|---|---|---|---|---|
| UniStream-FM | Codec neuronal causal | 48 kHz | 8 capas Split RVQ con MAMoE y flow matching | Sí, causal | no disponible | no disponible |
| Encodec (Meta) | Codec neuronal | 24 / 48 kHz | RVQ conv. estándar | Parcial (no estrictamente causal en su configuración por defecto) | MIT (código), CC-BY-NC-4.0 (pesos) | Sí |
| SoundStream (Google) | Codec neuronal | 24 kHz | RVQ | Parcial | Investigación | No oficiales |
| Descript Audio Codec | Codec neuronal | 44,1 kHz | RVQ | Orientado a compresión offline | MIT (código y pesos) | Sí |

Nota: estas alternativas se listan como referencia general del tipo de modelo; la ficha de UniStream-FM no ofrece tampoco números comparativos medidos.

## Limitaciones y advertencias

- Ausencia de pesos publicados en la información disponible: el repositorio solo aporta código y scripts, por lo que no es posible ejecutar el modelo sin entrenarlo.
- Licencia no declarada: no puede deducirse si el uso comercial del código o de futuros pesos está permitido; además, parte del dataset de música (MTG-Jamendo) se distribuye bajo CC-NC, lo que puede restringir la redistribución del modelo entrenado con esos datos.
- Sin resultados de benchmarks: no hay MUSHRA, ViSQOL, PESQ ni comparaciones medidas frente a Encodec o SoundStream.
- El modelo es de dominio audio, no un LLM: no soporta texto, instrucciones, tool calling ni razonamiento.
- Sesgos y calidad dependen de la distribución de datos: voz centrada en LibriLight (inglés mayoritariamente), música europea de Jamendo y audio ambiental de FSD50K; idiomas y géneros musicales fuera de ciertos rangos pueden degradar la calidad.
- Al ser un codec generativo en la reconstrucción (flow matching con 1 paso), las rutas de baja latencia pueden introducir artefactos y alucinaciones en contenido tonal o transitorio.
- El camino de instalación incluye una ruta conda hardcodeada (`/apdcephfs_qy3/share_304282677/dominikzhao/...`), señal de que el repositorio se publica tal cual desde un clúster interno y sin empaquetado de producción.
- La cifra 28,8 GB de tamaño del repo no se corresponde con un modelo listo para servir; no se detalla si incluye datos o checkpoints parciales.
- No se documenta mecanismo de streaming por chunks ni latencia algorítmica en muestras, así que la afirmación de tiempo real full-duplex no puede verificarse con datos de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhaomingyu/unistream-fm
- Cita del autor (Interspeech 2026) mencionada en la model card: no se proporciona enlace de paper ni DOI.
- Repositorio de código adicional: no disponible.
