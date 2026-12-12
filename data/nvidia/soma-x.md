# nvidia/SOMA-X

## Resumen

SOMA-X es un modelo paramétrico de cuerpo humano desarrollado por NVIDIA que unifica distintos modelos corporales paramétricos (SOMA-shape, SMPL, SMPL-X, MHR, ANNY y GarmentMeasurements) bajo una representación canónica de topología y esqueleto. La versión v0.3.0 añade capas de mano locales a la muñeca (izquierda y derecha) con identidad nativa SOMA y articulación, además de interoperabilidad con modelos MANO proporcionados por el usuario. El objetivo es desacoplar la identidad del cuerpo de la parametrización de la pose, de modo que un mismo pipeline de skinning (LBS) sirva para cualquier backend.

A diferencia de los modelos generativos basados en transformers, SOMA-X es un sistema analítico y paramétrico: su núcleo no contiene componentes neuronales entrenados. Se compone de tres módulos en forma cerrada (transferencia de malla baricéntrica, ajuste de esqueleto por RBF y Linear Blend Skinning), con un MLP opcional poco profundo para correcciones de superficie dependientes de la pose. Esto lo hace extremadamente ligero y determinista, adecuado para gráficos por computador, animación, captura de movimiento y robótica.

El modelo es relevante ahora porque ofrece una interfaz unificada de pose (77 articulaciones) y permite sustituir identidades entre backends sin reentrenar, lo que simplifica pipelines de producción en animación y simulación. Su licencia Apache 2.0 y su preparación declarada para uso comercial lo posicionan como una pieza de infraestructura reutilizable en herramientas de creación digital y robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Analítica/paramétrica; MLP opcional para correcciones de superficie dependientes de la pose |
| Parámetros totales | 0 en el núcleo analítico; ~3,1 × 10^6 coeficientes PCA (SOMA-shape, preajustados); ~1 × 10^8 si se habilita el MLP correctivo |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo geométrico, no de lenguaje) |
| Tipos de cuantización | No disponible (no es un modelo de pesos neuronales en el núcleo) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (float32); repo de 1,4 GB |

## Arquitectura y entrenamiento

El núcleo es analítico y consta de tres módulos en forma cerrada: (1) transferencia de malla baricéntrica mediante una matriz dispersa de correspondencia precalculada por backend, con coste O(V_h) por producto matriz-vector; (2) ajuste de esqueleto por regresión con funciones de base radial (RBF) y alineación de rotación Kabsch, que produce las transformaciones de un esqueleto de 77 articulaciones en una única resolución lineal por identidad; y (3) Linear Blend Skinning estándar con parametrización joint-orient relativa a T-pose, acelerado en GPU mediante kernels de NVIDIA Warp con interfaz compatible con `torch.export`.

Opcionalmente se puede activar un MLP correctivo poco profundo (2 capas ocultas, activaciones ReLU, ~1 × 10^8 parámetros) para reducir artefactos de superficie dependientes de la pose. El espacio de forma SOMA-shape se ajusta offline mediante PCA sobre datos de escaneo corporal (128 componentes principales × ~18.000 vértices de LOD medio × 3 ≈ 3,1 × 10^6 coeficientes), sin entrenamiento por gradiente. El modelo fue desarrollado de forma independiente por NVIDIA y no requiere cómputo de entrenamiento para su pipeline principal.

## Capacidades

- Estimación de pose y reconstrucción humana con interfaz de pose unificada y sustitución de identidad entre backends sin reentrenar.
- Generación y animación de movimiento aplicando secuencias de captura a cualquier modelo de identidad soportado mediante parametrización axis-angle.
- Síntesis de avatares y humanos digitales combinando libremente fuentes de identidad con la representación de pose de SOMA.
- Simulación y robótica: paso directo analítico ligero que permite pipelines en tiempo real con formas corporales diversas.
- Animación y reconstrucción de manos: capas locales a la muñeca izquierda/derecha con LOD medio, bajo y extra-bajo, y un prior de articulación muestreado.
- Interoperabilidad con modelos MANO proporcionados por el usuario y con los backends SMPL, SMPL-X, MHR, ANNY y GarmentMeasurements.
- Salida de mallas posadas en metros con LOD configurable (18.056, 4.505 o 612 vértices) y 77 posiciones articulares 3D.
- No soporta tool calling, agentes ni capacidades lingüísticas: no es un modelo de lenguaje.

## Casos de uso

