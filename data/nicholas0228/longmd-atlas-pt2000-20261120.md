# Nicholas0228/longmd-atlas-pt2000-20261120

## Resumen

LongMD ATLAS es un conjunto de checkpoints de un modelo de difusión para dinámica molecular de proteínas, publicado por el usuario Nicholas0228 (vinculado a la Universidad Carnegie Mellon según los enlaces de W&B del autor). No es un modelo de lenguaje: es un modelo generativo de trayectorias conformacionales de proteínas, entrenado con el pipeline LongMD y evaluado sobre el conjunto de test `atlas_test` (82 sistemas). Los checkpoints corresponden a 6.000 actualizaciones de entrenamiento base más 2.000 actualizaciones de post-entrenamiento, con cinco variantes que difieren en las funciones de pérdida auxiliares (colisión y par) y en la guía física en tiempo de muestreo.

La relevancia de esta publicación es metodológica: el autor compara sistemáticamente variantes con pérdida de colisión y de par frente a una ablación solo-MSE, y publica métricas de validación (RMWD, correlación de RMSF, ratio de RMSD por pares y porcentaje de clashes) junto con hashes SHA-256 de cada fichero. El resultado principal es que las pérdidas de colisión y par eliminan la mayoría de los clashes estéricos (en 82 de 82 sistemas frente a solo-MSE), sin diferencias claras en el resto de métricas.

El repositorio ocupa 72,5 GB y contiene pesos en formato PyTorch (`.pt`), tanto EMA (para evaluación) como crudos (con estado de optimizador y scheduler para reanudar entrenamiento). No se dispone de información sobre arquitectura, número de parámetros ni longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para dinámica de proteínas; detalles no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo científico de estructura proteica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), checkpoints EMA y crudos con estado de optimizador |
| Tamano del repositorio | 72,5 GB (36,23 GB en los ocho ficheros de las cuatro primeras runs) |
| Entrenamiento | 6.000 actualizaciones base + 2.000 de post-entrenamiento |
| Hardware de entrenamiento | 4 GPU H200 (runs en Rice RANGE); 4 GPU en ORCHARD para las primeras 500 actualizaciones |
| Semilla | 42 |
| EMA decay | 0,999 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de backbone, número de capas, dimensiones ocultas ni mecanismo de atención). Lo que sí se documenta es el esquema de entrenamiento: un modelo de difusión entrenado sobre embeddings precalculados y congelados por el autor, con batch global de 4 sobre 4 GPU y semilla 42. El proceso se divide en una fase base de 6.000 actualizaciones (cuyo checkpoint `base_5999.pt` es público en otro repositorio) y una fase de post-entrenamiento de 2.000 actualizaciones, con índice de guardado final `7999`.

Las innovaciones técnicas destacables son las funciones de pérdida auxiliares: una pérdida de colisión (peso `ALPHA_COLLISION`) que penaliza átomos pesados a menos de 0,11 nm entre sí, y una pérdida de par (peso `ALPHA_PAIR`) que actúa sobre pares de conformaciones. La run `c8_16_p1` añade además una guía física en tiempo de muestreo (`PHYS_WEIGHT=1`) aplicada cuando el ruido es de 1 Å o menos, también durante el rollout de post-entrenamiento. Se incluye una ablación solo-MSE (`GRAD_STEPS=0`) como control, y una run de control `c4_4_b` que replica los puntos de reinicio de (8,8) para aislar el efecto del orden de muestreo. El estado RNG y del sampler no se guarda, de modo que un reinicio vuelve a empezar la secuencia de muestreo de la semilla 42.

## Capacidades

