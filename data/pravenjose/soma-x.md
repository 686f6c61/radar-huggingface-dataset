# PravenJose/SOMA-X

## Resumen

SOMA-X (v0.3.0) es un framework unificado de modelos paramétricos de cuerpo humano desarrollado de forma independiente por NVIDIA. Resuelve el problema de la incompatibilidad entre modelos de cuerpo (SMPL, SMPL-X, MHR, ANNY, etc.) desacoplando la representación de identidad de la parametrización de pose: mapea cada backend a topologías y esqueletos canónicos para compartir un mismo pipeline de Linear Blend Skinning (LBS).

La arquitectura es analítica, sin componentes neuronales entrenados en el pipeline principal: transferencia de malla por coordenadas baricéntricas, ajuste de esqueleto por funciones de base radial (RBF) con alineamiento Kabsch y LBS acelerado con kernels de NVIDIA Warp. Incluye capas de mano izquierda y derecha locales a la muñeca con LODs mid, low y extra-low, y un MLP opcional de correcciones dependientes de pose (~1e8 parámetros).

Es relevante porque permite sustituir identidades entre backends sin reentrenar y ofrece un pase directo analítico (2,1 ms por malla en GPU con batch=1, más de 7.000 mallas/s en A100) apropiado para animación, reconstrucción, avatares y simulación robótica. El repositorio ocupa 0,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Analítica y paramétrica (transferencia baricéntrica, ajuste RBF-Kabsch, LBS); MLP superficial opcional de 2 capas ocultas con ReLU |
| Parámetros totales | 0 parámetros aprendidos en el pipeline principal; ~3,1 × 10^6 coeficientes PCA (128 componentes × ~18.000 vértices LOD mid × 3) prefijados; ~1 × 10^8 parámetros si se habilita el MLP correctivo |
| Parámetros activos | no procede (no es MoE) |
| Longitud de contexto | no aplica (modelo geométrico, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo ocupa 0,8 GB; tensores PyTorch float32 en la API descrita) |

## Arquitectura y entrenamiento

El núcleo no contiene redes neuronales entrenadas por gradiente. Se compone de tres módulos cerrados: una matriz dispersa de correspondencia baricéntrica precalculada por backend (la transferencia de topología es un producto matriz-vector disperso en O(V_h)); una regresión RBF con alineamiento rotacional de Kabsch que produce las transformaciones de esqueleto de 77 articulaciones en una resolución lineal por identidad; y LBS estándar con parametrización joint-orient relativa a T-pose, acelerado con kernels personalizados de NVIDIA Warp (compatible con `torch.export`).

La capa de cuerpo completo admite seis backends de identidad: SOMA-shape, SMPL, SMPL-X, MHR, ANNY y GarmentMeasurements. SOMA-X v0.3 añade capas de mano locales a la muñeca (izquierda y derecha) con prior de identidad y articulación nativos de SOMA, además de interoperabilidad con modelos MANO aportados por el usuario. El MLP correctivo opcional reduce artefactos de superficie. La computación de entrenamiento es no aplicable: el espacio de forma PCA se ajusta offline a partir de datos de escaneo corporal; no se documenta RLHF ni DPO. Se citan como referencias SMPL (Loper et al., 2015), SMPL-X (Pavlakos et al., 2019), MHR (Meta) y ANNY.

## Capacidades

- Generación de mallas 3D de cuerpo humano posadas a partir de coeficientes de identidad y parámetros de pose en ángulo-eje o matrices de rotación.
- Esqueleto articulado de 77 articulaciones (excluyendo la articulación raíz dummy) con posiciones 3D y transformaciones adaptadas por identidad.
- Interoperabilidad entre backends de identidad (SOMA-shape, SMPL, SMPL-X, MHR, ANNY, GarmentMeasurements) mediante topologías y esqueletos canónicos compartidos.
- Capa de manos locales a la muñeca con 25 articulaciones, LODs mid, low y xlo y articulación MANO interoperable.
- Soporte LOD multinivel: mid (18.056 vértices), low (4.505) y xlo (612) para el cuerpo; 2.859, 718 y 134 vértices por mano.
- Salida en metros en espacio de mundo (vértices posados y articulaciones) y vértices de mano en coordenadas locales a la muñeca; opcionalmente vértices en forma de reposo.
- Aprendizaje de pose dependiente de superficie mediante MLP correctivo opcional.
- No dispone de capacidades de lenguaje, visión ni tool calling: no es un modelo de texto.

## Casos de uso

