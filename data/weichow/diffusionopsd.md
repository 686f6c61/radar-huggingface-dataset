# WeiChow/DiffusionOPSD

## Resumen

DiffusionOPSD es un framework de post-entrenamiento para modelos de difusion texto-a-imagen basado en autodestilacion on-policy. Lo desarrolla el autor WeiChow y se publica como un conjunto de adaptadores LoRA de rango 32 que se aplican sobre dos backbones: Stable Diffusion 3.5 Medium (512x512) y Z-Image-Turbo (1024x1024). El problema que resuelve es la alineacion de la salida generada con recompensas a nivel de imagen (HPSv3, HPSv2.1, CLIPScore, PickScore) sin necesidad de reentrenar el modelo base completo.

La innovacion central es separar la sintesis del autoprofesor del backpropagation del estudiante: en cada iteracion externa, un autoprofesor con EMA congelado genera trayectorias y anclas de salida limpia, los gradientes normalizados de la recompensa local sintetizan profesores positivos y negativos acotados alrededor de cada ancla, y el estudiante destila esos profesores separados (detached) bajo un presupuesto finito de actualizaciones antes de refrescar el EMA. La variante DiffusionOPSD* (v2) simplifica a una sola rama con `M_tgt = 1`, `K = 1` y rollouts truncados en `sigma_q`.

El resultado practico es un paquete de adaptadores listos para usar con la libreria diffusers que mejoran la puntuacion de recompensa mantenida en 19 de 20 configuraciones evaluadas, con hasta un 44,0 % de mejora sobre el mejor baseline y hasta 2,57 veces la ganancia del ReFL anclado al base. Es relevante ahora porque ofrece una receta de RL para difusion con coste de GPU reducido (hasta un 74 % menos de horas-GPU por cada 100 actualizaciones que DiffusionNFT) y porque transfiere zero-shot a evaluadores no vistos y a preferencia humana ciega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA de rango 32 sobre modelos de difusion (SD3.5-M y Z-Image-Turbo) |
| Parametros totales | No disponible (adaptadores LoRA; el backbone no se redistribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; la ventana la fija el text encoder del backbone) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors en precision original del adaptador) |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el multilingue depende del text encoder del backbone) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), empaquetados en `new.zip` para la variante v2 |

## Arquitectura y entrenamiento

El metodo es un esquema de autodestilacion on-policy para modelos de difusion. En cada iteracion externa, un autoprofesor EMA congelado hace rollout de trayectorias para producir estados de consulta de bajo ruido y anclas de salida limpia. Los gradientes normalizados de la recompensa local sintetizan profesores positivos y negativos acotados alrededor de cada ancla, y la politica estudiante destila esos profesores separados bajo un presupuesto finito de actualizaciones; despues se actualiza el EMA en linea. Al sacar el decodificador y el modelo de recompensa del backward del estudiante, el coste computacional baja y se pueden medir por separado la ganancia de sintesis y la ganancia realizada.

La variante DiffusionOPSD* (v2) usa `M_tgt = 1`, `K = 1` y rollouts de prefijo de consulta truncados en `sigma_q`, combinando sintesis de autoprofesor en un solo paso con una cobertura de prompts mas amplia. Los checkpoints canonicos usan `K = 24/12` y `M_tgt = 2`. Se publican ocho adaptadores v2 (cuatro recompensas por cada uno de los dos backbones) y nueve adaptadores canonicos, todos como pesos de inferencia EMA del `checkpoint-100`. El entrenamiento se hizo con recompensas HPSv3, HPSv2.1, CLIPScore y PickScore, y se reporta entrenamiento conjunto multi-recompensa (PickScore/26 + CLIPScore + HPSv2.1) con transferencia zero-shot.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante adaptadores LoRA sobre SD3.5-M y Z-Image-Turbo.
- Alineacion con recompensas de calidad estetica y de preferencia humana (HPSv3, HPSv2.1).
- Alineacion con recompensas de fidelidad prompt-imagen (CLIPScore, PickScore).
- Variante `pointwise` especifica para Z-Image-Turbo con recompensa puntual.
- Entrenamiento multi-recompensa conjunto que transfiere a evaluadores no vistos.
- Mejora de composicionalidad medida en GenEval (+117,9 % en el escenario reportado).
- Transferencia a preferencia humana ciega con hasta un 90 % de win rate.
- Compatibilidad con el pipeline `text-to-image` de diffusers mediante PEFT.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagenes, no un LLM.

## Casos de uso

