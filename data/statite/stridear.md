# Statite/StrideAR

## Resumen

StrideAR es un método de inferencia sin entrenamiento (training-free) para acelerar la generación de vídeo autoregresiva. Lo desarrolla Statite y no introduce pesos nuevos: se aplica sobre modelos ya publicados como Krea Realtime 14B, Helios-Base 14B y LongLive-2.0 5B. La idea central es sustituir el enrutamiento perceptivo en línea por una asignación estriada de bloques: la mayoría de bloques de vídeo los genera un modelo borrador (drafter) más pequeño y rápido, mientras que un número limitado de bloques generados por el modelo objetivo (target) se distribuye de forma uniforme a lo largo de la secuencia. Esto controla la longitud de la racha más larga de bloques redactados y elimina el coste de puntuación del enrutamiento.

El resultado declarado es una aceleración de hasta 10,54× en Helios-Base 14B y de hasta 2,67× en Krea Realtime 14B sobre una H100, manteniendo una calidad medida muy cercana a la del modelo objetivo. En Krea, con k=7, se conserva el 99,7 % del Restricted VBench Quality-6 del target generando 2,04× más rápido. El método soporta text-to-video, image-to-video y video-to-video, y funciona tanto en GPUs NVIDIA Hopper como Blackwell con una única implementación.

Es relevante ahora porque la generación de vídeo autoregresiva de alta calidad es computacionalmente cara y los métodos de decodificación especulativa para vídeo aún están poco explorados. StrideAR ofrece una vía de aceleración que no requiere reentrenar ni convertir checkpoints, lo que reduce la barrera para desplegar modelos de 14B en producción con latencias más cercanas al tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Método de inferencia especulativa sobre backbones de vídeo autoregresivos (no es un modelo con pesos propios) |
| Parametros totales | No disponible (depende del backbone: 14B en Krea/Helios, 5B en LongLive) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone; se reportan rollouts de 36 bloques) |
| Tipos de cuantizacion | No disponible (las evaluaciones usan BF16) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0-and-cc-by-nc-sa-4.0 (licencia compuesta; ver enlace en el repositorio) |
| Formato de pesos | No disponible (utiliza los pesos públicos de los backbones soportados) |

## Arquitectura y entrenamiento

StrideAR no entrena ningún modelo. Es un esquema de decodificación especulativa aplicado a la generación de vídeo por bloques: un modelo borrador ligero propone bloques y el modelo objetivo interviene solo en un subconjunto distribuido de forma estriada. La innovación frente a propuestas previas como SDVG es que elimina el enrutamiento perceptivo en línea y su sobrecoste de puntuación, a la vez que acota la racha máxima de bloques redactados mediante el parámetro k. La implementación es única para Hopper y Blackwell: selecciona automáticamente FlashAttention-3 o FlashAttention-4 según la GPU, sin conversión de modelo ni implementación separada para Blackwell.

Los pares target/drafter soportados son: Krea Realtime 14B con Self-Forcing 1.3B DMD como borrador; Helios-Base 14B con Helios-Distilled 14B; y LongLive-2.0 5B con el mismo modelo y un LoRA DMD de 2 pasos de NVIDIA. Las evaluaciones publicadas usan rollouts de 36 bloques a 832×480, precisión BF16, cinco pasos de denoising y FlashAttention-3 en H100. No se especifican datos de entrenamiento porque el método no entrena.

## Capacidades

- Aceleración de generación text-to-video sobre Krea Realtime 14B, Helios-Base 14B y LongLive-2.0 5B.
- Soporte de image-to-video y video-to-video en Krea Realtime 14B.
- Decodificación especulativa con control explícito de la racha de bloques redactados mediante el parámetro k (evaluado en k=2, k=5 y k=7).
- Funcionamiento sin reentrenamiento y sin modelos de recompensa auxiliares.
- Compatibilidad con GPUs NVIDIA Hopper (H100) y Blackwell (B200) mediante selección automática de FlashAttention-3/4.
- Integración con ComfyUI a través del repositorio ComfyUI-StrideAR.
- No se documentan capacidades de tool calling, agentes ni reasoning multi-paso, al ser un método de generación de vídeo.

## Casos de uso

