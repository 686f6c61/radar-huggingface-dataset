# NovaeonStudio/qwen-image-2.1-mflux-q8

## Resumen

Qwen-Image-2.1 · mflux-q8 es una cuantización de 8 bits del modelo de difusión texto-a-imagen Qwen/Qwen-Image-2.1, empaquetada por Novaeon.Studio para ejecutarse de forma nativa sobre Apple Silicon mediante la librería mflux (Apple MLX). El objetivo es ofrecer un paquete listo para cargar en Mac sin necesidad de descargar los pesos en precisión completa (más de 40 GB) ni recurrir a cuantización en tiempo de ejecución. Los pesos no se han modificado: es una cuantización directa del modelo base, sin fine-tuning ni fusiones.

El modelo base es un transformer de difusión (DiT) de Qwen con un codificador de texto Qwen2.5-VL y un VAE de imagen. Esta build ocupa unos 22 GB en disco y requiere aproximadamente 18,4 GB de memoria unificada en pico, lo que la hace viable en equipos Apple Silicon con 24 GB o más. En un M5 Max de 128 GB rinde a unos 1,4 s por paso, con borradores de 8 pasos en torno a 14 segundos a 768².

Es relevante ahora porque, según el autor, cuando apareció la versión 2.1 no existía un paquete de 8 bits compatible con mflux, solo el modelo base en precisión completa. Esta build cubre ese hueco con un perfil de servicio documentado, un formato nativo de mflux y pesos ya cuantizados. La licencia es de investigación (Qwen Research License), por lo que el uso comercial queda restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) con codificador de texto Qwen2.5-VL y VAE de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (mflux-save --quantize 8); pesos ya cuantizados |
| Idiomas soportados | en |
| Licencia | qwen-research-license (solo investigación y evaluación; uso comercial requiere licencia aparte de Qwen) |
| Formato de pesos | safetensors (shards por componente: transformer, text_encoder, vae, processor) |
| Modelo base | Qwen/Qwen-Image-2.1 (relación: quantized, pesos sin modificar) |
| Tamaño en disco | ~22 GB |
| Memoria en pico | ~18,4 GB (768², 8 pasos) |
| Motor de inferencia | mflux 0.20.0 o superior (Apple MLX) |
| Librería | mflux |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema del modelo base Qwen-Image-2.1: un transformer de difusión (DiT) para la generación de imágenes, acompañado de un codificador de texto Qwen2.5-VL y un VAE de imagen. El repositorio organiza los componentes en carpetas separadas (`transformer/` con shards 0–3 más índice, `text_encoder/` con shards 0–7 más índice, `vae/` y `processor/` con tokenizador y plantilla de chat). Esta build es una cuantización de 8 bits realizada con `mflux-save --quantize 8`; no se ha aplicado fine-tuning, RLHF ni fusiones de pesos, por lo que las capacidades de generación corresponden al modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación del modelo original en la información proporcionada. La innovación destacable de esta build es operativa más que arquitectónica: empaquetado nativo para MLX, carga en segundos, formato safetensors por componente y un perfil de servicio documentado con pasos y guidance recomendados. El modelo base mantiene coherencia con muy pocos pasos (8 pasos con guidance 1.0), lo que abarata los borradores.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con resolución configurable, típicamente entre 1024 y 1536 píxeles por lado en múltiplos de 16.
- Elevada fidelidad en materiales, iluminación y realismo fotográfico, según las recomendaciones de prompting del autor.
- Generación con pocos pasos: funciona con 8 pasos y guidance 1.0 para borradores rápidos, y 20–30 pasos con guidance 2.5–3.5 para resultados finales.
- Control de reproducibilidad mediante semilla fija.
- Soporte de proporciones variables, incluyendo formatos panorámicos (por ejemplo, 1792×1008) y cuadrados (1328²).
- Generación de texto renderizado limitada: puede garabatear cadenas largas, por lo que se recomienda componer texto y logotipos reales después.
- Idioma de prompting: inglés (único idioma declarado).
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento, ya que es un modelo de difusión texto-a-imagen.

## Casos de uso

