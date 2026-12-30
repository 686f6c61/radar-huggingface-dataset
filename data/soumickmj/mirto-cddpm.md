# soumickmj/MIRTO-cDDPM

## Resumen

MIRTO-cDDPM es un modelo de difusion condicionada (cDDPM) entrenado para la deteccion no supervisada de anomalias en resonancias magneticas cerebrales (MRI) ponderadas en T2. Lo desarrolla el usuario soumickmj como parte del proyecto MIRTO, y su principio es reconstructivo: la difusion reconstruye una version "sana" del corte condicionada por un codigo latente del propio corte, y el mapa de anomalia se obtiene de la diferencia entre la imagen original y la reconstruida. El resultado por estudio es un mapa de anomalia, una segmentacion y un veredicto verdadero/falso por corte y por volumen.

El modelo tiene 55.512.977 parametros (55,5 M), ocupa 222 MB en `model.safetensors` y se distribuye con licencia CC BY-SA 4.0 para los pesos. Es relevante porque plantea una alternativa no supervisada a la segmentacion supervisada de lesiones, con inferencia determinista gracias al sembrado del ruido, y porque viene acompañado de un pipeline completo de preprocesado (espacio SRI24, skull-stripping) y de un contenedor listo para ejecutar.

Las limitaciones son importantes: el autor indica explicitamente que es de uso exclusivo en investigacion, que se entreno sobre IXI en T2 a 1,5 T y 3 T, y que solo procesa los 100 cortes centrales del volumen. No hay informacion sobre benchmarks ni sobre soporte multilingue (no aplica, es un modelo de imagen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDPm condicionada (diffusion probablemente U-Net, no detallado en la informacion disponible) |
| Parametros totales | 55.512.977 (55,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; procesa los 100 cortes centrales del volumen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (imagenes medicas) |
| Licencia | CC BY-SA 4.0 (pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un modelo de difusion condicionada (conditional Denoising Diffusion Probabilistic Model, cDDPM): un proceso generativo que, dado un codigo latente del corte, reconstruye una version sana de la imagen. La segmentacion se obtiene a partir de la diferencia entre el corte original y el reconstruido. La informacion disponible no detalla el backbone concreto (no se especifica si es U-Net ni el numero de pasos de difusion), por lo que este dato se marca como no disponible.

El entrenamiento se realizo sobre el dataset IXI, usando resonancias T2 a 1,5 T (subconjunto Guys) y a 3 T (subconjunto Hammersmith). El preprocesado requerido (skull-stripping y normalizacion al espacio SRI24) lo realiza el propio pipeline de MIRTO. La inferencia es repetible: el ruido se siembra, por lo que el mismo escaneo produce el mismo mapa en el mismo tipo de dispositivo. No se indica en la informacion disponible si hubo etapas de RLHF, DPO ni ajuste fino posterior (no son tipicas en este tipo de modelos).

## Capacidades

- Deteccion no supervisada de anomalias en MRI cerebral ponderada en T2.
- Generacion de mapa de anomalia por corte.
- Segmentacion de anomalias (pipeline `image-segmentation`).
- Clasificacion verdadero/falso por corte y por volumen.
- Inferencia determinista mediante sembrado del ruido (reproducible en el mismo tipo de dispositivo).
- Preprocesado incluido en el pipeline MIRTO: skull-stripping y transformacion al espacio SRI24.
- No dispone de tool calling, capacidades agenticas, multimodalidad texto-imagen ni generacion de texto.

## Casos de uso

- Investigacion en deteccion no supervisada de anomalias: como linea base en estudios academicos de UAD sobre MRI cerebral, donde se compara el mapa diferencial frente a metodos supervisados sin requerir anotaciones de lesion.
- Analisis retrospectivo de cohortes de MRI: procesar volumenes T2 ya adquiridos para generar mapas de anomalia y localizar regiones candidatas a lesion para revision por un radiologo.
- Control de calidad y verificacion de artefactos: comparando la reconstruccion "sana" con la imagen original se pueden identificar diferencias que orienten sobre artefactos o variaciones anatomicas.
- Generacion de datasets de investigacion: los mapas de anomalia pueden servir como pseudo-etiquetas para entrenar o ajustar clasificadores de segmentacion supervisados.
- Reproducibilidad de estudios: la naturaleza determinista (ruido sembrado) facilita la replicacion de experimentos en papers que citen el modelo.
- Validacion de pipelines de preprocesado: al integrarse en MIRTO con su propio contenedor, permite lanzar experimentos completos (fetch, preprocess, infer) de forma reproducible en infraestructura de investigacion.
- Docencia y formacion en imagen medica computacional: ejemplo practico de diffusion models aplicados a deteccion de anomalias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a la documentacion de resultados del repositorio MIRTO (`docs/results.md`), pero los numeros concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 55,5 M de parametros en fp32 (~222 MB) y un backbone de difusion U-Net tipico, se puede inferir en GPUs consumer con holgura (estimacion orientativa, no confirmada).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutarlo en modo inferencia por corte.
- Cabe en GPU consumer: si, en principio si, aunque no esta confirmado por el autor.
- Opciones de despliegue: pipeline MIRTO (`mirto weights fetch`, `mirto upstream fetch`, `mirto infer`), contenedor oficial en `soumickmj/MIRTO-containers` (opcion recomendada por el autor). No se menciona vLLM, llama.cpp ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables de UAD en MRI cerebral dentro de la informacion proporcionada. El autor cita el metodo original de Behrendt et al. (cDDPM para UAD en MRI) y el repositorio `Conditioned-Diffusion-Models-UAD` como referencia de la tecnica, pero no se aportan cifras comparativas.

## Limitaciones y advertencias

- **Uso exclusivo en investigacion**: la model card indica explicitamente "Research use only". No debe usarse en entorno clinico ni para diagnostico.
- **Solo T2**: entrenado unicamente sobre imagenes ponderadas en T2; no es aplicable a T1, FLAIR ni otras modalidades sin reentrenamiento.
- **Preprocesado obligatorio**: entrada esperada en espacio SRI24, sin craneo y normalizada; MIRTO hace el preprocesado, pero usar el modelo fuera del pipeline exige replicarlo.
- **Cobertura limitada**: solo analiza los 100 cortes centrales del volumen, no todo el cerebro.
- **Datos de entrenamiento**: IXI con dos subconjuntos (1,5 T y 3 T); posible sesgo hacia la distribucion de IXI (adultos sanos de una unica fuente).
- **Determinismo dependiente del dispositivo**: la reproducibilidad se garantiza en el mismo tipo de dispositivo; GPUs distintas pueden dar resultados ligeramente diferentes.
- **Licencia de pesos**: CC BY-SA 4.0, que exige atribucion y compartir-al-igual; puede no ser apta para reutilizacion comercial sin cumplir estas condiciones. La licencia del codigo original no esta indicada por sus autores.
- **Riesgo de alucinacion**: en un modelo generativo, la reconstruccion "sana" puede introducir supresiones o artefactos que originen falsos positivos o negativos en el mapa diferencial; debe interpretarse acompanado de revision profesional.
- **Sesgos no cuantificados**: no hay estudios de sensibilidad por sexo, edad o patologia publicados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/soumickmj/MIRTO-cDDPM
- Contenedores oficiales: https://huggingface.co/soumickmj/MIRTO-containers
- Repositorio MIRTO: https://github.com/soumickmj/MIRTO
- Resultados MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Paper arXiv: https://arxiv.org/abs/2610.02136
- Paper del metodo (Behrendt et al.): doi:10.1016/j.compbiomed.2025.109660
- Codigo original del metodo: https://github.com/FinnBehrendt/Conditioned-Diffusion-Models-UAD