- Generación de vídeo de formato largo en producción: con Krea Realtime 14B y k=2, un vídeo de 26,6 segundos pasa de 87,6 s a 32,8 s de latencia media en H100, lo que permite servir peticiones con una cola menor en plataformas de creación de contenido.
- Prototipado rápido de ideas creativas: usar k=7 en Krea mantiene el 99,7 % de la calidad Quality-6 del target con 2,04× de aceleración, adecuado para iteraciones donde la fidelidad fina importa menos que el tiempo de respuesta.
- Edición y transformación de vídeo existente: el soporte de video-to-video sobre Krea Realtime 14B permite aplicar el esquema a pipelines de restilización o reanimación de clips sin cambiar el modelo base.
- Despliegue en hardware de gama alta con B200: en Krea, k=2 alcanza 23,1 FPS frente a los 16 FPS de reproducción, lo que habilita generación por encima del tiempo real en un solo acelerador Blackwell.
- Investigación en decodificación especulativa para vídeo: el código permite comparar puntos de operación k y medir el compromiso latencia/calidad con métricas como VisionReward y Restricted VBench Quality-6.
- Integración en flujos de ComfyUI: mediante el nodo ComfyUI-StrideAR, estudios pequeños pueden acelerar sus grafos de generación de vídeo sin reentrenar ni convertir checkpoints.
- Evaluación comparativa de backbones: al soportar tres backbones distintos con el mismo método, sirve para estudiar cómo escala la aceleración según el tamaño del target y del drafter (de 1,51× en LongLive 5B a 10,54× en Helios 14B).

## Benchmarks y rendimiento

H100, Krea Realtime 14B, vídeo de 26,6 s, 150 prompts, 832×480, BF16, cinco pasos de denoising, FlashAttention-3:

| Metodo | Latencia media | Speedup | VisionReward | Quality-6 |
|---|---:|---:|---:|---:|
| Target-only | 87,6 s | 1,00× | 0,0914 | 78,06 |
| SDVG (k=2) | 56,8 s | 1,54× | 0,0855 | 76,95 |
| StrideAR k=2 | 32,8 s | 2,67× | 0,0876 | 77,25 |
| StrideAR k=5 | 39,0 s | 2,25× | 0,0943 | 77,32 |
| StrideAR k=7 | 42,9 s | 2,04× | 0,0972 | 77,85 |

H100, Helios-Base 14B, vídeo de 74 s a 640×384, 150 prompts:

| Metodo | Latencia media | Speedup |
|---|---:|---:|
| Target-only | 2911,5 s | 1,00× |
| SDVG (k=2) | 507,3 s | 5,74× |
| StrideAR k=2 | 276,2 s | 10,54× |
| StrideAR k=5 | 509,6 s | 5,71× |
| StrideAR k=7 | 666,5 s | 4,37× |

B200 (Blackwell), Krea Realtime 14B, vídeo de 26,6 s, media de cuatro prompts, FlashAttention-4:

| Metodo | Latencia media | FPS | Speedup |
|---|---:|---:|---:|
| Target-only | 51,8 s | 8,2 | 1,00× |
| StrideAR k=2 | 18,5 s | 23,1 | 2,81× |
| StrideAR k=5 | 21,6 s | 19,7 | 2,40× |
| StrideAR k=7 | 23,7 s | 18,0 | 2,19× |

A100, Krea Realtime 14B, vídeo de 26,6 s, media de cuatro prompts, seed 42, FlashAttention-2:

| Metodo | Latencia media | FPS | Speedup |
|---|---:|---:|---:|
| Target-only | 200,2 s | 2,1 | 1,00× |
| StrideAR k=2 | 64,1 s | 6,6 | 3,12× |
| StrideAR k=5 | 76,7 s | 5,6 | 2,61× |
| StrideAR k=7 | 85,0 s | 5,0 | 2,36× |

H100, LongLive-2.0 5B a 1280×704, cinco prompts, seed 42 (FPS de difusión, sin decodificación VAE):

