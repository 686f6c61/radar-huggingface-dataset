# venusleeyous/xielinyue-moss-lora

## Resumen

Xie Linyue (谢临月) es un LoRA de personaje para el modelo de generación de imágenes MOSS-Image, desarrollado por el usuario venusleeyous. No se trata de un modelo fundacional, sino de un adaptador de bajo rango entrenado sobre el checkpoint oficial `MOSS-Image-Base` para reproducir de forma consistente un personaje femenino concreto, con especial énfasis en estética hanfu (traje tradicional chino) y retratos fotorrealistas.

El adaptador se entrenó con un conjunto de 50 imágenes de alta resolución del personaje y se publica en tres checkpoints seleccionados (pasos 1050, 1350 y 1500) de un entrenamiento total de 1800 pasos. El autor documenta una metodología de selección de checkpoints basada en pruebas controladas en ComfyUI sobre varias bases de inferencia, lo que resulta útil para quien quiera reproducir el resultado.

Es relevante para desarrolladores e investigadores que trabajen con pipelines de text-to-image orientados a personajes consistentes, ya que incluye una configuración de inferencia detallada (sampler, CFG, SLG, resoluciones) y pesos con SHA-256 verificable. El repositorio ocupa 0,4 GB y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MOSS-Image, transformer de difusión |
| Parametros totales | no disponible (rango LoRA: linear 32 / alpha 32, bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolución recomendada 896x1344 o 848x1488) |
| Tipos de cuantizacion | pesos LoRA en bf16; base de entrenamiento bf16; inferencia documentada con base int8 (convrot8) |
| Idiomas soportados | zh, en (prompts) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 0,4 GB |
| Trigger word | 谢临月 |
| Checkpoints publicados | step1050, step1350, step1500 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 (linear 32, alpha 32) en precisión bf16, aplicado sobre el modelo base MOSS-Image (`moss_image_base_bf16.safetensors`). Se entrenó con AI-Toolkit usando la arquitectura `moss_image:base` con cuantización `convrot8`. Una decisión técnica destacable es la exclusión de la capa 22 (`ignore_if_contains: ["layers.22."]`) para preservar la pureza del contraste en la guía SkipLayerGuidance (SLG), que el autor configura sobre esa misma capa en inferencia.

Los hiperparámetros documentados son: learning rate 0,00015 con scheduler constante, optimizador adamw8bit, `timestep_type: shift`, batch size 1, acumulación de gradiente 2, resolución de entrenamiento [512, 1024] y 1800 pasos totales. El conjunto de datos consta de 50 imágenes de alta resolución del personaje, compartiendo fuente de datos con otro LoRA del mismo autor para Krea 2. El autor reporta que el checkpoint 1500 corresponde al mínimo de loss medio del ciclo (0,6290) y que a partir de 1650 aparece sobreajuste del filtro de piel del dataset, con caída de nitidez.

## Capacidades

- Generación de retratos fotorrealistas de un personaje concreto (Xie Linyue) mediante el trigger word 谢临月.
- Reproducción de estética hanfu (vestimenta tradicional china) y escenas de época.
- Retratos modernos: abrigo contemporáneo, corte bob, escenas nocturnas urbanas.
- Composición de cuerpo completo en escenarios como jardines del sur de China (江南园林).
- Control de escenas mediante prompts naturales en chino (recomendado) o inglés.
- Integración en ComfyUI mediante `LoraLoaderModelOnly` con fuerza 1.0 (hasta 1.10 en bases de fuerte prior realista).
- Compatibilidad con múltiples bases de inferencia MOSS-Image (SFT int8, Moody-Moss-Mix, PaxSinica, entre otras).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de imagen.

## Casos de uso

