# zkwr1081/Moss-image-anime-lora-GGUF

## Resumen

MOSS-Image Anime LoRA GGUF es un adaptador LoRA en formato GGUF para el modelo de difusión de texto a imagen MOSS-Image, desarrollado por el usuario zkwr1081 a partir del adaptador original de axiomofmind. El adaptador aplica un estilo anime seinen de acción, con iluminación cinematográfica, personajes adultos expresivos, siluetas marcadas y entornos densos. Se distribuye como conversión independiente en F16 del LoRA canónico (step 2000) y de una variante alternativa (step 1500), y está pensado para aplicarse en tiempo de inferencia sobre el transformer base MOSS-Image-SFT-GGUF sin necesidad de fusionar pesos.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de estilo listo para usarse con stable-diffusion.cpp en entornos con recursos limitados; por otro, aclara qué componentes adicionales son necesarios (transformer base, codificador de texto Qwen3.5-9B, tokenizer y VAE) y cuáles no se incluyen en el repositorio. El adaptador tiene 37.158.912 parámetros y ocupa 0,2 GB en el repositorio, con dos ficheros GGUF de 70,9 MiB cada uno.

El modelo no incluye el transformer de difusión base ni el codificador de texto ni el VAE: es exclusivamente un adaptador. Su licencia es Apache 2.0 y el pipeline declarado es text-to-image. No se dispone de información sobre idiomas soportados ni de benchmarks de calidad de imagen en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre transformer de difusión MOSS-Image; rank 16, alpha 16 |
| Parámetros totales | 37.158.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 (GGUF); el transformer base admite Q8_0 y Q4_K_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (504 tensores LoRA en F16) |
| Modelo base | axiomofmind/Moss-Image-SFT-GGUF |
| Prompt de instancia | moss_seinen_style (trigger registrado, opcional en la configuración recomendada) |
| Tamaño de fichero | 70,9 MiB por adaptador (step 2000 y step 1500) |
| Commit de conversión | stable-diffusion.cpp b13a482 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas del transformer de difusión de MOSS-Image. Se entrenó contra MOSS-Image-Base durante 2.000 pasos y se convirtió a GGUF F16 de forma independiente desde el fichero `pytorch_lora_weights.safetensors` canónico. Los objetivos del transformer son compatibles con MOSS-Image-SFT, que produjo los mejores resultados de evaluación según el autor. La variante step 1500 proviene de un checkpoint intermedio del mismo entrenamiento y se comporta bien con escalas 0,7 y 1,0.

La conversión se realizó con `sd-cli.exe -M convert` usando `--type f16`, `--convert-name` y 16 hilos. El adaptador se aplica en tiempo de inferencia con `--lora-apply-mode at_runtime`, lo que permite ajustar la intensidad del estilo sin crear un modelo fusionado por cada cuantización del base. En la validación controlada se aplicaron 504/504 tensores LoRA tanto en el adaptador canónico como en el alternativo. No se dispone de información sobre la composición del dataset de entrenamiento, el número de imágenes, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio mecanismo LoRA.

## Capacidades

- Aplicación de estilo anime seinen sobre el modelo base MOSS-Image: acción dramática, iluminación cinematográfica, personajes adultos expresivos, siluetas fuertes y entornos densos.
- Generación de texto a imagen a 1024×1024 con el pipeline de stable-diffusion.cpp.
- Ajuste de intensidad del estilo mediante escala LoRA (recomendado 1,0 para step 2000; 0,7 o 1,0 para step 1500).
- Compatibilidad con prompts en lenguaje natural que incluyan "anime character" o "anime characters" sin necesidad del trigger `moss_seinen_style`.
- Aplicación en tiempo de ejecución sobre transformer cuantizado (validado con Q8_0; Q4_K_S usa la misma arquitectura y objetivos LoRA).
- No incluye capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un adaptador de imagen.

## Casos de uso