- Estimación de pose y reconstrucción humana: se introduce una secuencia de poses y coeficientes de identidad de cualquiera de los seis backends y se obtiene una malla coherente sin reentrenar, lo que facilita pipelines de captura de movimiento con identidades heterogéneas.
- Generación de movimiento y animación: aplicar secuencias mocap a cualquier identidad soportada con la misma parametrización axis-angle y 77 articulaciones, manteniendo la compatibilidad entre personajes sin reajustar pesos de skinning.
- Síntesis de avatares y humanos digitales: mezclar fuentes de identidad (por ejemplo, cuerpo de SMPL-X con manos nativas SOMA) manteniendo un único espacio de pose, útil para configuradores de personajes.
- Simulación y robótica: el pase directo analítico con latencia de 2,1 ms por malla en GPU permite bucles en tiempo real de simulación con formas corporales diversas, incluido el ajuste de esqueleto en menos de 1,68 ms.
- Animación y reconstrucción de manos: las capas de mano locales a la muñeca con 25 articulaciones y prior de articulación muestreado cubren detalle de dedos y agarres, con LODs para descargar coste según la distancia de cámara.
- Efectos de vestuario y GarmentMeasurements: usar el backend GarmentMeasurements para obtener cuerpos cuyas medidas corresponden a tallaje real, aplicable a probadores virtuales y herramientas de diseño textil.
- Producción por lotes a gran escala: con más de 7.033 mallas por segundo en A100 (batch 128) se pueden procesar datasets completos de captura o generar bancos de meshes para entrenamiento de redes de reconstrucción.
- Herramientas de autoría DCC y motores gráficos: exportar vértices y transformaciones de esqueleto desde PyTorch para retargeting en Blender, Unreal o Unity.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento documentados son de carga computacional:

| Métrica | Valor |
|---|---|
| Throughput | > 7.033 mallas posadas/s en NVIDIA A100 80 GB (batch 128, ruta GPU Warp) |
| Latencia (batch=1, GPU) | 2,1 ms por malla |
| Latencia (batch=1, CPU 32 núcleos) | 12,1 ms por malla |
| Ajuste de esqueleto | < 1,68 ms (batch=1) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 0,8 GB y la salida es de tensores float32 con hasta 18.056 vértices por malla y 77 articulaciones, por lo que el consumo está dominado por el batch: con batch 128 son ~2,3 M de vértices en memoria intermedia, del orden de decenas de MB por tensor de salida.
- GPU recomendadas: NVIDIA A100 80 GB es la referencia documentada para el rendimiento máximo (batch 128 con ruta GPU Warp). No se detallan resultados en otras GPUs.
- GPU de consumo: el pase directo analítico y el uso de kernels Warp sugieren viabilidad en GPUs de consumo con CUDA, pero no hay datos publicados que lo confirmen.
- CPU: se reporta 12,1 ms por malla en CPU de 32 núcleos con batch 1, por lo que un despliegue sin GPU es viable para cargas moderadas.
- Opciones de despliegue: interfaz PyTorch con la librería NVIDIA Warp; compatibilidad con `torch.export` para exportar el grafo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo geométrico.
- Latencia y throughput estimados: los de la tabla de benchmarks (2,1 ms y 12,1 ms por malla; > 7.033 mallas/s en A100).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Articulaciones | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SOMA-X v0.3 | Framework paramétrico unificado | 0 aprendidos en el núcleo; ~1e8 MLP opcional | 77 cuerpo + 25 por mano | No aplica | Apache 2.0 | Hugging Face y GitHub (NVlabs) |
| SMPL | Modelo paramétrico de cuerpo | PCA de forma y pose | 24 | No aplica | Licencia propia de MPI | Sitio de MPI |
| SMPL-X | Modelo paramétrico expresivo | PCA de forma, pose y expresión | Cuerpo, manos y cara | No aplica | Licencia propia de MPI | Sitio de MPI |
| MHR (Meta) | Rig humano paramétrico | no disponible | no disponible | No aplica | no disponible | no disponible |
| ANNY | Modelo antropométrico de ciclo vital | no disponible | no disponible | No aplica | no disponible | no disponible |

SOMA-X no sustituye a SMPL, SMPL-X, MHR ni ANNY: los envuelve como backends de identidad, de modo que la comparación relevante es de interoperabilidad. La ventaja principal es una única interfaz de pose para seis backends frente a la heterogeneidad de parámetros de cada modelo individual.

## Limitaciones y advertencias

- El modelo no tiene capacidades de texto, visión ni generación semántica; no debe evaluarse como modelo de lenguaje.
- No hay pesos de red entrenados por gradiente en el núcleo; las identidades válidas se limitan al espacio de forma de cada backend. Los coeficientes fuera de distribución no se recortan y pueden producir geometría con artefactos.
- Los parámetros de pose no se limitan por clamping, por lo que poses extremas pueden generar colisiones o deformaciones.
- La calidad de las manos depende del backend elegido: con MANO aportado por el usuario la identidad y la articulación proceden de dicho modelo, no de los priors nativos de SOMA.
- El MLP correctivo de superficie es opcional y añade ~1e8 parámetros; no se documenta su coste de memoria ni su disponibilidad en el repo actual.
- No hay datos publicados de benchmarks de calidad, ni de sesgos, ni de cobertura idiomática o geográfica de las formas corporales.
- Licencia Apache 2.0 permite uso comercial, pero los backends de terceros (SMPL, SMPL-X, MANO, ANNY) conservan sus propias licencias, que deben verificarse por separado antes de producción.
- En despliegue, compatibilidad con `torch.export` y NVIDIA Warp condiciona el stack: no sirve un exportador genérico a ONNX u otros formatos sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/PravenJose/SOMA-X
- Repositorio y licencia Apache 2.0: https://github.com/NVlabs/SOMA-X
- Paper de referencia SOMA: "SOMA: Unifying Parametric Human Body Models" (referencia citada en la model card, sin URL en la información disponible)
- SMPL (Loper et al., 2015), SMPL-X (Pavlakos et al., 2019), MHR (Meta) y ANNY: referencias citadas en la model card sin URL en la información disponible
