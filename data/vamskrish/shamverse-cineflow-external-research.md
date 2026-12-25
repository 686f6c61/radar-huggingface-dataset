# vamskrish/shamverse-cineflow-external-research

## Resumen

ShamVerse CineFlow (external-base) es un repositorio de investigación de Vamshi Krishna Adam, investigador independiente, publicado el 21 de diciembre de 2026 y actualizado el 25 de diciembre de 2026. No es un modelo publicado: la propia model card indica explícitamente que se trata de un informe ("REPORT ONLY: no public model weights") sobre un adaptador LoRA entrenado sobre un modelo base externo de difusión de vídeo texto-a-vídeo, Wan-AI/Wan2.1-T2V-1.3B en formato nativo. Su relevancia es metodológica: documenta la verificación estructural de un adaptador de rango 8 (10.936.320 parámetros en factores LoRA, 300/300 actualizaciones de matriz no nulas, 600 tensores de gradiente finitos) tras una única actualización del optimizador.

El experimento R0 se ejecutó en un notebook de Kaggle con GPU V2 y produjo un checkpoint final de 43,85 MB cuyo digest fue verificado tras la descarga. El conjunto de datos empleado fueron ocho clips de ajuste procedentes de dos familias de fuentes de erupciones del USGS y del Hawaiian Volcano Observatory, con cuatro clips reservados de dos familias distintas. No existe modelo fusionado, endpoint de inferencia ni comparación de calidad de vídeo generado frente al base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8) sobre transformer de difusión de vídeo Wan2.1-T2V-1.3B en formato nativo |
| Parametros totales | 10.936.320 parámetros en factores LoRA; tamaño del modelo base no disponible en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint nativo del entrenador Musubi (43,85 MB); sin safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

El flujo descrito en la model card tiene cuatro etapas: el prompt y el ruido con semilla entran en un codificador de texto externo y en un modelo latente de vídeo; el transformer de difusión de vídeo Wan2.1-1.3B en formato nativo actúa como base del adaptador de rango 8; un códec/decoder externo reconstruye la secuencia de fotogramas. El diagrama de arquitectura del repositorio documenta la inferencia anterior sin adaptador, mientras que R0 verifica el delta de pesos del adaptador recién entrenado, no su salida de vídeo.

El entrenamiento R0 utilizó el modelo Wan-AI/Wan2.1-T2V-1.3B en formato nativo junto con un entrenador Musubi fijado por versión. Se realizó una única actualización del optimizador; la versión V1 falló en la inicialización del tokenizador y V2 corrigió ese problema de compatibilidad. El conjunto de datos consta de ocho clips de ajuste y cuatro de reserva, todos ellos de fuentes del USGS/Hawaiian Volcano Observatory declaradas de dominio público. No se documenta número de tokens, composición amplia del dataset, RLHF ni DPO.

## Capacidades

- Entrenamiento y verificación estructural de adaptadores LoRA sobre modelos de difusión de vídeo texto-a-vídeo.
- Verificación de integridad de checkpoints mediante digest y recarga estructural (300/300 objetivos mapeados).
- Registro reproducible de experimentos en notebooks de Kaggle con GPU V2.
- Generación de vídeo texto-a-vídeo únicamente como capacidad del modelo base externo Wan2.1-T2V-1.3B, no del adaptador publicado (no hay pesos públicos).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe, visión, audio ni modo de pensamiento.

## Casos de uso

