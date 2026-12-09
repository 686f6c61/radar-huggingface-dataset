# waxal-benchmarking/voxcpm2-multilang10-full

## Resumen

VoxCPM2 Multilang10 Full es un ajuste fino completo del modelo de síntesis de voz VoxCPM2 de OpenBMB, desarrollado por LyngualLabs dentro del proyecto WAXAL para dotar de capacidad TTS a diez lenguas africanas de bajos recursos. El modelo parte de un transformer de aproximadamente 2.290 millones de parámetros con arquitectura de difusión autorregresiva (diffusion-AR) sin tokenizador de texto, y añade un mecanismo de etiquetas de idioma (`<lang:XX>`) registradas como tokens reales en el tokenizador y en la tabla de embeddings de texto.

La relevancia del checkpoint es doble: por un lado, demuestra una receta reproducible de ajuste fino multilingüe con remuestreo por temperatura raíz cuadrada para equilibrar diez idiomas con hasta 5,5x de diferencia en horas de audio; por otro, cubre lenguas como yoruba, suajili, kinyarwanda, igbo, hausa, wolaytta, dholuo, amharés, oromo y sidama, para las que apenas existen sistemas TTS abiertos de calidad. La licencia Apache 2.0 y el formato safetensors facilitan su reutilización tanto en investigación como en productos comerciales.

Se trata de un checkpoint de investigación, no de un modelo pulido para producción: el propio autor advierte que aún no ha pasado por su pipeline automatizado de evaluación (CER vía ASR y DNSMOS) y que el ajuste fino completo sobre voz leída probablemente degrada el control de diseño de voz del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer diffusion-AR (autorregresiva con difusión) sin tokenizador de texto, con codec AudioVAE congelado |
| Parámetros totales | 2.290.029.120 (~2,29 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el repo ocupa 27,9 GB) |
| Idiomas soportados | Yoruba (yo), suajili (sw), kinyarwanda (rw), igbo (ig), hausa (ha), wolaytta (wal), dholuo (luo), amharés (am), oromo (om), sidama (sid) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `voxcpm`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de VoxCPM2: un sistema TTS sin tokenizador de texto que combina un decoder autorregresivo con un proceso de difusión para generar los tokens acústicos, y un codec AudioVAE que permanece congelado durante el ajuste fino. Sobre esta base, el equipo añadió diez tokens `<lang:XX>` al tokenizador, redimensionó la tabla de embeddings de texto con inicialización por media y entrenó todos los parámetros restantes en modo full fine-tuning.

El entrenamiento se realizó sobre la colección AfroNet, con 2.724.675 filas de entrenamiento tras remuestreo y 4.950 filas de validación reservadas. Para corregir el desequilibrio entre idiomas (de 1.038,7 h de yoruba a 188,2 h de sidama) se aplicó remuestreo con peso proporcional a la raíz cuadrada de las horas, reduciendo los idiomas grandes al 79–97 % y sobremuestreando los pequeños hasta 1,8x. Se ejecutaron 42.000 pasos (aproximadamente 0,99 épocas) con batch efectivo de 66 en 2× NVIDIA H200 mediante `torchrun` y DDP, learning rate de 1e-5 y 100 pasos de warmup. Un OOM de CUDA en el paso 15.000 obligó a reanudar con batch por GPU reducido de 4 a 3, grad-accum de 8 a 11, tope de tokens por batch de 8192 a 6144 y el allocator `expandable_segments` de PyTorch.

## Capacidades

- Síntesis de voz (text-to-speech) en diez lenguas africanas, con etiqueta de idioma obligatoria al inicio del texto (`<lang:yo>`, `<lang:sw>`, etc.).
- Clonación de voz mediante `prompt_wav_path` y `prompt_text` (transcripción literal del clip de referencia), igual que el modelo base.
- Generación controlada por CFG (`cfg_value`, por defecto 2.0) y número de pasos de inferencia (`inference_timesteps`, por defecto 22).
- Soporte de texto con ortografía nativa de cada lengua (por ejemplo, yoruba con diacríticos).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente TTS.
- No se documentan capacidades de visión, audio de entrada (salvo el prompt de clonación) ni modo thinking.

## Casos de uso

