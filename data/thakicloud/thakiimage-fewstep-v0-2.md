# ThakiCloud/ThakiImage-FewStep-v0.2

## Resumen

ThakiImage-FewStep-v0.2 es un adaptador LoRA de destilación few-step para el modelo base Qwen/Qwen-Image-2.1, desarrollado por ThakiCloud. Su función es reducir el número de pasos de muestreo necesarios para generar imágenes de 40 a 5, manteniendo la calidad visual y mejorando el renderizado de texto respecto al modelo base. Emplea destilación DMD2 (Distribution Matching Distillation 2) sobre el modelo original, sin reutilizar pesos de adaptadores anteriores, y se distribuye como un fichero safetensors de rango 64 y 335,6 MB en BF16.

El adaptador se entrenó exclusivamente con prompts de texto (33.305), sin imágenes, y define su propia lista de sigmas, lo que exige sustituir el scheduler del modelo base para que el muestreo sea correcto. La evaluación se realizó sobre un conjunto sellado de 300 prompts (243 de PartiPrompts y 57 de renderizado de texto), con métricas automáticas como PickScore, CLIP-H, SigLIP 2, coincidencia exacta de texto por OCR y diversidad de semilla mediante LPIPS.

Es relevante porque demuestra que es posible acelerar un modelo de difusión de gran tamaño a 5 pasos con un adaptador ligero, sin degradar la preferencia estética medida y mejorando el renderizado de texto frente a la referencia de 40 pasos. Su licencia es de investigación y uso no comercial (Qwen Research License), por lo que no está pensado para producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64, 224 módulos) sobre el transformer de difusión Qwen/Qwen-Image-2.1, destilación DMD2 |
| Parametros totales | 335.604.272 bytes (335,6 MB) en el fichero del adaptador; parámetros del modelo base no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | BF16 (único formato publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés); renderizado de texto en coreano y chino solo en una pequeña parte de la evaluación |
| Licencia | qwen-research (Qwen Research License, uso de investigación y no comercial) |
| Formato de pesos | safetensors (`thakiimage_fewstep_5step_v0.2.safetensors`) |
| Pasos de muestreo | 5 (CFG desactivado) |
| Sigmas | [1.0, 0.94, 0.8571429, 0.6666667, 0.4] (el scheduler añade el 0 final) |
| Resolución evaluada | 1024x1024, BF16, escala LoRA 1.0 |
| SHA256 | c22b7712884d4107373310d7ae900c577caabff4fa38eac57e352671b0e2dd0a |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre 224 módulos del transformer de difusión del modelo base Qwen/Qwen-Image-2.1. Se entrenó mediante destilación DMD2 en 5 pasos, con 1.200 actualizaciones, batch global de 4 y una única semilla, partiendo de los pesos originales del modelo base sin reutilizar adaptadores anteriores de ThakiCloud. El resultado es un checkpoint en BF16 con su propia lista de sigmas, que sustituye al scheduler dinámico del modelo base.

Los datos de entrenamiento consisten en 33.305 prompts de texto, sin imágenes, generados a partir del esquema de categorías propio de ThakiCloud, prompts escritos por un modelo de lenguaje (Qwen3.8-27B, Apache-2.0) y plantillas de renderizado de texto del propio equipo. No se usaron datasets de prompts externos. Los prompts de evaluación sellada se verificaron contra los de entrenamiento: 0 duplicados exactos y 0 casi duplicados (Jaccard de 3-gramas de palabras >= 0,6), y 0 respuestas de texto de evaluación citadas en los prompts de entrenamiento. Cabe señalar que las preguntas de renderizado de texto comparten plantillas y vocabulario con los prompts de entrenamiento, por lo que esos resultados no constituyen una prueba completamente fuera de distribución.

La innovación principal es la reducción de 40 a 5 pasos de muestreo con CFG desactivado, manteniendo o mejorando las métricas automáticas frente al modelo base. El adaptador requiere reemplazar el scheduler del modelo base; si se conserva el scheduler original, los cinco sigmas se desplazan una segunda vez y el calendario de muestreo resulta incorrecto.

## Capacidades

- Generación de imágenes texto-a-imagen en 5 pasos de muestreo con CFG desactivado.
- Renderizado de texto en imágenes: la model card reporta 51 aciertos exactos de 57 en el conjunto sellado, frente a 44 del modelo base a 40 pasos.
- Generación a resolución 1024x1024 en BF16 con escala LoRA 1.0.
- Compatibilidad con el pipeline estándar de Diffusers (`QwenImage21Pipeline` + `load_lora_weights`), con 224 de 224 módulos LoRA adjuntados sin conversión de claves.
- Diversidad de semilla medida mediante LPIPS (0,575 en el conjunto sellado).
- Soporte de prompts en inglés; renderizado de texto en coreano y chino solo parcialmente evaluado.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente generativo de imágenes.
- No incluye modo thinking, visión de entrada ni audio.

## Casos de uso

- Prototipado rápido de imágenes: con solo 5 pasos de muestreo, el adaptador permite iterar sobre prompts y estilos con una latencia mucho menor que la referencia de 40 pasos, adecuado para entornos de investigación y diseño exploratorio.
- Generación de carteles y rótulos con texto legible: el buen resultado en renderizado de texto (51 de 57 aciertos exactos) lo hace útil para generar imágenes con letreros, etiquetas o titulares en inglés, como el ejemplo de la model card ("A neon shop sign that reads OPEN LATE").
- Evaluación comparativa de métodos de destilación: sirve como referencia reproducible para investigadores que estudien destilación few-step, gracias a su linaje limpio, conjunto sellado y métricas automáticas documentadas.
- Investigación en eficiencia de muestreo: permite analizar el compromiso entre número de pasos, calidad estética (PickScore) y fidelidad al prompt (CLIP-H, SigLIP 2) en modelos de difusión de gran tamaño.
- Generación de material visual para experimentos académicos: al ser de uso no comercial, encaja en proyectos de investigación que necesiten imágenes sintéticas controladas a 1024x1024.
- Pruebas de integración con Diffusers y PEFT: útil para validar rutas de despliegue de adaptadores LoRA sobre pipelines de imagen, como demuestra la comprobación de compatibilidad con `QwenImage21Pipeline`.