- Generacion de arte conceptual con estetica alineada: aplicar el adaptador `sd35-m-hpsv3` o `z-image-turbo-hpsv3` sobre el backbone para obtener imagenes con mayor puntuacion estetica sin reentrenar el modelo base.
- Ilustracion editorial fiel al brief: usar los adaptadores de CLIPScore o PickScore cuando la prioridad es que la imagen respete el prompt, util en catalogos de producto y mockups.
- Prototipado rapido en 512x512: SD3.5-M con adaptadores DiffusionOPSD permite iterar en resolucion media con coste de inferencia contenido antes de pasar a produccion a 1024x1024.
- Produccion a 1024x1024 con pocos pasos: Z-Image-Turbo es un modelo destilado en pasos, y sus adaptadores permiten mantener la velocidad del backbone con la calidad alineada por recompensa.
- A/B testing de preferencia estetica: entrenar o seleccionar adaptadores por recompensa y comparar win rates en estudios ciegos con anotadores humanos.
- Investigacion en RL para difusion: reutilizar la receta on-policy self-distillation como baseline reproducible para experimentos de alineacion con recompensas de imagen.
- Personalizacion por dominio: servir como punto de partida para afinar adaptadores LoRA adicionales sobre un estilo de marca concreto manteniendo la licencia Apache 2.0.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Configuraciones de recompensa evaluadas | 20 |
| Victorias frente al mejor baseline | 19 de 20 |
| Mejora maxima sobre el mejor baseline | 44,0 % |
| Ganancia relativa al ReFL anclado al base | Hasta 2,57x |
| Reduccion de horas-GPU por 100 updates vs DiffusionNFT | Hasta 63 % (DiffusionOPSD) y 74 % (DiffusionOPSD*) |
| Aceleracion hasta calidad terminal del baseline | Hasta 13,1x |
| Mejora en GenEval composicional (entrenamiento multi-recompensa) | +117,9 % |
| Win rate en preferencia humana ciega | Hasta 90 % |

No se han publicado en la informacion disponible valores absolutos de FID, CLIPScore ni PickScore por checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del backbone. SD3.5-M en 512x512 requiere del orden de 10-16 GB en fp16, y Z-Image-Turbo a 1024x1024 requiere mas, tipicamente 16-24 GB en fp16.
- Los adaptadores LoRA en si ocupan muy poco (rango 32); el repositorio completo pesa 3,7 GB incluyendo `new.zip`.
- GPU recomendadas: A100 o H100 para entrenamiento y para inferencia a 1024x1024 con lotes grandes; RTX 4090 (24 GB) para inferencia a 1024x1024 en fp16; RTX 3090/4080 para 512x512.
- Cabe en GPU de consumo: si, con SD3.5-M a 512x512 en una RTX 3060 de 12 GB o superior; Z-Image-Turbo a 1024x1024 requiere 16 GB o mas.
- Despliegue: diffusers con PEFT para cargar los adaptadores; tambien es posible exportar a otros runners compatibles con SD3.5 y Z-Image-Turbo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La reduccion de coste reportada se refiere al entrenamiento (horas-GPU por 100 updates), no a inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Recompensas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionOPSD | LoRA de alineacion por RL | SD3.5-M y Z-Image-Turbo | HPSv3, HPSv2.1, CLIPScore, PickScore, pointwise | Apache 2.0 | Hugging Face |
| DiffusionNFT | Metodo de RL para difusion (baseline) | No especificado | No disponible | No disponible | Referenciado en el paper |
| ReFL | RL con recompensa de imagen (baseline) | No especificado | No disponible | No disponible | Referenciado en el paper |
| Backbones base (SD3.5-M, Z-Image-Turbo) | Modelos de difusion completos | Propios | No aplica | Consultar cada backbone | Hugging Face |

La comparativa cuantitativa con DiffusionNFT y ReFL se limita a las metricas relativas reportadas (mejora de recompensa y horas-GPU); no se dispone de tabla de benchmarks absolutos por modelo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar el backbone correspondiente (SD3.5-M o Z-Image-Turbo) con su propia licencia y requisitos.
- El rendimiento esta condicionado por el backbone; los adaptadores no mejoran capacidades fuera de la distribucion de las recompensas usadas en entrenamiento.
- Riesgo de sobreoptimizacion de recompensa (reward hacking): los adaptadores pueden mejorar la metrica sin mejorar la calidad percibida en dominios alejados del dataset de prompts.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los sesgos de los datos de entrenamiento del backbone y de los modelos de recompensa.
- Idiomas: no se especifican; el soporte multilingue depende del text encoder del backbone.
- La licencia Apache 2.0 cubre los adaptadores, pero el uso comercial del backbone queda sujeto a su licencia propia.
- Los pesos publicados son EMA de `checkpoint-100`; no se documentan curvas de convergencia ni intervalos de confianza por checkpoint.
- El repositorio incluye `new.zip` con la variante v2, que debe descargarse y descomprimirse aparte de los adaptadores canonicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WeiChow/DiffusionOPSD
- Paper (arXiv 2608.24646): https://arxiv.org/abs/2608.24646
- Pagina del proyecto: https://diffusionopsd.github.io/
- Blog de la variante v2: https://diffusionopsd.github.io/blog/v2/
- Codigo en GitHub: https://github.com/worldbench/DiffusionOPSD
- Backbone SD3.5 Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Backbone Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
