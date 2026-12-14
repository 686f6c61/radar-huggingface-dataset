# TUaxhuiax/nimbus-theme-generator

## Resumen

Nimbus Theme Generator es un adaptador LoRA para Stable Diffusion XL que transforma breves descripciones de diseño (design briefs) en paquetes completos de tokens de sistema de diseño: colores, escalas de espaciado, rampas tipográficas y estados de componentes. Lo desarrolla TUaxhuiax bajo el paraguas del Nimbus Design Kit y se publica con licencia Apache-2.0. Su propuesta es inusual: en lugar de generar imágenes fotorrealistas, emplea el pipeline de difusión para producir artefactos estructurados de diseño representables como JSON.

El modelo resuelve un problema concreto del flujo de trabajo frontend: arrancar un sistema de diseño desde cero requiere decisiones coordinadas de paleta, tipografía y espaciado que suelen consumir horas de trabajo manual. Nimbus propone generar un `tokens.json` coherente a partir de una frase como "calm fintech dashboard, dense spacing, high contrast", manteniendo nombres semánticos estables entre ejecuciones (por ejemplo `color.surface.raised`).

Se apoya en `stabilityai/stable-diffusion-xl-base-1.0` y se entrenó sobre el dataset complementario Nimbus UI Screens. El adaptador tiene rango 16 y alpha 32, y se distribuye en formato safetensors para cargarse con la librería diffusers. Es un modelo muy reciente (octubre de 2026) y con nula tracción pública en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (UNet + VAE + text encoders) |
| Parametros totales | no disponible (adaptador LoRA con rango 16 y alpha 32; el modelo base SDXL tiene 2.600 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompts de texto; el modelo base usa CLIP con 77 tokens por chunk) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en bf16/safetensors; admite las cuantizaciones del modelo base) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`nimbus_theme_lora.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre Stable Diffusion XL, un modelo de difusión latente compuesto por un UNet, un VAE y dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG). El entrenamiento se realizó durante 12.000 pasos con batch size 4 en precisión bf16 y gradient checkpointing, sobre el dataset Nimbus UI Screens, que el autor publica como complemento.

La innovación práctica del proyecto no está en la arquitectura, sino en el uso del pipeline de difusión como generador de artefactos estructurados: el adaptador aprende a mapear descripciones textuales a representaciones de tokens de diseño. El autor menciona además un `token_linter` que rechaza pares de contraste inaccesibles, lo que sugiere un post-procesado que valida los tokens generados contra criterios de accesibilidad. No se documentan detalles sobre el volumen del dataset, la composición exacta ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Generación de paquetes `tokens.json` completos a partir de un brief de una línea.
- Producción de tokens de color, escalas de espaciado, rampas tipográficas y estados de componentes.
- Mantenimiento de nombres semánticos estables entre ejecuciones (por ejemplo `color.surface.raised`).
- Re-skinning de marca: acepta un `tokens.json` existente como semilla.
- Validación de accesibilidad mediante `token_linter`, que descarta pares de contraste no conformes.
- Soporte de prompts en inglés; no se documenta capacidad multilingüe.
- No soporta generación de imágenes fotorrealistas ni assets visuales generales, según la propia model card.

## Casos de uso

- Arranque de sistemas de diseño: un equipo frontend puede pasar un brief como "calm fintech dashboard, dense spacing, high contrast" y obtener un `tokens.json` inicial que sirva de base para iterar en Figma o en código.
- Re-skinning de marca: dado un `tokens.json` existente de un producto, el adaptador permite generar variantes de tema manteniendo la estructura semántica de los tokens, útil para productos con múltiples marcas o líneas de negocio.
- Prototipado rápido en herramientas de diseño: integrar el adaptador en un plugin que genere paletas y escalas tipográficas coherentes antes de que el equipo de diseño intervenga.
- Generación de temas para dashboards internos: con briefs cortos y controlados (3-8 palabras clave, según el autor) se obtienen temas completos para aplicaciones de datos o paneles administrativos.
- Validación de accesibilidad en pipelines de CI: el `token_linter` puede ejecutarse sobre los tokens generados para bloquear combinaciones de contraste que incumplan WCAG antes de llegar a producción.
- Exploración de variantes controladas: generar varias propuestas de tema a partir del mismo brief para comparar alternativas de espaciado y color en fases tempranas de diseño.
- Documentación de sistemas de diseño: producir artefactos de tokens reproducibles que sirvan como referencia en la documentación interna del equipo.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son las métricas de evaluación sobre 2.000 briefs retenidos, con CLIP score y validez de tokens:

| Split | CLIP score | Validez de tokens |
|---|---|---|
| In-domain | 0.312 | 99,4% |
| Out-of-domain | 0.274 | 96,1% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo de generación de imágenes y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; el modelo base SDXL requiere aproximadamente 8-10 GB en fp16 y en torno a 6-8 GB con optimizaciones de memoria.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción; RTX 4090 o RTX 3090 para uso individual.
- Cabe en GPU consumer: sí, en RTX 3060 de 12 GB o superiores con fp16 y técnicas de offloading; en GPUs de 8 GB puede requerir `enable_model_cpu_offload` o cuantización del UNet.
- Opciones de despliegue: diffusers (carga nativa del LoRA), ComfyUI, Automatic1111 y otros frontends compatibles con LoRA de SDXL; no se documenta soporte de vLLM, llama.cpp ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la categoría de generación de tokens de diseño mediante difusión. Como referencia del modelo base y de adaptadores LoRA de SDXL:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimbus Theme Generator | LoRA r16 sobre SDXL | no aplica | CLIP 0.312 in-domain | Apache-2.0 | Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 | 2.600 M | 77 tokens por chunk | Referencia del modelo base | CreativeML Open RAIL++-M | Hugging Face |
| Adaptadores LoRA genéricos para SDXL | variable (r4-r128) | no aplica | no disponible | variable | Hugging Face |

La comparación con alternativas específicas de generación de sistemas de diseño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Deriva ocasional de nombres de tokens en `snake_case` para palabras compuestas; el autor indica que los nombres compuestos se dividen en límites camelCase antes del renderizado.
- Las paletas grandes (más de 24 colores) pueden truncarse.
- No emite tokens de movimiento ni de interacción, lo que limita su uso en sistemas de diseño que cubran animaciones o estados transaccionales.
- Solo soporta inglés; no se documenta capacidad multilingüe.
- No es un modelo de imagen general: la model card excluye explícitamente la generación de assets fotorrealistas.
- Riesgo de alucinación en tokens: aunque el `token_linter` filtra contrastes inaccesibles, no se documenta validación semántica de los nombres generados.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base SDXL (CreativeML Open RAIL++-M) al redistribuir el conjunto.
- Modelo sin descargas ni likes en el momento de la ficha: no hay evidencia de uso en producción ni de validación por terceros.
- El contacto del autor remite a un "design-tools tracker" sin URL pública documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TUaxhuiax/nimbus-theme-generator
- Dataset complementario: https://huggingface.co/datasets/TUaxhuiax/nimbus-ui-screens
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Librería diffusers: https://github.com/huggingface/diffusers
