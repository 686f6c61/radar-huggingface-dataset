# seungjunlee96/BrainCT-CLIP

## Resumen

BrainCT-CLIP es un modelo fundacional de visión-lenguaje en 3D para tomografía computarizada cerebral sin contraste (NCCT), desarrollado en el MI2RL (Medical Imaging and Intelligent Reality Lab) del Asan Medical Center de la Universidad de Ulsan. Extiende el modelo BiomedCLIP de Microsoft —un codificador visual ViT-B/16 junto a un codificador de texto PubMedBERT-256— al dominio volumétrico de la TC craneal, incorporando un módulo aprendible de ventana de TC y un transformer inter-corte que agrega hasta 32 cortes axiales.

El modelo resuelve el problema de la priorización de estudios en la lista de trabajo radiológica: permite detectar hallazgos relevantes de forma zero-shot y reordenar la cola de informes sin retirar ningún estudio de la misma. Acompaña al estudio publicado en *npj Digital Medicine* (2026) sobre un sistema colaborativo generalista-especialista para la despriorización segura de TC cerebrales.

Con 214,8 millones de parámetros, un repositorio de 0,9 GB y licencia Apache 2.0, es un modelo de tamaño contenido orientado exclusivamente a investigación. Su relevancia actual radica en que demuestra que un enfoque de visión-lenguaje contrastivo, entrenado sobre 135.635 pares serie-informe, puede alcanzar un AUROC de 0,86 en detección zero-shot de hallazgos en un cohorte multicéntrico de 2.805 estudios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP vision-lenguaje volumetrico: ViT-B/16 (vision) + PubMedBERT-256 (texto) + transformer inter-corte de 6 capas |
| Parametros totales | 214.817.542 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 cortes axiales de 224x224; texto de hasta 256 tokens PubMedBERT |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (informes predominantemente en ingles, con pasajes en coreano traducidos) |
| Licencia | apache-2.0 (con aviso de licencia MIT upstream de BiomedCLIP) |
| Formato de pesos | safetensors (model.safetensors, 859 MB) |

## Arquitectura y entrenamiento

BrainCT-CLIP parte de BiomedCLIP y lo adapta a volúmenes de TC. El componente clave es un módulo de ventana de TC aprendible: una convolución 1x1 con sigmoide acotada que convierte la unidad Hounsfield de un solo canal en tres canales aprendidos, inicializados en ventanas de cerebro (30/50), subdural (40/80) y hueso (120/200) HU, y que convergieron a nivel/ancho de 29,82/71,16, 44,83/115,22 y 121,03/293,10 HU respectivamente. Sobre los cortes procesados actúa un transformer inter-corte de 6 capas, 8 cabezas, `d_model=512`, `dim_feedforward=2048` y codificación posicional sinusoidal, con pooling `[CLS]` sobre hasta 32 cortes axiales. La entrada se remuestrea a 0,4 x 0,4 x 5,0 mm con HU recortadas a [-1000, 3072].

El preentrenamiento es contrastivo lenguaje-imagen sobre 135.635 pares serie-informe de TC cerebral sin contraste (133.288 exploraciones, Hospital A, enero 2000 – agosto 2018; edad mediana 52 años, 51% mujeres). Los informes eran mayoritariamente en inglés con pasajes en coreano traducidos automáticamente con X-ALMA 13B. El estudio retrospectivo contó con aprobación de comités de ética en tres instituciones (Asan Medical Center, Gangneung Asan Hospital y Jeju Halla General Hospital) con consentimiento informado eximido. Los pesos liberados corresponden a la etapa 2, época 276 de 310.

## Capacidades

- Clasificación zero-shot de imágenes de TC cerebral mediante prompts de texto en lenguaje natural.
- Detección de hallazgos relevantes (categorías Normal, Benign, Critical) sin entrenamiento específico por tarea.
- Representaciones volumétricas 3D a partir de 32 cortes axiales con ventanas de TC aprendidas.
- Linear probing sobre los embeddings extraídos para tareas de clasificación supervisada.
- Procesamiento de metadatos clínicos auxiliares (edad y sexo) en la inferencia zero-shot.
- Búsqueda y alineamiento visión-lenguaje sobre informes radiológicos en inglés.
- No dispone de tool calling, function calling, capacidades de agente, modo de razonamiento extendido, visión natural, audio ni generación de texto libre.

## Casos de uso

