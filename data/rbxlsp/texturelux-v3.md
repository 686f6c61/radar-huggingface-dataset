# RBXLSP/TextureLux-V3

## Resumen

TextureLux V3 es un adaptador de estilo (LoRA/LyCORIS) para el modelo de difusion de imagenes MOSS-Image, desarrollado por el usuario RBXLSP. No es un modelo base autonomo, sino un complemento que se carga sobre OpenMOSS-Team/MOSS-Image-Base (en bf16) para reforzar la textura y el detalle material en ilustraciones de estilo anime. Su funcion principal es mejorar la representacion de tejidos, cabello, piel e iluminacion, y aumentar la fidelidad a instrucciones largas en prompts descriptivos.

El adaptador se entrena con una combinacion de tecnicas: DoRA, NaRA, FLowRA y LoRA clasico (exportado como LyCORIS), sobre un dataset pequeno y curado de 333 ilustraciones anime mas 25 imagenes de regularizacion, durante 1.400 pasos. El resultado es un fichero de 74,3 millones de parametros entrenables que se aplica sobre las capas de atencion (`proj_q/k/v/o`) y las capas FFN (`proj_ffn_up_gate/down`) del transformer de difusion.

Es relevante para quienes trabajan con MOSS-Image en ComfyUI y necesitan un ajuste fino de estilo con bajo coste computacional y sin reentrenar el modelo base. La version V3 amplia el dataset, elimina muestras de baja calidad y regenera los captions con un modelo mas potente, lo que segun el autor mejora el seguimiento de instrucciones y reduce elementos alucinados no solicitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/LyCORIS (DoRA + NaRA + FLowRA) sobre transformer de difusion MOSS-Image |
| Parametros totales | No disponible (el adaptador entrena 74.313.728 parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del text encoder Qwen3.5-9B del modelo base) |
| Tipos de cuantizacion | Pesos exportados en safetensors; el modelo base se usa en bf16 |
| Idiomas soportados | No disponible (prompts en chino e ingles segun los tags y ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportacion LyCORIS) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MOSS-Image-Base, un modelo de difusion texto-a-imagen cuyo text encoder es Qwen3.5-9B en int8 con "convrot". La arquitectura del adaptador combina varias tecnicas: DoRA (weight-decomposed low-rank adaptation), NaRA (adaptacion con hiperred), FLowRA (asignacion de rangos mixtos por modulo) y LoRA clasico, exportado finalmente como LyCORIS. Los rangos son mixtos entre 1 y 64 en 232 de las 252 capas, con una media de aproximadamente 26,6 y `alpha = rank` (escalado equivalente 1.0). Los modulos afectados son las proyecciones de atencion (`proj_q/k/v/o`) y las proyecciones FFN (`proj_ffn_up_gate/down`).

El entrenamiento usa 1.400 pasos con batch size 4, optimizador Muon con LR 5e-5 (0,5x para la hiperred NaRA), weight decay 1e-4, scheduler cosine con 80 pasos de warmup y grad clip 1.0. La inicializacion emplea EVA durante 90 batches con `sim_thresh` 0.99 en fp32 para acelerar la convergencia. La hiperred usa Fourier sigma con dim 64, scale 16, hidden 256/512, `c_scale` 0.1 y export sigma 0.5. El dataset consta de 333 ilustraciones anime y 25 imagenes de regularizacion, con longitudes de lado entre 925 y 10.704 px (mediana 1.344) y captions en prosa de 391 a 1.673 caracteres (mediana 870). Las imagenes se redimensionan a 0,25 MP con size step 16, relacion de aspecto entre 0,33 y 3,0, recorte central y filtro lanczos. Se usa el scheduler de tiempos de MOSS (`mu` -1,09, `s` 0,95, `shift` 1.0, `cutoff` 0,95, `uniform_mix` 0,01), precision bf16 y dropout de modulo 0,0 con text drop 0,1.

## Capacidades

- Mejora de textura material en ilustraciones anime: refuerza el detalle en ropa, cabello, piel e iluminacion.
- Seguimiento de instrucciones largas: segun el autor, ejecuta mejor descripciones extensas de vestuario, angulo de camara, iluminacion y materiales.
- Reduccion de elementos no solicitados: disminuye la aparicion de objetos alucinados respecto a V2.
- Compatibilidad con otros adaptadores: reduce la interferencia excesiva cuando se combina con otros LoRA a baja intensidad.
- Control de intensidad: el parametro `strength` permite desde un refuerzo sutil de textura (por debajo de 0,4) hasta su uso como estilo principal (1.0).
- Sin palabra de activacion (trigger word): no requiere token especial en el prompt.
- Generacion texto-a-imagen condicionada por prompt negativo: recomienda usar negative prompt.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de imagen, no un modelo de lenguaje.