- Reproducción de experimentos de ajuste fino con LoRA: el repositorio documenta el notebook de Kaggle, el número exacto de parámetros del adaptador y el digest del checkpoint, lo que permite replicar el protocolo de una actualización de optimizador sobre Wan2.1-1.3B.
- Auditoría de integridad de checkpoints en investigación: el recibo de verificación legible por máquina (CINEFLOW-R0-VERIFICATION.json) sirve como plantilla para registrar tensores de gradiente finitos, actualizaciones de matriz no nulas y mapeo de objetivos tras recarga.
- Estudio de procedencia de datos: el repositorio detalla el origen de los clips (USGS/Hawaiian Volcano Observatory) y la separación entre ajuste y reserva, útil como ejemplo de trazabilidad en conjuntos pequeños de dominio público.
- Validación de compatibilidad de entrenadores: el fallo de inicialización del tokenizador en V1 y su corrección en V2 documentan un caso concreto de integración entre un entrenador Musubi fijado y un modelo base en formato nativo.
- Diseño de protocolos de evaluación negativa: el repositorio registra explícitamente que no se ha completado la comparación base frente a adaptador con la misma semilla, lo que sirve como referencia de qué queda pendiente antes de afirmar mejoras.
- Base para investigación sobre adaptadores de vídeo de bajo rango: con 10,9 millones de parámetros en factores LoRA y un checkpoint de 43,85 MB, el experimento ilustra el coste mínimo de un adaptador de rango 8 sobre un transformer de difusión de 1,3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay comparación de vídeo generado base frente a adaptador ni benchmark de calidad independiente; la única métrica reportada es estructural (600 tensores de gradiente finitos, 10.936.320 parámetros LoRA, 300/300 actualizaciones de matriz no nulas, 300/300 objetivos mapeados tras recarga estructural).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se publican pesos del adaptador ni se valida un endpoint de inferencia.
- GPU utilizadas en el experimento: Kaggle GPU V2 (una actualización de optimizador sobre Wan2.1-1.3B en formato nativo).
- Modelo base de referencia: Wan-AI/Wan2.1-T2V-1.3B, un transformer de difusión de vídeo de 1,3B parámetros; los requisitos de VRAM del base no se detallan en el repositorio.
- Opciones de despliegue: no disponibles; no hay modelo fusionado ni endpoint validado. El entrenamiento se realizó con un entrenador Musubi fijado y el preflight histórico con Wan-AI/Wan2.1-T2V-1.3B-Diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ShamVerse CineFlow (external-base) R0 | 10.936.320 en factores LoRA sobre Wan2.1-1.3B | No disponible | No disponible | Solo informe; sin pesos públicos |
| Wan-AI/Wan2.1-T2V-1.3B | 1,3B (modelo base) | No disponible | No disponible en el repositorio | Pesos públicos en Hugging Face y variante Diffusers |
| ShamVerse Kinesis (track nativo del mismo autor) | No disponible | No disponible | No disponible | Track de investigación separado; sin datos de pesos en el repositorio |

No se dispone en la información proporcionada de comparativas con otros adaptadores LoRA de vídeo ni con modelos de difusión de vídeo de tamaño equivalente.

## Limitaciones y advertencias

- No hay pesos públicos: la model card declara "REPORT ONLY: no public model weights" y "no deployment or public weights".
- El checkpoint LoRA es privado y el acceso al notebook de Kaggle es solo para el propietario ("owner access").
- No existe comparación de salida de vídeo generada entre el modelo base y el adaptador; la verificación R0 es estructural, no de calidad.
- El modelo no es nativo ni es un endpoint de producción; no se hace ninguna afirmación de calidad de vídeo ni de lanzamiento.
- El conjunto de datos es muy reducido (ocho clips de ajuste y cuatro de reserva) y de una única temática (erupciones volcánicas), sin audio y sin corpus comercial amplio.
- No se ha realizado evaluación de seguridad ni de serving en producción; la propia model card las enumera como pasos pendientes antes de cualquier lanzamiento comercial.
- Licencia no especificada: no se puede asumir uso comercial.
- La versión V1 del entrenamiento falló en la inicialización del tokenizador; conviene fijar versiones del entrenador Musubi y del modelo base.
- El repositorio remite a un estándar de portafolio unificado del mismo autor, que también debe consultarse para conocer el alcance de la investigación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-cineflow-external-research
- Notebook de Kaggle del experimento R0 (acceso del propietario): https://www.kaggle.com/code/vams2krish/shamverse-cineflow-external-r0-one-update?scriptVersionId=387893359
- Estándar de portafolio de investigación del autor: https://huggingface.co/vamskrish/shamverse-research-portfolio-standard
- Modelo base de referencia: Wan-AI/Wan2.1-T2V-1.3B (Hugging Face) y Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Suplemento técnico y recibo de verificación (CINEFLOW-R0-ADAPTER-VERIFICATION.md y CINEFLOW-R0-VERIFICATION.json): referenciados en la model card del repositorio.
