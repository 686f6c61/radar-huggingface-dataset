# Pavelonia/LTX-Video-2B-0.9.8-distilled-QNN

## Resumen

LTX-Video 2B 0.9.8 distilled en formato QNN es una compilación del modelo de generación de vídeo de Lightricks (LTX-Video 2B, versión destilada 0.9.8) en binarios de contexto QNN para la NPU Hexagon de Qualcomm. El autor del repositorio es Pavelonia (con referencias cruzadas a la cuenta timmyboy26), y el paquete está pensado para ejecutar generación de vídeo texto-a-vídeo e imagen-a-vídeo íntegramente en dispositivos Android con chipset Snapdragon, sin depender de la nube.

El modelo base es un transformer de difusión de aproximadamente 2.000 millones de parámetros con 28 bloques, destilado para reducir el número de pasos de denoising (8 pasos en las mediciones publicadas). La compilación QNN fija las formas de los grafos, de modo que cada variante produce una resolución y un número de fotogramas concretos: 512x320 o 768x512 con 25 fotogramas, y clips de 5 segundos (121 fotogramas) decodificados por ventanas. Según las mediciones del autor, un clip de 25 fotogramas a 768x512 tarda unos 25,9 segundos en un Snapdragon 8 Elite.

Su relevancia radica en que demuestra inferencia de difusión de vídeo en NPU móvil con latencias de decenas de segundos, algo poco habitual en modelos de vídeo de esta categoría, y en que cubre un rango amplio de generaciones Hexagon (v69 a v85) mediante carpetas específicas por chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (LTX-Video 2B, 28 bloques) compilado a binarios de contexto QNN para NPU Hexagon |
| Parametros totales | 2B (según denominación del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; la ventana relevante es la longitud del prompt y el número de fotogramas) |
| Tipos de cuantizacion | FP16 en builds estándar; INT8 en pesos e INT16 en activaciones para `v73-int/`; el encoder T5-XXL auxiliar se distribuye en GGUF `q4_0` |
| Idiomas soportados | No disponibles (prompts de texto; el encoder T5-XXL es multilingüe por herencia, pero no se documenta) |
| Licencia | `ltx-video-open-weights-license-0.x` (categoría `other`) |
| Formato de pesos | Binarios QNN (`.bin`) por chunk más `ltxv_qnn_stub.safetensors` con tensores de forma; VAE en `.bin` y, como dependencia, `.safetensors` y `.gguf` |

## Arquitectura y entrenamiento

El modelo base LTX-Video 2B es un transformer de difusión para vídeo. En esta compilación, los 28 bloques del transformer se reparten en cuatro binarios de contexto (`ltxv_chunk0.bin` a `ltxv_chunk3.bin`): el chunk 0 incluye las proyecciones de patchify, caption y timestep, y el chunk 3 incluye la cabeza de salida. El decodificador VAE es el de la versión 0.9.5, condicionado por timestep, con timestep de decodificación 0.05. El archivo `ltxv_qnn_stub.safetensors` contiene únicamente los tensores de forma que necesita stable-diffusion.cpp para detectar el modelo; los pesos reales residen en los binarios de contexto.

Los grafos tienen formas fijas, lo que impone la resolución y el número de fotogramas de cada carpeta. Los chips Snapdragon 8 Gen 1 y 8 Gen 2 no disponen de espacio de direcciones suficiente para 768x512; en el 8 Gen 1 los cuatro chunks del transformer no caben simultáneamente y el runner mantiene dos cargados y transmite los otros dos en cada paso. Los builds FP16 requieren un HTP con soporte FP16 y 8 MB de VTCM. La variante `v73-int/` está dirigida a HTP v73 sin FP16, con todas las operaciones en enteros (pesos INT8, activaciones INT16) y grafos compilados para 4 MB de VTCM; su salida del transformer presenta un 1,08 % de error frente a FP32 por chunk, comparable al 1,11 % del build FP16. Los chips 7 Gen 1 y 6 Gen 1, con 2 MB de VTCM, no tienen build. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de vídeo texto-a-vídeo (pipeline `text-to-video`).
- Generación de vídeo imagen-a-vídeo: la codificación de la imagen se realiza en la NPU en menos de medio segundo, según el autor.
- Destilación para pocos pasos: 8 pasos de denoising en las mediciones publicadas.
- Salidas de duración corta (25 fotogramas) y de 5 segundos (121 fotogramas) mediante decodificación por ventanas con el decodificador de 25 fotogramas.
- Ejecución íntegra en dispositivo (on-device) en Android sobre NPU Hexagon, con el encoder de texto T5-XXL y el encoder VAE de imagen ejecutándose en CPU.
- Integración con stable-diffusion.cpp (detección del modelo mediante el stub de safetensors).
- No se documentan soporte de tool calling, capacidades de agente, modo de razonamiento ni otras modalidades distintas de texto e imagen como entrada.