## Casos de uso

- Ilustracion anime de personajes: aplicar el adaptador con `strength` entre 0,15 y 0,4 sobre MOSS-Image para enriquecer el detalle de telas y cabello sin alterar la composicion general.
- Direccion de arte con estilo definido: usar `strength` cercano a 1.0 como estilo principal cuando se busca una estetica de textura marcada y coherente en una serie de imagenes.
- Produccion de key visuals con descripciones largas: aprovechar la mejora en seguimiento de instrucciones para prompts extensos que detallan vestuario, iluminacion y materiales en una sola pasada.
- Integracion en pipelines de ComfyUI: cargar el adaptador mediante el nodo RBkreb/comfyui-moss-nara dentro de flujos de generacion por lotes.
- Combinacion con otros adaptadores de estilo: aplicar TextureLux V3 a baja intensidad junto a otros LoRA para anadir textura sin sobrescribir el estilo principal.
- Prototipado rapido de conceptos: usar el "Fast Mode" documentado por el autor para iteraciones rapidas antes de renderizar la version final con el adaptador LyCORIS.
- Correccion de planos de detalle: en encuadres cerrados (rostro, manos, tejidos) donde la textura es critica, subir la intensidad del adaptador manteniendo el prompt negativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparaciones visuales cualitativas (imagenes base frente a LyCORIS y Fast Mode) sin metricas numericas como FID, CLIP score o similares.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,2 GB (repo completo), por lo que su carga anade muy poca VRAM frente al modelo base.
- El requisito real de VRAM lo determina MOSS-Image-Base en bf16, no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; el adaptador en si no impone requisitos adicionales.
- No se dispone de datos sobre si el conjunto cabe en GPU de consumo (RTX 4090, etc.); depende del modelo base.
- Despliegue: ComfyUI con el nodo RBkreb/comfyui-moss-nara; no es compatible con el cargador nativo de ComfyUI.
- Parametros de muestreo recomendados: sampler euler, CFG entre 2,5 y 3,5, con negative prompt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros entrenables | Contexto / base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TextureLux V3 | Adaptador LoRA/LyCORIS para MOSS-Image | 74.313.728 | MOSS-Image-Base bf16 | Apache 2.0 | Hugging Face (RBXLSP/TextureLux-V3) |
| TextureLux V2 | Version anterior del mismo adaptador | No disponible | MOSS-Image-Base | Apache 2.0 (presumible) | Referenciada en la model card, sin enlace directo |
| MOSS-Image-Base | Modelo de difusion texto-a-imagen | No disponible | Text encoder Qwen3.5-9B | No disponible | Hugging Face (OpenMOSS-Team/MOSS-Image-Base) |

No se dispone de informacion sobre otros adaptadores de textura comparables para MOSS-Image ni de metricas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El autor declara no haber realizado pruebas de degradacion ("未做劣化测试"), por lo que el comportamiento fuera de su dominio no esta caracterizado.
- En escenas con texto, interfaces de usuario o fotorrealismo puede degradar la imagen; se recomienda reducir `strength` o no usar el adaptador.
- Dataset de entrenamiento muy pequeno (333 imagenes), lo que limita la diversidad de estilos y puede provocar sobreajuste al estilo anime de las muestras.
- No es compatible con el cargador nativo de ComfyUI; requiere el nodo externo RBkreb/comfyui-moss-nara.
- La licencia Apache 2.0 del adaptador no cubre necesariamente el modelo base; deben revisarse por separado las condiciones de MOSS-Image-Base para uso comercial.
- Riesgo de alucinacion visual (elementos no solicitados) reducido respecto a V2 pero no eliminado, segun el propio autor.
- Idiomas soportados no documentados formalmente; los ejemplos y tags apuntan a chino e ingles.
- Sin datos de benchmarks, latencia ni requisitos de VRAM del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RBXLSP/TextureLux-V3
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio del nodo ComfyUI: https://github.com/RBkreb/comfyui-moss-nara
- Entrenador utilizado: https://github.com/RBkreb/KohakuMossTrainer
