# t8star/Minimax-h3_Singularity_V3_Loras

## Resumen

MiniMax H3 · Singularity V3 LoRAs for ComfyUI es un conjunto de dos adaptadores LoRA publicados por el usuario t8star que reproducen, de forma aproximada, el efecto del modelo fusionado Singularity V3 (original de DataifyResearch) sobre el modelo base MiniMax-H3 de Comfy-Org. El objetivo es evitar tener que descargar y cargar el checkpoint completo de Singularity V3, de unos 34 GB, permitiendo aplicar sus mejoras sobre un flujo de trabajo H3 ya operativo mediante un único nodo LoRA en ComfyUI.

Los adaptadores no son LoRAs de entrenamiento del autor original, sino deltas extraídos mediante descomposición SVD con truncamiento aleatorio a partir de los pesos fusionados de Singularity V3. Se ofrecen dos variantes: Enhance R32 (310 MB), pensada para un primer uso y para separar la mejora general de V3, y Ref2VA R32–256 (1,35 GB), que aproxima además los reemplazos de capas FL2VA en los bloques 25–49 del modelo base.

La relevancia actual reside en que permite experimentar con variantes de un modelo de generación de vídeo a partir de imagen y referencia (image-to-video / reference-to-video) sin duplicar el almacenamiento del checkpoint completo, aunque con la advertencia explícita de que la calidad final de vídeo no ha sido evaluada por el autor de los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo de difusión MiniMax-H3 (arquitectura del modelo base no disponible en la información proporcionada) |
| Parametros totales | No disponible (adaptadores de 310 MB y 1,35 GB en BF16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 para los pesos LoRA; el modelo base se distribuye en INT8 ConvRot |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MiniMax H3 Community License Agreement (licencia "other") |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Los archivos son adaptadores LoRA de rango bajo aplicados sobre los módulos de atención y MLP del modelo base MiniMax-H3. No se trata de LoRAs entrenados: t8star extrae dos deltas aproximados a partir de los pesos fusionados de Singularity V3 (versión `84f681f33ae00fe194b508392da926555b502e95`) mediante descomposición SVD con truncamiento aleatorio. Para la variante Enhance R32 se construye primero una referencia híbrida aplicando las reglas públicas de reemplazo de capas (bloques 25–49, módulos `attn.qkv_proj`, `attn.out_proj`, `mlp.fc1` y `mlp.fc2`) y después se extrae el delta de V3 respecto a esa referencia. Para la variante Ref2VA R32–256 se extrae directamente el delta de V3 respecto al Ref2VA completo, usando rango 256 en los 100 módulos de la zona de reemplazo y rango 32 en los 108 restantes.

El proceso de extracción descompone los pesos INT8 por filas, calcula la diferencia en coordenadas ConvRot, aplica SVD truncada y rota de vuelta el factor derecho a las coordenadas originales; las partes no cuantizadas se restan en FP32. Las proyecciones ascendente y descendente del LoRA se almacenan en BF16 con `alpha = rank` por módulo, y no se incluyen deltas de AdaLN. En total, cada adaptador cubre 208 módulos y 624 tensores, verificados en forma, precisión y valores en los tres checkpoints INT8 ConvRot del modelo base (Ref2VA, Ref2VA pruned y FL2VA).

## Capacidades

- Aplicación de la mejora general de Singularity V3 sobre un flujo MiniMax-H3 existente sin cargar el checkpoint completo.
- Generación de vídeo a partir de imagen (image-to-video) y de referencia (reference-to-video) heredada del modelo base.
- Generación de vídeo con audio (audio-video) según las etiquetas del repositorio.
- Aproximación de los reemplazos de capas FL2VA en los bloques 25–49 mediante la variante Ref2VA R32–256.
- Integración directa en ComfyUI mediante el nodo nativo Load LoRA (Model Only), sin necesidad de conectar CLIP.
- Control de intensidad mediante `strength_model`, con puntos de referencia sugeridos en 0,0, 0,5 y 1,0.
- Compatibilidad declarada con los tres checkpoints INT8 ConvRot de MiniMax-H3 (Ref2VA, Ref2VA pruned y FL2VA).
- No es un LoRA de aceleración: no modifica el número de pasos ni el calendario de sigma.
- No dispone de capacidad de razonamiento, tool calling ni agentes: es un adaptador de generación de vídeo.

## Casos de uso

- Prototipado rápido de variantes visuales en ComfyUI: aplicar el LoRA Enhance R32 sobre un flujo H3 existente permite comparar el aspecto de Singularity V3 frente al modelo base con la misma semilla, sin descargar 34 GB adicionales.
- Evaluación comparativa de checkpoints: fijar material, prompt, resolución, número de fotogramas y muestreo, y alternar `strength_model` entre 0,0, 0,5 y 1,0 para medir el impacto del delta sobre movimiento, cámara y detalle de iluminación.
- Flujos de reference-to-video con presupuesto de almacenamiento limitado: equipos que ya trabajan con `minimax_h3_ref2va_int8_convrot.safetensors` pueden incorporar la estética de V3 añadiendo solo 310 MB en lugar de un checkpoint completo.
- Experimentación con reemplazos de capas FL2VA: la variante Ref2VA R32–256 permite aproximar el efecto de los bloques 25–49 sustituidos por FL2VA sin cambiar de modelo base ni mantener dos checkpoints en disco.
- Integración en pipelines de generación de vídeo automatizados: el adaptador se inserta como un nodo más entre Load Diffusion Model y el resto del grafo, por lo que puede versionarse y conmutarse por configuración en un pipeline de ComfyUI.
- Investigación sobre extracción de deltas de modelos fusionados: los parámetros de extracción documentados (SVD truncada, rangos por módulo, rotación ConvRot) sirven como referencia reproducible para estudiar cómo aproximar un checkpoint fusionado mediante LoRA.
- Despliegue en entornos con VRAM o disco restringidos: al no requerir el checkpoint Singularity V3 completo, reduce el espacio en disco y el tiempo de carga inicial del flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que solo se ha verificado la carga en CPU y la aplicación de parches de pesos en ComfyUI, y que no se ha realizado generación de vídeo completa ni comparación humana de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores; depende íntegramente del checkpoint MiniMax-H3 sobre el que se apliquen (los checkpoints de referencia son INT8 ConvRot).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base MiniMax-H3 no especifica requisitos en la documentación disponible.
- Opciones de despliegue: ComfyUI con el nodo nativo Load LoRA (Model Only), colocado después de Load Diffusion Model y antes de la entrada MODEL del flujo original. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles. El autor señala que no es un LoRA de aceleración y que no debe modificarse el número de pasos ni el calendario de sigma.
- Almacenamiento: 310 MB (Enhance R32) o 1,35 GB (Ref2VA R32–256), frente a los aproximadamente 34 GB del checkpoint Singularity V3 completo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Enhance R32 (este repo) | LoRA sobre MiniMax-H3 | 310 MB | No disponible | Sin evaluación de calidad de vídeo | MiniMax H3 Community License | Hugging Face |
| Ref2VA R32–256 (este repo) | LoRA sobre MiniMax-H3 | 1,35 GB | No disponible | Sin evaluación de calidad de vídeo | MiniMax H3 Community License | Hugging Face |
| Singularity V3 (DataifyResearch) | Checkpoint fusionado completo | Aprox. 34 GB | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| MiniMax-H3 Ref2VA (Comfy-Org) | Modelo base de difusión | No disponible | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |

## Limitaciones y advertencias

- Los adaptadores son derivados modificados por t8star, no LoRAs entrenados por el autor original, y no reconstruyen de forma sin pérdidas el checkpoint Singularity V3.
- No se ha evaluado la calidad final de generación de vídeo; solo se comprobó la carga en CPU y la aplicación de parches de pesos.
- Las dos variantes contienen cambios solapados: no deben apilarse entre sí ni aplicarse sobre el checkpoint Singularity V3 completo.
- La variante Ref2VA R32–256 es más grande porque aproxima también cambios del modelo base, lo que no implica necesariamente mejor calidad de imagen.
- No se incluyen deltas de AdaLN, por lo que la aproximación es parcial.
- La licencia MiniMax H3 Community License Agreement restringe el uso y la distribución: no está disponible para la Unión Europea, el Reino Unido, Corea del Sur ni Estados Unidos. Es obligatorio leer LICENSE y NOTICE antes de descargar o usar los archivos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- Riesgo de artefactos con `strength_model` alto: el autor advierte de posibles fantasmas, sobresaturación de nitidez, desviación de color o inestabilidad de personajes a 1,0.
- No se ha verificado compatibilidad con otros checkpoints base ni con combinaciones de LoRAs de aceleración.
- El modelo base solo declara soporte para chino e inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t8star/Minimax-h3_Singularity_V3_Loras
- Licencia: https://huggingface.co/t8star/Minimax-h3_Singularity_V3_Loras/blob/main/LICENSE
- Aviso legal: https://huggingface.co/t8star/Minimax-h3_Singularity_V3_Loras/blob/main/NOTICE
- Adaptador Enhance R32: https://huggingface.co/t8star/Minimax-h3_Singularity_V3_Loras/blob/main/H3_Singularity_V3_Enhance_R32_BF16.safetensors
- Adaptador Ref2VA R32–256: https://huggingface.co/t8star/Minimax-h3_Singularity_V3_Loras/blob/main/H3_Singularity_V3_Ref2VA_R32-256_BF16.safetensors
- Modelo base MiniMax-H3 (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main/diffusion_models
- Checkpoint Singularity V3 original: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3/tree/84f681f33ae00fe194b508392da926555b502e95
- README del autor original de Singularity V3: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3/blob/84f681f33ae00fe194b508392da926555b502e95/README_zh.md
- Perfil del autor en Hugging Face: https://huggingface.co/t8star
- Bilibili del autor: https://space.bilibili.com/385085361
- YouTube del autor: https://www.youtube.com/@T8star-Aix/