## Casos de uso

- Generación de vídeo en aplicaciones Android sin conexión: el paquete está diseñado para integrarse en LLM Hub y producir clips de 25 fotogramas a 512x320 o 768x512 en la propia NPU, con latencias de 12 a 52 segundos según el chipset, lo que permite funciones de creación de vídeo en modo avión o con datos móviles restringidos.
- Prototipado de vídeo generativo en móvil para demostraciones y ferias: al no requerir servidor, se puede enseñar generación de vídeo en tiempo casi interactivo en un Snapdragon 8 Elite (25,9 s para 768x512x25) o en un 8 Gen 3 (39,8 s).
- Funciones de accesibilidad o comunicación aumentada: convertir una fotografía tomada con el móvil en un clip breve mediante imagen-a-vídeo, aprovechando que la codificación de la imagen en NPU tarda menos de medio segundo.
- Creación de clips de 5 segundos para redes sociales en dispositivos de gama alta: la variante de 121 fotogramas a 512x320 se ejecuta en 72 segundos en un Galaxy S25 Ultra y en 2,5 minutos en un Galaxy S24 Ultra, según las mediciones en BrowserStack.
- Evaluación y benchmarking de NPUs Hexagon: el repositorio separa builds por versión de Hexagon (v69, v73, v75, v79, v81, v85) y ofrece tiempos desglosados por etapa (encoder de texto, pasos de denoising, decodificación VAE), lo que lo convierte en una referencia práctica para medir rendimiento de difusión en NPU.
- Investigación sobre cuantización entera en NPU: la variante `v73-int/` con pesos INT8 y activaciones INT16 y 4 MB de VTCM sirve como caso de estudio de compilación QNN en chips sin FP16.
- Integración en pipelines de escritorio o embebido mediante stable-diffusion.cpp: el stub de safetensors permite que herramientas basadas en esa librería detecten el modelo y deleguen la inferencia en los binarios QNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor publica mediciones de latencia por dispositivo:

| Dispositivo | Chip | Salida | Total | Encoder texto (CPU) | 8 pasos (NPU) | Decode VAE (NPU) |
|---|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | 8 Elite Extreme Gen 6 | 768x512x25 | 27,8 s | – | – | – |
| Galaxy Z Fold8 Ultra | 8 Elite Gen 5 | 768x512x25 | 26 s | – | – | – |
| Snapdragon 8 Elite | 8 Elite | 768x512x25 | 25,9 s | 6,1 s | 15,2 s | 4,4 s |
| Snapdragon 8 Elite | 8 Elite | 512x320x25 | 12,2 s | – | – | – |
| Snapdragon 8 Gen 3 | 8 Gen 3 | 768x512x25 | 39,8 s | 10,3 s | 22,7 s | 6,7 s |
| Galaxy Tab S9+ | 8 Gen 2 | 512x320x25 | 36 s | 22,9 s | 9,2 s | 4,1 s |
| Galaxy Tab S8 Ultra | 8 Gen 1 | 512x320x25 | 51,5 s | 24,6 s | 21,6 s | 4,8 s |
| motorola razr plus 2024 (`v73-int`) | 8s Gen 3 | 512x320x25 | 41 s | – | – | 12,5 s |

Clips de 5 segundos (512x320, 121 fotogramas), medidos en LLM Hub sobre dispositivos BrowserStack: Galaxy S25 Ultra (8 Elite) 72 s (encoder de texto 12 s, 8 pasos 45 s incluyendo recarga de chunks, decodificación por ventanas en NPU 11 s); Galaxy S25 (8 Elite) 83 s; Galaxy S24 Ultra (8 Gen 3) 2,5 min (8 pasos 117 s, decodificación 14 s); Galaxy Tab S9+ (8 Gen 2) 3,0 min (encoder de texto 14 s, 8 pasos 143 s con chunks transmitidos en cada paso, decodificación 18 s).

Nueva medición del 30 de noviembre de 2026 con el runtime QAIRT 2.52: Galaxy S25 Ultra (8 Elite) 768x512x25 en 46 s y Galaxy S24 Ultra (8 Gen 3) 768x512x25 en 72 s, ambos con decodificador en NPU. En 8 Elite Gen 5 (Galaxy S26 Ultra, Z Fold8 Ultra) el decodificador v81 provoca un fallo de la NPU con el runtime 2.52 y la aplicación decodifica en CPU (unos 12 minutos por clip), manteniendo el transformer en NPU.

## Requisitos de hardware

