# nnlnvv/revise-vln-stage2-v4-cleanbase437m

## Resumen

Revise-VLN `Stage 2-v4-CleanBase437M` es un sistema de reescritura de instrucciones para navegación visión-lenguaje (VLN) desarrollado por el usuario nnlnvv, empaquetado como un plug-in monocular "universal" de aproximadamente 437 millones de parámetros totales. Su función es reescribir instrucciones de navegación antes de pasarlas a un backbone VLN congelado (como LightNav-0.5 pinhole o backbones discretos de tres acciones), sin necesidad de ajuste fino del modelo base.

El sistema combina dos submodelos: un reranker de rutas basado en DeBERTa-v3-base (188,7M parámetros) que selecciona entre candidatos, y un generador dual-candidato basado en FLAN-T5-Base (247,6M parámetros) que produce la instrucción reescrita. La inferencia es estrictamente one-shot y open-loop en `t=0`, es decir, no consume retroalimentación del entorno tras la primera observación.

Su relevancia radica en que demuestra mejoras medibles sobre el backbone congelado sin reentrenarlo: +1,96 puntos porcentuales en éxito en `val_unseen` de R2R-CE y +2,69 puntos en SPL, con un coste computacional reducido apto para despliegue on-device y sin dependencia de LLM en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema dual: reranker DeBERTa-v3-base + generador FLAN-T5-Base (encoder-decoder) |
| Parametros totales | ~437M (188,7M reranker + 247,6M generador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema se compone de dos checkpoints más un componente sin pesos propios:

- `k2_reranker_best_hit_geo/` (188,7M parámetros, 731 MB): reranker de rutas basado en DeBERTa-v3-base con mecanismo set-aware, entrenado estrictamente sobre 54 escenas de entrenamiento de MP3D. Su tarea es puntuar y seleccionar entre candidatos de ruta.
- `clean_flan_t5_base_best/` (247,6M parámetros, 948 MB): generador dual-candidato basado en FLAN-T5-Base entrenado desde cero. Produce dos tipos de reescritura: `C1` (corrección de apertura por prepend puro) y `C2` (aclaración fiel a la ruta). Se entrenó sobre pares limpiados en caja blanca de `train40/es5` y no emplea el token `[KEEP]`.
- `Black-Box Nav-Verify@t0` (0M): componente sin pesos que consulta al backbone VLN conectado sobre el fotograma inicial de cámara `o_0`.

La inferencia es estrictamente one-shot y open-loop en `t=0`, con decodificación determinista (temperatura 0). Se incluye un mecanismo de veto de continuidad (`ContVeto`) y una variante de alta precisión (`HighPrec`) con umbrales `err0>45 & d_err>15 & m1>=0.70`, que activa la reescritura en el 13,2% de los casos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reescritura de instrucciones de navegación visión-lenguaje para backbones VLN congelados.
- Reranking set-aware de rutas candidatas mediante DeBERTa-v3-base.
- Generación dual-candidato (`C1` corrección de apertura, `C2` aclaración fiel a ruta) mediante FLAN-T5-Base.
- Verificación de navegación en caja negra sobre el fotograma inicial (`t=0`).
- Mecanismo de veto de continuidad (`ContVeto`) para filtrar reescrituras perjudiciales.
- Modo de alta precisión (`HighPrec`) con tasa de edición reducida (13,2%).
- Operación one-shot y open-loop, sin retroalimentación del entorno.
- Compatibilidad con backbones discretos de tres acciones y con LightNav-0.5 pinhole.
- Ejecución on-device sin LLM en la nube.

## Casos de uso

- Navegación robótica indoor con instrucciones en lenguaje natural: el sistema reescribe la instrucción inicial para que un backbone VLN congelado (por ejemplo, LightNav-0.5 pinhole) la interprete con mayor fidelidad, logrando +1,96 pp de éxito en `val_unseen` sin reentrenar el backbone.
- Despliegue en dispositivos con recursos limitados: al sumar ~437M parámetros y ~1,68 GB de pesos, el plug-in puede ejecutarse en hardware de borde sin depender de servicios LLM externos.
- Mejora de pipelines VLN existentes sin reentrenamiento: el sistema se acopla a backbones ya entrenados y actúa como capa de preprocesamiento de instrucciones, reduciendo el coste de iteración.
- Escenarios con requisitos de privacidad o conectividad intermitente: la ausencia de llamadas a LLM en la nube permite operar en entornos cerrados o con conectividad restringida.
- Filtrado selectivo de reescrituras: el modo `HighPrec` (13,2% de tasa de edición) permite aplicar la reescritura solo cuando el beneficio esperado es alto, minimizando el riesgo de degradar instrucciones ya correctas.
- Evaluación comparativa de backbones VLN: el componente `Black-Box Nav-Verify@t0` permite consultar al backbone sobre `o_0` y medir la calidad de la instrucción reescrita antes de ejecutar la trayectoria completa.
- Investigación en reescritura de instrucciones: el generador FLAN-T5-Base entrenado desde cero sobre pares limpiados sirve como base para estudiar técnicas de clarificación fiel a ruta (`C1`/`C2`) en tareas de navegación.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre R2R-CE con LightNav-0.5 pinhole congelado:

| Conjunto | Metrica | Baseline | Con Revise-VLN | Delta |
|---|---|---|---|---|
| `val_unseen` (N=1.839) | SR | 75,75% | 77,71% | +1,96 pp (88/52, net +36, p=0,0030) |
| `val_unseen` (N=1.839) | SPL | 69,91% | 72,60% | +2,69 pp |
| `val_unseen` (N=1.839) | NE | — | — | -0,412 m |
| 7 escenas selladas (N=1.173) | SR | 73,91% | 76,64% | +2,73 pp (62/30, net +32, p=0,0011) |
| 7 escenas selladas (N=1.173) | SPL | — | — | +3,21 pp |
| 7 escenas selladas (N=1.173) | NE | — | — | -0,500 m |
| `[HighPrec]` (13,2% edit rate) | SR | — | 77,38% | +1,63 pp (43/13, net +30, p=0,0001) |
| `train_dev` (6 escenas indoor, N=1.282) | SR | 87,52% | 89,31% | +1,79 pp (5W-1T-0L, p=0,0027) |
| `train_dev` | SPL | — | — | +2,35 pp |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 1,68 GB en safetensors, por lo que la inferencia en FP16 requeriría aproximadamente 1 GB de VRAM para los pesos, más overhead de activaciones.
- GPU recomendadas: no disponible. Por tamaño (~437M parámetros), cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se especifica en la información disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El autor indica ejecución on-device.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El sistema es un plug-in específico para VLN con arquitectura dual (DeBERTa-v3 + FLAN-T5) y no se han listado alternativas directas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Revise-VLN Stage 2-v4-CleanBase437M | ~437M | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; el generador FLAN-T5-Base podría producir reescrituras no fieles a la ruta original, aunque el sistema incluye `ContVeto` y el modo `HighPrec` para mitigarlo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto. El entrenamiento se realizó sobre `train40/es5`, lo que sugiere un dominio acotado a escenas de MP3D.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones adicionales conocidas.
- Caveats para producción: la inferencia es estrictamente one-shot y open-loop en `t=0`, sin retroalimentación del entorno; el sistema está diseñado para backbones VLN concretos (LightNav-0.5 pinhole y backbones discretos de tres acciones) y su generalización a otros backbones no está documentada. Las mejoras reportadas son modulares (+1,63 a +2,73 pp según conjunto) y dependen del backbone subyacente. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/nnlnvv/revise-vln-stage2-v4-cleanbase437m
- Repositorio de código: https://github.com/VLN-team/Long-term-memory-semantic-reconstruction/tree/mhw (tag `stage2-v4-cleanbase437m-pinhole-77.71`)
