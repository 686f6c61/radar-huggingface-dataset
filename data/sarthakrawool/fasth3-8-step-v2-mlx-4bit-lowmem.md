# SarthakRawool/FastH3-8-Step-V2-MLX-4bit-LowMem

## Resumen

FastH3 8-Step V2 MLX 4-bit (low memory) es una conversión cuantizada a 4 bits para Apple Silicon del modelo FastVideo-FastH3-8-Step-V2, un derivado destilado a 8 pasos de MiniMax H3. Lo publica SarthakRawool como build MLX pensada para Shuttrr, la aplicación de generación de vídeo del propio autor, y permite generar vídeo con audio sincronizado a partir de texto, o a partir de un primer o último fotograma, en Macs con chip Apple. El modelo base es de FastVideo; la arquitectura subyacente (transformer de difusión, codificador de texto Qwen3-VL-32B, VAEs de vídeo y audio) es de MiniMax.

La relevancia de esta ficha es doble. Por un lado, demuestra que es viable ejecutar un generador de vídeo-audio de gran tamano en hardware de consumo Apple mediante cuantización agresiva y streaming de pesos desde el SSD: el transformer en 4 bits ocupa 25 GB y, con solo dos bloques en memoria, la generación consume unos 6,2 GB de pico. Por otro, arrastra una restricción territorial severa: la licencia MiniMax H3 Community no permite su uso en la Unión Europea, Reino Unido, Corea del Sur ni Estados Unidos, lo que limita su aplicabilidad para buena parte del público objetivo de esta web.

