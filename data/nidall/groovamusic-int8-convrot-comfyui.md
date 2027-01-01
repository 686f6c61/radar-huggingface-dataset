# NidAll/GroovaMusic-INT8-ConvRot-ComfyUI

## Resumen
GroovaMusic-INT8-ConvRot-ComfyUI es una cuantización en un único archivo de los pesos de inclusionAI/GroovaMusic, un modelo texto-a-música que combina modelos de lenguaje, una flow head, un decodificador de forma de onda y un tokenizador. Lo publica el usuario NidAll, no el desarrollador original (Ant Group / inclusionAI), y está empaquetado para su uso dentro de ComfyUI mediante el nodo ComfyUI-GroovaMusic-INT8.

El archivo safetensors pesa 3,5 GB e incluye los 257 módulos lineales cuantizados a INT8 con esquema ConvRot-256 y redondeo ajustado con GPTQ a activaciones generadas por el propio modelo, mientras que las proyecciones entre redes, el cuantizador escalar, la stop head y las normas permanecen en BF16. El decodificador de forma de onda usa convoluciones en FP16 y parámetros de activación y filtro antialias en FP32.

Su relevancia es práctica: sobre una RTX A6000 48 GB reduce el tiempo de generación a 4,4× tiempo real con el sampler multistep de 12 pasos frente a 3,4× en BF16, y baja el pico de memoria de 6,5 GiB a 4,2 GiB. La licencia es estrictamente académica y no comercial, lo que limita su uso a investigación y prototipado interno.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline texto-a-audio con modelos de lenguaje, flow head y decodificador de forma de onda; pesos del modelo base) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 ConvRot-256 con redondeo GPTQ por fila y búsqueda de recorte; BF16 en proyecciones, cuantizador escalar, stop head y normas; FP16 en convoluciones del decodificador; FP32 en filtro antialias y activaciones |
| Idiomas soportados | no disponible |
| Licencia | groovamusic-academic-research-license (uso académico no comercial) |
| Formato de pesos | safetensors (un solo archivo de 3,5 GB) |

## Arquitectura y entrenamiento
El paquete integra en un único archivo todos los componentes del modelo base: los modelos de lenguaje, la flow head, el decodificador de forma de onda y el tokenizador. La cuantización ConvRot-256 se aplica a 257 capas lineales con búsqueda de recorte por fila, y el redondeo de esas capas se ajustó mediante GPTQ usando activaciones extraídas de 80 canciones generadas por el propio modelo a partir de 10 prompts, con hasta dos minutos de duración cada una. Los tensores están renombrados y fusionados, con constantes precalculadas, y el archivo incluye hashes de origen y la lista completa de capas en sus metadatos.

En el decodificador se ha plegado la normalización de pesos (weight norm) y las convoluciones pasan a FP16, manteniendo en FP32 el filtro antialias y los parámetros de activación. El script de conversión, el proceso de calibración y la evaluación están disponibles en el repositorio `scripts/`, y los resultados en bruto en `benchmarks.json`.

## Capacidades
- Generación de canciones completas a partir de texto (pipeline text-to-audio), con prompts de texto como entrada.
- Generación de varias canciones en un mismo lote: el autor reporta hasta 16 canciones por pasada en la fase de generación de latentes.
- Razonamiento sobre la estructura de una partitura/score dentro del pipeline: el modelo genera decisiones de "stop" por paso y el siguiente token del score con una coincidencia del 99,3 % respecto a FP32.
- Integración con ComfyUI: el nodo permite construir flujos de trabajo mediante el grafo de ComfyUI y cargar el archivo desde `models/diffusion_models`.
- Elección de sampler y número de pasos: `euler` (40 pasos, configuración original) o `multistep` (8, 12 o 20 pasos, por defecto 12).
- No se documentan capacidades de tool calling, agentes, visión, audio-a-texto ni multilingüismo.

