# Sonam5/FarmSAM

## Resumen

FarmSAM es una colección de checkpoints "student" destilados para el rastreador de vídeo de SAM 3 (Segment Anything Model 3) de Meta, orientados a la monitorización de ganado en cámaras fijas de granja. El autor, Sonam5, sustituye el backbone de imagen de SAM 3 por un TinyViT-21M-512 mucho más ligero, entrenado mediante destilación de características sobre fotogramas sin etiquetar de un entorno concreto, mientras el resto del tracker (neck, decodificador de máscaras, atención de memoria y codificador de memoria) permanece intacto.

El resultado es un backbone un 91 % más pequeño y 3,6 veces más rápido que el de SAM 3, con una pérdida mínima de precisión en el mantenimiento de identidad: un 99,23 % frente al 99,80 % de SAM 3 en terneros lecheros. El modelo se distribuye como pesos PyTorch (`.pt`) y requiere los pesos originales de `facebook/sam3` bajo su licencia con acceso restringido.

Es relevante porque demuestra que la destilación de características sobre dominios muy específicos permite llevar un modelo de segmentación y seguimiento de última generación a hardware modesto (una sola GPU A10) sin reentrenar el pipeline completo, un patrón aplicable a otros dominios de visión con cámaras fijas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT-21M-512 (trunk) + cabeza de pirámide de características, integrado en el tracker de vídeo de SAM 3 |
| Parametros totales | 60,20 M (con el tracker de SAM 3); backbone: 40,66 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen 1.024 × 1.024 |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, se cargan en bf16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | sam-license (otra, con acceso restringido a los pesos de `facebook/sam3`) |
| Formato de pesos | PyTorch (`.pt`, pickle); hashes en `CHECKSUMS.sha256` |

## Arquitectura y entrenamiento

FarmSAM emplea un esquema de destilación de características: se congelan las salidas objetivo de SAM 3 sobre fotogramas sin etiquetar de una granja concreta y se entrena un student TinyViT-21M-512 con cabeza de pirámide de características para reproducir el mapa de características `[1, 1024, 72, 72]` que espera el tracker. El student sustituye únicamente el backbone de imagen; el neck, el decodificador de máscaras, la atención de memoria y el codificador de memoria de SAM 3 se reutilizan sin cambios. Se prefiere el conjunto de pesos EMA en la carga y se hace cast a bf16.

Se publican tres students, uno por conjunto de datos: el de terneros (10.514 fotogramas, con minería nocturna), el de PigTrack (3.000 fotogramas) y el de Edimburgo (3.000 fotogramas, marcado como no comercial). Además se incluyen detectores RF-DETR (Small, 512 para cerdos; RF-DETR-Seg Small, 624 para terneros) que permiten arrancar las pistas sin cajas iniciales. El entrenamiento se apoya en el dataset `Sonam5/Calf-Play-Behavior-Dataset` y en el preprint arXiv 2604.27128.

## Capacidades

- Segmentación y seguimiento de vídeo multiobjeto (MOT) de animales en cámaras fijas de granja.
- Generación de máscaras por fotograma a partir de cajas o máscaras de referencia en el primer frame.
- Seguimiento con mantenimiento de identidad a lo largo de secuencias, incluyendo condiciones nocturnas en el student de terneros.
- Detección de objetos previa mediante los detectores RF-DETR incluidos (cerdos y terneros), con umbrales de 0,70 y 0,35 respectivamente.
- Integración con el tracker de SAM 3 mediante `core.load_arm`, que intercambia el backbone sin tocar el resto del pipeline.
- No soporta tool calling, agentes, texto ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Monitorización de identidad de terneros en establos: el student de terneros mantiene la identidad correcta el 99,23 % del tiempo en seis ventanas evaluadas, lo que permite asociar comportamientos (juego, alimentación) a animales concretos durante días.
- Seguimiento de cerdos en naves comerciales: el student de PigTrack y el detector RF-DETR Small (AP50 0,979 en PigTrack) permiten generar trayectorias por individuo para análisis de ocupación y bienestar.
- Despliegue en hardware de borde en granja: con 60,20 M de parámetros totales y 41–43 ms por fotograma de backbone en una A10, cabe en servidores modestos o GPUs de consumo, evitando enviar vídeo a la nube.
- Investigación en destilación de características: el repositorio incluye el pipeline completo (objetivos almacenados de SAM 3, entrenamiento del student, intercambio en el tracker) reutilizable para otros dominios con cámaras fijas.
- Análisis de comportamiento animal a partir de pistas: las trayectorias generadas alimentan métricas de actividad, interacción social o detección de anomalías en lotes.
- Detección y segmentación previa en pipelines de visión: los detectores RF-DETR publicados pueden usarse de forma independiente para localizar animales antes de aplicar el tracker.
- Validación de modelos ligeros frente a SAM 3 en un banco de pruebas real: las tablas de RESULTS.md permiten comparar precisión y velocidad antes de comprometerse con un despliegue.

## Benchmarks y rendimiento

| Dataset, metrica | Student | SAM 3 | SAM 2.1-small | SAM 2.1-tiny | EdgeTAM |
|:---|---:|---:|---:|---:|---:|
| Terneros lecheros, identidad correcta %, 6 ventanas | 99,23 | 99,80 | 98,77 | 98,96 | 91,29 |
| Cerdos Edimburgo, HOTA, 4 clips | 74,05 | 75,54 | 75,18 | 74,52 | 71,21 |
| PigTrack, HOTA, 25 secuencias | 73,25 | 85,87 | 80,90 | 79,38 | 71,16 |

