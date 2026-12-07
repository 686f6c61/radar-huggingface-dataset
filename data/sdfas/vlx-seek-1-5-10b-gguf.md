# sdfas/VLX-Seek-1.5-10B-GGUF

## Resumen

VLX-Seek 1.5-10B es un modelo de visión-lenguaje (VLM) orientado a detección de objetos zero-shot y grounding, desarrollado por omlab. El repositorio que nos ocupa, sdfas/VLX-Seek-1.5-10B-GGUF, contiene la conversión a formato GGUF del checkpoint original, empaquetada para su uso con el runtime C++/GGML de Asher-1/VLX-Seek-GGML, un motor de inferencia sin dependencias de Python en tiempo de ejecución.

La arquitectura es un pipeline multimodal en cadena: un detector de propuestas WeDetect-Uni genera regiones candidatas, una torre visual principal basada en Qwen3.5-VL y una torre auxiliar C-RADIOv4 con SimpleFPN extraen características, un módulo HFRE codifica las regiones y un LLM Qwen3.5 de 10B produce la salida final. El resultado es un sistema capaz de localizar y etiquetar objetos descritos en lenguaje natural sobre una imagen, con soporte para múltiples idiomas de consulta (inglés y chino).

La relevancia de esta conversión radica en que permite ejecutar el modelo completo sin Python, con paridad token a token respecto al backend oficial en las precisiones f16 y q8_0, y con un rendimiento de decodificación superior (hasta 2,2 veces más rápido en q8_0 sobre CUDA). Esto facilita el despliegue en entornos embebidos, aplicaciones de escritorio o servicios con requisitos estrictos de dependencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: WeDetect-Uni (propuestas) + Qwen3.5-VL (torre visual principal) + C-RADIOv4 con SimpleFPN (torre auxiliar) + HFRE (codificación de regiones) + Qwen3.5 LLM 10B |
| Parametros totales | 10B (según nombre del modelo; el dato de safetensors de 253.824 no es coherente con el tamaño declarado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, q8_0, f32 (detector requiere f32 obligatoriamente) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de cadena completa para detección y grounding visual. El primer componente es WeDetect-Uni, un detector de propuestas que genera un conjunto de cajas candidatas; este componente debe permanecer en f32 porque su salida condiciona directamente las regiones que procesa el LLM. A continuación, la torre visual principal (Qwen3.5-VL) y una torre auxiliar C-RADIOv4 con SimpleFPN extraen características multimodales. El módulo HFRE (fused CUDA RoIAlign) codifica las regiones propuestas, y finalmente el LLM Qwen3.5 de 10B genera la respuesta en texto (etiquetas, cajas o descripciones).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio GGUF se centra en los aspectos de conversión, paridad numérica y rendimiento del runtime C++/GGML, no en los detalles del entrenamiento del modelo base. La innovación técnica destacable es la paridad token a token con el backend oficial de Python en las precisiones f16 y q8_0, verificada mediante benchmarks con generación greedy, y la implementación de un runtime sin Python con API C estable para integración.

## Capacidades

- Detección de objetos zero-shot: localiza y etiqueta objetos descritos en lenguaje natural sobre una imagen.
- Grounding visual: asocia expresiones textuales a regiones concretas de la imagen.
- Generación de texto multimodal: responde en formato image-text-to-text.
- Soporte multilingüe limitado a inglés y chino.
- Pipeline completo de propuestas, codificación de regiones y generación mediante LLM.
- API C estable (vlx_seek_capi.h) para integración en aplicaciones embebidas.
- Ejecución sin Python en tiempo de inferencia (solo se requiere Python para la conversión inicial).
- Compatibilidad con CPU, CUDA y Vulkan en el runtime C++/GGML.

## Casos de uso

- Detección de objetos en imágenes de vigilancia: el modelo permite consultas como "persona; coche; bicicleta" y devuelve cajas delimitadoras con etiquetas, adecuado para sistemas de monitorización que requieren ejecución sin Python en dispositivos perimetrales.
- Análisis de imágenes médicas o industriales: grounding de regiones de interés descritas textualmente, con la ventaja de que el detector de propuestas en f32 mantiene la precisión de las cajas.
- Automatización de inventario visual: identificación y localización de productos en estanterías o almacenes mediante consultas en lenguaje natural, con despliegue en GPU consumer (RTX 4090) gracias a la cuantización q8_0.
- Moderación de contenido visual: detección de elementos específicos (por ejemplo, "cuchillo; arma") en imágenes subidas por usuarios, integrable mediante la API C en servicios backend.
- Robótica y navegación asistida: localización de obstáculos u objetos relevantes descritos por el operador, con latencia de primer token de aproximadamente 113 ms en CUDA q8_0.
- Investigación en visión por computador: banco de pruebas para experimentos de grounding y detección zero-shot con paridad verificada respecto al backend oficial, útil para reproducibilidad.
- Procesamiento por lotes de imágenes en pipelines de datos: el throughput de decodificación de 93,3 tok/s en CUDA q8_0 permite procesar grandes volúmenes de imágenes con descripciones textuales.

## Benchmarks y rendimiento

La model card proporciona datos de latencia y throughput del runtime C++/GGML comparados con el backend oficial de Python, medidos en una RTX 4090 con generación greedy:

| Métrica | CUDA q8_0 | Vulkan q8_0 | CUDA f16 | Vulkan f16 | Python (referencia) |
|---|---|---|---|---|---|
| Decodificación (tok/s) | 93,3 | 90,7 | 54,5 | 52,1 | 42,9 |
| TTFT (ms, estado estacionario) | 113 | no disponible | no disponible | no disponible | 109 |
| Ratio TTFT vs Python | 1,04x | no disponible | 1,46x | no disponible | 1,0x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, COCO mAP, etc.) en la información disponible. Los datos de paridad indican identidad token a token en generación greedy para f16 y q8_0, con ratios de ruido numérico de 0,8 a 2,0 en q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: el LLM en f16 ocupa 17,9 GB y en q8_0 9,5 GB; la torre visual suma 2,02 GB en f16 o 1,35 GB en q8_0; el detector WeDetect-Uni requiere 431 MB en f32. El total en q8_0 ronda los 11,3 GB, y en f16 supera los 20 GB.
- GPU recomendadas: RTX 4090 (verificada en los benchmarks), A100 y H100 para despliegues de mayor volumen; el runtime soporta CUDA y Vulkan.
- Cabe en GPU consumer: sí, en configuraciones q8_0 con al menos 12 GB de VRAM (por ejemplo, RTX 4070 Ti o superior); la configuración f16 requiere alrededor de 24 GB.
- Opciones de despliegue: runtime C++/GGML propietario del repositorio Asher-1/VLX-Seek-GGML (compilación con CMake, soporte CUDA y Vulkan); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: decodificación de 93,3 tok/s en CUDA q8_0 y 54,5 tok/s en CUDA f16; TTFT de 113 ms en CUDA q8_0. La CPU no es un objetivo de latencia (dominada por prefill).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base omlab/VLX-Seek-1.5-10B es el referente directo, pero no se han publicado comparativas con otros VLM de detección zero-shot (como Grounding DINO, Florence-2 o Qwen2.5-VL) en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| VLX-Seek 1.5-10B (GGUF) | 10B | no disponible | apache-2.0 | GGUF |
| omlab/VLX-Seek-1.5-10B | 10B | no disponible | apache-2.0 | safetensors (presumiblemente) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El detector de propuestas WeDetect-Uni debe ejecutarse en f32; usar q8_0 o f16 altera el conjunto de cajas propuestas y, por tanto, la salida final.
- Los idiomas soportados se limitan a inglés y chino; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación o limitaciones de contexto del modelo base.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las licencias de los componentes individuales (Qwen3.5, C-RADIOv4, WeDetect-Uni) antes de un despliegue en producción.
- El runtime C++/GGML es específico de este repositorio y no es compatible con ecosistemas estándar como llama.cpp u Ollama; la integración requiere compilación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El dato de parámetros totales en safetensors (253.824) no es coherente con el tamaño declarado de 10B; se recomienda tratarlo con cautela.
- La fecha de creación del repositorio (2026-12-07) es futura respecto a la fecha actual, lo que puede indicar un error en los metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sdfas/VLX-Seek-1.5-10B-GGUF
- Modelo base: https://huggingface.co/omlab/VLX-Seek-1.5-10B
- Runtime C++/GGML: https://github.com/Asher-1/VLX-Seek-GGML
- Benchmarks del runtime: https://github.com/Asher-1/VLX-Seek-GGML/tree/main/cpp_ggml/benchmarks
- Directorio de gráficos de benchmarks: https://github.com/Asher-1/VLX-Seek-GGML/tree/main/cpp_ggml/benchmarks/charts
- Scripts de conversión: https://github.com/Asher-1/VLX-Seek-GGML/tree/main/cpp_ggml/scripts
- Repositorio GGML: https://github.com/ggml-org/ggml
