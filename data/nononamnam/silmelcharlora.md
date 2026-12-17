# nononamnam/silmeLCharLora

## Resumen

silmeLCharLora es un adaptador LoRA de tipo personaje (character LoRA) para el modelo de generación de imágenes MOSS-Image, desarrollado por el usuario nononamnam y publicado en Hugging Face. Su función es incorporar al modelo base la identidad visual de un personaje original denominado "SlimeL", activable mediante la palabra de disparo `slmel`. El adaptador se distribuye en formato safetensors con un tamaño de repositorio de 0,8 GB e incluye tres checkpoints de entrenamiento (1000, 1500 y 2000 pasos).

El LoRA está pensado para su uso en ComfyUI con la extensión de nodos de MOSS-Image, concretamente mediante el nodo `MOSSLoraSplitQKV`, que fusiona las matrices Q/K/V divididas del adaptador. La model card documenta con detalle un flujo de inferencia verificado sobre el modelo base cuantizado a INT8, con una configuración concreta de muestreo (1024x1024, 50 pasos, CFG 3,0, sampler euler/simple) y una recomendación explícita de prompt: `slmel, woman, anime`. Es relevante ahora porque documenta un caso práctico de adaptación de personaje sobre una arquitectura de difusión reciente (MOSS-Image) y detalla los problemas típicos de activación de la palabra de disparo en cadenas de inferencia cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión MOSS-Image; el adaptador almacena pesos Q/K/V separados que se fusionan al cargar |
| Parametros totales | No disponible (adaptador LoRA; el repositorio ocupa 0,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de texto) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base usado en la verificación es INT8 (moss_image_base_int8_convrot y qwen3.5_9b_int8_convrot) |
| Idiomas soportados | No disponibles (prompts documentados en inglés) |
| Licencia | No disponible en los metadatos; la model card indica que los pesos pueden usarse para creación personal y secundaria, conservando la documentación al redistribuir o integrar |
| Formato de pesos | safetensors (claves con separador de punto en `lora/`; exportación original de KohakuMoss con claves con guion bajo en `adapter/`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de personaje entrenado sobre el modelo base OpenMOSS-Team/MOSS-Image (relación `adapter`). Según la model card, el entrenamiento se realizó con el entrenador KohakuMossTrainer sobre el checkpoint `moss_image_base_bf16`, con el codificador de texto congelado (Qwen3.5-9B) y un conjunto de 66 imágenes anotadas. Solo se entrenó la parte de generación de imagen; el lado de texto no contiene pesos entrenados, por lo que el parámetro `strength_clip` del nodo `MOSSLoraSplitQKV` no tiene efecto sobre este adaptador.

El adaptador almacena los pesos en formato Q/K/V separado (756 claves originales), que el nodo `MOSSLoraSplitQKV` adapta a 504 claves y aplica como 168 parches efectivos. La model card advierte de que un cargador LoRA genérico puede omitir las claves QKV y aplicar el adaptador solo parcialmente sin mostrar errores. Se distribuyen tres checkpoints: 1000, 1500 (recomendado para empezar) y 2000 pasos. El checkpoint de 1500 pasos se validó con intensidad 1,0 y la configuración de muestreo descrita en la model card.

## Capacidades

- Generación de imágenes text-to-image de un personaje original ("SlimeL") mediante la palabra de disparo `slmel`.
- Reproducción de rasgos de identidad del personaje: ojos rojos, delineado de ojos marcado, pinza roja para el pelo, tocado blanco con volantes y goteo negro en las puntas del cabello.
- Control de escena y composición añadiendo descripciones tras la secuencia base `slmel, woman, anime` (por ejemplo, retrato de medio cuerpo en una cafetería o cuerpo entero en una calle lluviosa).
- Compatible con ComfyUI 0.36.0 mediante los nodos MOSSImageUNETLoader, MOSSLoraSplitQKV, ModelSamplingSD3, SkipLayerGuidanceDiTSimple, KSampler, VAELoader y EmptyFlux2LatentImage.
- Funciona sobre el modelo base cuantizado a INT8, sin necesidad del codificador de texto en BF16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas; es un modelo exclusivamente de imagen.

## Casos de uso

- Generación de ilustraciones de personaje consistente: usar el prompt `slmel, woman, anime` con el checkpoint de 1500 pasos y la configuración de muestreo verificada para obtener retratos del personaje con rasgos estables entre generaciones.
- Creación de escenas narrativas: mantener la secuencia base y añadir descripciones de entorno, como `waist-up portrait in a warmly lit cafe` o `full-body view, standing on a rainy city street at night`, para ilustrar escenas de una historia con el mismo personaje.
- Producción de arte para proyectos personales o fan art: el adaptador está orientado a creación personal y secundaria, por lo que encaja en proyectos de ilustración no comerciales o de pequeño alcance.
- Pruebas de integración de LoRA en pipelines ComfyUI: el repositorio sirve como caso de referencia para validar la carga de LoRA con Q/K/V separado mediante `MOSSLoraSplitQKV` y comprobar en los logs el mensaje de 168 parches efectivos.
- Comparación de checkpoints en flujos de ajuste fino: los checkpoints de 1000, 1500 y 2000 pasos permiten evaluar el equilibrio entre fidelidad al personaje y control de la composición en un mismo pipeline.
- Generación en equipos con GPU de 16 GB: al funcionar con el modelo base en INT8 y sin codificador de texto en BF16, el flujo es viable en tarjetas de 16 GB de VRAM, según la model card.
- Prototipado de personajes originales para cómic o animación: el LoRA permite iterar sobre apariencia y vestuario antes de invertir en un entrenamiento de mayor alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente comparativas cualitativas de prompts (por ejemplo, `slmel, woman, anime` frente a `slmel` solo) y no reporta métricas cuantitativas como FID, CLIP score ni evaluaciones de similitud de identidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card indica que el flujo con el modelo base en INT8 funciona en una GPU de 16 GB, sin codificador de texto en BF16.
- GPU recomendadas: no se especifican modelos concretos; el requisito documentado es disponer de al menos 16 GB de VRAM para la configuración INT8 verificada.
- Cabe en GPU de consumo: sí, según la model card, en tarjetas de 16 GB con el modelo base cuantizado a INT8.
- Opciones de despliegue: ComfyUI 0.36.0 con los nodos de MOSS-Image y la extensión que aporta `MOSSLoraSplitQKV`; los pesos del modelo base pueden obtenerse en Comfy-Org/MOSS-Image.
- Latencia y throughput: no disponibles. La configuración verificada usa 50 pasos de muestreo a 1024x1024 con CFG 3,0, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros LoRA de personaje ni de modelos comparables sobre MOSS-Image, por lo que no es posible establecer una comparativa con cifras.

## Limitaciones y advertencias

- La palabra de disparo aislada (`slmel`) puede generar un logotipo tipográfico en lugar de un personaje; es necesario añadir un término de tipo de imagen como `anime` para estabilizar la generación de figura humana.
- El conjunto de entrenamiento no contiene muestras con la palabra de disparo sola (las 66 anotaciones incluyen `slmel,` seguido de descripción), lo que explica la debilidad del disparador aislado.
- El parámetro `strength_clip` no tiene efecto porque el codificador de texto se congeló durante el entrenamiento y el adaptador no contiene pesos del lado de texto.
- Usar un cargador LoRA genérico en lugar de `MOSSLoraSplitQKV` puede aplicar el adaptador solo parcialmente sin mostrar errores; hay que verificar en los logs el mensaje de 168 parches efectivos.
- La validación documentada se realizó con un único seed (20261204) y una configuración concreta; no se garantiza el mismo comportamiento con otros seeds, resoluciones o combinaciones de modelos.
- La model card no aclara si la cuantización INT8 agrava el problema del disparador aislado; no se realizó una comparación controlada.
- El tocado de doncella puede aparecer aunque no se solicite, especialmente al cambiar de vestuario; la identidad del personaje y el control del vestuario son independientes.
- Riesgo de sesgos y de alucinación: no documentado en la información disponible.
- Licencia: no disponible en los metadatos; la model card restringe el uso a creación personal y secundaria y pide conservar la documentación al redistribuir. No se confirma permiso para uso comercial.
- El personaje es una creación original del autor; no se documentan restricciones adicionales sobre su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nononamnam/silmeLCharLora
- Modelo base MOSS-Image: https://huggingface.co/OpenMOSS-Team/MOSS-Image
- Pesos del modelo base para ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Checkpoint recomendado (1500 pasos): ./lora/slmel_moss_1500.safetensors (dentro del repositorio)
- Checkpoints alternativos: ./lora/slmel_moss_1000.safetensors y ./lora/slmel_moss_2000.safetensors (dentro del repositorio)
- Exportación original de KohakuMoss: ./adapter/ (dentro del repositorio)
- Script de conversión de claves: ./tools/convert_lora.py (dentro del repositorio)
- Muestras de prueba: ./samples/ (dentro del repositorio)
