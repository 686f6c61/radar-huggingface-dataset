# yanfei0725/structured-extensible-propagation-layer

## Resumen

SXPL (Structured eXtensible Propagation Layer) es una capa de computación neuronal experimental orientada a modelos generativos espaciotemporales, publicada por el usuario yanfei0725 en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo generativo independiente, sino de un componente arquitectónico concebido para sustituir el bloque feed-forward (FFN) convencional en un backbone de difusión para vídeo (UViTBlock, dim=3072). Su propuesta central es reemplazar la transformación de características puramente feed-forward por un mecanismo de propagación estructurada en dos dominios: uno espacial (vecindades espacio-temporales locales mediante convolución depthwise 3×3×3) y otro funcional (grupos funcionales aprendibles con acoplamiento de bajo rango).

El proyecto se encuentra en fase experimental y el propio autor advierte explícitamente que no está validado como reemplazo directo del FFN. La nomenclatura ha evolucionado de DPL a SPL y finalmente a SXPL, con primer commit el 2026-12-08. La relevancia actual es fundamentalmente de investigación arquitectónica: explora si la información debe propagarse por relaciones estructuradas en lugar de solo transformarse, y documenta con detalle el impacto en el recuento de parámetros y las estrategias de compensación de capacidad.

El repositorio no incluye pesos entrenados, pipeline de inferencia ni resultados de benchmarks; es un artefacto de investigación de arquitectura con código PyTorch y documentación matemática, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa de propagación estructurada de doble dominio (espacial + funcional) sobre backbone UViT de difusión para vídeo; sustituye el FFN SwiGLU |
| Parametros totales | No disponible como modelo completo; la capa SXPL/DPLCore aporta 6,425 M por bloque en 16 bloques |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de código PyTorch; no se publican pesos) |

## Arquitectura y entrenamiento

SXPL introduce un mecanismo de propagación estructurada en dos dominios acoplados bidireccionalmente. El dominio espacial ("spatial ripple") aplica una convolución depthwise 3×3×3 sobre vecindades espacio-temporales locales, preservando la organización espacial y las dependencias locales; una máscara espacial limita únicamente el rango válido y no construye una matriz de adyacencia global N×N. El dominio funcional ("functional ripple") organiza la información en G grupos funcionales aprendibles con acoplamiento a nivel de grupo mediante A_f(C) = A_f⁰ + ΔA_f(C), donde ΔA_f(C) es un incremento semántico compartido de bajo rango, con un mecanismo opcional de recogida selectiva Query/KV. Los roles de cada grupo emergen del entrenamiento, sin semántica codificada manualmente.

El acoplamiento entre dominios es una modulación bidireccional acotada: P̃_s = P_s ⊙ (1 + γ_s·g·tanh(Proj(P_f))), con P̃_f simétrico y la salida final P_SXPL = P̃_s + P̃_f. El factor γ está parametrizado por debajo de un límite superior y g es un factor de calentamiento ACT. La actualización de estado es un paso único de primer orden Q' = Q + α·Norm(P_SXPL), con α≈0 en la inicialización, de modo que el paso 0 es estrictamente identidad (verificado por aserción en el autotest). En el backbone UViTBlock de dimensión 3072, el FFN SwiGLU original de expansión 4× (75,553 M de parámetros por bloque) se sustituye por _SXPLFFN, que al ser propagación estructurada de la misma dimensión (no_ffn_expansion = True) reduce el FFN por bloque a 6,425 M, invirtiendo la ratio FFN:atención de 2:1 a 1:6.