## Benchmarks y rendimiento

Conjunto sellado de 300 prompts (243 de PartiPrompts, 57 de renderizado de texto), usado una sola vez. Delta calculado como diferencia pareada frente al adaptador anterior de 5 pasos (v0.1), con intervalo de confianza bootstrap del 95 % (10.000 remuestreos).

| Arm | PickScore | CLIP-H | SigLIP 2 | Texto exacto (de 57) | Diversidad de semilla (LPIPS) |
|---|---|---|---|---|---|
| Qwen-Image-2.1, 40 pasos (referencia) | 22,284 | 35,923 | 17,487 | 44 | 0,609 |
| Adaptador anterior de 5 pasos (v0.1) | 22,373 | 35,575 | 16,875 | 52 | 0,548 |
| Este adaptador, 5 pasos | 22,561 | 36,367 | 17,243 | 51 | 0,575 |
| Delta vs. adaptador anterior | +0,188 [+0,095, +0,281] | +0,792 [+0,260, +1,287] | +0,368 [+0,061, +0,663] | -1 (-1,75 pp) | +0,027 |
| Delta vs. referencia de 40 pasos (no es puerta) | +0,277 [+0,179, +0,371] | +0,444 [-0,095, +0,950] | -0,245 [-0,564, +0,081] | +7 | -0,034 |

La puerta de publicación fijada de antemano constaba de cinco reglas, todas superadas: (R1) PickScore no peor que -0,05; (R2) límite inferior de CLIP o SigLIP 2 por encima de 0; (R3) caída de texto exacto de como máximo 3 pp; (R4) caída de diversidad de semilla de como máximo 0,02; (R5) frente a la referencia de 40 pasos, PickScore >= referencia - 0,1 y CLIP >= referencia - 0,3. Frente a la referencia de 40 pasos, el adaptador es superior en PickScore; las diferencias en CLIP y SigLIP 2 tienen intervalos que incluyen cero (no se detecta diferencia, no que sean iguales). No se han publicado resultados de HPSv2.1 ni de benchmarks de renderizado de texto independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 335,6 MB en BF16 y se suma a los requisitos del modelo base Qwen/Qwen-Image-2.1, que no se detallan en la información proporcionada.
- GPU recomendadas: la comprobación de despliegue se realizó en una NVIDIA B200 con torch 2.11.0+cu130, diffusers 0.41.0, transformers 5.17.0 y peft 0.20.0.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base, cuyos requisitos no se especifican.
- Opciones de despliegue: Diffusers con `QwenImage21Pipeline` y `load_lora_weights` (verificado, 224 de 224 módulos LoRA adjuntados sin conversión de claves). Otras opciones como vLLM, llama.cpp u Ollama no aplican a un modelo de difusión y no se mencionan.
- Latencia y throughput: no disponibles; solo se confirma que el muestreo se realiza en 5 pasos en lugar de 40, lo que reduce el coste computacional del bucle de difusión.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThakiImage-FewStep-v0.2 | LoRA de destilación sobre Qwen-Image-2.1 | 5 | 335,6 MB (adaptador) | no aplica | qwen-research (no comercial) | Hugging Face |
| Qwen-Image-2.1 (base) | Modelo de difusión texto-a-imagen | 40 | no disponible | no aplica | según modelo base | Hugging Face |
| Adaptador anterior v0.1 de 5 pasos (ThakiCloud) | LoRA de destilación | 5 | no disponible | no aplica | no disponible | Público (referencia de comparación) |

La comparación se limita a las alternativas presentes en la información proporcionada; no se dispone de datos de otros modelos de difusión few-step comparables.

## Limitaciones y advertencias

- Una sola semilla de entrenamiento, elegida como mejor candidata sobre un conjunto de desarrollo con una regla fijada de antemano; los resultados del conjunto sellado provienen de una única ejecución y otra semilla podría dar cifras distintas.
- Solo métricas automáticas (PickScore, CLIP-H, SigLIP 2, coincidencia exacta por OCR, LPIPS); no se realizó evaluación humana de preferencia estética ni de fidelidad al prompt.
- No se analizaron resultados por categoría (por ejemplo, ilustración o estilos artísticos), ni HPSv2.1, ni un benchmark independiente de renderizado de texto.
- Solo se evaluó a 1024x1024; otras resoluciones no están probadas.
- Los prompts en inglés dominan la evaluación; el renderizado de texto en coreano y chino solo fue una pequeña parte de los 57 prompts de texto.
- Los resultados de renderizado de texto no son una prueba completamente fuera de distribución, porque las preguntas comparten plantillas y vocabulario con los prompts de entrenamiento.
- Hereda las limitaciones y el comportamiento de seguridad del modelo base; el adaptador no añade entrenamiento de seguridad.
- Licencia qwen-research: uso de investigación y no comercial; restricciones para uso comercial.
- Requiere sustituir el scheduler del modelo base; conservar el scheduler original produce un calendario de muestreo incorrecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia (referenciada en la model card): LICENSE del repositorio
- Salidas de ejemplo: samples/examples_grid_a.jpg y samples/examples_grid_b.jpg (en el repositorio)
- Script de inferencia: inference.py (en el repositorio)