- Generación de trayectorias conformacionales de proteínas mediante difusión, orientada a reproducir dinámica molecular.
- Muestreo con guía física opcional en tiempo de inferencia (`--sample_diffusion.phys_step 1`).
- Evaluación mediante pesos EMA (decay 0,999) para obtener la versión suavizada del modelo.
- Reanudación de entrenamiento desde checkpoints crudos, que incluyen pesos, optimizador, scheduler, fase y estado de paso.
- Reducción de clashes estéricos gracias a las pérdidas de colisión y de par (efecto verificado en 82 de 82 sistemas del test).
- Soporte de comparación multi-run con réplicas y distintos números de rangos (4 u 8), con la advertencia de que el número de rangos altera el ruido de muestreo.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión ni modos de razonamiento; no aplican a este tipo de modelo.

## Casos de uso

- Predicción de ensembles conformacionales de proteínas: el modelo genera trayectorias que pueden usarse para estimar la flexibilidad de regiones concretas, comparando el RMSF por target con el de una simulación de referencia.
- Cribado de hipótesis estructurales: dado un sistema del conjunto `atlas_test`, generar trayectorias con el checkpoint EMA y medir el RMWD frente a la dinámica molecular de referencia para descartar o priorizar conformaciones.
- Estudio de contactos no nativos y artefactos estéricos: la pérdida de colisión reduce el porcentaje de átomos pesados a menos de 0,11 nm, lo que hace estos checkpoints adecuados para generar estructuras sin solapamientos severos antes de refinamiento.
- Reproducción de experimentos de dinámica de proteínas: los ficheros SHA-256 y los registros de run permiten replicar exactamente las condiciones de entrenamiento y muestreo, útil en trabajos de reproducibilidad.
- Reanudación y ajuste fino de un pipeline de difusión proteica: los checkpoints crudos incluyen optimizador y scheduler, lo que permite continuar el entrenamiento desde el paso 7999 con el mismo estado (salvo RNG y sampler).
- Comparación metodológica de funciones de pérdida: la inclusión de la ablación solo-MSE y de la run de control permite evaluar el impacto aislado de las pérdidas de colisión y par en un entorno con 8 rangos.
- Docencia e investigación en generación de estructuras: el conjunto de cinco runs con distintas ponderaciones sirve como material de estudio sobre el efecto de los términos de regularización geométrica.

## Benchmarks y rendimiento

Resultados del test final sobre 82 sistemas de `atlas_test` con pesos EMA, 8 rangos (procedimiento ORCHARD), una semilla por run:

| Pesos | RMWD ↓ | RMSF r por target ↑ | RMSF r global ↑ | Ratio RMSD por pares (1 = MD) | Clash % ↓ |
|---|---:|---:|---:|---:|---:|
| Base (sin post-entrenamiento) | 2,0589 | 0,9113 | 0,8514 | 0,9133 | 0,2754 |
| (4,4) | 2,0132 | 0,9047 | 0,8711 | 0,7998 | 0,0157 |
| (8,8) | 2,0096 | 0,9031 | 0,8618 | 0,8987 | 0,0095 |
| (4,4) control | 2,0188 | 0,9065 | 0,8631 | 0,8474 | 0,0169 |
| Solo MSE | 1,9427 | 0,9058 | 0,8707 | 0,9584 | 0,2354 |
| (8,16) con guía física `c8_16_p1` | 1,9963 | 0,8993 | 0,8701 | 0,9375 | 0,0642 |
| `c8_16_p1` con guía también en test | 2,0370 | 0,8964 | 0,8696 | 0,9349 | 0,0643 |

Conclusiones declaradas por el autor: las pérdidas de colisión y par eliminan la mayoría de clashes (82 de 82 sistemas frente a solo-MSE); el resto de métricas no muestra diferencias claras entre solo-MSE y las runs con estas pérdidas; `c8_16_p1` no difiere claramente de (8,8) ni de solo-MSE en las demás métricas, tiene más clashes que (8,8) y (4,4) (en 82 de 82 sistemas) y menos que solo-MSE (en 82 de 82); la guía en tiempo de test no produce diferencias claras.

## Requisitos de hardware

