# Wasserstoff-AI/odin-bifrost

## Resumen

Wstf-Odin-Bifröst es un motor de generación de vídeo cinematográfico de código abierto publicado por Wasserstoff Innovation (Wasserstoff-AI) bajo licencia Apache-2.0. No se trata de un único modelo de difusión, sino de un pipeline de cuatro etapas que combina un escenario 3D físico escrito en Rust con Vulkan, dos backbones de generación de vídeo de la familia Wan (Wan2.2-TI2V-5B y Wan2.1-VACE-14B), un conjunto de adaptadores LoRA especializados que actúan como mezcla de expertos (MoE) sobre el backbone de 14B, y un módulo de superresolución temporal (FlashVSR-v1.1) que eleva la salida a 1080p.

El objetivo declarado es resolver problemas clásicos de los generadores de vídeo: movimiento poco realista (extremidades robóticas, marcha acelerada, cruce de rodillas), lip-sync limitado a primeros planos y falta de control físico de la escena. Para ello separa el control geométrico determinista (etapa "antes de la IA": cámaras, esqueletos de 96 huesos, máscaras y profundidad por actor) de la síntesis neuronal, y añade un acabado óptico determinista posterior.

El modelo está orientado a escenas conversacionales multilingües, con soporte específico de hindi e inglés, y a la generación de planos con lenguaje corporal completo. El repositorio ocupa 1,3 GB y se distribuye en formato diffusers/safetensors con adaptadores PEFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: escenario 3D en Rust/Vulkan + difusión de vídeo (Wan2.1-VACE-14B y Wan2.2-TI2V-5B) con LoRA-MoE dinámico + superresolución temporal FlashVSR-v1.1 |
| Parámetros totales | 14B (tier Pro, backbone Wan2.1-VACE-14B) y 5B (tier Fast, Wan2.2-TI2V-5B) |
| Parámetros activos | No disponible (la etiqueta "mixture-of-experts" se refiere a adaptadores LoRA conmutables, no a un MoE de parámetros dispersos) |
| Longitud de contexto | No disponible (modelo de vídeo; no aplica ventana de tokens de texto) |
| Tipos de cuantización | No especificados en la model card; el tier Pro se ejecuta en BF16 |
| Idiomas soportados | Inglés (en), hindi (hi), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT individuales en `weights/`), integración con diffusers |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro etapas. La etapa 1 (`bifrost-stage-rs` + `cinema_studio.html`) es un escenario 3D puro en Rust con Vulkan que emula lentes cinematográficas rectilíneas de 24–135 mm sin distorsión de 360°, mundos en escala métrica SI (1 unidad = 1,0 m), rigs humanos vestidos de 96 huesos con retargeting biomecánico de la marcha (`male_casual`, `boy_explorer`, `female_casual`) y máscaras de profundidad e `object_id` exactas por actor. La etapa 2 ofrece dos niveles: el tier Fast usa Wan2.2-TI2V-5B para texto-a-vídeo e imagen-a-vídeo nativo a 1280×704 y 24 FPS con encadenado de primer/último fotograma; el tier Pro monta sobre un único backbone Wan2.1-VACE-14B en BF16 varios expertos LoRA conmutables en caliente: `motion_physics_v3` (experto de locomoción de alto ruido, rank 32, sigma en [0,22, 0,98], 160 pasos, entrenado con metraje real de viandantes a 16 FPS y escala 1,000×), `eyes_face_v2` (experto de mirada y parpadeo de bajo ruido, rank 32, sigma en [0,02, 0,65], 120 pasos, con refinamiento espacial de ojos a 512 px), `audio_lipsync_v2` (sincronización labial a 25 FPS con gestos corporales) y 12 LoRA de entidad sin parpadeo. La etapa 2.5 aplica FlashVSR-v1.1, una superresolución de vídeo por difusión temporal en un solo paso con atención dispersa restringida por localidad (LCSA) implementada en PyTorch puro, sin compilación CUDA en C++. La etapa 3 (`post_grade.py`) aplica un acabado óptico determinista con perfiles tipo ARRI Alexa Natural, Kodak Vision3 500T, Kodak Portra 400 y Neutral Rec.709.

No se detalla en la información disponible el volumen de tokens o clips de entrenamiento de los backbones Wan, ni si hubo RLHF o DPO; los adaptadores LoRA indican recetas de ajuste supervisado con número de pasos y rangos de sigma concretos.

## Capacidades

- Generación de vídeo texto-a-vídeo e imagen-a-vídeo con encadenado de primer y último fotograma.
- Generación de vídeo con audio: lip-sync a 25 FPS sincronizado con habla, incluyendo hindi, y gestos de cuerpo, brazos y manos en planos de medio cuerpo 16:9.
- Control 3D determinista: cámaras con lentes físicas, escala métrica, esqueletos de 96 huesos y retargeting de estilos de marcha.
- Mezcla de expertos LoRA conmutable en caliente sobre un único backbone de 14B (locomoción, mirada/parpadeo, lip-sync, entidades).
- Superresolución de vídeo de 480p/720p a 1080p/2K con preservación del audio AAC sincronizado.
- Acabado cinematográfico determinista con perfiles de color de película.
- Soporte multilingüe centrado en inglés e hindi.
- No se menciona soporte de tool calling ni de razonamiento multi-paso; es un modelo generativo de vídeo, no un LLM.