- Captura de movimiento y retargeting: aplicar secuencias mocap a cualquier identidad soportada usando la misma parametrización axis-angle, sin reentrenar por backend.
- Producción de animación y videojuegos: generar mallas posadas a más de 7.000 mallas/segundo en A100, integrable en pipelines de renderizado y exportación.
- Avatares y humanos digitales: mezclar fuentes de identidad (SMPL, SMPL-X, MHR, ANNY) con la representación de pose de SOMA para crear personajes diversos.
- Robótica y simulación: usar el paso directo analítico (2,1 ms por malla en GPU, batch 1) para simulación en tiempo real con formas corporales variadas.
- Antropometría y ajuste de prendas: emplear el backend GarmentMeasurements y el espacio PCA de forma para generar cuerpos con medidas específicas.
- Reconstrucción y animación de manos: usar las capas locales a la muñeca con LOD bajo o extra-bajo para aplicaciones de realidad aumentada o interfaces hápticas.
- Herramientas de creación 3D: integrar la API PyTorch compatible con `torch.export` en editores y motores para sustituir identidades en tiempo de ejecución.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Throughput (A100 80GB, batch 128, GPU Warp) | > 7.033 mallas posadas/segundo |
| Latencia (batch 1, GPU) | 2,1 ms por malla |
| Latencia (batch 1, CPU 32 núcleos) | 12,1 ms por malla |
| Ajuste de esqueleto (batch 1) | < 1,68 ms |
| Cómputo de entrenamiento | No aplica (pipeline sin entrenamiento por gradiente) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el núcleo analítico no requiere VRAM significativa más allá de los tensores de entrada y salida; con el MLP correctivo opcional (~1 × 10^8 parámetros) se estiman varios cientos de MB en float32.
- GPU recomendadas: NVIDIA A100 80GB para máximo throughput; cualquier GPU NVIDIA compatible con Warp para el pipeline GPU.
- Cabe en GPU de consumo: sí, el núcleo analítico funciona en GPUs consumer; el MLP opcional también es ligero.
- Opciones de despliegue: PyTorch con NVIDIA Warp; interfaz compatible con `torch.export`; ejecución en CPU (32 núcleos) viable con latencia de 12,1 ms por malla.
- Latencia y throughput: ver tabla de benchmarks (2,1 ms GPU batch 1; > 7.033 mallas/s en A100 batch 128).

## Comparativa con modelos similares

| Modelo | Tipo | Articulaciones | Backends de identidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOMA-X v0.3.0 | Paramétrico analítico unificado | 77 (+25 por mano) | SOMA-shape, SMPL, SMPL-X, MHR, ANNY, GarmentMeasurements, MANO | Apache 2.0 | Hugging Face (nvidia/SOMA-X) |
| SMPL | Paramétrico lineal | 24 | Propio | Licencia específica (no comercial sin acuerdo) | Sitio oficial |
| SMPL-X | Paramétrico lineal con manos y cara | 54 | Propio | Licencia específica (no comercial sin acuerdo) | Sitio oficial |
| MHR (Meta) | Rig humano | No disponible en la información | Propio | No disponible | No disponible |

SOMA-X se distingue por unificar varios backends bajo una sola interfaz de pose y por su licencia Apache 2.0 permisiva para uso comercial, frente a las licencias restrictivas habituales de SMPL y SMPL-X.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni generativo: no genera texto, código ni respuestas; su ámbito es la geometría 3D del cuerpo humano.
- Los coeficientes de identidad fuera de la distribución del espacio de forma pueden producir geometría con artefactos; no hay recorte duro.
- La calidad depende del backend de identidad elegido y de la corrección de los parámetros de pose introducidos.
- El MLP correctivo es opcional; sin él pueden aparecer artefactos de superficie dependientes de la pose.
- No se han documentado sesgos demográficos del espacio de forma en la información disponible; la cobertura antropométrica depende de los datos de escaneo usados en el ajuste PCA offline.
- Aunque la licencia es Apache 2.0, el uso de backends de terceros (SMPL, SMPL-X, MANO) puede estar sujeto a sus propias licencias restrictivas, que el usuario debe verificar por separado.
- No se proporcionan datos de benchmarks comparativos frente a alternativas, lo que limita la evaluación objetiva del rendimiento relativo.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/SOMA-X
- Repositorio GitHub (LICENSE): https://github.com/NVlabs/SOMA-X/blob/main/LICENSE
- Referencia SMPL (Loper et al., 2015): no disponible en la información proporcionada
- Referencia SMPL-X (Pavlakos et al., 2019): no disponible en la información proporcionada
- Referencia MHR (Momentum Human Rig, Meta): no disponible en la información proporcionada
- Referencia ANNY: no disponible en la información proporcionada
