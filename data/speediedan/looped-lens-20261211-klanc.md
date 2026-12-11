# speediedan/looped-lens-20261211-klanc

## Resumen

`looped-lens-20261211-klanc` es un artefacto de investigación publicado por el usuario `speediedan` en Hugging Face. No se trata de un modelo de lenguaje generativo completo, sino de una "lente" (lens) ajustada por visita (per-visit) para el reto de interpretabilidad Looped Lens (referencias `interpretune/looped-lens-dynamics#162` y `#137`). Su función es mapear estados ocultos intermedios de un modelo con bucles (looped transformer) a distribuciones sobre el vocabulario, mediante una cabeza de lectura (`lm_head`) aplicada sobre una combinación afín y una ruta FiLM de los estados de cada bloque completado de la visita.

El artefacto implementa la fórmula `lm_head(norm(A_v h + b_v + U (g_v * (D x_v + d) + c_v)))`, donde `x_v` concatena las representaciones RMSNorm del estado actual `h` y de los estados `s_1..s_4` de los bloques completados en la visita. Los mapas `A_v, b_v` son los mapas `ident_U` congelados del trabajo previo `#137`, mientras que la ruta FiLM corresponde al estado guardado de la época 4 del ajuste `#162` (`resid_k4_e4.pt`).

Es relevante ahora porque acompaña al reto de interpretabilidad sobre dinámicas de modelos con bucles, y se empaqueta específicamente para perfilado por visita en NDIF (referencias `#171`, `P2-Q66e`). El repositorio ocupa 0,6 GB y contiene los tensores `A/b` en bf16 y los tensores FiLM en fp32 para las 48 visitas. No hay información sobre arquitectura base, parámetros del modelo subyacente ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de lectura (block-path lens) sobre estados de un modelo con bucles; combina mapas afines `A_v, b_v` congelados y una ruta FiLM por visita |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo subyacente y de la visita; se usan 4 bloques completados `s_1..s_4` más el estado `h`) |
| Tipos de cuantizacion | no disponible; los tensores se almacenan en bf16 (`A/b`) y fp32 (FiLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | tensores PyTorch (`resid_k4_e4.pt` referenciado); bf16 para `A/b`, fp32 para FiLM |

## Arquitectura y entrenamiento

El artefacto no es un transformer entrenado desde cero, sino una cabeza de lectura ajustada sobre estados intermedios de un modelo con bucles. La lente toma como entrada el estado oculto `h` de la visita y los estados `s_1..s_4` de los bloques ya completados, los normaliza con RMSNorm, los concatena en `x_v` y aplica una ruta FiLM modulada por `g_v` junto con una transformación lineal `D` y sesgos `d, c_v`. La salida se combina con los mapas afines congelados `A_v h + b_v` (procedentes de `ident_U` en `#137`) y se pasa por `lm_head(norm(...))` para producir una distribución sobre el vocabulario completo.

El entrenamiento se realizó sobre las 88.552 filas de `#137` (84.122 de entrenamiento y 4.430 de validación) del almacén de estados de `#125/#137`, con semilla 139 y 4 épocas. La función de pérdida combina la NLL gold con 4 veces la KL entre la lectura de `ident_U` del mismo estado y la lectura de la lente, evaluada sobre todo el vocabulario en cada par (fila, visita). El estado conservado es el de la época 4 (`resid_k4_e4.pt`). El resultado se marca como CANDIDATE bajo `P2-R3` con `pair_v2` en `#162`, con un proxy fresco de 0,2932 en la lista de visitas `[47]`.

## Capacidades

- Lectura interpretativa de estados ocultos: proyecta estados intermedios de un modelo con bucles a distribuciones sobre el vocabulario completo.
- Perfilado por visita: mantiene parámetros específicos por visita (`A_v, b_v, g_v, c_v`) para las 48 visitas empaquetadas.
- Aproximación a la lectura del modelo base: la pérdida KL contra `ident_U` busca preservar la distribución de referencia.
- Integración con NDIF: empaquetado explícitamente para perfilado por visita en la infraestructura NDIF (`#171`, `P2-Q66e`).
- No es un modelo generativo: no produce texto de forma autónoma ni soporta tool calling, agentes ni razonamiento multi-paso.
- Multilingüismo: no disponible (depende del vocabulario y modelo subyacentes, no documentados).

## Casos de uso

- Análisis de dinámicas en modelos con bucles: inspeccionar cómo evoluciona la distribución de lectura a lo largo de las visitas de un looped transformer, comparando la lente con la lectura del modelo base.
- Validación de hipótesis de interpretabilidad: usar la KL frente a `ident_U` como métrica para evaluar si una representación intermedia conserva información predictiva del siguiente token.
- Perfilado en NDIF: ejecutar el perfilado por visita sobre las 48 visitas empaquetadas para estudiar el comportamiento del modelo en cada iteración del bucle.
- Reproducción de experimentos del reto: servir como artefacto de referencia para el reto Looped Lens (`#162`, `P2-Q65`) y comparar con otras lentes candidatas (`pair_v2`).
- Estudio de la ruta FiLM: analizar el efecto de la modulación `g_v` sobre la representación concatenada de bloques completados en tareas de sondeo (probing).
- Investigación sobre mapas afines congelados: evaluar el impacto de mantener `A_v, b_v` fijos frente a reajustarlos, usando este artefacto como línea base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico reportado es un proxy fresco de 0,2932 en la lista de visitas `[47]` bajo `pair_v2`, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,6 GB en disco (bf16 para `A/b`, fp32 para FiLM), por lo que la lente en sí cabe en cualquier GPU consumer con al menos 1-2 GB libres.
- GPU recomendadas: cualquiera con soporte bf16 y fp32; para el modelo subyacente (no incluido) se requeriría hardware acorde a su tamaño, no documentado.
- Cabe en GPU consumer: sí para la lente; el modelo base sobre el que se aplica no está incluido ni documentado.
- Opciones de despliegue: carga directa de tensores PyTorch (`resid_k4_e4.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras lentes o artefactos comparables con especificaciones públicas (parámetros, contexto, licencia) que permitan una comparación rigurosa. La referencia interna `pair_v2` de `#162` es la única alternativa mencionada, sin datos públicos de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; su uso está restringido a interpretabilidad y perfilado.
- Dependencia del modelo subyacente: la lente solo tiene sentido aplicada al modelo con bucles y al almacén de estados de `#125/#137`; fuera de ese contexto, los resultados no son válidos.
- Licencia no especificada: no se puede asumir uso comercial; se debe contactar con el autor antes de cualquier despliegue en producción.
- Riesgo de sobreajuste al conjunto de validación: el proxy de 0,2932 se reporta sobre una única lista de visitas (`[47]`), lo que limita la generalización de la métrica.
- Idiomas y sesgos: no documentados; al depender del vocabulario del modelo base, hereda sus sesgos y limitaciones lingüísticas.
- Estado CANDIDATE: el artefacto no está marcado como definitivo; puede ser reemplazado por versiones posteriores del reto.
- Sin garantías de soporte: repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-klanc
- Referencia del reto: `interpretune/looped-lens-dynamics#162` (P2-Q65)
- Mapas `ident_U` de referencia: `looped-lens-dynamics#137`
- Almacén de estados: `#125/#137`
- Perfilado NDIF: `looped-lens-dynamics#171` (P2-Q66e)
- Paper, blog, repositorio o demo adicionales: no disponible
