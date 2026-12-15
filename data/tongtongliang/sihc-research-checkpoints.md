# TongtongLiang/sihc-research-checkpoints

## Resumen

`sihc-research-checkpoints` es un repositorio de Hugging Face publicado por el usuario TongtongLiang que agrupa pesos y checkpoints de reanudacion de entrenamiento para una linea de investigacion sobre generacion de imagenes denominada SiHC (experimentos de "residual-stream burden"). No es un modelo unico, sino un catalogo de decenas de variantes arquitectonicas y objetivos de entrenamiento distintos: controles en espacio de pixeles, variantes SiHC, modelos DeCo, DiP y PixelDiT, ejecuciones historicas de tipo blockwise y ejecuciones adicionales de investigacion.

El repositorio ocupa 287,5 GB y esta orientado a reproducibilidad de investigacion, no a uso en produccion: los archivos son checkpoints en formato `.pt` de PyTorch, con variantes "weights_only" (solo pesos, sin estado del optimizador) y variantes "resume" (con estado completo de entrenamiento). La model card distingue explicitamente entre usar los pesos crudos `model` para mediciones de representacion y el estado EMA documentado para generacion.

Su relevancia es acotada: se trata de material de investigacion sin pipeline declarado, sin licencia especificada y sin idiomas declarados, pensado para que otros investigadores reproduzcan o comparen experimentos sobre arquitecturas de difusion y flujos de velocidad (velocity/clean) en generacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: `local_thc_v2_fused_5x8_adaln_d1024_b4`, `shc_8x12x8_d1152_b4`, `sihc_1x12_d768_b4`, `sihc_sublayer_1x12_d768_b4`, `mhc_jit_b16_n4`, `static_hc_jit_b16_n4_p8`, `hyperdit_b`, `jit_b16`, entre otras |
| Parametros totales | No disponible (varia por checkpoint; los nombres sugieren dimensiones como d768, d1024, d1152) |
| Parametros activos | No disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos `.pt` en precision de entrenamiento) |
| Idiomas soportados | No disponible (modelos de generacion de imagen, no de texto) |
| Licencia | No disponible |
| Formato de pesos | `.pt` de PyTorch; variantes `weights_only` y `resume` (con estado del optimizador) |

## Arquitectura y entrenamiento

El repositorio agrupa varias familias de arquitecturas de generacion de imagenes basadas en difusion y en formulaciones de "velocity" y "clean" (prediccion de campo de velocidad frente a prediccion directa de la imagen limpia). Los nombres de los checkpoints codifican la configuracion: por ejemplo, `sihc_5x8_d1024_velocity_repa_dinov3l` sugiere una variante SiHC con 5x8 bloques, dimension 1024, objetivo velocity y una perdida de representacion tipo REPA alineada con DINOv3-L; `shc_8x12x8_d1152_b4` indica 8x12x8 bloques con dimension 1152 y batch 4.

El catalogo separa explicitamente controles y variantes: `group1/` contiene controles en espacio de pixeles y variantes SiHC; `resume/group6/` contiene modelos clean/velocity entrenados en coordenadas de parche blanqueadas; `resume/external_group1/` contiene checkpoints controlados de tamano B de DeCo, DiP y PixelDiT; `flagship/` y `scaling_law/` corresponden a ejecuciones historicas blockwise. Se menciona un control "write-only" retirado del indice de resultados del paper, cuyos archivos originales permanecen por trazabilidad.

No se documentan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO (poco habituales en generacion de imagen). Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. El objetivo declarado es el estudio del "residual-stream burden", es decir, la carga de representacion en el flujo residual de la red.

## Capacidades