## Casos de uso
- Investigación académica sobre modelos texto-a-música: comparar cuánto degrada la cuantización INT8 respecto a BF16/FP32 usando las métricas del repositorio (error relativo medio del 1,5 % y error del percentil 95 del 2,4 % frente a FP32).
- Evaluación de cuantización post-entrenamiento: el archivo sirve como caso de estudio reproducible de ConvRot + GPTQ sobre un pipeline multimodal con varias redes, con scripts de conversión y evaluación incluidos.
- Prototipado de flujos de trabajo en ComfyUI: diseñar y depurar grafos texto-a-canción antes de moverlos a producción con modelos con licencia permisiva.
- Generación de directorios/demos de audio sintético en entornos de laboratorio: el rendimiento de 4,4× tiempo real en una sola GPU permite iterar sobre prompts y samplers en ciclos de segundos.
- Estudios de sensibilidad a la cuantización en pipelines generativos: comparar `euler` 40 pasos (error medio 6,7 %) frente a `multistep` 20 pasos (0,8 %) con los mismos pesos INT8.
- Validación de infraestructura de despliegue en memoria reducida: medir picos de VRAM (4,2 GiB en ComfyUI completo) para planificar capacidad en entornos académicos con GPUs compartidas.
- Comparación de calidad perceptual: el repositorio `samples/` ofrece los mismos tres prompts en BF16 con 40 pasos `euler` y en este archivo con 12 pasos `multistep` para pruebas de escucha.

## Benchmarks y rendimiento
El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas de calidad musical); las cifras disponibles son de velocidad y de fidelidad respecto al modelo original en FP32/BF16.

Rendimiento en ComfyUI (RTX A6000 48 GB, PyTorch 2.16.0+cu132, mediana de tres ejecuciones, modelo ya cargado):

| Canciones | Sampler | INT8 | BF16 |
|---:|---|---:|---:|
| 1 | `multistep`, 12 pasos | 4,4× tiempo real | 3,4× |
| 1 | `euler`, 40 pasos | 1,7× | 1,3× |
| 4 | `multistep`, 12 pasos | 9,7× | no disponible |

Pico de memoria en la tarjeta completa, incluido ComfyUI: 4,2 GiB en INT8 y 6,5 GiB en BF16.

Generación sola sin decodificación, 220 fotogramas:

| Configuración | Canciones | Tiempo por fotograma | Velocidad | Memoria pico |
|---|---:|---:|---:|---:|
| Pipeline original BF16, 40 pasos | 1 | 148 ms | 1,1× | 6,5 GB |
| INT8, `euler`, 40 pasos | 1 | 94 ms | 1,7× | 2,6 GB |
| INT8, 12 pasos | 1 | 33 ms | 4,9× | 2,6 GB |
| INT8, 12 pasos | 4 | 44 ms | 14,6× | 2,7 GB |
| INT8, 12 pasos | 16 | 96 ms | 26,8× | 2,9 GB |
| BF16, `euler`, 40 pasos | 1 | 121 ms | 1,3× | 5,1 GB |
| BF16, 12 pasos | 1 | 43 ms | 3,8× | 5,1 GB |
| BF16, 12 pasos | 4 | 58 ms | 11,0× | 5,1 GB |
| BF16, 12 pasos | 16 | 149 ms | 17,2× | 5,3 GB |

Fidelidad frente a FP32 con el mismo historial y ruido (tres prompts no vistos en la calibración, dos canciones por prompt, 720 fotogramas):

| Pesos | Error medio | Percentil 95 |
|---|---:|---:|
| BF16 | 1,0 % | 1,7 % |
| INT8 sin ajuste | 1,7 % | 2,8 % |
| INT8 ajustado (este archivo) | 1,5 % | 2,4 % |

Ninguna decisión de stop cambió en ningún fotograma. En la escritura del score, INT8 y FP32 coinciden en el token más probable el 99,3 % de las veces (BF16 y FP32, el 99,4 %).

