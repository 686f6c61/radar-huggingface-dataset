# RBXLSP/SpectraTorrent

## Resumen

SpectraTorrent es un adaptador de estilo de tipo DoRA (Weight-Decomposed Low-Rank Adaptation) desarrollado por el usuario RBXLSP para el modelo base MOSS-Image-Base de OpenMOSS-Team. Su propósito es inyectar una estética de color complejo y pop-art en el pipeline de generación de imágenes texto-a-imagen, incluyendo escenas fotográficas y composiciones de estética anime. No se trata de un modelo completo, sino de un conjunto de pesos adaptadores de 0,2 GB que se cargan sobre el modelo base en bf16.

El adaptador se entrenó durante 1.000 pasos sobre un conjunto de 287 imágenes de color complejo y fotografía de color, más 25 imágenes de regularización, con un rank y alpha de 32. Incorpora dos innovaciones técnicas: la inicialización EVA (Explained Variance Adaptation) para acelerar la convergencia y un término de colaboración magnitud-dirección de DoRA que empuja la correlación entre el cambio de magnitud y la norma de la actualización de bajo rango hacia −0,55.

Es relevante para quienes trabajan con MOSS-Image en ComfyUI y buscan un control estilístico fino y ligero (sin trigger word) para reforzar la saturación y la densidad cromática, con la posibilidad de modular la intensidad mediante el parámetro de fuerza del LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DoRA (LoRA con descomposición magnitud-dirección) sobre transformer de difusión MOSS-Image |
| Parámetros totales | no disponible (adaptador de 0,2 GB en safetensors) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos exportados en bf16; compatibles con el loader LoRA de ComfyUI) |
| Idiomas soportados | no disponible (etiqueta `zh` en la model card; prompts en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación en formato ComfyUI) |

## Arquitectura y entrenamiento

El adaptador aplica DoRA sobre los módulos de atención (`proj_q`, `proj_k`, `proj_v`, `proj_o`) y sobre las capas feed-forward (`proj_ffn_up_gate`, `proj_ffn_down`) del modelo base MOSS-Image-Base. El rank y el alpha son ambos 32. La inicialización se realizó con EVA durante 90 batches, con `sim_thresh` 0,99 y precisión fp32. El entrenamiento usó AdamW con LR 1e-4, weight decay 1e-4, betas 0,9/0,95, scheduler cosine y warmup de 60 pasos, con grad clip 1,0. El dropout fue 0,0 a nivel de módulo y 0,05 para el texto.

La innovación principal es el término de colaboración magnitud-dirección de DoRA (referenciado como DORA_COLLAB), con peso 0,01, objetivo −0,55, kappa 0,1 y gain clip 0,5–2,0. En el último paso, la correlación rho alcanzó −0,547 y el gain 1,03, lo que indica que el entrenamiento convergió hacia el objetivo planteado. El dataset consta de 287 imágenes principales con longitudes de lado entre 474 y 8.438 px (mediana 2.200) y descripciones en lenguaje natural de 439 a 1.286 caracteres (mediana 681), redimensionadas a 0,25 MP, más 25 imágenes de regularización. Los time steps siguen el scheduler de MOSS con `mu` −1,09, `s` 0,95, `shift` 1,0, `cutoff` 0,95 y `uniform_mix` 0,01.

## Capacidades

- Modificación de estilo en generación texto-a-imagen: refuerza la saturación, la densidad cromática y la estética pop-art sobre el modelo base MOSS-Image.
- Compatible con escenas fotográficas (paisajes, vehículos, retratos) y con composiciones de estética anime (personajes, escenas dinámicas).
- Funciona sin trigger word: el estilo se activa por la fuerza del LoRA, no por tokens específicos en el prompt.
- Modulación de intensidad: strength 1.0 para pop-art explícito; strength 0.15–0.3 para un realce sutil del color.
- Integración con ComfyUI mediante el nodo `MossNara_Loader` del repositorio RBkreb/comfyui-moss-nara o mediante el cargador LoRA nativo de ComfyUI.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un adaptador de imagen.

## Casos de uso

- Ilustración editorial pop-art: aplicar strength 1.0 para generar portadas y carteles con paletas saturadas y planos de color densos, aprovechando la estética que el adaptador refuerza de forma explícita.
- Fotografía de producto estilizada: con strength 0.15–0.3 se realza el color de imágenes de coches, alimentos o moda sin perder el aspecto fotográfico, útil en catálogos y campañas.
- Concept art para animación: composiciones de personajes anime con paletas vibrantes, usando strength intermedio para mantener legibilidad de formas y rostros.
- Generación de fondos y texturas para videojuegos: patrones de color complejo y estética pop que sirven como base para assets 2D en pipelines de arte.
- Exploración creativa en estudios de diseño: variaciones rápidas de una misma escena base alternando strength para comparar registros estilísticos antes de producir la versión final.
- Prototipado de campañas publicitarias: generación de moodboards con color intensificado para presentar direcciones visuales a clientes sin invertir en sesiones fotográficas.
- Enseñanza y demostración de técnicas DoRA: el adaptador y su trainer (KohakuMossTrainer) sirven como ejemplo reproducible de entrenamiento DoRA con inicialización EVA y término de colaboración magnitud-dirección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye comparaciones visuales cualitativas entre el modelo base y el adaptador con los parámetros euler + sgm_uniform, 50 pasos, CFG 3.2 y MOSS-Image-SFT bf16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador; depende del modelo base MOSS-Image. El adaptador en sí ocupa 0,2 GB.
- GPU recomendadas: no disponible en la información proporcionada; el modelo base en bf16 requiere GPUs de gama alta con memoria suficiente para el transformer de difusión completo.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador es ligero, pero el modelo base condiciona el requisito real de VRAM.
- Opciones de despliegue: ComfyUI (cargador LoRA nativo o nodo `MossNara_Loader` del repositorio RBkreb/comfyui-moss-nara).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SpectraTorrent | Adaptador DoRA de estilo | MOSS-Image-Base | no disponible (0,2 GB) | no aplica | Apache 2.0 | Hugging Face |
| Alternativas de adaptadores de estilo para MOSS-Image | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No se realizaron pruebas de degradación: no se evaluó la preservación de texto, interfaces de usuario, escenas fotorrealistas ni la fidelidad al prompt.
- Los planos de color planos y la alta densidad cromática pueden engrosar o deformar rasgos faciales, líneas finas y estructuras pequeñas en primeros planos; en ese caso se recomienda reducir el strength o no usar el adaptador.
- El adaptador depende del modelo base MOSS-Image-Base; no es funcional de forma autónoma.
- La model card está redactada mayoritariamente en chino; la documentación en otros idiomas es limitada.
- No hay datos publicados sobre sesgos, tasas de alucinación visual ni comportamiento multilingüe de los prompts.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base MOSS-Image-Base antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/RBXLSP/SpectraTorrent
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio del loader para ComfyUI: https://github.com/RBkreb/comfyui-moss-nara
- Repositorio del trainer: https://github.com/RBkreb/KohakuMossTrainer
- Paper EVA (arXiv): https://arxiv.org/abs/2410.07170
- Repositorio EVA: https://github.com/ml-jku/EVA
- DOI del paper DORA_COLLAB: https://doi.org/10.1145/3820915.3820964