- Ilustración de portadas para cómics o novelas seinen: el adaptador produce composiciones de acción con iluminación dramática y siluetas marcadas, adecuadas para portadas de estilo adulto; se usaría con el transformer Q8_0 y prompts descriptivos de escena.
- Concept art para videojuegos con estética anime: permite generar variaciones de personajes y entornos en 1024×1024 con 50 pasos y CFG 3, integrable en un pipeline de previsualización rápida.
- Storyboarding de escenas de acción: la combinación de prompt natural y escala LoRA 1,0 permite iterar sobre encuadres y composiciones sin reentrenar el modelo base.
- Generación de fondos y entornos densos para animación: el estilo enfatiza entornos ricos en detalle, útil para previsualizar escenarios antes de producirlos a mano.
- Pruebas de estilo en flujos con recursos limitados: al ser un GGUF F16 de 70,9 MiB aplicable en tiempo de ejecución, se puede probar el estilo sobre distintas cuantizaciones del base sin duplicar modelos fusionados.
- Evaluación comparativa de adaptadores: la presencia de dos checkpoints (step 2000 y step 1500) permite comparar estilos y escalas en el mismo pipeline con semilla y parámetros fijos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. El autor proporciona únicamente comprobaciones de correctitud temporal sobre una NVIDIA RTX PRO 6000 Blackwell Max-Q:

| Ejecución | Muestreo | Extremo a extremo |
|---|---:|---:|
| SFT Q8_0 sin LoRA | 41,40 s | 46,26 s |
| SFT Q8_0 + LoRA F16 GGUF | 55,41 s | 60,36 s |

Estos tiempos corresponden a 1024×1024, 50 pasos, CFG 3, Euler/discrete, flow shift 5 y semilla 101, y el propio autor indica que son comprobaciones de correctitud, no benchmarks generales de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; depende del transformer base (Q8_0 o Q4_K_S), del codificador de texto Qwen3.5-9B y del VAE, no solo del adaptador (70,9 MiB).
- GPU recomendadas: el autor validó en NVIDIA RTX PRO 6000 Blackwell Max-Q; no se especifican otras GPU.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; el codificador de texto Qwen3.5-9B y el transformer de difusión condicionan el requisito real.
- Opciones de despliegue: stable-diffusion.cpp con soporte MOSS (compilación específica), mediante `sd-cli.exe` y los wrappers PowerShell y Bash incluidos en `examples/`.
- Latencia y throughput: 60,36 s extremo a extremo con LoRA a 1024×1024, 50 pasos, CFG 3 en la GPU citada; sin LoRA, 46,26 s.
- Componentes obligatorios: transformer base MOSS-Image-SFT-GGUF, codificador de texto Qwen3.5-9B, `tokenizer.json` oficial de MOSS y VAE oficial MOSS/FLUX.2.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros adaptadores LoRA de anime para MOSS-Image ni comparativas con alternativas de la misma categoría (por ejemplo, LoRAs para SDXL o FLUX). No se dispone de parámetros, contexto ni rendimiento de modelos comparables en la información consultada.

## Limitaciones y advertencias

- El repositorio no contiene el transformer base, el codificador de texto, el tokenizer ni el VAE; sin esos componentes el adaptador no es funcional.
- Puede producir anatomía, manos, caras, texto y objetos mecánicos malformados, según advierte el propio autor.
- Uso previsto restringido a generación creativa lícita con personajes adultos ficticios de anime y entornos relacionados.
- El trigger registrado `moss_seinen_style` existe, pero las configuraciones preferidas lo omiten; usarlo o no cambia el resultado y debe validarse por caso.
- La variante step 1500 solo se comprobó con una verificación de carga en tiempo de ejecución a escala 0,7 (504/504 tensores), no de calidad de imagen.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación visual más allá de los defectos de generación citados.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las licencias del modelo base y del codificador de texto Qwen3.5-9B, que se distribuyen por separado.
- Los tiempos reportados corresponden a una GPU profesional concreta y no deben extrapolarse a otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zkwr1081/Moss-image-anime-lora-GGUF
- Modelo base (GGUF): https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
- LoRA original: https://huggingface.co/axiomofmind/Moss-image-anime-lora
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
