# sanabada/data266-team26-p2-naruto-run1-lora-r16

## Resumen

El modelo `sanabada/data266-team26-p2-naruto-run1-lora-r16` es un adaptador LoRA (Low-Rank Adaptation) para generación de imágenes texto-a-imagen, entrenado sobre Stable Diffusion 1.5. Lo desarrolla el usuario sanabada en el contexto de la asignatura DATA 266 (laboratorio 2, equipo 26) y su objetivo es aprender el estilo artístico de una única franquicia de anime a partir de un conjunto de 1221 imágenes con leyendas automáticas BLIP.

Técnicamente no es un modelo completo, sino un conjunto de adaptadores de atención en el UNet de SD 1.5 (módulos to_k, to_q, to_v y to_out.0), con rango 16 y alpha 16, lo que supone 3.188.736 parámetros entrenables, un 0,37 % del UNet. El entrenamiento se realizó en una sola Tesla T4 durante 1,009 horas GPU con un pico de 3,22 GiB de memoria.

Es relevante como ejemplo reproducible de ajuste fino eficiente de difusión: el adaptador mejora de forma clara la fidelidad al dominio (KID de 0,0087 frente a 0,1117 del modelo base) sin degradar la alineación texto-imagen (CLIP score 25,32 frente a 25,28), y demuestra que con menos de 1100 imágenes y una GPU de consumo se puede especializar un modelo generativo en un estilo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion 1.5 (adaptadores en to_k, to_q, to_v, to_out.0) |
| Parametros totales | 3.188.736 parametros entrenables (0,37 % del UNet); el modelo base SD 1.5 tiene aproximadamente 860 M en el UNet |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-a-imagen; no usa contexto de tokens de lenguaje) |
| Tipos de cuantizacion | no disponible (se infiere en fp16 segun el ejemplo de la model card) |
| Idiomas soportados | no disponible (las leyendas de entrenamiento son en ingles via BLIP) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (repositorio diffusers, subcarpeta step_1000) |

## Arquitectura y entrenamiento

El adaptador se inyecta en el UNet de Stable Diffusion 1.5 con rango 16 y alpha 16, modificando únicamente las proyecciones de atención (to_k, to_q, to_v y to_out.0). El entrenamiento usó el conjunto `lambdalabs/naruto-blip-captions`: 1221 imágenes, sin corruptas ni duplicadas, divididas en 1099 de entrenamiento y 122 de test (90/10, semilla 266), recortadas al centro a 512×512 y con leyendas BLIP como prompts.

Los hiperparámetros fueron: AdamW con lr 0,0001, schedule coseno, 100 pasos de warm-up, Min-SNR con gamma 5,0, fp16, 3000 pasos con batch 4 (10,92 épocas) y dropout de leyendas del 10 % (sustituidas por prompt vacío). El checkpoint seleccionado fue el paso 1000 con fuerza 1,0, elegido sobre prompts de validación por el mayor style score (0,758) manteniendo CLIP de validación 25,84 frente a 25,87 del base menos 1,5. El coste total fue de 1,009 horas GPU en Tesla T4.

## Capacidades

- Generación de imágenes texto-a-imagen con estética de anime aprendida del conjunto de entrenamiento.
- Transferencia de estilo: aplica el estilo de la franquicia a prompts genéricos.
- Composición con el modelo base: se carga como adaptador LoRA sobre SD 1.5 y puede combinarse con otros adaptadores mediante `set_adapters`.
- Control de fuerza del adaptador mediante `adapter_weights` (el valor recomendado es 1,0).
- Prompt negativo: el ejemplo de la model card usa `nsfw, nudity, naked`.
- Inferencia con DPM-Solver++ a 30 pasos y CFG 7,5, configuración validada por el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni entrada multimodal más allá de texto.

## Casos de uso