- Ejecución exclusiva en NPU Hexagon de Qualcomm; no hay build para GPU ni CPU como ruta principal.
- Carpetas por versión de Hexagon: `v69/` (Snapdragon 8 Gen 1, 8+ Gen 1), `v73/` (8 Gen 2), `v73-int/` (8s Gen 4, 8s Gen 3, 7+ Gen 3, 7 Gen 4), `v75/` (8 Gen 3), `v79/` (8 Elite), `v81/` (8 Elite Gen 5), `v85/` (8 Elite Gen 6, 8 Elite Extreme Gen 6).
- Resolución máxima por chip: 512x320x25 en v69, v73 y v73-int; 768x512x25 en v75, v79, v81 y v85. El 8 Gen 1 y el 8 Gen 2 no tienen espacio de direcciones para 768x512.
- Memoria: los builds FP16 necesitan HTP con FP16 y 8 MB de VTCM; `v73-int/` está compilado para 4 MB de VTCM. Los chips 7 Gen 1 y 6 Gen 1 (2 MB de VTCM) no tienen build.
- En el 8 Gen 1 los cuatro chunks del transformer no caben a la vez y el runner alterna dos cargados con dos transmitidos en cada paso.
- El runner libera los chunks del transformer para el encoder de texto y los recarga para el muestreo; en un motorola razr plus 2024 de 12 GB Android mató la aplicación con ambos en memoria.
- Dependencias auxiliares en CPU: `t5xxl_fp16-q4_0.gguf` y `ltxv_0.9.5_vae_fp16.safetensors` de calcuis/ltxv-gguf.
- Opciones de despliegue: aplicación LLM Hub (repositorio del autor) y stable-diffusion.cpp para la detección del modelo; no se documentan vLLM, llama.cpp ni TGI, que no aplican a binarios QNN.
- Latencia y throughput: ver la tabla de benchmarks; el repositorio ocupa 43,3 GB y contiene todas las variantes por chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-Video 2B 0.9.8 distilled QNN (este) | 2B | Vídeo 25 o 121 fotogramas a 512x320 o 768x512 | 25,9 s por clip 768x512x25 en Snapdragon 8 Elite | ltx-video-open-weights-license-0.x | Hugging Face, binarios QNN por chip |
| Lightricks/LTX-Video (base) | 2B | Vídeo, resolución y duración variables según configuración | No disponible en la información proporcionada | Licencia LTX-Video | Hugging Face |
| calcuis/ltxv-gguf | Basado en LTX-Video | Vídeo vía GGUF en CPU/GPU | No disponible | Según modelo base | Hugging Face (provee T5-XXL y VAE usados aquí) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de vídeo en la información proporcionada.

## Limitaciones y advertencias

- Formas fijas: cada carpeta produce exactamente la resolución y el número de fotogramas indicados; no hay libertad de resolución ni de duración dentro de un mismo build.
- Cobertura de chips incompleta: los Snapdragon 7 Gen 1 y 6 Gen 1 no tienen build por falta de VTCM; el 8 Gen 1 y el 8 Gen 2 están limitados a 512x320.
- La variante `v73-int/` solo se ha ejecutado de extremo a extremo en una NPU v73 (Snapdragon 8 Gen 2), no en los cuatro chips a los que está destinada (8s Gen 4, 8s Gen 3, 7+ Gen 3, 7 Gen 4).
- Fallo conocido: en 8 Elite Gen 5 el decodificador v81 provoca un fallo de la NPU con el runtime QAIRT 2.52 y la decodificación cae a CPU, con unos 12 minutos por clip.
- Gestión de memoria: en dispositivos de 12 GB como el motorola razr plus 2024, Android mató la aplicación al mantener en memoria el transformer y el encoder de texto; el runner debe liberar y recargar chunks, lo que añade segundos por clip.
- El encoder de texto T5-XXL y el encoder VAE de imagen se ejecutan en CPU, lo que domina el tiempo total en chips antiguos (24,6 s de encoder de texto en un 8 Gen 1 frente a 21,6 s de denoising).
- Licencia `ltx-video-open-weights-license-0.x` con categoría `other`: es necesario revisar sus términos antes de uso comercial; no se detallan restricciones concretas en la información disponible.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad prompt-vídeo en la información proporcionada.
- El repositorio ocupa 43,3 GB por incluir todas las variantes; la descarga completa no es necesaria si solo se usa un chip.
- No se documentan idiomas soportados ni calidad multilingüe de los prompts.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pavelonia/LTX-Video-2B-0.9.8-distilled-QNN
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN/blob/main/LICENSE.txt
- Aplicación LLM Hub: https://github.com/timmyy123/LLM-Hub
- Dependencias T5-XXL y VAE: https://huggingface.co/calcuis/ltxv-gguf
- Muestras de vídeo: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN/resolve/main/media/8elite_city_768x512.mp4 y https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN/resolve/main/media/8elite_puppy_512x320.mp4
