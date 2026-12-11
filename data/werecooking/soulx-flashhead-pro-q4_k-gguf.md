# WeReCooking/SoulX-FlashHead-Pro-Q4_K-GGUF

## Resumen

SoulX-FlashHead Pro Q4_K es una conversión al formato GGUF del checkpoint Pro del modelo SoulX-FlashHead-1_3B, desarrollado originalmente por Soul-AILab. Se trata de un modelo generativo de vídeo especializado en *talking heads*: a partir de un retrato de referencia y una pista de audio de conducción, sintetiza vídeo facial con articulación labial sincronizada. La conversión la firma el usuario WeReCooking y está pensada para ejecutarse en el navegador mediante WebGPU, usando la implementación audio.cpp.

El paquete cuantiza el transformador de difusión (DiT) a Q4_K, mientras que conserva el VAE de Wan 2.1 en BF16 y el codificador de audio Wav2Vec2 en FP32. El resultado es un único fichero de aproximadamente 1,5 GB (frente a los 2,25 GB de la variante Q8_0), lo que reduce en torno a un tercio la descarga a costa de una ligera pérdida de fidelidad respecto al checkpoint de referencia.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar generación de vídeo con sincronización labial en hardware de consumo (una RTX 5090) y directamente desde Chrome vía WebGPU, un escenario poco habitual para modelos de difusión de vídeo. El modelo base tiene 1.728.958.387 parámetros y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con VAE de Wan 2.1 y codificador de audio Wav2Vec2 |
| Parámetros totales | 1.728.958.387 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K (DiT); Q8_0 disponible como comparación; VAE en BF16; audio encoder en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (audio.cpp), pesos originales en safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusión para generación de vídeo: un DiT procesa latentes condicionados por un retrato de referencia y por las características de audio extraídas con Wav2Vec2-base-960h. La decodificación de los latentes a fotogramas la realiza el VAE de Wan 2.1, que se mantiene en BF16 para preservar calidad. En esta conversión concreta, el DiT contiene 308 tensores Q4_K, 525 tensores BF16 y 10 tensores FP16, lo que indica una cuantización selectiva: solo una parte del DiT se cuantiza a 4 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La conversión emplea el mapeo Pro de audio.cpp y la herramienta audiocpp_gguf con tipo q4_k y las precisiones originales para VAE y audio. La inferencia se realiza con cuatro pasos de denoising y fragmentos de 28 fotogramas.

## Capacidades

- Generación de vídeo de *talking head* a partir de un retrato y audio de conducción.
- Sincronización labial con audio mono de 16 kHz.
- Salida de vídeo a 320x320 píxeles en la configuración probada.
- Ejecución en navegador mediante WebGPU/WASM64 (implementación audio.cpp).
- Generación por fragmentos (*chunks*) de 28 fotogramas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos de pensamiento, visión general ni audio de salida.

## Casos de uso

- Creación de avatares parlantes para vídeo corporativo: el modelo genera un presentador sintético a partir de un retrato fijo y una locución grabada, útil para formación interna o comunicados sin rodaje.
- Doblaje y localización de vídeo: sustituyendo la pista de audio de un vídeo existente por una traducción, el modelo puede regenerar la articulación labial sincronizada con el nuevo audio.
- Prototipado rápido de personajes en el navegador: gracias a la implementación WebGPU, un diseñador puede probar avatares directamente en Chrome sin instalar un stack de GPU dedicado.
- Asistentes virtuales con cara: integración en interfaces web donde un avatar responde con voz y gesto facial sincronizado, aprovechando la ejecución en cliente.
- Generación de contenido para redes sociales: producción de clips cortos de un personaje con audio pregrabado sin necesidad de un estudio de captura de movimiento.
- Investigación en generación de vídeo: el paquete Q4_K sirve como banco de pruebas para estudiar el impacto de la cuantización en la calidad de la articulación y la estabilidad temporal.
- Demostraciones educativas de difusión de vídeo: el tamaño reducido (1,5 GB) y la ejecución en navegador facilitan mostrar el funcionamiento interno de un DiT de vídeo en entornos docentes.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad, no de calidad en benchmarks estándar. Se obtuvieron en una RTX 5090 con Chrome WebGPU, retrato y semilla idénticos, audio mono de 16 kHz, salida 320x320 y cuatro pasos de denoising, con tres fragmentos de 28 fotogramas por ejecución (se miden los dos últimos).