- Prototipado de ilustración de estilo anime: cargar el adaptador sobre SD 1.5 y generar variaciones de personajes con la estética aprendida; útil para maquetas y pruebas de concepto en investigación académica.
- Estudio de eficiencia de LoRA en difusión: reproducir el experimento (3000 pasos, batch 4, T4) para comparar metodologías de ajuste fino con un coste de aproximadamente 1 hora GPU.
- Evaluación de métricas generativas: usar el par KID/CLIP reportado como referencia para validar pipelines de evaluación de modelos de difusión.
- Generación de fondos y texturas con estilo anime para proyectos no comerciales, aplicando el adaptador con fuerza moderada para mezclar con el estilo base.
- Docencia y talleres: ejemplo mínimo de entrenamiento e inferencia con diffusers y `load_lora_weights`, reproducible en GPU de consumo.
- Investigación sobre sesgo de estilo: analizar cómo un adaptador especializado arrastra prompts fuera de dominio hacia la estética aprendida, útil para estudiar deriva de dominio en modelos generativos.
- Composición de adaptadores: combinar este LoRA con otros adaptadores de SD 1.5 para experimentar con mezclas de estilo en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Este adaptador | SD 1.5 base |
|---|---|---|
| KID in-domain (20 prompts × semillas 0/1) | 0,0087 ± 0,0044 | 0,1117 |
| CLIP score | 25,32 | 25,28 |
| LPIPS diversity | 0,751 | 0,751 |
| Evaluación humana, estilo (4 evaluadores × 25 pares ciegos) | 84 % preferencia | — |
| Evaluación humana, prompt | 45 % preferencia | — |
| Style score en validación (checkpoint paso 1000) | 0,758 | — |
| CLIP de validación | 25,84 | 25,87 |

Los benchmarks se obtuvieron con 20 prompts fijos, semillas 0 y 1, DPM-Solver++ a 30 pasos y CFG 7,5. El propio autor advierte que el KID sobre 20 imágenes es ruidoso.

## Requisitos de hardware

- VRAM de inferencia: el entrenamiento usó un pico de 3,22 GiB en fp16 con batch 4; la inferencia de SD 1.5 con LoRA en fp16 requiere aproximadamente 4-6 GiB, aunque no se publica una cifra exacta.
- GPU de entrenamiento validadas: Tesla T4 (1,009 horas GPU para 3000 pasos).
- GPU de inferencia recomendadas: cualquier GPU con al menos 6-8 GiB de VRAM; cabe en consumer GPU como RTX 3060, RTX 4060, RTX 4070 y superiores.
- Despliegue: diffusers con `StableDiffusionPipeline` y `load_lora_weights` (método documentado por el autor). Otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros entrenables | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Naruto LoRA r16) | LoRA sobre SD 1.5 | 3,19 M | 512×512 | creativeml-openrail-m | Hugging Face, 51 descargas |
| SD 1.5 base | UNet completo | ~860 M | 512×512 | creativeml-openrail-m | Hugging Face |
| SDXL | UNet + refiner | ~2,6 B + 6,6 B | 1024×1024 | openrail++ | Hugging Face |
| Flux.1 dev | DiT | ~12 B | 1024×1024 | licencia no comercial | Hugging Face |

No se dispone de datos de benchmarks de adaptadores LoRA comparables de la misma franquicia en la información proporcionada.

## Limitaciones y advertencias

- Aprende el estilo de una única franquicia a partir de unas 1099 imágenes con leyendas automáticas; las leyendas genéricas impiden solicitar personajes por nombre.
- Los prompts fuera de dominio derivan hacia la estética anime aprendida.
- Los prompts composicionales (colores, recuentos, posiciones) suelen fallar.
- El KID calculado sobre 20 imágenes es ruidoso y no debe interpretarse como una medida robusta.
- Las imágenes de entrenamiento representan personajes con derechos de autor; el autor restringe el uso a investigación académica no comercial.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso; conviene revisar sus cláusulas antes de cualquier despliegue.
- Mantener activado el safety checker de SD y no usar el modelo para imitar o suplantar a personas reales.
- No hay información sobre sesgos demográficos ni sobre comportamiento multilingüe de los prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanabada/data266-team26-p2-naruto-run1-lora-r16
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Conjunto de datos: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Librería diffusers: https://github.com/huggingface/diffusers
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