| Metodo | FPS 16 s (speedup) | Quality-6 16 s | FPS 32 s (speedup) | Quality-6 32 s |
|---|---:|---:|---:|---:|
| 4-step target-only | 25,17 (1,00×) | 81,85 | 24,60 (1,00×) | 81,00 |
| StrideAR k=2 | 38,01 (1,51×) | 81,16 | 39,00 (1,59×) | 79,55 |
| StrideAR k=5 | 32,99 (1,31×) | 81,38 | 36,10 (1,47×) | 80,36 |
| StrideAR k=7 | 30,18 (1,20×) | 81,32 | 34,37 (1,40×) | 81,58 |
| 2-step drafter-only | 41,73 (1,66×) | 79,83 | 40,86 (1,66×) | 79,79 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los backbones de 14B en BF16 requieren del orden de decenas de GB y las evaluaciones se hacen en H100 80 GB y B200. El borrador de Krea (Self-Forcing 1.3B) es mucho más ligero.
- GPUs recomendadas: NVIDIA H100 (Hopper) y B200 (Blackwell) son las plataformas de referencia. También se reportan resultados en A100, aunque como benchmark de investigación separado de la receta de instalación publicada.
- GPU de consumo: no se documenta soporte en GPUs consumer; no hay datos para RTX 4090 u otras.
- Despliegue: implementación propia en el repositorio GitHub, con nodo para ComfyUI (ComfyUI-StrideAR). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a generación de vídeo.
- Latencia y throughput: en B200 con Krea y k=2, 18,5 s para 26,6 s de vídeo (23,1 FPS, por encima de los 16 FPS de reproducción); en H100 con Krea y k=2, 32,8 s (2,67×); en A100 con Krea y k=2, 64,1 s (3,12×). En Helios 14B con H100 y k=2, 276,2 s para 74 s de vídeo (10,54×).

## Comparativa con modelos similares

| Metodo | Tipo | Backbone evaluado | Speedup maximo | Calidad relativa | Licencia |
|---|---|---|---:|---|---|
| StrideAR | Especulativo estriado, training-free | Krea 14B, Helios 14B, LongLive 5B | 10,54× (Helios) / 2,67× (Krea) | 99,7 % Quality-6 a k=7 en Krea | apache-2.0-and-cc-by-nc-sa-4.0 |
| SDVG | Especulativo con enrutamiento perceptivo | Krea 14B, Helios 14B | 5,74× (Helios) / 1,54× (Krea) | Inferior a StrideAR en VisionReward y Quality-6 en los puntos evaluados | No disponible |
| Drafter-only (2 pasos) | Generación solo con borrador | LongLive 5B | 1,66× | Quality-6 de 79,83 frente a 81,85 del target | No disponible |
| Target-only | Generación sin aceleración | Krea 14B, Helios 14B, LongLive 5B | 1,00× | Referencia de calidad | Según backbone |

No se dispone de comparación con otros aceleradores de vídeo fuera de los reportados en la model card.

## Limitaciones y advertencias

- La licencia es compuesta (apache-2.0-and-cc-by-nc-sa-4.0), con componente no comercial (CC BY-NC-SA 4.0); es imprescindible revisar el enlace de licencia del repositorio antes de un uso comercial.
- El método hereda las limitaciones de los backbones: sesgos y riesgos de alucinación visual de Krea Realtime, Helios y LongLive no se abordan en la model card.
- La calidad medida en Krea con Quality-6 queda ligeramente por debajo del target en todos los puntos de operación, aunque la diferencia es pequeña (77,25-77,85 frente a 78,06).
- En Helios, el mayor speedup (10,54× con k=2) no va acompañado de métricas de calidad en la tabla publicada; solo se reportan latencias.
- En LongLive 5B la aceleración es modesta (1,20×-1,59×) y las diferencias de calidad pueden reflejar el tamaño reducido de la muestra (cinco prompts).
- Las mediciones en B200 no incluyen calidad y son independientes del preprint; las de A100 son un benchmark de investigación separado de la receta de instalación publicada.
- No hay información sobre idiomas soportados ni sobre comportamiento multilingüe de los prompts.
- No se documenta soporte en GPUs de consumo, lo que limita el despliegue fuera de entornos con H100, B200 o A100.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Statite/StrideAR
- Página del proyecto: https://statite.ai/stridear/
- Paper: https://statite.ai/stridear/stridear.pdf
- Preprint anterior: https://statite.ai/stridear/specar.pdf
- Repositorio GitHub: https://github.com/statite-ai/StrideAR
- Nodo ComfyUI: https://github.com/statite-ai/ComfyUI-StrideAR
- Krea Realtime 14B: https://huggingface.co/krea/krea-realtime-video
- Self-Forcing 1.3B DMD (drafter de Krea): https://huggingface.co/gdhe17/Self-Forcing
- Helios-Base 14B: https://huggingface.co/BestWishYsh/Helios-Base
- Helios-Distilled 14B: https://huggingface.co/BestWishYsh/Helios-Distilled
