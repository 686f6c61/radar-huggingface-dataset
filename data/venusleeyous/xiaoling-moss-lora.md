# venusleeyous/xiaoling-moss-lora

## Resumen

Xiaoling (小玲) es un LoRA de personaje para el modelo de generación de imágenes MOSS-Image, desarrollado por el usuario venusleeyous. Se trata de un adaptador de bajo rango entrenado sobre el checkpoint base oficial `moss_image_base_bf16.safetensors` con un conjunto de 86 imágenes de alta resolución de un personaje femenino concreto. Su función es fijar la identidad facial y el estilo del personaje bajo la palabra de activación `xiaoling`, de modo que el modelo base genere retratos consistentes del mismo rostro en distintas escenas, iluminaciones y encuadres.

El adaptador se distribuye en tres checkpoints seleccionados tras un barrido de pasos de entrenamiento (2000, 2200 y 2800), cada uno con un perfil distinto de nitidez y fidelidad facial. El repo ocupa 0,4 GB e incluye la configuración de entrenamiento completa (AI-Toolkit) y ejemplos comparativos. Está pensado para su uso en ComfyUI con los nodos estándar de carga de LoRA.

Es relevante ahora porque MOSS-Image es una familia de modelos de difusión texto-a-imagen con soporte nativo de chino e inglés, y este tipo de LoRA de personaje permite reutilizar el modelo base para producción de contenido con identidad consistente sin reentrenar el modelo completo. La información disponible es la model card del autor; no hay datos independientes de benchmarks ni de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MOSS-Image, un modelo de difusión texto-a-imagen tipo transformer (DiT) |
| Parametros totales | no disponible (el repo ocupa 0,4 GB; rango LoRA `linear: 32 / linear_alpha: 32` en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; el texto de entrada lo procesa el codificador Qwen3.5 9B del pipeline) |
| Tipos de cuantizacion | el LoRA se distribuye en bf16; el modelo base y el codificador de texto se usan en int8 (`convrot8`) en los ejemplos del autor |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (un archivo por checkpoint) |

## Arquitectura y entrenamiento

El LoRA se entrena con AI-Toolkit sobre la arquitectura `moss_image:base` con cuantización `convrot8`. La estructura del adaptador es de rango 32 con alpha 32 en bf16, y se excluye explícitamente la capa `layers.22.` (`ignore_if_contains: ["layers.22."]`) para preservar la pureza del contraste en el skip-layer guidance (SLG) que se aplica en inferencia sobre esa capa. El conjunto de entrenamiento son 86 imágenes de alta resolución del personaje, con resolución de entrenamiento entre 512 y 1024 píxeles.

Los hiperparámetros son: learning rate 0,00015 con scheduler constante, optimizador adamw8bit, `timestep_type: shift`, batch size 1 con acumulación de gradiente 2, y 2800 pasos totales. El autor realizó un barrido de checkpoints en los pasos 1400, 2000, 2200, 2400, 2600 y 2800, evaluando cuatro escenas ortogonales sobre el checkpoint SFT y dos escenas sobre el mix `Moody-Moss-Mix-V7.1` (una en inglés y otra en chino puro). Descartó 1400 por falta de definición facial y 2400/2600 por una caída de nitidez (efecto de suavizado) consistente en ambos modelos base, y conservó 2000, 2200 y 2800.

## Capacidades

- Generación de retratos de un personaje concreto con identidad facial consistente bajo la palabra de activación `xiaoling`.
- Funciona con prompts en inglés y en chino; el autor verifica el disparo cruzado en ambos idiomas.
- Control de encuadre: retrato frontal, medio cuerpo, plano cercano y cuerpo entero en exteriores.
- Reproducción de peinados característicos, en particular el descrito como `half-up loose romantic low bun with long hair cascading over one shoulder`.
- Compatible con distintos checkpoints base de MOSS-Image (SFT int8, `Moody-Moss-Mix-V7.1`, `Moss-1111_hina_MOSSImage_R4`, `Moss-绮真RefinedRealism`, `Moss-PaxSinica_V3`), lo que permite variar el estilo fotográfico manteniendo el rostro.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de generación de imágenes, no un modelo de lenguaje.

## Casos de uso

- Producción de retratos de personaje consistentes para narrativa visual o cómic: el LoRA fija el rostro en múltiples escenas e iluminaciones, lo que evita la deriva de identidad entre viñetas.
- Creación de contenido para redes sociales con un personaje recurrente: se generan variaciones de encuadre y vestuario manteniendo la misma cara, con prompts en inglés o chino.
- Pruebas de estilo fotográfico sobre un mismo sujeto: al combinarlo con distintos checkpoints base (SFT, Moody, PaxSinica) se comparan acabados realistas, cinematográficos o de estudio sin cambiar de personaje.
- Ilustración de moda o belleza: el checkpoint 2800 ofrece detalle extremo en poros y cabello, útil para primeros planos de alta resolución a 896×1344.
- Localización de campañas bilingües: el disparo funciona tanto con prompts en inglés como en chino, lo que permite generar el mismo personaje para mercados anglosajón y chino.
- Prototipado rápido en ComfyUI: con 25 pasos, sampler `er_sde` y CFG 3.0, el flujo es ligero y adecuado para iterar variaciones antes de una selección final.
- Generación de material de referencia para artistas: los tres checkpoints permiten elegir entre una versión más suave y generalizable (2000) o una de máximo detalle y bloqueo facial (2800).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (FID, CLIP score, etc.) en la información disponible. El autor aporta métricas internas de nitidez por checkpoint sobre sus propias escenas de prueba:

| Checkpoint | Loss medio del ciclo | Nitidez en SFT (hp) | Nitidez en Moody-V7.1 (hp) | Posición recomendada |
|---|---|---|---|---|
| 2000 | no disponible | 6,98 (plano entero) | no disponible | Alternativa ligera y generalizable |
| 2200 | no disponible | no disponible | 3,67 / 4,52 (escenas EN/ZH) | Checkpoint principal |
| 2800 | 0,5464 | 5,83 (P1) / 5,74 (P3) | no disponible | Máximo detalle y bloqueo facial |

Estos valores son mediciones del propio autor sobre un conjunto reducido de escenas y no constituyen una evaluación independiente.

## Requisitos de hardware

- El adaptador pesa 0,4 GB en total (tres archivos safetensors); la VRAM la determina el modelo base MOSS-Image, no el LoRA.
- El modelo base se usa en los ejemplos en int8 (`moss_image_sft_int8_convrot`) junto con el codificador de texto Qwen3.5 9B en int8 y el VAE `flux2-vae`; el consumo conjunto no está cuantificado en la información disponible.
- GPU recomendadas: no disponibles de forma explícita. Por el tamaño del codificador de texto (9B) y del transformer de difusión, se requiere una GPU con al menos 16-24 GB de VRAM para las configuraciones int8 indicadas; no hay confirmación del autor.
- No se confirma que quepa en GPU de consumo con menos de 16 GB; el autor no documenta requisitos mínimos.
- Despliegue: ComfyUI con `LoraLoaderModelOnly` (strength 1.0, hasta 1.10-1.15 en bases de fuerte prior realista), sampler `er_sde` con scheduler `simple`, 25 pasos, CFG 3.0, SLG con `single_layers = "22"`, `start_percent = 0.0`, `end_percent = 0.5`. Resoluciones recomendadas 896×1344 y 848×1488.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Idiomas | Checkpoints | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xiaoling MOSS-Image LoRA (este) | LoRA de personaje | MOSS-Image | en, zh | 3 (2000/2200/2800) | no disponible | Hugging Face |
| xiaoling-lora (Krea 2) | LoRA de personaje | Krea 2 | no disponible | no disponible | no disponible | Hugging Face (mismo autor, misma fuente de datos) |
| LoRA de personaje genéricos para MOSS-Image | LoRA de personaje | MOSS-Image | en, zh | variable | variable | no disponible |

La única alternativa directamente comparable documentada es la versión del mismo personaje para Krea 2, del mismo autor y con la misma fuente de datos, lo que permite trasladar la identidad entre dos familias de modelos de imagen. No se dispone de datos de rendimiento comparativo entre ambas.

## Limitaciones y advertencias

- No se especifica licencia; no hay autorización explícita para uso comercial. Debe contactarse con el autor antes de cualquier despliegue en producción.
- El LoRA está entrenado sobre un único personaje con 86 imágenes; la generalización a poses o expresiones muy alejadas del conjunto de entrenamiento no está verificada.
- El autor documenta un efecto de suavizado (pérdida de nitidez) en los checkpoints 2400 y 2600; los tres checkpoints publicados evitan ese problema, pero el 2200 puede mostrar menor detalle que el 2800 en primeros planos.
- Riesgo de sobreajuste al rostro del personaje: con strength superior a 1.0 en bases de prior realista fuerte puede rigidizar la expresión o reducir la variabilidad de pose.
- El disparo en chino está verificado solo en una escena (cafetería de tarde); el soporte multilingüe más amplio no está documentado.
- No hay evaluación independiente de sesgos; al ser un LoRA de personaje femenino concreto, puede reproducir sesgos de representación del conjunto de entrenamiento.
- El uso de SLG sobre la capa 22 es necesario para el resultado esperado; omitirlo altera el contraste y la fidelidad del retrato.
- Las métricas de nitidez son mediciones subjetivas del autor, no benchmarks reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/venusleeyous/xiaoling-moss-lora
- Versión del mismo personaje para Krea 2: https://huggingface.co/venusleeyous/xiaoling-lora
- Configuración de entrenamiento: https://huggingface.co/venusleeyous/xiaoling-moss-lora/blob/main/config.yaml
- Checkpoint 2200: https://huggingface.co/venusleeyous/xiaoling-moss-lora/blob/main/xiaoling_moss_lora_step2200.safetensors
- Checkpoint 2000: https://huggingface.co/venusleeyous/xiaoling-moss-lora/blob/main/xiaoling_moss_lora_step2000.safetensors
- Checkpoint 2800: https://huggingface.co/venusleeyous/xiaoling-moss-lora/blob/main/xiaoling_moss_lora_step2800.safetensors
