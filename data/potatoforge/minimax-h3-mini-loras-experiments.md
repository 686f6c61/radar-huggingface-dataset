# PotatoForge/minimax-h3-mini-loras-experiments

## Resumen

`PotatoForge/minimax-h3-mini-loras-experiments` es un repositorio de LoRAs experimentales de rango reducido (rank 1 y rank 4) derivados de una colección de LoRAs publicados para MiniMax H3, un modelo de generación de vídeo y audio. El repositorio lo mantiene el usuario PotatoForge y no entrena nada: aplica una truncación SVD simple sobre los pesos originales de cada LoRA y los guarda en BF16 para reducir su tamaño de entre 1 y 4 GB a entre 10 y 80 MB (hasta dos órdenes de magnitud de compresión).

El interés práctico está en el despliegue: los LoRA originales de turbo y step-distillation (4 y 8 pasos) para MiniMax H3 ocupan varios gigabytes, lo que complica su carga en flujos de ComfyUI con VRAM ajustada o su distribución. Este repositorio ofrece 15 ficheros derivados de cinco proyectos distintos (lightx2v, TaoLiveAIGC, ZhengmingYu, silveroxides y Pika-Labs), junto con una métrica explícita de cuánta actualización de pesos sobrevive a la truncación (del 79,6 % al 99,7 %).

Se trata de material claramente experimental: el autor indica "barely tested" y solo dos de los 15 ficheros han sido renderizados, en una prueba de un único seed sin revisión auditiva del audio generado. No es un modelo base ni un LoRA entrenado, sino un derivado de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre MiniMax H3; truncación SVD de pesos originales |
| Parámetros totales | no disponible en número de parámetros; rango (rank) 1 o 4 por capa LoRA |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; los ficheros se guardan en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | BF16 (safetensors), formato ComfyUI en algunos adaptadores |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento. Cada fichero se obtiene truncando por SVD los factores de baja escala de un LoRA original, de modo que se conserva una aproximación de rango 1 o 4 a la actualización de pesos `W_original` de cada capa adaptadora. Dos variantes de rango 1 se distinguen: `per_qkv`, que aplica rango 1 por separado a las proyecciones q, k y v dentro de la capa fusionada `qkv_proj`, y la variante estándar, que aplica un único rango 1 a toda la capa fusionada. La primera conserva más información a cambio de unos 5 MB adicionales.

La métrica de fidelidad reportada es `1 - |W_original - W_small|^2 / |W_original|^2` calculada sobre todas las capas LoRA en norma de Frobenius. Los valores van del 99,7 % (lightx2v FL2V 4-step v1.3 rank 4) al 79,6 % (Silver FL2V Dareties 4to8step rank 1 `per_qkv`). Los ficheros DMAD retienen menos (87-91 %) porque su actualización se reparte en más direcciones. Esta métrica describe los pesos, no la calidad visual ni auditiva del vídeo generado.

Los LoRA de origen son: FL2V 4-step v1.3 y 8-step v1.2 y ref2v 8-step v1.1 de lightx2v; TaoMate H3-FL2VA 3-step; DMAD 4-step y 8-step full-critic (versiones ComfyUI); el merge DARE de 4 LoRAs de silveroxides (4to8step, v0.1-v1.0, 768p v4 step600); y el Pika H3 Flex Turbo 8-step HD FL2VA.

## Capacidades

- Generación de vídeo con audio sincronizado (FL2VA: first-last-frame-to-video-audio) mediante adaptadores de destilación a pocos pasos.
- Generación de vídeo guiada por imagen de referencia (ref2va) con los LoRA `ref2v`, que requieren una base MiniMax H3 ref2va y no la FL2VA.
- Destilación a 3, 4 y 8 pasos, pensada para reducir el coste de muestreo frente al modelo completo.
- Compatibilidad con ComfyUI (la mayoría de ficheros provienen de conversiones o variantes ComfyUI).
- Truncación de rango para reducir el peso del adaptador de 1-4 GB a 10-80 MB.
- No es un modelo de texto, razonamiento, código ni tool calling; no ofrece ventana de contexto lingüística.

## Casos de uso

- Operación de MiniMax H3 con VRAM ajustada: sustituir un LoRA turbo de varios GB por su equivalente rank 1 de 10-25 MB para poder cargar el pipeline de vídeo en una GPU de consumo sin sacrificar el espacio dedicado al modelo base y al VAE.
- Flujos de ComfyUI en producción: los ficheros siguen el formato ComfyUI y las convenciones de nombre de los LoRA originales, por lo que pueden insertarse en grafos existentes cambiando únicamente la ruta del adaptador.
- Distribución y compartición de adaptadores: un fichero de 10-39 MB se puede versionar en Git o enviar en un repositorio ligero, frente a los 1-4 GB del original.
- Experimentación con destilación a pocos pasos: comparar variantes 4-step, 8-step y merges DARE (silveroxides) sobre una misma base para elegir el equilibrio calidad/coste de muestreo.
- Generación de vídeo con audio a partir de primera y última imagen: los LoRA FL2VA permiten interpolar entre dos fotogramas clave con pista de audio en 4 u 8 pasos.
- Iteración rápida en pipelines de previsualización: con 8 pasos, `euler`, `simple`, video shift 6 y audio shift 3, un adaptador de 15 MB permite generar borradores antes de lanzar una pasada con el LoRA completo.
- Investigación sobre sensibilidad a rango: el repositorio publica la fracción de actualización retenida por fichero, lo que permite correlacionar rango con calidad percibida en vídeo y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación cualitativa es una prueba de terceros con los ficheros v1.3 rank 1 (rango 1 y `per_qkv`), renderizados a 1344×768, 124 fotogramas y 8 pasos, frente al LoRA completo, con cuatro prompts y un único seed. En fotogramas muestreados y en mediciones de audio ambos ficheros se mantuvieron cerca del LoRA completo, sin pérdida de calidad atribuible al rango 1; el fichero `per_qkv` resultó habitualmente más cercano en audio. No se comprobaron las palabras habladas por escucha ni se registraron tiempos de generación. El resto de los 13 ficheros no ha sido renderizado. Existe un vídeo de muestra a 864×480 y 4 pasos.