- Audiolibros y contenido educativo en lenguas africanas: el modelo permite sintetizar textos largos en yoruba, suajili o amharés con una sola etiqueta de idioma, cubriendo idiomas donde la oferta TTS comercial es escasa.
- Accesibilidad y lectura de pantalla: integración en aplicaciones de lectura para usuarios de wolaytta, dholuo, sidama u oromo, con voces clonadas a partir de grabaciones de referencia para mantener consistencia de marca o de locutor.
- Locución para medios locales: generación de voces para radio comunitaria o podcasts en kinyarwanda, igbo o hausa, usando clonación de voz con un clip de referencia del locutor habitual.
- Preservación lingüística: creación de corpus de audio sintético para lenguas de bajos recursos, útil para aumentar datos de entrenamiento de sistemas ASR o de traducción.
- Prototipado de asistentes de voz: gracias a la licencia Apache 2.0, se puede integrar en demos y productos internos de atención al ciudadano en suajili o hausa sin restricciones de uso comercial.
- Investigación en TTS multilingüe: el checkpoint sirve como referencia de receta de ajuste fino con remuestreo balanceado y tokens de idioma, replicable en otras familias de lenguas.
- Evaluación comparativa de voces: al existir un modelo hermano de 28 idiomas, permite estudiar el compromiso entre cobertura lingüística y calidad por lengua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que este checkpoint aún no ha pasado por su pipeline automatizado de evaluación (CER basado en ASR con Meta Omnilingual ASR y puntuación de naturalidad DNSMOS), por lo que cualquier impresión de calidad es informal y basada en escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2,29 B parámetros en precisión completa (fp32) se necesitan aproximadamente 9,2 GB solo para pesos; en fp16/bf16 unos 4,6 GB; en cuantizaciones de 8 bits o 4 bits el requisito bajaría, aunque no se documentan formatos GGUF ni cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA H200; para inferencia se recomienda al menos una GPU con 16 GB o más (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) y posiblemente en GPUs de 12–16 GB con cuantización, aunque no hay datos oficiales.
- Opciones de despliegue: la librería `voxcpm` con `VoxCPM.from_pretrained`; se requiere `optimize=False` porque `torch.compile` (ruta por defecto) falla en algunos entornos como HF ZeroGPU Spaces. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste depende de `inference_timesteps` (22 por defecto) y del uso o no de `torch.compile`.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| waxal-benchmarking/voxcpm2-multilang10-full | ~2,29 B | 10 africanos | No disponible | Apache 2.0 | Hugging Face |
| waxal-benchmarking/voxcpm2-multilang28-full | No disponible (mismo base VoxCPM2) | 28 africanos | No disponible | Apache 2.0 | Hugging Face |
| openbmb/VoxCPM2 (base) | ~2 B | Multilingüe general (inferido por ortografía) | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación sin evaluación automatizada: no hay CER ni DNSMOS publicados para este modelo concreto.
- El ajuste fino completo sobre voz leída probablemente reduce el control de diseño de voz por prompt de texto y la generación en idiomas no entrenados, según hallazgos previos en ajustes de una sola lengua sobre la misma base; no se ha verificado formalmente cuánto sobrevive.
- La etiqueta `<lang:XX>` es obligatoria: omitirla puede degradar la pronunciación, ya que el modelo base no tiene mecanismo nativo de selección de idioma.
- Riesgo de alucinación acústica y de pronunciación incorrecta en textos con ortografía atípica o mezcla de idiomas.
- La calidad de traducción y transcripción varía por idioma según el propio autor; los idiomas con menos horas (sidama, oromo, amharés, dholuo, wolaytta) parten de menos datos.
- Sesgos de los datos de origen: la colección AfroNet y los corpus de voz leída pueden no representar variedades dialectales, habla espontánea ni voces infantiles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de origen pueden tener condiciones adicionales que conviene revisar antes de producción.
- `optimize=False` es obligatorio en algunos entornos, lo que reduce la velocidad de inferencia; no se documentan cuantizaciones ni despliegues optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waxal-benchmarking/voxcpm2-multilang10-full
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Modelo hermano de 28 idiomas: https://huggingface.co/waxal-benchmarking/voxcpm2-multilang28-full
- Demo en vivo (Space): https://huggingface.co/spaces/Professor/voxcpm-multilingual-demo
- Organización WAXAL: https://huggingface.co/waxal-benchmarking
- LyngualLabs: https://lynguallabs.org
- Colección AfroNet (datos de origen): https://huggingface.co/Professor
