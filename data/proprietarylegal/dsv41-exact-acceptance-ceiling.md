# ProprietaryLegal/dsv41-exact-acceptance-ceiling

## Resumen

Este repositorio no contiene un modelo generativo desplegable, sino un artefacto de investigación metodológica publicado por PLI Labs (Proprietary Legal Intelligence) que documenta cómo medir el techo de aceptación (*acceptance ceiling*) de un borrador especulativo (*drafter*) greedy frente a un modelo objetivo (*target*) DeepSeek-V4.1-Flash-1017. El método reconstruye trayectorias de tokens comprometidos capturadas en producción, las reinyecta contra el mismo target servido con `prompt_logprobs: 20` y calcula la probabilidad de aceptación que tendría un oráculo target-greedy frente al drafter realmente desplegado.

El interés técnico reside en separar dos fuentes de pérdida de aceptación en decodificación especulativa: la entropía propia del muestreo del target y el desajuste del drafter. Al medir las probabilidades reales del target sobre los prefijos observados, el método estima cuánto margen de mejora existe si se adaptara el drafter, sin necesidad de entrenar ni de medir throughput real. Se ejecutó sobre hardware DGX Spark / GB10 como target y un drafter x86 sobre RTX 3090.

El estado declarado es explícitamente "research-only": el replay de log-probabilidades y la agregación están completos, pero la adaptación del drafter y cualquier ganancia de velocidad en serving quedan sin cualificar. Los pesos, capturas, prompts y tokens no se publican; solo se distribuyen método y resultados agregados. La licencia del repositorio es Apache 2.0, pero el modelo base referenciado (DeepSeek-V4.1-Flash-1017) tiene sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto metodológico; el target referenciado es DeepSeek-V4.1-Flash-1017) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el drafter capturado se describe como cuantizado, sin especificar formato) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (repositorio); condiciones del modelo base no especificadas |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

El repositorio describe un procedimiento de medición, no una arquitectura de red. El componente central es `d1/exact_ceiling.py`, que para cada petición capturada reconstruye la secuencia contigua de tokens comprometidos y emite una petición de completado con `prompt_logprobs: 20` contra el mismo target, tokenizador y contrato de muestreo. Un único prefill por secuencia devuelve las log-probabilidades del siguiente token sobre los prefijos comprometidos, incluida la del token observado.

El scorer calcula, para cada posición `k`, la probabilidad de aceptación del oráculo (`max p_k`, condicionada a que los tokens previos coincidan con el argmax del target) y la del drafter capturado (`p_k(d_k)`, condicionada a que los previos coincidan con los del drafter). El indicador de coincidencia previa restringe cada término a los prefijos que esa cadena habría alcanzado, evitando multiplicar probabilidades marginales como si las posiciones fueran independientes. Un token propuesto fuera del soporte devuelto recibe probabilidad cero, de modo que su puntuación es una cota inferior.

Como alternativa barata existe `d1/ceiling.py`, una *logit lens* que aplica la normalización final y la cabeza de salida del target a la entrada de su última capa, saltándose esa capa y el colapso aprendido del stream; se reporta como proxy con su tasa de acierto sobre tokens comprometidos y su score de cadena greedy como suelos empíricos. La incertidumbre se estima por bootstrap agrupado por petición (se remuestrean peticiones completas, no observaciones sueltas), aunque solo había cuatro peticiones disponibles, por lo que los intervalos agrupados son anchos. El diagnóstico KL compara el target con un drafter de referencia nativo en FP32 forzado por teacher forcing, usando el soporte devuelto más un cubo de masa residual, y no constituye un KL sobre el vocabulario completo ni contra el drafter cuantizado capturado.

## Capacidades

- Medición del techo de aceptación de un drafter especulativo greedy a temperatura 1 frente a su target, usando las probabilidades reales del target sobre prefijos comprometidos.
- Separación cuantitativa entre la aceptación perdida por entropía del target y la perdida por desajuste del drafter.
- Diagnóstico posicional: identifica que las posiciones tardías del borrador concentran el mayor desajuste, allí donde el drafter predice más allá de su último estado observado del target.
- Comparación de un drafter con su target sobre prefijos comprometidos idénticos.
- Estimación por *logit lens* con calibración de confianza a temperatura y validación dejando peticiones completas fuera.
- Intervalos de incertidumbre agrupados por petición mediante bootstrap.
- Diagnóstico KL aproximado contra un drafter de referencia FP32 nativo.
- No ofrece generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es un arnés de evaluación.

## Casos de uso

