# webmp3/Sakura-Qwen-Image-2.1-Uncensored-Omni-GGUF

## Resumen

Sakura · Qwen-Image-2.1 Uncensored Omni v0.2 (GGUF) es una redistribución en formato GGUF de los pesos cuantizados de Qwen-Image-2.1 Uncensored Omni v0.2, desarrollado por ChatR Labs como un ajuste fino (fine-tune) del modelo Qwen-Image-2.1 de Qwen. La ficha la mantiene el usuario webmp3 bajo el proyecto Sakura y su objetivo es ofrecer el modelo en seis niveles de cuantización GGUF listos para usarse en `stable-diffusion.cpp` y ComfyUI, empaquetando el codificador de texto, el VAE y el adaptador de 8 pasos en el mismo repositorio.

El modelo cubre la generación de imágenes a partir de texto y la edición de imágenes existentes (image-to-image), y se publica sin filtro de prompt ni de salida, enmarcado explícitamente como material para adultos y de uso no comercial. Los metadatos del Hub indican 8.190.735.360 parámetros de peso completos y un repositorio de 46,0 GB repartido entre las distintas variantes cuantizadas.

Es relevante ahora porque demuestra que un fine-tune de un modelo de generación de imágenes de última generación puede ejecutarse con GPU de consumo de 8 a 16 GB gracias a las cuantizaciones GGUF y a un adaptador de destilación de 8 pasos, aunque con advertencias serias sobre licencia y uso responsable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión (pipeline texto-a-imagen / imagen-a-imagen) con codificador de texto Qwen3-VL-8B-Instruct; detalles internos de bloques no disponibles |
| Parámetros totales | 8.190.735.360 (pesos completos, metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K; codificador de texto en formato mmproj BF16 y Q4_K_M; VAE en safetensors bf16; adaptador LoRA fp32 |
| Idiomas soportados | No disponible |
| Licencia | `other` / `qwen-research` (uso no comercial: solo investigación o evaluación) |
| Formato de pesos | GGUF (modelo de difusión y codificador de texto), safetensors (VAE), LoRA fp32 (adaptador de 8 pasos) |

Tamaños por archivo indicados por el autor:

| Variante | Tamaño del modelo de imagen | Con `--offload-to-cpu` | Todo en GPU |
|---|---:|---|---|
| Q8_0 | 7,2 GiB | 12 GB (RTX 3060 12 GB, RTX 4070) | 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT) |
| Q6_K | 5,6 GiB | 12 GB (RTX 3060 12 GB, RTX 4070) | 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT) |
| Q5_K_M | 4,9 GiB | 8 GB (RTX 4060, RX 7600) | 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT) |
| Q4_K_M | 4,2 GiB | 8 GB (RTX 4060, RX 7600) | 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT) |
| Q3_K_M | 3,3 GiB | 8 GB (RTX 4060, RX 7600) | 12 GB (RTX 3060 12 GB, RTX 4070) |
| Q2_K | 2,6 GiB | 8 GB (RTX 4060, RX 7600) | 12 GB (RTX 3060 12 GB, RTX 4070) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión para texto-a-imagen e imagen-a-imagen que utiliza un codificador de texto multimodal Qwen3-VL-8B-Instruct (distribuido aquí como GGUF con su proyector mmproj BF16 para la ruta de visión en edición de imágenes) y un VAE de Qwen-Image en safetensors bf16 (`qwen_image_2.1_vae_bf16.safetensors`). Sobre el modelo de difusión se aplica un adaptador LoRA de destilación en fp32 (`chatrlabs-omni-turbo-v0.2-8step-fp32`) que permite generar con 8 pasos y `cfg-scale` 1,0 mediante la técnica `er_sde` y el planificador `simple`; sin adaptador, la configuración recomendada es de 35 pasos con `cfg-scale` 5,0 y prompt negativo de un solo espacio, lo que multiplica por unas nueve veces el número de pasadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO. El modelo base declarado es `chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized`, a su vez derivado de `Qwen/Qwen-Image-2.1`, y la distribución incluye etiquetas `imatrix`, lo que sugiere una cuantización guiada por matriz de importancia. El proceso de eliminación de filtros de prompt y salida es una característica del ajuste fino de ChatR Labs, no de esta redistribución.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con prompts descriptivos largos y concretos, incluyendo textos legibles dentro de la imagen (por ejemplo, títulos de carteles).
- Edición de imágenes (image-to-image): permite indicar cambios sobre una imagen de entrada mediante la opción `--llm_vision` y `-r`, describiendo la modificación en el prompt.
- Estilos muy variados: fotorrealismo, ilustración, anime, grabado ukiyo-e, póster, arte conceptual, macro de estudio.
- Control de resolución con anchura y altura múltiplos de 32; el autor muestra ejemplos a 1024×1024 y comenta que las imágenes de más de un megapíxel requieren más memoria.
- Aceleración mediante adaptador LoRA de 8 pasos incluido en el repositorio.
- Funcionamiento sin filtro de prompt ni de salida (contenido para adultos).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes: la etiqueta `conversational` del Hub no viene respaldada por ninguna descripción funcional en la model card.

## Casos de uso