- Entrenamiento documentado en 4 GPU H200 (runs en Rice RANGE) y 4 GPU en ORCHARD para las primeras 500 actualizaciones de (4,4) y (8,8); no se especifica el modelo exacto de las GPU de ORCHARD.
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (72,5 GB) incluye pesos EMA y crudos con estado de optimizador, por lo que no equivale al peso de un único checkpoint en memoria.
- GPU recomendadas: no disponible más allá de las H200 usadas en entrenamiento; no se documenta compatibilidad con GPU de consumo.
- Despliegue: el código de referencia es el repositorio `HC24701806/longmd`, rama `flame-experiments`, commit `513935c2e96a9c4d7887d545be51fa2f47a7185d`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El autor advierte que el número de rangos (4 u 8) cambia el ruido de muestreo de cada sistema, por lo que las comparaciones solo son válidas con el mismo número de rangos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongMD ATLAS (este) | Difusión para dinámica de proteínas | no disponible | no disponible | no disponible | Pesos públicos en HF |
| Checkpoint base LongMD (`base_5999`) | Difusión, fase base | no disponible | no disponible | no disponible | Público en `Nicholas0228/longmd-atlas-checkpoints-20261118` |
| LongMD PT500 | Difusión, 500 actualizaciones | no disponible | no disponible | no disponible | Público en `Nicholas0228/longmd-atlas-pt500-20261118` |

No se dispone de información sobre otros modelos comparables de la misma categoría (generación de trayectorias proteicas por difusión) en la documentación proporcionada. Los dos repositorios del mismo autor sirven como referencia de progresión (base y PT500), pero no como alternativas independientes.

## Limitaciones y advertencias

- No se publica licencia; el uso comercial queda sin definir y requiere contacto con el autor.
- No se documentan sesgos, pero al ser un modelo entrenado sobre un conjunto concreto (`atlas_test` y datos de entrenamiento no descritos) puede no generalizar a familias proteicas fuera de la distribución.
- Riesgo de alucinación estructural: el modelo puede generar conformaciones plausibles pero no físicamente realizables; el propio autor mide clashes y muestra que solo-MSE conserva un 0,2354 % de átomos pesados en conflicto.
- Las comparaciones se hacen con una sola semilla por run y con 8 rangos; el autor advierte que el número de rangos altera el ruido de muestreo, de modo que los resultados no son directamente comparables entre configuraciones de 4 y 8 rangos.
- El estado RNG y del sampler no se guarda: un reinicio desde checkpoint crudo reinicia el orden de muestreo de la semilla 42, lo que impide reproducir exactamente la secuencia de datos de una run interrumpida.
- La guía física en tiempo de test no muestra diferencias claras según el autor; no debe asumirse como mejora.
- No hay información sobre longitud de contexto, idiomas ni cuantización; el modelo no es de propósito general y no debe evaluarse con benchmarks de lenguaje.
- El repositorio es grande (72,5 GB) y contiene checkpoints duplicados (EMA y crudos), lo que exige planificar el almacenamiento antes de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Nicholas0228/longmd-atlas-pt2000-20261120
- Checkpoint base: https://huggingface.co/Nicholas0228/longmd-atlas-checkpoints-20261118/tree/main/checkpoints/base-recovery5500-v1
- Checkpoints PT500: https://huggingface.co/Nicholas0228/longmd-atlas-pt500-20261118
- Código (rama de experimentos): https://github.com/HC24701806/longmd/tree/flame-experiments
- Resultados Rice: https://github.com/HC24701806/longmd/blob/flame-experiments/sweep_results/RICE_RESULTS.md
- Actualización Rice: https://github.com/HC24701806/longmd/blob/flame-experiments/sweep_results/RICE_UPDATE_20261121.md
- Run de W&B: https://wandb.ai/hc06-carnegie-mellon-university/longmd/runs/lram6kb0
- README de la run `c8_16_p1`: https://huggingface.co/Nicholas0228/longmd-atlas-pt2000-20261120/blob/main/c8_16_p1/README.md
