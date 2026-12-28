# statecliques/stereocrafter2-clean-edges-lora

## Resumen

StereoCrafter2 Clean Edges LoRA es un adaptador de bajo rango (rank 16) creado por el usuario statecliques para StereoCrafter2, el modelo de inpainting de vídeo de TencentARC que rellena los huecos generados al convertir vídeo 2D en estéreo 3D. El problema que aborda es concreto: cuando StereoCrafter2 rellena una zona descubierta junto a una persona u objeto, tiende a inventar contenido del propio sujeto (un borde de chaqueta, una oreja extra, un halo de piel) en lugar de reconstruir el fondo que debería haber detrás.

El LoRA se entrenó sobre StereoCrafter2 con el LoRA de destilación de pasos de lightx2v (Wan2.1 T2V 14B, v2, rank 128) ya fusionado a fuerza 1.0 y con 5 pasos LCM, y está pensado para usarse dentro de Inpainting V2 de StereoCrafter Studio. El repositorio ocupa 0,2 GB y contiene un único fichero `v2_clean_edges_r16.safetensors` con 240 pares de tensores float32 que afectan a las capas de self-attention (q, k, v, out) y feed-forward de los 40 bloques principales del transformer.

Su relevancia es acotada pero práctica: es un ajuste quirúrgico para un paso muy específico de un pipeline de conversión 2D a 3D, con una licencia restrictiva (solo académica e investigación) heredada de StereoCrafter2 y sin soporte de loaders LoRA estándar, lo que obliga a fusionarlo manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer 3D de vídeo `WanVACETransformer3DModel` (base: StereoCrafter2, derivado de Wan2.1-VACE-14B) |
| Parametros totales | No disponible (el LoRA afecta a 240 pares de tensores en 40 bloques; no se indica el recuento de parámetros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificado por el autor; el LoRA se fusiona sobre el transformer sin cuantizar y la cuantización se aplica después |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | `stereocrafter2-license` (academic, research and education use only; sin uso comercial ni de producción) |
| Formato de pesos | `safetensors` (float32; claves `<module>.lora_A` y `<module>.lora_B`, sin alpha) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 con 240 pares de tensores float32 que cubren las proyecciones q, k, v, out de self-attention y las capas feed-forward de los 40 bloques principales del transformer de StereoCrafter2. No hay parámetro alpha: la fusión se define como `W += strength * (lora_B @ lora_A)`. Las claves no siguen el formato habitual de PEFT ni de ComfyUI, por lo que los loaders LoRA convencionales pueden no leer el fichero; la model card incluye una función de fusión manual en PyTorch.

El entrenamiento consistió en 2.000 pasos con AdamW, learning rate 1e-4 y una ponderación de pérdida extra dentro de los huecos. Se usaron aproximadamente 4.000 muestras de 33 fotogramas a 480x272, recortadas de metraje de película de 1184 píxeles de ancho. Los huecos se generaron sobre fotogramas reales, mayoritariamente junto a un sujeto cercano, de modo que el fondo verdadero era conocido. El LoRA se entrenó con el LoRA de destilación de pasos de lightx2v (Wan2.1 T2V 14B, v2, rank 128) ya fusionado a fuerza 1.0 y a 5 pasos LCM; el autor indica que no lo ha probado sin ese LoRA de destilación. Las muestras de entrenamiento no se distribuyen.

## Capacidades

- Relleno de huecos en vídeo estéreo (inpainting) generados al deformar vídeo 2D a 3D, con énfasis en bordes junto a sujetos cercanos.
- Reducción de artefactos concretos: líneas finas que trazan el hueco junto a pelo y cabezas, halo de piel que sangra hacia el fondo, piezas inventadas del sujeto (oreja, mejilla o borde de chaqueta extra) y rellenos más brillantes que el fondo circundante.
- Integración en el pipeline de Inpainting V2 de StereoCrafter Studio.
- No es un modelo de texto: no tiene capacidades de generación de lenguaje, tool calling, agentes ni multilingüismo.
- No incluye modo thinking, visión ni audio como capacidades propias; su función es exclusivamente de adaptador de inpainting sobre el modelo base.

## Casos de uso

- Conversión 2D a 3D de metraje con personas en primer plano: el LoRA corrige los huecos junto a pelo, cabezas y hombros para que se rellenen con el fondo real y no con fragmentos inventados del sujeto, que es el caso para el que se entrenó.
- Postproducción estéreo de clips cortos en investigación: permite generar pares estereoscópicos a partir de vídeo 2D monoculares con bordes más limpios, dentro de un entorno académico y sin uso comercial.
- Evaluación de pipelines de inpainting de vídeo: sirve como componente de referencia para comparar la calidad de relleno de bordes entre distintas configuraciones de StereoCrafter2.
- Prototipado en StereoCrafter Studio: se carga como paso adicional en Inpainting V2 tras fusionar el LoRA de destilación de pasos, para experimentar con 5 pasos LCM.
- Investigación sobre destilación de pasos en modelos de vídeo: al estar entrenado con el LoRA de lightx2v fusionado, es un caso de estudio de cómo un adaptador de bajo rango interactúa con un modelo previamente destilado.
- Limpieza de artefactos de halo en fondos simples: en clips con fondos poco complejos el LoRA puede eliminar el halo de piel y las líneas trazadas, aunque el autor advierte que en esos casos la mejora puede ser pequeña.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una evaluación cualitativa y una métrica de brillo sobre cuatro clips reales excluidos del entrenamiento:

| Metrica | Sin LoRA | Con LoRA |
|---|---|---|
| Desviación de brillo del borde rellenado (escala 0-255) | 5-6 niveles demasiado brillante | ~1 nivel de desviación |
| Contornos trazados | Presentes | Eliminados en 2 de 4 clips |
| Halo de tono de piel | Presente | Eliminado en 1 de 4 clips |
| Clip restante | — | Mixto: desaparece una columna pálida, pero un borde de cabeza oscuro y desenfocado se expande más hacia el hueco |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base StereoCrafter2 (derivado de Wan2.1-VACE-14B) y de la cuantización aplicada después de fusionar el LoRA.
- GPU recomendadas: no disponible. El autor no indica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no disponible; al tratarse de un adaptador sobre un transformer de vídeo de 14B, la viabilidad depende de la cuantización del modelo base.
- Opciones de despliegue: fusión manual del LoRA en PyTorch sobre el transformer sin cuantizar (código incluido en la model card) e integración en StereoCrafter Studio (Inpainting V2). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor solo indica que el entrenamiento y el uso previsto se hicieron a 5 pasos LCM con el LoRA de destilación de lightx2v fusionado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros adaptadores LoRA para StereoCrafter2 ni comparativas con modelos de inpainting de vídeo alternativos.

## Limitaciones y advertencias

- Licencia restrictiva: `stereocrafter2-license` limita el uso a fines académicos, de investigación y educativos, sin uso comercial ni de producción. Se hereda de StereoCrafter2, que a su vez es un fine-tuning de Wan2.1-VACE-14B (Apache 2.0).
- Dependencia no verificada: el LoRA se entrenó con el LoRA de destilación de pasos de lightx2v fusionado a 1.0 y a 5 pasos LCM; el autor no lo ha probado sin ese LoRA, que no se incluye en el repositorio.
- Compatibilidad de carga: las claves no siguen el formato PEFT ni ComfyUI, por lo que los loaders LoRA habituales pueden no leer el fichero; es necesario fusionarlo manualmente.
- Artefactos en fondos complejos: en fondos desenfocados y con mucho detalle el relleno puede verse con aspecto de purpurina o brillo granulado.
- Alucinación de contenido: el modelo puede seguir inventando detalle cuando el fondo oculto es difícil de inferir.
- Mejora limitada en fondos simples: en clips con fondos sencillos el LoRA puede no producir diferencias apreciables.
- Resultado mixto en un caso: en uno de los cuatro clips de evaluación, un borde de cabeza oscuro y desenfocado se expandió más hacia el hueco.
- Carácter no oficial: es un LoRA comunitario, no respaldado por Tencent, el equipo de Wan ni lightx2v.
- Datos de entrenamiento no distribuidos: las muestras usadas no se incluyen, lo que dificulta la reproducibilidad.
- Sin información de sesgos, idiomas ni contexto: al ser un modelo de vídeo, no aplican las métricas habituales de modelos de lenguaje, pero tampoco se documentan sesgos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/statecliques/stereocrafter2-clean-edges-lora
- Modelo base StereoCrafter2: https://huggingface.co/TencentARC/StereoCrafter2
- StereoCrafter Studio: https://github.com/NowIAmBecomeDepth/StereoCrafterStudio
- Licencia del modelo (LICENSE y NOTICE en el repositorio): https://huggingface.co/statecliques/stereocrafter2-clean-edges-lora/blob/main/LICENSE