El repositorio pesa unos 65 GB y se distribuye en safetensors con la librería MLX. No es un modelo de lenguaje: es un pipeline text-to-video y text-to-audio-video, por lo que las métricas de benchmarks de NLP no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (MiniMax H3) con codificador de texto Qwen3-VL-32B (50 capas) y torre de visión; VAEs de vídeo y audio separados; decodificador de detalle 2x opcional |
| Parametros totales | no disponible (el repo ocupa unos 65 GB; el transformer cuantizado, 25 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado por el codificador Qwen3-VL-32B; no se especifica) |
| Tipos de cuantizacion | 4 bits (group 64) en atención y feed-forward; 8 bits en modulación, gate y text embedder; bf16 disponible como referencia |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license_name: minimax-h3-community); uso restringido al "Applicable Territory" (excluye UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | safetensors (MLX), un archivo por bloque en el transformer |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada de FastVideo-FastH3-8-Step-V2, que a su vez es una destilación a 8 pasos de MiniMax H3. La pila incluye un transformer de difusión con atención y feed-forward en 4 bits (group 64), mientras que las capas de modulación, gate y el embedder de texto se mantienen en 8 bits para preservar calidad. El codificador de texto es Qwen3-VL-32B (50 capas) con su torre de visión, lo que habilita la condición por primer o último fotograma (image-to-video). Los VAEs de vídeo y audio se mantienen sin modificar, y se incluye el decodificador de detalle MiniMax-H3-X2-Detail-v1 para el modo 2x.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esos detalles corresponden al modelo original de MiniMax y no se reproducen en la model card. La innovación técnica destacable de esta build es el streaming de pesos desde el SSD: Shuttrr carga solo dos bloques del transformer en memoria a la vez, lo que reduce el pico de generación a unos 6,2 GB. La decodificación se realiza aparte y eleva el pico total a 13,6 GB en 864x480 y 16-19 GB en el modo 1280x704 con decodificador 2x. La generación usa kernels de atención VSA enrutados y la gramática de prompt propia de MiniMax H3, con un esquema de fotogramas de 17n+5.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación de vídeo con audio a partir de un primer o último fotograma (image-to-video), gracias a la torre de visión del codificador Qwen3-VL.
- Generación de audio sincronizado con el vídeo (text-to-audio-video).
- Destilación a 8 pasos: inferencia rápida en comparación con modelos de difusión de decenas de pasos.
- Decodificador de detalle 2x opcional para aumentar resolución (por ejemplo, 640x352 a 1280x704).
- Ejecución en Apple Silicon mediante MLX, con streaming de pesos desde SSD.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje agéntico.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado de vídeo publicitario en Mac: generar clips cortos de unos 5 segundos con sonido a 864x480 en unos 3,5 minutos, suficiente para validar guiones y ritmo antes de producir en alta calidad.
- Iteración de storyboards: usar el modo image-to-video con primer y último fotograma para animar transiciones entre dos ilustraciones y evaluar la continuidad de una secuencia.
- Creación de contenido para redes sociales: el modo 640x352 con decodificador 2x entrega 1280x704 en 109-123 segundos, adecuado para piezas verticales u horizontales de formato corto.
- Doblaje y sonorización automática de clips: al generar audio sincronizado, sirve para producir borradores con voz y ambiente sin pasar por un estudio de sonido.
- Investigación en generación audiovisual: el build MLX permite reproducir experimentos de destilación a 8 pasos y cuantización 4 bits en hardware de consumo, comparando fidelidad frente a bf16.
- Integración en aplicaciones de escritorio para macOS: Shuttrr ya lo integra; otros desarrolladores pueden reutilizar el pipeline MLX para añadir generación de vídeo-audio a sus apps nativas.
- Demos y educación: el bajo pico de memoria de generación (unos 6,2 GB) permite mostrar generación de vídeo en un Mac Studio de 64 GB sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye mediciones de rendimiento de inferencia en un Mac Studio M5 Max de 64 GB con Shuttrr (prompt "porch", seed 7, 124 fotogramas = 5,2 s con sonido):

| Configuracion | Por paso | Clip completo | Pico de memoria (MLX) |
|---|---|---|---|
| 864x480, 4 bits con streaming desde SSD (2 bloques en memoria) | 21,0-22,6 s | 208-218 s | 13,6 GB (generación 6,2 GB; el resto es decodificación) |
| 864x480, bf16 con streaming (referencia) | 25,2 s | 249 s | 13,6 GB |
| 640x352 + decodificador 2x = 1280x704, bf16 con streaming | 11,0-11,7 s | 109-123 s | 16-19 GB (decodificación) |

La cuantización 4 bits produce clips limpios con todas las palabras inteligibles, pero no genera los mismos fotogramas que bf16: misma escena y acción, una toma ligeramente distinta. No se han medido Macs más pequeños.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 13,6 GB de pico en 864x480 (6,2 GB solo para generación) y 16-19 GB en 1280x704 con decodificador 2x.
- Hardware medido: Mac Studio M5 Max con 64 GB de memoria unificada.
- Cabe en Apple Silicon de consumo: sí, siempre que se disponga de al menos unos 16-20 GB de memoria unificada y espacio en SSD para los 65 GB del repo; el streaming reduce el requisito de memoria a costa de latencia.
- GPU recomendadas: Apple Silicon (M-series); no se documenta soporte para CUDA, A100, H100 ni RTX 4090 en esta build MLX.
- Opciones de despliegue: MLX y la aplicación Shuttrr (0.3.9 o posterior); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline.
- Latencia y throughput: 21,0-22,6 s por paso a 864x480 en 4 bits; 11,0-11,7 s por paso a 640x352 con decodificador 2x en bf16. Clip de 124 fotogramas en 208-218 s (4 bits) o 109-123 s (modo 2x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastH3-8-Step-V2-MLX-4bit-LowMem (este) | no disponible (repo 65 GB; transformer 25 GB) | no disponible | 21-22,6 s/paso a 864x480; 13,6 GB pico | MiniMax H3 Community (excluye UE, UK, Corea del Sur, EE. UU.) | Hugging Face, MLX, integrado en Shuttrr |
| FastVideo-FastH3-8-Step-V2 (base) | no disponible | no disponible | no disponible | MiniMax H3 Community | Hugging Face |
| MiniMax H3 (original) | no disponible | no disponible | no disponible | MiniMax H3 Community | Distribución oficial de MiniMax |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Restricción territorial: la licencia MiniMax H3 Community solo permite uso, modificación y redistribución dentro del "Applicable Territory", que excluye expresamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos. No debe descargarse ni usarse en esos territorios.
- Uso comercial condicionado: se exige mostrar "MiniMax H3" en los productos comerciales y solicitar autorización separada a MiniMax si los ingresos anuales superan los 20 millones de dólares.
- Prohibición de mejora de otros modelos: los resultados generados no pueden usarse para mejorar otros modelos de IA.
- Obligación de conservar LICENSE y NOTICE con cualquier copia, y marcar los archivos modificados.
- La cuantización 4 bits no reproduce los fotogramas de bf16: misma escena y acción, pero una toma distinta; puede haber diferencias de detalle y coherencia temporal.
- Solo se ha medido en un Mac Studio M5 Max de 64 GB; el rendimiento en Macs más pequeños es desconocido.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación visual y de audio: no cuantificado en la model card.
- Idiomas soportados: no disponibles.
- Requiere aceptar la licencia antes de la descarga en Shuttrr; el pipeline no es un modelo de lenguaje y no soporta tool calling ni agentes.
- Es una conversión no oficial, no respaldada por MiniMax ni por FastVideo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SarthakRawool/FastH3-8-Step-V2-MLX-4bit-LowMem
- Modelo base: https://huggingface.co/FastVideo/FastVideo-FastH3-8-Step-V2
- Repositorio de Shuttrr: https://github.com/sarthakrawool/shuttrr
- Licencia (LICENSE en el repo): https://huggingface.co/SarthakRawool/FastH3-8-Step-V2-MLX-4bit-LowMem/blob/main/LICENSE