| Modelo | Parametros backbone | Parametros totales | Backbone, ms por fotograma | Extremo a extremo, fps |
|:---|---:|---:|---:|---:|
| Student | 40,66 M | 60,20 M | 41,56–42,61 | 4,83–5,01 |
| SAM 3 | 446,24 M | 465,78 M | 152,46 | 3,25 |
| SAM 2.1-small | 33,95 M | 46,06 M | 15,04 | 7,83 |
| SAM 2.1-tiny | 26,85 M | 38,96 M | 12,78 | 8,00 |
| EdgeTAM | 4,71 M | 13,90 M | 10,03 | 13,05 |

Medición en una GPU A10, 4 objetos, decodificación de fotogramas incluida. La identidad de terneros se puntúa contra cadenas verificadas por expertos sobre máscaras de una ejecución anterior del student, por lo que mide la permanencia de la pista en el animal, no la calidad de la máscara. La ventaja de velocidad se reduce al aumentar el número de objetos rastreados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 5,6 GB e incluye tres students y tres detectores. Con 60,20 M de parámetros en bf16, los pesos del student rondan los 120 MB, pero el tracker de SAM 3 añadido eleva el consumo.
- GPU recomendadas: una A10 es suficiente para las cifras publicadas; GPUs de gama alta (A100, H100) darán más margen con muchos objetos.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras; por el tamaño de pesos es plausible, pero no está verificado en la información disponible.
- Despliegue: PyTorch con el repositorio `github.com/Sonam525/FarmSAM`; requiere `hf auth login` con los términos de `facebook/sam3` aceptados. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: backbone de 41,56–42,61 ms por fotograma y 4,83–5,01 fps extremo a extremo con 4 objetos en una A10; SAM 3 logra 3,25 fps en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Enfoque | HOTA PigTrack | Identidad terneros | Licencia |
|:---|---:|---|---:|---:|---|
| FarmSAM (student) | 60,20 M | Destilación de SAM 3 sobre dominio de granja | 73,25 | 99,23 | sam-license |
| SAM 3 | 465,78 M | Modelo completo de Meta | 85,87 | 99,80 | sam-license (acceso restringido) |
| SAM 2.1-small | 46,06 M | Segmentación y seguimiento genérico | 80,90 | 98,77 | no disponible en la información |
| EdgeTAM | 13,90 M | Modelo de borde | 71,16 | 91,29 | no disponible en la información |

El student no supera a SAM 3 en HOTA de PigTrack (73,25 frente a 85,87), pero iguala prácticamente la identidad de terneros con un backbone 91 % menor. Frente a SAM 2.1-small pierde en HOTA pero gana en identidad de terneros y en velocidad extremo a extremo (4,83–5,01 frente a 7,83 fps, aunque SAM 2.1-small tiene backbone más rápido). EdgeTAM es más pequeño y rápido pero claramente inferior en precisión.

## Limitaciones y advertencias

- Cada student está destilado sobre un conjunto de datos concreto; si los corrales o las condiciones de cámara difieren, hay que destilar uno propio.
- El student de Edimburgo está marcado como no comercial; verificar la licencia antes de cualquier uso productivo.
- La licencia sam-license es "other" y el uso requiere aceptar los términos de `facebook/sam3`; no es una licencia permisiva estándar.
- Los pesos están en formato pickle (`.pt`): verificar el SHA-256 antes de cargarlos por riesgo de ejecución de código.
- Las pistas necesitan cajas o máscaras iniciales, o bien un detector; no funcionan sin arranque.
- La ventaja de velocidad disminuye al aumentar el número de objetos rastreados.
- Los resultados de identidad en terneros se midieron sobre máscaras de una ejecución anterior del propio student, no sobre máscaras de referencia independientes.
- No hay datos publicados sobre sesgos, alucinación (no aplica a un modelo visual) ni soporte multilingüe.
- El uso previsto es investigación en destilación y seguimiento de animales en cámaras fijas; no se indica uso clínico, comercial ni de vigilancia fuera de ese ámbito.
- No se han publicado resultados de benchmarks en la información disponible para tareas ajenas a las tres evaluadas.

## Enlaces

- Hugging Face: https://huggingface.co/Sonam5/FarmSAM
- Repositorio de código: https://github.com/Sonam525/FarmSAM
- Preprint: https://arxiv.org/abs/2604.27128
- Resultados completos: https://github.com/Sonam525/FarmSAM/blob/main/docs/RESULTS.md
- Pesos de identidad de terneros: https://huggingface.co/Sonam5/Calf-Identity-Tracking-Weights
- Dataset de comportamiento de terneros: https://huggingface.co/datasets/Sonam5/Calf-Play-Behavior-Dataset
- Pesos base de SAM 3 (Meta, acceso restringido): https://huggingface.co/facebook/sam3
- Modelo base del backbone: https://huggingface.co/timm/tiny_vit_21m_512.dist_in22k_ft_in1k
- Licencia: https://huggingface.co/Sonam5/FarmSAM/blob/main/LICENSE_SAM.txt