## Requisitos de hardware

- VRAM del adaptador: 10-101 MB en BF16 según fichero; el LoRA original correspondiente ocupa 1-4 GB.
- La VRAM dominante la determina el modelo base MiniMax H3, no el adaptador; los requisitos del base no están en la información disponible.
- No hay datos sobre GPU recomendadas ni sobre si el pipeline completo cabe en GPU de consumo; la reducción de peso del LoRA libera entre 1 y 4 GB de memoria frente a usar el adaptador original.
- Despliegue: entorno ComfyUI (explícitamente mencionado), sampler `lcm` o `euler`, scheduler `simple`, con ajustes específicos por adaptador:
  - DMAD: lcm, simple, video shift 12, audio shift 2, strength 1.0, cfg 1.0.
  - Pika Flex: 8 pasos, CFG 1, euler, simple, video shift 6, audio shift 3, strength 1.0.
  - Muestra del autor: 4 pasos, euler, simple, strength 1.0, video shift 6, audio shift 3.
- Latencia y throughput: no disponibles; el autor señala que no se registraron tiempos de generación.
- Nota de compatibilidad: los ficheros 8-step v1.2 y Silver Dareties contienen capas `adaln_proj`; si la base es una versión podada, ComfyUI sustituye esas capas y registra un mensaje por capa, pero el resto de capas siguen aplicándose.

## Comparativa con modelos similares

| Modelo / fichero | Rango | Tamaño | Actualización retenida | Contexto | Licencia | Uso |
|---|---|---|---|---|---|---|
| lightx2v FL2V 4-step v1.3 (original) | rango completo | 1-4 GB | 100 % | no disponible | MiniMax H3 Community | adaptador base |
| lightx2v FL2V 4-step v1.3 rank 1 `per_qkv` | 1 por q/k/v | 15 MB | 97,5 % | no disponible | MiniMax H3 Community | renderizado y validado |
| lightx2v FL2V 4-step v1.3 rank 1 | 1 | 10 MB | 95,7 % | no disponible | MiniMax H3 Community | renderizado y validado |
| lightx2v FL2V 4-step v1.3 rank 4 | 4 | 39 MB | 99,7 % | no disponible | MiniMax H3 Community | sin renderizar |
| DMAD 4-step full-critic rank 4 `per_qkv` | 4 por q/k/v | 61 MB | 90,6 % | no disponible | MiniMax H3 Community | sin renderizar |
| Pika Flex Turbo 8-step HD rank 4 `per_qkv` | 4 por q/k/v | 61 MB | 92,4 % | no disponible | MiniMax H3 Community | sin renderizar |

Los LoRA originales de lightx2v, TaoLiveAIGC, ZhengmingYu, silveroxides y Pika son los comparables directos; los cinco están referenciados en la model card y todos se distribuyen en el mismo ecosistema MiniMax H3.

## Limitaciones y advertencias

- Material experimental: el autor lo califica como "barely tested"; solo 2 de los 15 ficheros se han renderizado y con un solo seed.
- La métrica de actualización retenida mide fidelidad de pesos, no calidad visual ni de audio; un valor alto no garantiza resultado equivalente.
- DMAD y el merge DARE conservan proporcionalmente bastante menos actualización (79,6-91 %) y su efecto en vídeo no se ha comprobado.
- No se ha realizado revisión auditiva de las palabras habladas en las muestras.
- Los LoRA `ref2v` necesitan una base MiniMax H3 ref2va; usarlos sobre FL2VA no es correcto.
- Las capas `adaln_proj` de los ficheros 8-step v1.2 y Silver Dareties se omiten si la base está podada.
- Riesgo de deriva y artefactos al truncar a rango 1 sin validación sistemática; conviene hacer un A/B con el LoRA completo antes de producción.
- Licencia: MiniMax H3 Community License Agreement (Copyright © 2026 MiniMax). Los ficheros son Model Derivatives sujetos a sus términos, restricciones de uso y Acceptable Use Policy; no es una licencia permisiva y debe revisarse antes de uso comercial.
- Sesgos e idiomas no documentados; no hay información sobre composición de datos de entrenamiento de los LoRA originales.
- Uso responsable: al ser un adaptador de generación de vídeo con audio, puede producir contenido sintético engañoso; no se especifican filtros ni marcas de agua.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PotatoForge/minimax-h3-mini-loras-experiments
- lightx2v/Minimax-h3-Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- TaoLiveAIGC/TaoMate-H3-FL2VA: https://huggingface.co/TaoLiveAIGC/TaoMate-H3-FL2VA
- ZhengmingYu/DMAD: https://huggingface.co/ZhengmingYu/DMAD
- silveroxides/MiniMax-H3_tests: https://huggingface.co/silveroxides/MiniMax-H3_tests
- Pika-Labs/Pika-H3-Flex-Turbo-LoRA: https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA
- Vídeo de muestra (relativo al repositorio): minimax_h3_rank1/samples/rank1_per_qkv_864x480_4step.mp4
- Licencia (fichero LICENSE en el repositorio): MiniMax H3 Community License Agreement