Sensibilidad al sampler, con pesos FP32 y respecto a una solución de 64 pasos:

| Sampler | Error medio |
|---|---:|
| `euler`, 40 pasos (original) | 6,7 % |
| `multistep`, 8 pasos | 3,9 % |
| `multistep`, 12 pasos (por defecto) | 2,0 % |
| `multistep`, 20 pasos | 0,8 % |

No se ha realizado ninguna prueba de escucha formal.

## Requisitos de hardware
- VRAM: 4,2 GiB de pico en ComfyUI completo con el archivo INT8; 6,5 GiB con el modelo en BF16. La generación sola sin decodificación usa 2,6–2,9 GB en INT8.
- GPU de referencia: RTX A6000 48 GB (PyTorch 2.16.0+cu132), la única configuración medida por el autor.
- Consumo en GPU de consumo: por el pico de 4,2 GiB en el flujo completo y 2,6 GB en generación, cabría en tarjetas de 8 GB o más; no hay mediciones publicadas en RTX 4090, RTX 3090 ni similares.
- Despliegue: pensado exclusivamente para ComfyUI con el nodo `ComfyUI-GroovaMusic-INT8`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que el pipeline no es un LLM puro.
- Latencia y throughput: 33 ms por fotograma con 1 canción y 12 pasos en INT8, 96 ms por fotograma con 16 canciones; 4,4× tiempo real en ComfyUI con el decodificador incluido. El pipeline original ejecutaba 250 fotogramas con su backend nativo y sin el paquete opcional flash-attn, que podría acelerarlo.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Velocidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GroovaMusic-INT8-ConvRot (este) | no disponible | no disponible | 4,4× tiempo real en ComfyUI; 4,2 GiB pico; error 1,5 % frente a FP32 | académica no comercial | Hugging Face, safetensors 3,5 GB + nodo ComfyUI |
| inclusionAI/GroovaMusic (BF16) | no disponible | no disponible | 3,4× tiempo real; 6,5 GiB pico; error 1,0 % frente a FP32 | no disponible | Hugging Face |
| Otros modelos texto-a-música | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos texto-a-música en la información proporcionada, por lo que la comparativa se limita al modelo base y su versión cuantizada.

## Limitaciones y advertencias
- Licencia `groovamusic-academic-research-license`: solo investigación académica no comercial. Se prohíbe expresamente el uso en producción, los servicios de generación alojados y el entrenamiento de otros modelos. Copyright (c) 2026 Ant Group.
- No se ha realizado ninguna prueba de escucha: las métricas del autor miden proximidad numérica al modelo original, no calidad musical percibida.
- Las muestras de comparación se desvían tras unos fotogramas aunque compartan semilla, por lo que la comparación debe ser de calidad sonora y no de notas concretas.
- El sampler afecta más que los pesos: usar `euler` con 40 pasos introduce un error medio del 6,7 % frente a la solución de 64 pasos, muy superior al del propio INT8.
- El archivo es una modificación de terceros (NidAll), no una versión oficial de inclusionAI; los tensores están renombrados y fusionados.
- Requiere una extensión específica de ComfyUI; no es un formato GGUF ni se carga con runners estándar de LLM.
- El pipeline original usó 250 fotogramas sin flash-attn; los números comparativos pueden variar con esa optimización instalada.
- No hay información sobre sesgos, alucinaciones, idiomas o cobertura de prompts publicada por el autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NidAll/GroovaMusic-INT8-ConvRot-ComfyUI
- Modelo base: https://huggingface.co/inclusionAI/GroovaMusic
- Nodo de ComfyUI: https://github.com/NidAll/ComfyUI-GroovaMusic-INT8
- Licencia: https://huggingface.co/NidAll/GroovaMusic-INT8-ConvRot-ComfyUI/blob/main/LICENSE.txt
