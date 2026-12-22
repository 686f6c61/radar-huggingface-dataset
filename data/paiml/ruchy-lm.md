# paiml/ruchy-lm

## Resumen

`paiml/ruchy-lm` es un modelo de lenguaje embebido publicado por el autor `paiml` bajo la etiqueta `ruchy`, orientado a ejecucion determinista en el propio entorno del lenguaje Ruchy. La model card lo describe como un "Embedded Deterministic LM & RL Policy", es decir, un LM embebido acompanado de una politica de aprendizaje por refuerzo (`ruchy-policy.apr`), y lo etiqueta como `deterministic-transformer` y `rlvr` (reinforcement learning with verifiable rewards).

La caracteristica diferencial declarada es la reproducibilidad bit a bit: el peso `ruchy-lm.apr` se entreno con `det_math` sin instrucciones FMA, de modo que los resultados son identicos entre x86-64 y ARM64. El formato de pesos es propietario (`aprender-lm-v1`, linea base ASCII hexadecimal), exportado desde el tag de git `v5.19.0`.

El modelo tiene licencia dual MIT OR Apache-2.0 y, en el momento de la consulta, registra 0 descargas y 0 likes en Hugging Face. No se publican datos de arquitectura, numero de parametros, contexto ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer determinista (etiqueta `deterministic-transformer`); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT OR Apache-2.0 (dual) |
| Formato de pesos | `aprender-lm-v1` (legacy ASCII hex baseline), ficheros `.apr` (`ruchy-lm.apr`, `ruchy-policy.apr`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un transformer determinista entrenado con `det_math` y aritmetica sin FMA (zero-FMA), lo que garantiza que la inferencia produzca resultados identicos en x86-64 y ARM64. El paquete incluye ademas una politica RL (`ruchy-policy.apr`) obtenida mediante RLVR, aunque la card advierte explicitamente que esa politica esta ajustada al host (`host-tuned`) y no es determinista entre arquitecturas, a diferencia del LM.

No se especifican en la informacion disponible el numero de parametros, la profundidad o dimensiones del transformer, el volumen o composicion del dataset de entrenamiento, ni si se aplicaron tecnicas adicionales como RLHF o DPO mas alla del RLVR mencionado en las etiquetas.

## Capacidades

- Generacion de texto propia de un modelo de lenguaje, segun la denominacion "LM" de la model card.
- Politica de aprendizaje por refuerzo con recompensas verificables (`rlvr`) empaquetada como artefacto separado (`ruchy-policy.apr`).
- Ejecucion determinista bit a bit en x86-64 y ARM64 para el artefacto `ruchy-lm.apr`.
- Verificacion de integridad anonima mediante `MANIFEST.sha256`.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia reproducible en pipelines de CI: al ser determinista bit a bit entre x86-64 y ARM64, el modelo permite comparar salidas exactas entre runners de integracion continua sin tolerancias por diferencias de FMA.
- Modelos embebidos en herramientas del ecosistema Ruchy: el formato `.apr` y la exportacion desde el repo `ruchy` (tag `v5.19.0`) sugieren su uso como LM integrado en el propio lenguaje o en utilidades asociadas.
- Verificacion de integridad de artefactos: el `MANIFEST.sha256` permite auditar que los pesos desplegados coinciden con los publicados antes de cargarlos en produccion.
- Investigacion en RLVR: la politica `ruchy-policy.apr` sirve como referencia para experimentos de refuerzo con recompensas verificables, siempre que se ejecute en el mismo host de ajuste.
- Despliegue en entornos ARM64 y x86-64 mixtos: la paridad determinista elimina la necesidad de mantener dos conjuntos de pesos o validaciones separadas por arquitectura.
- Reproduccion de experimentos academicos: la combinacion de version de git (`v5.19.0`), hash de manifiesto y aritmetica determinista facilita replicar resultados exactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el numero de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `aprender-lm-v1` es propietario y la card solo referencia la carga de artefactos `.apr` del ecosistema Ruchy.
- Latencia y throughput: no disponibles; la card menciona que `ruchy-policy.apr` se ajusto a partir de mediciones locales de benchmark, pero no publica cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- La politica `ruchy-policy.apr` no es determinista entre arquitecturas: esta ajustada al host y puede degradarse en maquinas distintas a la de calibracion.
- El formato de pesos `aprender-lm-v1` es propietario y ASCII hexadecimal, lo que limita la interoperabilidad con herramientas estandar como llama.cpp, vLLM o transformers.
- No se publican parametros, contexto ni idiomas, por lo que no es posible evaluar su idoneidad para cargas de produccion concretas.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible.
- El repositorio presenta 0 descargas y 0 likes, sin senales de adopcion ni validacion externa.
- Licencia dual MIT OR Apache-2.0: permisiva para uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento, no documentada.
- La model card no detalla el dataset ni el proceso de entrenamiento, lo que dificulta auditar riesgos de contenido o sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/paiml/ruchy-lm
- Referencia de git citada en la card: tag `v5.19.0` del repositorio `ruchy` (no se proporciona URL en la informacion disponible)
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