- Ilustración conceptual y arte para videojuegos: generar conceptos de gran formato (ciudades flotantes, mechas, criaturas) a 1024×1024 con Q5_K_M o Q6_K en una RTX 4060 Ti de 16 GB, aprovechando el adaptador de 8 pasos para iterar rápido.
- Edición de imágenes en producción creativa: sustituir colores, objetos o fondos sobre una imagen existente usando `--llm_vision` con el proyector mmproj, sin reentrenar nada.
- Generación de carteles, portadas y material gráfico con texto en la imagen: la model card muestra un póster con título y eslogan legibles, lo que sirve para prototipado de cartelería y maquetas.
- Investigación sobre seguridad y filtrado de modelos generativos: el modelo carece de filtros, por lo que es adecuado para evaluar riesgos de jailbreak, sesgos y contenido inapropiado en entornos controlados de laboratorio.
- Despliegue en entornos con GPU de gama media: las variantes Q4_K_M y Q5_K_M caben con `--offload-to-cpu` en 8 GB (RTX 4060, RX 7600), lo que permite incorporar generación de imágenes a flujos de trabajo locales.
- Integración en ComfyUI: los archivos GGUF están etiquetados para ComfyUI y `stable-diffusion.cpp`, de modo que se pueden orquestar nodos de edición y generación dentro de pipelines visuales existentes.
- Evaluación de cuantizaciones GGUF: el repositorio ofrece seis niveles con `imatrix` y tamaños documentados, útil para estudiar la degradación de calidad frente a memoria en modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento documentado es de memoria: ChatR Labs midió unos 8 GB de memoria gráfica con su propio archivo Q5_K_M a 768×1152 sobre una RTX 5090. El autor también señala que el modo sin adaptador (35 pasos, CFG 5,0) requiere aproximadamente nueve veces más pasadas que el modo de 8 pasos. No hay cifras de latencia, throughput ni métricas de calidad objetivas (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada: los tamaños de archivo van de 2,6 GiB (Q2_K) a 7,2 GiB (Q8_0) solo para el modelo de imagen; hay que sumar el codificador de texto (Qwen3-VL-8B-Instruct en Q4_K_M o mmproj BF16) y unos 3 GiB adicionales para la imagen, según los cálculos del autor.
- GPU recomendadas por variante: Q8_0 y Q6_K con carga secuencial en 12 GB (RTX 3060 12 GB, RTX 4070) y completas en 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT); Q5_K_M y Q4_K_M con carga secuencial en 8 GB (RTX 4060, RX 7600) y completas en 16 GB; Q3_K_M y Q2_K con carga secuencial en 8 GB y completas en 12 GB.
- Cabe en GPU de consumo: sí, desde 8 GB con `--offload-to-cpu` en las cuantizaciones bajas.
- Opciones de despliegue: `stable-diffusion.cpp` (probado con `master-1352-400a530`), ComfyUI; etiqueta `endpoints_compatible` en el Hub.
- Resolución práctica: alrededor de 1 megapíxel; las imágenes mayores y la edición exigen más memoria.
- Latencia y throughput: no disponibles; solo se conoce la relación aproximada de 8 pasos frente a 35 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sakura-Qwen-Image-2.1-Uncensored-Omni-GGUF | 8.190.735.360 (completos) | No disponible | `qwen-research` (no comercial) | GGUF en Hugging Face, 46,0 GB, 2197 descargas | Seis cuantizaciones, incluye VAE, codificador y adaptador de 8 pasos |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized | No disponible | No disponible | No disponible en esta ficha | Hugging Face | Modelo base del anterior; el autor menciona medición de 8 GB en RTX 5090 a 768×1152 |
| Qwen/Qwen-Image-2.1 | No disponible | No disponible | No disponible en esta ficha | Hugging Face | Modelo original de Qwen; esta distribución es un fine-tune sin filtros |

No hay datos de benchmarks que permitan comparar calidad entre estas variantes, y no se han identificado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido: la licencia `qwen-research` limita el uso a investigación o evaluación; no se permite uso comercial según la model card.
- Contenido para adultos: el modelo está publicado sin filtro de prompt ni de salida. El autor advierte explícitamente contra generar imágenes sexuales o degradantes de personas reales sin su consentimiento, y prohíbe en absoluto cualquier imagen de este tipo con menores.
- Responsabilidad del usuario: el autor declara que la responsabilidad sobre lo generado recae en quien lo usa; no hay moderación incorporada.
- Riesgo de alucinación visual y de artefactos: como modelo de difusión sin benchmarks publicados, no hay garantía objetiva de fidelidad al prompt ni de coherencia anatómica o de texto en la imagen.
- Limitaciones de resolución: los ejemplos son de 1024×1024 y el autor indica que imágenes de más de un megapíxel, así como la edición, necesitan más memoria; anchura y altura deben ser múltiplos de 32.
- Requisito peculiar de prompt negativo: en modo sin adaptador el prompt negativo debe ser un único espacio, y se recomienda no incluir `\n` ni otras cadenas en la configuración de referencia; el modo sin adaptador multiplica por nueve las pasadas.
- Idiomas soportados: no disponibles en los metadatos; no hay garantía de que los prompts en castellano funcionen igual que en inglés.
- Sesgos conocidos: no documentados por el autor, pero al ser un fine-tune sin filtros sobre un modelo base, hereda los sesgos de su dataset de entrenamiento, que no se describe.
- Dependencia de versión: el autor probó `stable-diffusion.cpp` en `master-1352-400a530`; otras versiones pueden requerir ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen-Image-2.1-Uncensored-Omni-GGUF
- Modelo base: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo original: https://huggingface.co/Qwen/Qwen-Image-2.1
- README en chino: README_zh.md (en el repositorio de Hugging Face)
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp/releases
- Licencia: LICENSE (en el repositorio de Hugging Face)
