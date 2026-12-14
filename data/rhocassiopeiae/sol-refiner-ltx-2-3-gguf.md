# RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF

## Resumen

SoL-Refiner LTX-2.3 One-Step es un modelo de refinado de vídeo (video-to-video) desarrollado por NVIDIA a partir de Lightricks LTX-2.3, orientado a la restauración generativa y mejora de calidad de vídeo en un único paso de inferencia. Esta ficha describe la cuantización comunitaria publicada por RhoCassiopeiae en formato GGUF, que redistribuye los pesos del modelo original en versiones comprimidas para reducir requisitos de almacenamiento y memoria de inferencia. El modelo cuenta con aproximadamente 19.700 millones de parámetros según los metadatos del Hub.

La relevancia de esta publicación radica en que permite ejecutar un modelo de refinado de vídeo de gran tamano en hardware más modesto: las variantes cuantizadas van desde 9,16 GB (Q4_K video-only) hasta 22,0 GB (Q8_0 completo). Se ofrecen dos familias de archivos: una completa que conserva la arquitectura transformer audio-vídeo original, y otra "video-only" que elimina los tensores de audio y la atención cruzada audio-vídeo para flujos de trabajo exclusivamente de vídeo.

Es importante subrayar que se trata de una modificación comunitaria, no de una versión oficial de NVIDIA ni de Lightricks, y que su uso y redistribución quedan sujetos a la LTX-2 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer audio-vídeo (LTX-2.3); variante video-only sin tensores de audio |
| Parametros totales | 19.714.944.369 (~19,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (en variante completa y video-only) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2-community-license-agreement (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión para audio y vídeo derivado de Lightricks LTX-2.3 y refinado por NVIDIA como SoL-Refiner en configuración "One-Step", es decir, diseñado para producir el refinado en un solo paso de inferencia en lugar de un proceso iterativo de múltiples pasos. La arquitectura original incluye componentes de audio y atención cruzada audio-vídeo; la variante video-only de esta cuantización elimina esos tensores para reducir tamano y uso de VRAM.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO (poco habituales en modelos de difusión de vídeo). La modificación aplicada en este repositorio consiste exclusivamente en la cuantización de los pesos y en la eliminación de tensores de audio para las variantes video-only; el autor indica que no se distribuye la implementación privada de cuantización ni su flujo de trabajo.

## Capacidades

- Refinado y restauración de vídeo en un solo paso (one-step): mejora de calidad sobre un vídeo de entrada.
- Procesamiento video-to-video: toma un clip existente y genera una versión refinada.
- Variante completa con soporte de audio: conserva los componentes de audio y la atención cruzada audio-vídeo.
- Variante video-only: procesamiento exclusivo de vídeo, sin generación ni procesamiento de audio.
- Integración en flujos de restauración generativa de vídeo (por ejemplo, mediante el motor SOLARYS de la aplicación Chromastering).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual.

## Casos de uso

- Restauración de metraje antiguo o degradado: el modelo recibe un clip de baja calidad y devuelve una versión refinada en un solo paso, lo que reduce el coste computacional frente a pipelines iterativos.
- Remasterización de archivo audiovisual: usando la variante completa (Q6_K o Q8_0) se puede refinar vídeo preservando la pista de audio asociada.
- Postproducción de vídeo en estudio: integración en una aplicación de codificación y análisis de calidad como Chromastering para mejorar la calidad percibida antes de la codificación final.
- Mejora de vídeo generado por IA: refinar la salida de modelos de generación de vídeo para reducir artefactos y aumentar nitidez.
- Procesamiento en hardware de consumo: las variantes video-only Q4_K (9,16 GB) y Q6_K (12,5 GB) permiten ejecutar el refinado en GPUs con 12-16 GB de VRAM.
- Pipelines de mejora por lotes: al ser one-step, el coste por clip es bajo, lo que facilita procesar grandes volúmenes de vídeo en servidores con GPUs de 24 GB o más.
- Investigación en restauración generativa: servir como base cuantizada para experimentar con técnicas de refinado de vídeo sin necesidad de los pesos completos en precisión original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante. Q4_K video-only (9,16 GB de pesos) requiere aproximadamente 10-12 GB de VRAM; Q6_K video-only (12,5 GB) en torno a 14-16 GB; Q8_0 video-only (15,6 GB) alrededor de 17-19 GB. Las variantes completas con audio requieren más: Q4_K 12,8 GB, Q6_K 17,5 GB y Q8_0 22,0 GB de pesos, más overhead de activaciones.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para las variantes video-only Q6_K y Q8_0; A100 40/80 GB y H100 para las variantes completas Q8_0 y para procesamiento por lotes.
- Cabe en GPU de consumo: sí, las variantes video-only Q4_K y Q6_K en GPUs de 12-16 GB; la Q8_0 video-only en GPUs de 24 GB.
- Opciones de despliegue: motores de inferencia compatibles con GGUF y con el conjunto de tensores del modelo (el autor advierte que las variantes video-only requieren un motor capaz de cargar el conjunto reducido de tensores). No se especifican en la información disponible integraciones concretas con llama.cpp, Ollama, vLLM o TGI, que en su mayoría están orientados a modelos de lenguaje y no a difusión de vídeo.
- Latencia y throughput: no disponibles. Al ser one-step, el coste por clip es inferior al de modelos de difusión multi-paso, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoL-Refiner LTX-2.3 One-Step (esta cuantización GGUF) | ~19,7 mil millones | no disponible | Refinado de vídeo one-step (GGUF) | LTX-2 Community License | Hugging Face (comunidad) |
| SoL-Refiner LTX-2.3 One-Step (original NVIDIA) | ~19,7 mil millones | no disponible | Refinado de vídeo one-step (pesos completos) | LTX-2 Community License | Hugging Face (Efficient-Large-Model) |
| Lightricks LTX-2.3 | no disponible | no disponible | Generación/refinado de vídeo y audio | LTX-2 Community License | Hugging Face (Lightricks) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Se trata de una modificación comunitaria, no oficial; el autor no garantiza equivalencia numérica exacta con los pesos originales.
- La cuantización puede alterar la precisión numérica y la calidad de salida respecto al modelo en precisión completa.
- Las variantes video-only no pueden generar ni procesar audio y requieren un motor de inferencia compatible con el conjunto reducido de tensores; usarlas con un motor que espere los tensores de audio fallará.
- Riesgo de artefactos o alucinaciones visuales inherente a los modelos generativos de vídeo; no se documentan sesgos específicos.
- La licencia LTX-2 Community License Agreement impone restricciones de uso y redistribución; es imprescindible revisarla antes de cualquier uso comercial.
- No se documentan idiomas soportados ni longitud de contexto; no aplica el concepto de ventana de contexto textual habitual.
- El repositorio ocupa 207 GB en total; conviene descargar solo la variante necesaria.
- No se aportan datos de benchmarks, latencia ni throughput, lo que dificulta estimar el rendimiento en producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF
- Modelo base (NVIDIA SoL-Refiner LTX-2.3 One-Step): https://huggingface.co/Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step
- Proyecto NVIDIA SoL-Refiner: https://nvlabs.github.io/Sana/Sol-Refiner/
- Lightricks LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Aplicación Chromastering: https://www.chromastering.app