- Generacion de imagenes en espacio de pixeles y en espacio latente (variantes `latent_sihc` en `raev2/`).
- Modelado generativo mediante objetivos de difusion en formulacion "clean" y "velocity".
- Entrenamiento con perdidas de representacion tipo REPA alineadas con DINOv3-L (segun los nombres de checkpoint).
- Variantes con atencion/contexto configurable (`ctx32s4`) y con factorizacion (`factorized`, `sublayer`).
- Variantes con normalizacion AdaLN (`adaln_d1024`), HyperDiT y JiT (`jit_b16`).
- Capacidad de reanudar entrenamiento desde checkpoints `resume` con estado del optimizador.
- No se documentan capacidades de texto, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Reproduccion de experimentos academicos: investigadores que quieran replicar los resultados del paper sobre residual-stream burden pueden cargar los checkpoints `weights_only` y evaluar metricas de representacion con los pesos crudos `model`.
- Comparacion de arquitecturas de difusion: el catalogo incluye controles DeCo, DiP y PixelDiT junto a variantes SiHC bajo configuraciones de tamano B, lo que permite comparaciones controladas de arquitectura en igualdad de condiciones.
- Estudio de objetivos de entrenamiento: las variantes `clean` frente a `velocity` permiten analizar el efecto del objetivo de prediccion en la calidad de generacion y en la carga del flujo residual.
- Analisis de escalado: los directorios `scaling_law/` y `flagship/` (d1024 y d1152) sirven para estudiar el comportamiento al aumentar dimensiones y profundidad.
- Reanudacion de entrenamientos largos: los checkpoints `resume` con estado del optimizador permiten continuar entrenamientos desde la epoca 80, 200 o 440 sin reiniciar.
- Investigacion sobre representaciones internas: el uso documentado de pesos `model` para mediciones de representacion y del estado EMA para generacion facilita estudios de interpretabilidad y de alineacion con modelos de vision como DINOv3-L.
- Generacion de imagenes en laboratorio: las variantes entrenadas en coordenadas de parche blanqueadas (`resume/group6/`) permiten experimentar con generacion en espacio de parches.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 287,5 GB, pero el tamano por checkpoint individual no se detalla; los nombres sugieren modelos de dimension 768 a 1152, compatibles con GPUs de gama alta, aunque no se confirma.
- GPU recomendadas: no disponible. Por las dimensiones implicadas (d768-d1152) y el formato `.pt` de PyTorch, es razonable esperar GPUs con al menos 24-80 GB de VRAM, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser checkpoints de investigacion en `.pt`, el despliegue requiere cargar los pesos con el codigo de entrenamiento del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sihc-research-checkpoints` | No disponible | No disponible | No disponible | Hugging Face (repo de investigacion) |
| DeCo (variante control en `resume/external_group1/`) | No disponible | No disponible | No disponible | Incluido en este mismo repo |
| DiP (variante control en `resume/external_group1/`) | No disponible | No disponible | No disponible | Incluido en este mismo repo |
| PixelDiT (variante control en `resume/external_group1/`) | No disponible | No disponible | No disponible | Incluido en este mismo repo |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un catalogo de checkpoints de investigacion sin pipeline declarado, sin licencia y sin documentacion de inferencia.
- Licencia no especificada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier uso fuera de investigacion.
- Riesgo de confusion entre checkpoints: el repositorio mezcla arquitecturas, objetivos y formatos (`weights_only` frente a `resume`), y la model card advierte de usar pesos `model` para mediciones y estado EMA para generacion; un uso incorrecto invalida resultados.
- Checkpoints retirados: el control "write-only" fue retirado del indice de resultados del paper aunque sus archivos siguen presentes, lo que puede llevar a usar pesos no validados.
- Sin datos de sesgo, alucinacion o calidad de generacion: no hay evaluaciones publicadas en la informacion disponible.
- Formato `.pt` de PyTorch: requiere el codigo de entrenamiento original para cargar y ejecutar los modelos; no hay conversion a GGUF ni safetensors.
- Tamano del repositorio: 287,5 GB dificultan la descarga y el almacenamiento en entornos de investigacion modestos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TongtongLiang/sihc-research-checkpoints
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demos) en la informacion proporcionada.