| Formato DiT | Tamaño del paquete (bytes) | Tiempos de chunk en caliente | FPS generados |
|---|---:|---|---:|
| Q8_0 Pro (comparación) | 2.245.474.144 | 14,73 / 14,90 s | 1,89 |
| Q4_K Pro | 1.498.085.216 | 14,50 / 14,25 s | 1,95 |

El Q4_K no alcanza el objetivo de 15 FPS. Solo la decodificación del VAE de Wan tardó entre 3,52 y 3,56 s por chunk en caliente, frente al presupuesto de 1,87 s para todas las etapas a 15 FPS. Una muestra pareada de tres fotogramas entre Q8 y Q4_K dio 16,19 dB de PSNR; el autor advierte que compara dos trayectorias renderizadas y no constituye una valoración perceptual de calidad. No se evaluaron la articulación del habla ni sesiones largas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete Q4_K ocupa 1,5 GB en disco y el Q8_0 2,25 GB, por lo que la VRAM necesaria será superior a esas cifras por los buffers de activación y el VAE.
- GPU probada: una RTX 5090 ejecutando Chrome WebGPU.
- Compatibilidad con GPU de consumo: el autor demuestra funcionamiento en una RTX 5090; no se documenta en modelos inferiores.
- Opciones de despliegue: implementación WebGPU/WASM64 de audio.cpp (familia soulx_flashhead); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: aproximadamente 14,3-14,9 s por chunk de 28 fotogramas en caliente (Q4_K), equivalente a 1,95 FPS generados; el VAE de Wan consume 3,52-3,56 s por chunk.
- Se documentan además pruebas de kernels alternativos (proyección feed-forward en WebGPU con INT8 y rotación Hadamard, 2,94 ms de mediana; ruNNtime 0.5.0, 49,24 ms por bloque sintético; LiteRT.js 2.6.0, 10,71-21,46 ms en una convolución 3D reescrita), que son sondas de componentes y no benchmarks del modelo completo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación interna es entre el propio Q4_K y el Q8_0 del mismo checkpoint:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoulX-FlashHead Pro Q4_K | 1.728.958.387 | no disponible | 1,95 FPS (RTX 5090, WebGPU) | Apache 2.0 | GGUF, audio.cpp |
| SoulX-FlashHead Pro Q8_0 | 1.728.958.387 | no disponible | 1,89 FPS (RTX 5090, WebGPU) | Apache 2.0 | GGUF, audio.cpp |

## Limitaciones y advertencias

- El Q4_K no alcanza el objetivo de 15 FPS; la decodificación del VAE de Wan por sí sola excede el presupuesto de tiempo para todas las etapas.
- La diferencia de PSNR de 16,19 dB frente al Q8_0 indica divergencia en las trayectorias generadas; no es una medida de calidad perceptual, pero sugiere que la cuantización altera expresiones y poses finales.
- No se evaluaron la articulación del habla ni sesiones largas, por lo que el comportamiento en producciones extensas es desconocido.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación visual: no documentado, pero inherente a los modelos generativos de vídeo.
- Idiomas soportados no disponibles; el codificador de audio es Wav2Vec2-base-960h, entrenado originalmente en inglés, lo que puede limitar la sincronización con otros idiomas.
- La licencia Apache 2.0 del paquete se hereda del modelo base; conviene verificar las licencias de los componentes (VAE de Wan 2.1 y Wav2Vec2) antes de uso comercial.
- El modelo genera únicamente vídeo a partir de audio y retrato; no incluye motor de diálogo, que debe aportarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WeReCooking/SoulX-FlashHead-Pro-Q4_K-GGUF
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-FlashHead-1_3B
- Codificador de audio Wav2Vec2: https://huggingface.co/facebook/wav2vec2-base-960h
- Documentación de audio.cpp para la familia soulx_flashhead: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/soulx_flashhead.md