- Prototipado rápido de imágenes en Mac: usar la configuración de 8 pasos y guidance 1.0 para generar borradores en unos 14 segundos a 768² y validar direcciones visuales antes de invertir en renders finales.
- Fotografía de producto simulada: el modelo responde bien a lenguaje de lentes e iluminación ("85 mm", "rim light", "volumetric"), lo que permite generar bodegones de producto sobre mármol oscuro o fondos de estudio con luz de contorno.
- Ilustración de arquitectura y escenas: con resoluciones panorámicas como 1792×1008 se pueden generar corredores de centros de datos, interiores o exteriores con iluminación volumétrica y detalle cinematográfico.
- Exploración de paletas de marca: el autor recomienda dirigir una paleta consistente mediante el prompt (por ejemplo, "midnight navy background, amber-to-coral glow, indigo accents") para mantener coherencia visual en series de imágenes.
- Estudios de forma y composición abstracta: con 8 pasos y guidance 1.0 se obtienen estudios rápidos de forma que sirven como material de referencia para diseño.
- Generación local sin conexión en estaciones de trabajo Apple Silicon: al requerir unos 18 GB de memoria en pico, se puede ejecutar en un Mac con 24 GB o más sin depender de servicios en la nube, útil en entornos con requisitos de privacidad.
- Investigación y evaluación de modelos de difusión: la licencia de investigación permite usar el paquete para experimentos académicos y comparativas de cuantización en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (tipo MMLU, FID u otros) en la información disponible. El autor sí documenta medidas de rendimiento en hardware concreto:

| Resolucion | Pasos | Tiempo | Memoria en pico |
|---|---|---|---|
| 768² | 8 | ~14 s | ~18,4 GB |
| 1328² | 8 | ~30 s (incluye carga) | ~18 GB |

Medido en un Apple M5 Max con 128 GB de memoria unificada, en 8 bits. El tiempo escala de forma aproximadamente lineal con el número de pasos y el área de píxeles. La primera llamada incluye un coste único de carga del modelo; las llamadas posteriores con el modelo residente son más rápidas. La velocidad indicada es de ~1,4 s por paso.

## Requisitos de hardware

- VRAM/memoria estimada: ~18,4 GB en pico a 768² con 8 pasos; ~18 GB a 1328² con 8 pasos. En disco, ~22 GB.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor indica que es cómodo en máquinas con 24 GB o más; la build se creó y midió en un Apple M5 Max de 128 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma nativa, ya que el paquete está empaquetado para Apple MLX y la librería mflux. No se documenta soporte para CUDA en esta build.
- ¿Cabe en GPU de consumo? No se documenta para GPU de consumo; el requisito declarado es Apple Silicon con 24 GB o más de memoria unificada.
- Despliegue: mflux 0.20.0 o superior, mediante el comando `mflux-generate-qwen-2.1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: ~1,4 s por paso en M5 Max; ~14 s para 8 pasos a 768²; ~30 s para 8 pasos a 1328² incluyendo carga.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La comparación más directa posible es con su propio modelo base:

| Modelo | Cuantizacion | Tamaño en disco | Memoria en pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovaeonStudio/qwen-image-2.1-mflux-q8 | 8 bits (mflux) | ~22 GB | ~18,4 GB (768², 8 pasos) | qwen-research-license | Hugging Face, vía mflux |
| Qwen/Qwen-Image-2.1 (base) | precisión completa | más de 40 GB según el autor | no disponible | qwen-research-license | Hugging Face |

Para el resto de alternativas de la misma categoría (modelos de difusión texto-a-imagen): no disponible.

## Limitaciones y advertencias

- Licencia restrictiva: se distribuye bajo la Qwen Research License Agreement, solo para investigación o evaluación. Cualquier uso comercial requiere una licencia separada de Qwen (model-business@notice.qwencloud.com).
- Idioma: solo se declara inglés para el prompting; no se documenta soporte multilingüe.
- Texto renderizado: como la mayoría de modelos de difusión, puede garabatear cadenas largas; se recomienda componer texto y logotipos reales después de generar la imagen.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero al ser una cuantización directa del modelo base hereda los del modelo original, que no se detallan.
- Alucinación visual: no se documenta una evaluación específica; al ser un modelo generativo de imágenes, puede producir detalles incoherentes, especialmente en texto y estructuras finas.
- Restricción de plataforma: el paquete está empaquetado para Apple MLX y la librería mflux; no se documenta compatibilidad con CUDA ni con otros motores de inferencia.
- No volver a cuantizar: el modelo ya está cuantizado a 8 bits; el autor advierte de no pasar `--quantize` de nuevo.
- Resolución: se recomiendan múltiplos de 16 y un rango de 1024–1536 por lado; 1328² es el valor por defecto sugerido.
- Reproducibilidad: para resultados reproducibles hay que fijar la semilla; sin ella, las salidas varían entre ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/qwen-image-2.1-mflux-q8
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Librería mflux: https://github.com/filipstrand/mflux
- Novaeon.Studio: https://novaeon.studio/
- Licencia (copia en el repositorio): LICENSE
- Atribución (copia en el repositorio): NOTICE
- Contacto de licencias comerciales de Qwen: model-business@notice.qwencloud.com