Para compensar la pérdida de capacidad se añaden cuatro componentes aditivos, todos con inicio en identidad (zero-init) en el paso 0: (1) backfill SwiGLU de bajo rango con +18,87 M por bloque en los 16 bloques (h=2048); (2) ParallelMultiCore cada 4 bloques con rank=1024 y out_rank=768, combinando tres núcleos A, B y C; (3) el operador residual conjunto R2 (J15/18/19/23) cada 4 bloques, con J19 como reconstrucción de detalle consciente de frecuencia; y (4) cuatro componentes PL-X cada 8 bloques (2 de 16), de 2,17 M cada uno, que aportan estado multi-tasa, memoria entre profundidades, amortiguación adaptativa y capacidad selectiva. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- No es un modelo generativo autónomo: es una capa de computación que se integra en un backbone de difusión para vídeo.
- Propagación de información en dominio espacial mediante convolución depthwise 3×3×3 sobre vecindades espacio-temporales.
- Propagación en dominio funcional mediante grupos aprendibles con acoplamiento de bajo rango y recogida selectiva opcional Query/KV.
- Acoplamiento bidireccional acotado entre ambos dominios con telemetría de coeficientes ρ_s y ρ_f.
- Actualización de estado de primer orden con inicio en identidad estricta, lo que permite cargar checkpoints padre sin perturbar la salida.
- Mecanismos de rollback por variables de entorno (ffn_type=hg/swiglu, PYRAGATE_SXPL_FFN_EXPAND=0, PYRAGATE_MULTICORE_EVERY=0, PYRAGATE_R2_JOINT_EVERY=0, PYRAGATE_PLX_EVERY=0) para aislar componentes.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en arquitecturas de difusión para vídeo: sustituir el FFN SwiGLU de un UViTBlock por _SXPLFFN para estudiar el efecto de la propagación estructurada frente a la transformación feed-forward convencional en la calidad de generación.
- Experimentos de ablación controlada: gracias a los rollbacks por variable de entorno, un equipo puede activar o desactivar cada uno de los cuatro componentes de compensación (backfill SwiGLU, ParallelMultiCore, R2 joint, PL-X) de forma independiente y medir su contribución.
- Estudio de eficiencia de parámetros: comparar el recuento por bloque (75,553 M del FFN original frente a 6,425 M de SXPL más los componentes de relleno) para analizar el compromiso entre capacidad y coste estructural.
- Prototipado de mecanismos de acoplamiento entre dominios: la formulación P̃_s = P_s ⊙ (1 + γ_s·g·tanh(Proj(P_f))) sirve como base para investigar modulaciones acotadas y su estabilidad en el entrenamiento.
- Análisis de inicio en identidad: el diseño con α≈0 y gates zero-init permite integrar la capa en checkpoints preentrenados sin degradar la salida inicial, útil para experimentos de cirugía de modelos.
- Docencia y divulgación técnica: el repositorio incluye documentación matemática completa (docs/MATH.md) y diagramas de arquitectura y flujo de datos que sirven para explicar propagación estructurada frente a atención y FFN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no publicarse pesos ni un modelo completo.
- GPU recomendadas: no disponible; el backbone de referencia opera con dimensión 3072 y 16 bloques, lo que sugiere GPUs de gama alta para experimentación, pero no se confirma en la información.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del backbone (dimensión 3072, 16 bloques) hace plausible su ejecución en GPUs de consumo de gama alta, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el artefacto es código PyTorch para investigación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SXPL (yanfei0725) | Capa de propagación estructurada para difusión de vídeo | 6,425 M por bloque (capa) | No disponible | Apache 2.0 | Código en Hugging Face, sin pesos |
| FFN SwiGLU 4× (referencia interna) | Bloque feed-forward convencional | 75,553 M por bloque | No aplica | No aplica | Sustituido por SXPL en el backbone |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos directamente comparables de la misma categoría (capas de propagación estructurada para generación de vídeo) en la documentación proporcionada.

## Limitaciones y advertencias

- Estado experimental: el propio autor indica que no está validado como reemplazo directo del FFN.
- No es un modelo generativo independiente ni un modelo de lenguaje; no puede usarse para generación de texto, código, razonamiento ni tareas de NLP.
- No se publican pesos entrenados, pipeline de inferencia ni resultados de benchmarks, por lo que no es evaluable empíricamente a partir de la información disponible.
- La sustitución del FFN reduce la capacidad por bloque de 75,553 M a 6,425 M parámetros, lo que exige los cuatro componentes de compensación para no quedar estructuralmente infracapacitado.
- Riesgo de alucinación: no aplica en el sentido habitual, pero al no haber validación empírica, cualquier afirmación sobre su rendimiento generativo carece de respaldo.
- Sesgos conocidos: no documentados; al no haber dataset ni evaluación publicados, no es posible evaluar sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al no existir pesos ni modelo completo, la aplicabilidad comercial es nula en el estado actual.
- Dependencia de variables de entorno específicas (PYRAGATE_*) para el control de componentes, lo que añade complejidad operativa en producción.
- Idiomas soportados no disponibles; la documentación está en inglés y chino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yanfei0725/structured-extensible-propagation-layer
- Paper referenciado en los tags: arxiv:2609.02748 (no se dispone de URL directa en la información proporcionada)
- Documentación matemática: docs/MATH.md (dentro del repositorio)
- Changelog: CHANGELOG.md (dentro del repositorio)
- Diagramas de arquitectura: assets/architecture.svg y assets/chart_dataflow.svg (dentro del repositorio)