- Priorización de listas de trabajo radiológicas: el modelo puntúa cada TC cerebral y permite reordenar la cola de informes manteniendo todos los estudios en ella; en el estudio, el 18% de los estudios se despriorizaron sin escalar ningún caso crítico (100% de los 324 hallazgos relevantes fueron escalados).
- Triaje colaborativo con IA comercial: combinado mediante OR lógico con un sistema comercial, sirve como segunda señal para decidir qué estudios revisar antes, aprovechando su AUROC de 0,86 en detección zero-shot.
- Investigación en modelos fundacionales médicos: su arquitectura CLIP 3D y su módulo de ventana aprendible sirven como base para experimentos de adaptación a otras modalidades volumétricas.
- Selección de cohortes retrospectivas: los embeddings permiten agrupar y filtrar estudios por similitud con descripciones textuales para construir datasets de investigación.
- Linear probing para tareas específicas: congelando el codificador y entrenando una capa lineal se alcanza un AUROC de 0,87, útil para prototipar clasificadores con pocos datos etiquetados.
- Evaluación de generalización multi-hospital: su disponibilidad pública y su licencia Apache 2.0 permiten reproducir los experimentos del artículo en cohortes externas.
- Docencia y validación metodológica: sirve para ilustrar pipelines de visión-lenguaje médico con preprocesamiento estricto de HU y remuestreo.

## Benchmarks y rendimiento

| Tarea / ajuste | Cohorte | Metrica | Resultado [IC 95%] |
|---|---|---|---|
| Deteccion zero-shot de hallazgos relevantes | Agrupada (3 hospitales, n = 2.805) | AUROC | 0,86 [0,84–0,88] |
| Deteccion con linear probe | Agrupada (3 hospitales, n = 2.805) | AUROC | 0,87 [0,85–0,89] |
| Linear probe con umbral de desarrollo al 95% | Agrupada (3 hospitales, n = 2.805) | Sensibilidad / NPV / Especificidad | 96% / 97% / 33% |
| Triaje colaborativo (BrainCT-CLIP OR IA comercial) | Externa (2 hospitales, n = 2.001; 324 relevantes) | Escalados / Despriorizados | 100% (324/324) / 18% (368/2.001) |

No se han publicado en la informacion disponible resultados de benchmarks genericos como MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (214,8 M de parametros) mas el overhead del volumen de entrada (32 x 224 x 224) y del transformer inter-corte; en la practica, 2-4 GB son suficientes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; se ha validado en CUDA (el quick start instala wheels de PyTorch con CUDA 11.8) y funciona en CPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: paquete propio `brainct_clip` instalado desde el repositorio de GitHub; no hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrainCT-CLIP | 214,8 M | 32 cortes 224x224 + 256 tokens | AUROC 0,86 zero-shot en cohorte multicentrica de 2.805 estudios | Apache 2.0 | Hugging Face |
| BiomedCLIP (modelo base) | no disponible | 1 imagen 224x224 + 256 tokens | No evaluado en TC 3D en la informacion disponible | MIT | Hugging Face |
| Alternativas de clasificacion de TC cerebral | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos fundacionales de TC cerebral 3D con los que establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: no es un producto sanitario, no esta aprobado para uso clinico y no debe emplearse para tomar o retener decisiones clinicas, ni como segundo lector.
- Sesgo geografico y de equipos: entrenamiento retrospectivo en tres hospitales de Corea del Sur; no se ha establecido la generalizacion a otras poblaciones, protocolos de escaner o cohortes pediatricas.
- Sesgo de edad: menor discriminacion en pacientes de 65 anos o mas (P agrupada = 0,001), por la mayor prevalencia de hallazgos benignos cronicos en estudios sin hallazgos relevantes.
- Sin despliegue prospectivo: la evaluacion es retrospectiva y no se ha medido el impacto real sobre tiempos de respuesta ni resultados clinicos.
- Requisito estricto de preprocesamiento: la entrada debe ser TC cerebral axial sin contraste, remuestreada a 0,4 x 0,4 x 5,0 mm y con unidades Hounsfield intactas; un preprocesamiento incorrecto invalida las predicciones.
- Riesgo de alucinacion y falsos negativos: la especificidad del 33% en el umbral de desarrollo implica una tasa elevada de falsos positivos, y la sensibilidad del 96% deja margen de error en la deteccion.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, pero el aviso NOTICE recoge la licencia MIT de BiomedCLIP y los autores solicitan uso estrictamente de investigacion y reproducibilidad.
- Idioma: el codificador de texto solo maneja ingles (PubMedBERT); no hay soporte multilingue.
- Sin datos de cuantizacion publicados ni integracion con servidores de inferencia estandar, lo que limita el despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seungjunlee96/BrainCT-CLIP
- Repositorio de codigo: https://github.com/seungjunlee96/BrainCT-CLIP
- Articulo: Lee S., Paik W., Kim G., Chung W. J., Hong G.-S., Kim N. "Collaborative generalist-specialist AI for safe worklist deprioritization of non-contrast brain computed tomography". *npj Digital Medicine*, 2026. DOI: https://doi.org/10.1038/s41746-026-03447-y
- Modelo base BiomedCLIP: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