- Producción de ilustraciones de personaje consistente: usar el checkpoint 1050 con fuerza 1.0 y prompts en chino para obtener retratos de alta nitidez en escenas de época y modernas, manteniendo el mismo rostro entre imágenes.
- Diseño de vestuario hanfu: generar variaciones de atuendo tradicional sobre el mismo personaje para catálogos o referencias de cosplay, aprovechando la cobertura del entrenamiento en esta estética.
- Storyboarding de narrativa visual: encadenar prompts de escena (jardín, cafetería nocturna, calle urbana) con el mismo personaje para mantener continuidad visual en un cómic o novela ligera.
- Pruebas de bases de inferencia: el repositorio documenta configuraciones para cuatro bases distintas, lo que permite evaluar cómo interactúa un LoRA de personaje con distintos priors realistas.
- Prototipado rápido en ComfyUI: con resoluciones 896x1344 y 25 pasos con sampler `er_sde` y CFG 3.0, el flujo es ligero y adecuado para iteración local.
- Investigación sobre sobreajuste en LoRA de personajes: los tres checkpoints publicados (1050, 1350, 1500) permiten estudiar el efecto del número de pasos en nitidez y fidelidad facial bajo condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta comparaciones visuales cualitativas entre checkpoints (s0900, s1050, s1350, s1500) en cuatro escenas ortogonales con la base `moss_image_sft_int8_convrot` y dos escenas con `Moody-Moss-Mix-V7.1`, pero sin métricas numéricas (FID, CLIP score, similitud facial).

## Requisitos de hardware

- El adaptador pesa 0,4 GB; el requisito real lo marca el modelo base MOSS-Image, no el LoRA.
- VRAM estimada: no disponible de forma oficial; la inferencia documentada usa base int8 (`moss_image_sft_int8_convrot`) con VAE `flux2-vae` y text encoder `qwen3.5_9b_int8_convrot`, lo que sugiere un consumo elevado, probablemente por encima de 16 GB en configuraciones int8.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del text encoder (9B) y la base de difusión, se requiere GPU de gama alta (A100, H100 o RTX 4090) para un flujo cómodo.
- Despliegue: ComfyUI es el entorno documentado por el autor, con nodos `LoraLoaderModelOnly`, `SkipLayerGuidanceDiTSimple` y sampler `er_sde`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xielinyue-moss-lora (este) | LoRA de personaje | MOSS-Image | 896x1344 / 848x1488 | no disponible | Hugging Face |
| xielinyue-lora (Krea 2) | LoRA de personaje | Krea 2 | no disponible | no disponible | Hugging Face (mismo autor) |
| LoRA de personaje genérico sobre Flux/SDXL | LoRA de personaje | Flux / SDXL | variable | variable | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparables entre estos adaptadores en la información proporcionada.

## Limitaciones y advertencias

- Es un LoRA de un personaje concreto: no sirve como modelo general de generación; su uso está limitado a la identidad y estética entrenadas.
- Riesgo de sobreajuste: el autor advierte que a partir del paso 1650 se filtra el filtro de piel del dataset y cae la nitidez; los checkpoints publicados evitan ese régimen, pero el margen es estrecho.
- Dependencia de la base: los resultados varían según la base de inferencia (SFT int8, Moody-Moss-Mix, PaxSinica, etc.) y la fuerza del LoRA; no hay garantía de comportamiento fuera de las combinaciones documentadas.
- Idiomas: prompts recomendados en chino; el soporte en inglés está declarado pero no se detalla su calidad.
- Licencia no especificada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Riesgo de alucinación visual y artefactos en composiciones complejas (cuerpo completo, múltiples personajes) no evaluado en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- Fecha de creación declarada en 2026-12-10, posterior a la consulta habitual; verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/venusleeyous/xielinyue-moss-lora
- LoRA del mismo personaje para Krea 2: https://huggingface.co/venusleeyous/xielinyue-lora
- Configuración de entrenamiento: config.yaml (incluido en el repositorio)
- Checkpoints: xielinyue_moss_lora_step1050.safetensors, xielinyue_moss_lora_step1350.safetensors, xielinyue_moss_lora_step1500.safetensors
