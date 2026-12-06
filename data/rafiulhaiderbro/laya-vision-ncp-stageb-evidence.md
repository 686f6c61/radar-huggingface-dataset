# RafiulHaiderbro/laya-vision-ncp-stageb-evidence

## Resumen

LAYA-Vision EvidenceGate es un checkpoint de sonda (probe) correspondiente a la etapa B de un estudio academico sobre verificacion de evidencia multimodal, desarrollado en el marco de un trabajo de fin de curso (CS 668) de la Pace University. Se trata de un artefacto de investigacion a escala de sonda, publicado para permitir la reproducibilidad de un experimento concreto sobre el conjunto de datos NewsCLIPpings, que empareja imagenes con pies de foto potencialmente descontextualizados.

El modelo tiene 201.161.350 parametros totales segun los pesos en safetensors y un repositorio de 0,8 GB. La model card no describe la arquitectura interna, el tokenizador ni el regimen de entrenamiento mas alla del numero de pasos del ajuste (245 pasos) y el hash SHA-256 del fichero de pesos. No se declara licencia, idiomas soportados ni pipeline en Hugging Face.

Su relevancia es limitada fuera del contexto del estudio: los resultados registrados muestran AUC de 0,5917 en la variante pair-only y 0,5798 en la variante con evidencia recuperada, lo que indica que la evidencia recuperada no mejoro la deteccion en esta etapa (en la etapa A ocurrio lo mismo: 0,5911 frente a 0,5819). El modelo principal del estudio es otro checkpoint publicado por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 201.161.350 |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo (transformer, MoE, hibrido u otra), ni el tokenizador, ni la composicion del dataset de entrenamiento mas alla del uso del conjunto NewsCLIPpings como sonda de evaluacion de 300 elementos. Se indica que el checkpoint corresponde a la etapa B de un filtro de evidencia en dos etapas y que la variante publicada es la "fitted arm" de 245 pasos, con un fichero de pesos completo de 804.696.880 bytes.

No se documenta si hubo RLHF, DPO, ajuste supervisado clasico u otra tecnica de alineacion, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato verificable de entrenamiento es el numero de pasos de ajuste y el hash del fichero de pesos, que permite comprobar la integridad de la descarga.

## Capacidades

- Clasificacion o puntuacion de pares imagen-texto en el contexto del filtro de evidencia del estudio LAYA-Vision (etapa B).
- Evaluacion de evidencia recuperada frente a la senal solo de par (pair-only), segun la comparacion registrada en la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision mas alla del emparejamiento imagen-texto del experimento.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Reproduccion del experimento: cargar el checkpoint con los pesos safetensors y verificar el hash SHA-256 para replicar las lecturas AUC registradas (0,5917 pair-only y 0,5798 con evidencia) sobre la sonda NewsCLIPpings de 300 elementos.
- Auditoria metodologica: comparar la etapa B con la etapa A del mismo estudio para analizar por que la evidencia recuperada no mejoro la deteccion en ninguna de las dos etapas.
- Investigacion sobre descontextualizacion de imagenes: usar el checkpoint como linea base debil en experimentos de verificacion de pares imagen-texto, siempre que se documente su AUC cercano a 0,59.
- Docencia y formacion: emplear el artefacto como ejemplo de publicacion de sondas de investigacion con trazabilidad de pesos y resultados, en un curso de vision por computador o aprendizaje automatico.
- Analisis de sesgo en datasets: inspeccionar el comportamiento del modelo sobre NewsCLIPpings para estudiar como la evidencia recuperada puede degradar la senal en filtros de dos etapas.
- Comparacion de checkpoints del mismo autor: contrastar este checkpoint con el modelo principal del estudio (laya-vision-fullft-mmfakebench) para evaluar la diferencia entre un artefacto de sonda y un modelo ajustado completo.

## Benchmarks y rendimiento

Los unicos resultados publicados son las lecturas AUC del propio estudio sobre la sonda NewsCLIPpings de 300 elementos:

| Configuracion | Etapa A (AUC) | Etapa B (AUC) |
|---|---|---|
| Pair-only | 0,5911 | 0,5917 |
| Con evidencia recuperada | 0,5819 | 0,5798 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 201 millones de parametros, los pesos en precision completa ocuparian aproximadamente 0,8 GB, pero no se documenta el preprocesador ni el grafo de inferencia.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente si, dado el tamano de los pesos (0,8 GB), aunque no se confirma en la model card.
- Opciones de despliegue: no se documentan; el formato safetensors permite cargarlo con bibliotecas estandar de transformers o safetensors, pero se desconoce la clase de modelo necesaria.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos suficientes para establecer una comparacion con alternativas de deteccion de descontextualizacion imagen-texto.

## Limitaciones y advertencias

- Artefacto de sonda: el propio autor lo describe como un checkpoint a escala de sonda publicado para reproducibilidad, no como un modelo listo para produccion.
- Rendimiento limitado: las lecturas AUC registradas (0,5917 y 0,5798) estan cerca del azar, lo que desaconseja su uso como filtro real de verificacion.
- La evidencia recuperada no mejoro la deteccion en ninguna de las dos etapas del estudio, segun los datos del autor.
- Licencia no declarada: no se puede asumir permiso para uso comercial ni para redistribucion sin consultar al autor.
- Idiomas no declarados: se desconoce si el modelo maneja textos en castellano u otras lenguas.
- Arquitectura y preprocesador no documentados: la integracion en un pipeline requiere inspeccionar los pesos y el codigo del estudio.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un artefacto de investigacion, no se han publicado analisis de sesgo.
- Fecha de creacion futura en los metadatos (2026-12-05): conviene verificar la procedencia y el estado del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/RafiulHaiderbro/laya-vision-ncp-stageb-evidence
- Modelo principal del estudio: https://huggingface.co/RafiulHaiderbro/laya-vision-fullft-mmfakebench