- Decidir si merece la pena adaptar un drafter a una carga de trabajo concreta: el método cuantifica el margen recuperable antes de invertir en entrenamiento, comparando la aceptación del oráculo target-greedy con la del drafter desplegado sobre las mismas trayectorias.
- Auditoría de rendimiento de decodificación especulativa en producción: permite atribuir una tasa de aceptación baja a entropía del target o a desajuste del drafter, en lugar de asumir una única causa.
- Priorización de posiciones para entrenamiento del drafter: al revelar que las posiciones tardías concentran el desajuste, orienta qué segmentos de la cadena conviene reforzar.
- Comparación de variantes de drafter sobre un mismo target: cualquier drafter puede puntuarse contra los mismos prefijos comprometidos, siempre que se aporten las capturas y acceso al target.
- Validación de proxies baratos: la *logit lens* de última capa se contrasta contra el replay exacto, de modo que un equipo puede decidir si le basta el proxy (mucho más económico) para monitorización continua.
- Diseño de experimentos de serving con hardware heterogéneo: el caso documentado combina target en DGX Spark / GB10 con drafter x86 en RTX 3090, útil para planificar despliegues con offload entre nodos.
- Investigación metodológica sobre estimación de aceptación: el tratamiento de la dependencia entre posiciones mediante indicadores de coincidencia previa y el bootstrap agrupado por petición son reutilizables en otros estudios de decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio reporta únicamente resultados agregados de aceptación y diagnósticos metodológicos, sin cifras concretas en la información proporcionada, y declara explícitamente que no debe interpretarse como evidencia de mejora en serving ni como techo general para políticas de borrado probabilísticas arbitrarias.

## Requisitos de hardware

- No se requiere GPU para consumir el repositorio: no contiene pesos ni capturas, solo código y resultados agregados.
- Para reproducir el método hace falta acceso al target servido (DeepSeek-V4.1-Flash-1017) con soporte de `prompt_logprobs: 20` y las capturas propias de tráfico.
- El escenario documentado emplea un target sobre DGX Spark / GB10 y un drafter x86 sobre RTX 3090; no se detallan VRAM, precisión ni configuración de cuantización del drafter.
- El replay exacto exige un prefill por secuencia contra el target, por lo que el coste escala con el número de peticiones capturadas y su longitud.
- La *logit lens* de última capa es la alternativa de bajo coste cuando no se quiere pagar el replay completo, a cambio de ser un proxy.
- Opciones de despliegue, latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Arnés de evaluación de decodificación especulativa genérico | Framework de serving con decodificación especulativa (p. ej. vLLM, TGI) |
|---|---|---|---|
| Naturaleza | Metodología y resultados agregados | Métricas de aceptación y throughput | Motor de inferencia |
| Pesos incluidos | No | No | No (carga pesos de terceros) |
| Mide techo de oráculo target-greedy | Sí | No habitualmente | No |
| Separa entropía del target y desajuste del drafter | Sí | Rara vez | No |
| Requiere capturas propias y acceso al target | Sí | Variable | No |
| Licencia | Apache 2.0 | Variable | Apache 2.0 / otras |

No se dispone de datos comparativos de rendimiento frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El estado es research-only: la adaptación del drafter y cualquier ganancia de velocidad en serving están sin cualificar.
- El término "exact" se refiere solo a las probabilidades devueltas por el target servido sobre los prefijos registrados; el techo reportado es una estimación de muestra finita para un oráculo target-greedy, no una garantía poblacional ni una mejora de throughput medida.
- Solo había cuatro peticiones disponibles, por lo que los intervalos agrupados por petición son anchos y la potencia estadística es muy baja.
- Un token del drafter fuera del soporte devuelto recibe probabilidad cero, lo que convierte su puntuación en una cota inferior.
- El diagnóstico KL no es un KL sobre el vocabulario completo y no se calcula contra el drafter cuantizado capturado, sino contra una referencia FP32 nativa forzada por teacher forcing.
- La *logit lens* es un proxy que omite la última capa y el colapso aprendido del stream; su estimación calibrada depende de supuestos y el replay exacto la sustituye en lugar de validarla.
- No debe usarse como evidencia de que la adaptación mejora el serving, ni como techo general para políticas de borrado probabilísticas arbitrarias.
- No se publican capturas, prompts, tokens, volcados de referencia ni pesos, lo que impide la reproducción directa sin aportar datos propios y acceso al target.
- La licencia Apache 2.0 cubre el repositorio, pero el uso del modelo base DeepSeek-V4.1-Flash-1017 queda sujeto a sus propias condiciones, no detalladas aquí.
- Idiomas soportados y sesgos: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-exact-acceptance-ceiling
- Código y documentación en GitHub: https://github.com/ProprietaryLegal/dsv41-exact-acceptance-ceiling
- Visión general del stack: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-2xDGX-Spark-x86-offload
- Colección completa: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Código fuente completo DSV41: https://huggingface.co/ProprietaryLegal/dsv41-offload
- Repositorio GitHub DSV41: https://github.com/ProprietaryLegal/dsv41-offload
- Arnés de medición: https://huggingface.co/ProprietaryLegal/dsv41-window-harness
- Borrado muestreado: https://huggingface.co/ProprietaryLegal/dsv41-sampled-drafting
- Estado y lecciones (2026-10-27): https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
