# Nical21/cat-s100p-hbm

## Resumen

CAT S100P HBM es un paquete de inferencia compilado para robótica de locomoción, concretamente para estimar la transitabilidad del terreno en robots cuadrúpedos. Lo publica el usuario Nical21 en Hugging Face y deriva del proyecto CAT (Capability-Aware Traversability) del laboratorio EESC-LabRoM, combinando un backbone DINOv3 ViT-B/16, un módulo CLIPSeg y un decodificador SPADE propio de CAT. El resultado se compila a formato HBM en precisión int16 para ejecutarse en la placa D-Robotics S100P con el runtime `nash-m` y el toolchain OE 3.7.0.

El modelo no es un modelo de lenguaje: es un pipeline de visión por computador orientado a robótica que produce mapas de transitabilidad (una puntuación por píxel que indica si el robot puede pisar esa zona). Su relevancia está en que empaqueta un stack de tres modelos (DINOv3, CLIPSeg y CAT) en artefactos compilados listos para desplegar en hardware embebido de bajo consumo, algo poco habitual en el ecosistema abierto.

El repositorio es de acceso restringido (gated) y la licencia no es única: el checkpoint CAT es MIT, los pesos CLIPSeg son Apache-2.0 y DINOv3 arrastra su propia licencia con restricciones de uso. El tamaño total del repo es de aproximadamente 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-B/16 + CLIPSeg + decodificador SPADE (CAT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | int16 (formato HBM compilado) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | dinov3-license (bundle no MIT-only; CAT MIT, CLIPSeg Apache-2.0) |
| Formato de pesos | `.pth` (checkpoint CAT), `.hbm` (int16 compilado), `.npy`, `.json` |

## Arquitectura y entrenamiento

El pipeline combina tres componentes. DINOv3 ViT-B/16 actúa como extractor de características visuales con arquitectura Vision Transformer de 12 capas y parches de 16x16. CLIPSeg (variante `rd64-refined`) aporta segmentación guiada por prompt textual, y el decodificador SPADE de CAT fusiona ambas señales para producir el mapa de transitabilidad. El checkpoint CAT se entrenó en el proyecto upstream `EESC-LabRoM/capability-aware-traversability`; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o ajuste por preferencias.

La innovación principal del paquete es la compilación a HBM int16 para el acelerador D-Robotics S100P con el toolchain OE 3.7.0 y runtime `nash-m`. Esto implica que los artefactos están atados a esa combinación concreta de hardware y software: cualquier otro toolchain requiere recompilación. El bundle incluye prototipos, vectores de robot, embeddings de prompt (`cond.npy`) y estadísticas de profundidad (`depth_stats.json`), lo que sugiere un flujo de calibración por robot.

## Capacidades

- Estimación de transitabilidad del terreno por píxel para robots cuadrúpedos.
- Segmentación visual guiada por prompt mediante CLIPSeg.
- Extracción de características densas con DINOv3 ViT-B/16.
- Inferencia en hardware embebido D-Robotics S100P a 10 Hz (configuración declarada).
- Soporte de calibración por robot mediante vectores y prototipos incluidos.
- Verificación de integridad mediante `checksums/SHA256SUMS`.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo de visión puro.

## Casos de uso

- Navegación autónoma de cuadrúpedos en interiores: el modelo genera un mapa de transitabilidad que el planificador de movimiento usa para evitar escaleras no transitables o suelos resbaladizos, aprovechando la segmentación guiada por prompt para distinguir tipos de superficie.
- Inspección de infraestructuras con robot cuadrúpedo: en escenarios como `plaza_steps` o `broad_staircase` (donde el modelo reporta MAE de 0,0587 y 0,0699 respectivamente), el robot puede decidir si sube o rodea un tramo de escaleras.
- Exploración en entornos con niebla o nieve: los escenarios `foggy_ridge_path` y `snowy_forest_road` del benchmark NaviTrace muestran que el modelo mantiene cierta capacidad de estimación incluso con visibilidad degradada, aunque con IoU más baja en nieve (0,4095).
- Despliegue en robot de bajo consumo: la compilación int16 HBM permite ejecutar el pipeline completo en la placa S100P sin GPU dedicada, útil en plataformas móviles con presupuesto energético limitado.
- Calibración por unidad: los vectores de robot y prototipos incluidos permiten ajustar el modelo a las características concretas de cada cuadrúpedo antes de desplegarlo en campo.
- Investigación en transitabilidad: el checkpoint CAT en `.pth` y los scripts del repositorio GitHub permiten reproducir el benchmark NaviTrace y comparar variantes del decodificador.
- Integración en pipelines de percepción existentes: al ser un paquete autocontenido con checksums, se puede incorporar como etapa de percepción en un stack ROS o similar, siempre que el hardware objetivo sea S100P con el toolchain indicado.

## Benchmarks y rendimiento

Resultados declarados en NaviTrace held-out (4 escenas, configuración 10 Hz):

| Escena | MAE medio | IoU medio |
|---|---:|---:|
| broad_staircase | 0,0699 | 0,9242 |
| foggy_ridge_path | 0,0855 | 0,7365 |
| plaza_steps | 0,0587 | 0,9751 |
| snowy_forest_road | 0,0488 | 0,4095* |

\* El autor advierte que las referencias casi constantes hacen inestables Pearson e IoU para algunos robots; los detalles están en la documentación del GitHub.

No se han publicado resultados comparativos con otros modelos de transitabilidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en el acelerador D-Robotics S100P, no en GPU convencional.
- GPU recomendadas: no aplica para el despliegue HBM; para recompilar o entrenar desde el checkpoint `.pth` se necesitaría una GPU con memoria suficiente para DINOv3 ViT-B/16 y CLIPSeg (estimación no disponible en la información).
- Compatibilidad con GPU de consumo: no aplica al paquete HBM; el checkpoint `.pth` podría ejecutarse en GPU de consumo para experimentación, pero no se especifican requisitos.
- Opciones de despliegue: runtime `nash-m` sobre D-Robotics S100P con OE 3.7.0 y `hobot-dnn` 4.0.3 (baseline RDK OS 4.0.3-Beta). Otros toolchains requieren recompilación.
- Latencia y throughput: configuración de 10 Hz declarada en el benchmark; no se detallan latencias por etapa ni throughput absoluto.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de transitabilidad para robots cuadrúpedos con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La transitabilidad es una puntuación del modelo, no una garantía de seguridad; el autor recomienda validar en el robot concreto antes de usarlo en producción.
- El paquete HBM está atado a `nash-m` + OE 3.7.0 y al baseline RDK S100P / RDK OS 4.0.3-Beta / hobot-dnn 4.0.3; otros toolchains exigen recompilación.
- La licencia es mixta: DINOv3 impone restricciones de uso (militar, nuclear, espionaje, armas ilegales) y la redistribución de artefactos derivados requiere revisar la licencia; el bundle no es solo MIT.
- El repositorio es gated: el acceso requiere aceptar la licencia DINOv3 y los términos del dataset en `THIRD_PARTY_NOTICES.md`.
- El escenario `snowy_forest_road` muestra un IoU de 0,4095, lo que indica degradación notable en condiciones de nieve.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica a un modelo de visión) ni limitaciones idiomáticas.
- El modelo es exclusivamente para robots cuadrúpedos ("quadruped-only runtime"); no está diseñado para otras morfologías.

## Enlaces

- Hugging Face: https://huggingface.co/Nical21/cat-s100p-hbm
- GitHub del proyecto: https://github.com/mirrormetech/cat_s100p
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Repositorio upstream CAT: https://github.com/EESC-LabRoM/capability-aware-traversability
- Pesos CLIPSeg: https://huggingface.co/CIDAS/clipseg-rd64-refined