## Casos de uso

- Publicidad y contenido de marca con personajes conversacionales: el pipeline permite generar escenas de medio cuerpo con habla sincronizada en hindi e inglés y aplicar después un grade de película, útil para campañas localizadas sin rodaje.
- Doblaje y localización de vídeo: `audio_lipsync_v2` sincroniza el movimiento labial con una pista de audio dada a 25 FPS, lo que permite adaptar un clip existente a otro idioma manteniendo el lenguaje corporal.
- Previsualización cinematográfica (previz): la etapa Rust/Vulkan genera planos con cámaras de 24–135 mm, profundidad y máscaras por actor que sirven como base de composición antes de la síntesis neuronal.
- Creación de vídeo para redes sociales a partir de una sola imagen: el tier Fast de 5B produce clips de 81 fotogramas (3,4 s) a 1280×704 en unos 2 min 47 s en una RTX 6000 Ada, adecuado para iteración rápida.
- Restauración y reescalado de metraje: FlashVSR-v1.1 eleva clips de 480p/720p a 1080p/2K en 26–76 s por clip conservando el audio, útil para archivos o material de baja resolución.
- Animación de personajes con física creíble: el retargeting de marcha y el experto `motion_physics_v3` permiten generar viandantes con cadencia realista para videojuegos, simulaciones o contenido educativo.
- Prototipado de escenas 3D con control fino: estudios pequeños pueden montar el escenario Rust y sustituir o reentrenar adaptadores LoRA individuales sin tocar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas operativas: generación de 81 fotogramas (3,4 s) en 2 min 47 s en 1× RTX 6000 Ada para el tier 5B, superresolución a 1080p en 26–76 s por clip y valores de `strobe` (por ejemplo 1,008–1,095) como indicador interno de estabilidad temporal.

## Requisitos de hardware

- Tier Fast (Wan2.2-TI2V-5B): cabe en GPUs de consumo de 16–24 GB de VRAM según la model card; ejemplo medido en 1× RTX 6000 Ada.
- Tier Pro (Wan2.1-VACE-14B en BF16): requiere VRAM sustancialmente mayor; no se especifica cifra exacta, pero un backbone de 14B en BF16 implica del orden de 28 GB solo en pesos, por lo que se recomiendan A100 80 GB, H100 o RTX 6000 Ada con suficiente memoria.
- Superresolución FlashVSR-v1.1: implementada en PyTorch puro, sin compilación CUDA en C++, lo que facilita el despliegue.
- Despliegue: integración con diffusers; la etapa 3D requiere toolchain de Rust y Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vídeo).
- Latencia y throughput: 2 min 47 s por clip de 3,4 s en el tier 5B; 26–76 s por clip en el enhancer. No hay datos de throughput para el tier 14B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wstf-Odin-Bifröst (tier Pro) | 14B (VACE) + LoRA-MoE | Clips cortos con lip-sync a 25 FPS | Apache-2.0 | Hugging Face, diffusers |
| Wstf-Odin-Bifröst (tier Fast) | 5B (TI2V) | 81 fotogramas a 24 FPS | Apache-2.0 | Hugging Face, diffusers |
| Wan2.1-VACE-14B (base) | 14B | No disponible | No disponible en esta ficha | Hugging Face |
| Wan2.2-TI2V-5B (base) | 5B | No disponible | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros generadores de vídeo en la información proporcionada; la comparación se limita a los modelos base declarados.

## Limitaciones y advertencias

- La model card es fundamentalmente promocional y no incluye evaluación cuantitativa frente a otros modelos; los claims de calidad no están respaldados por benchmarks públicos.
- El "MoE" es una mezcla de adaptadores LoRA conmutables, no un modelo de mezcla de expertos con enrutamiento disperso; conviene no confundir ambos conceptos al planificar el despliegue.
- El tier Pro exige un backbone de 14B en BF16 y varios adaptadores adicionales, con requisitos de VRAM elevados y sin cifras oficiales publicadas.
- El soporte de idiomas se limita a inglés, hindi y una etiqueta genérica "multilingual"; no hay evidencia de calidad en otras lenguas.
- Riesgo de alucinación visual y artefactos temporales inherente a la difusión de vídeo; los valores `strobe` reportados son métricas internas del autor, no estándares.
- La licencia Apache-2.0 permite uso comercial, pero los modelos base Wan y FlashVSR pueden tener condiciones propias que deben verificarse por separado.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- No hay información sobre sesgos demográficos, de género o culturales en los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-bifrost
- Sitio del autor: https://thewasserstoff.com
- Modelo base Wan2.1-VACE-14B: https://huggingface.co/Wan-AI/Wan2.1-VACE-14B
- Modelo base Wan2.2-TI2V-5B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
