# SZLHOLDINGS/Moons-Nano

## Resumen

Moons-Nano es un artefacto publicado por SZLHOLDINGS (organización de Stephen P. Lutar Jr.) bajo el identificador `SZLHOLDINGS/Moons-Nano`. Según la propia model card, se describe como un clasificador NumPy mínimo con arquitectura 2→8→2 (dos entradas, ocho unidades ocultas con activación tanh, dos salidas con softmax) entrenado con SGD para estudiar la frontera de decisión del problema sintético clásico de "dos lunas". No es un modelo fundacional ni de lenguaje: el autor indica en la tarjeta que los pesos son "unos pocos cientos de floats" y que no debe confundirse con un modelo de 1,5B ni con un chatbot.

El interés de esta ficha es, por tanto, metodológico y de auditoría, no de rendimiento. La model card audita (con fecha 2026-12-21) que el repositorio no contiene en realidad pesos cargables ni código ejecutable: la lista de ficheros son 14 elementos y 627 111 bytes de tarjeta, licencia, avisos, activos y recibos, etiquetados como `szl-kind:card-only`. El propio autor lo declara un "software / reference / test fixture" y recomienda no tratarlo como modelo de producción.

La relevancia actual es limitada para desarrolladores e investigadores que busquen capacidad generativa, pero puede ser útil como ejemplo de trazabilidad documental, de etiquetado de evidencia (REPORTED frente a UNAVAILABLE) y de higiene de metadatos; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso 2→8→2 (entrada 2, oculta 8 con tanh, salida 2 con softmax), entrenado con SGD |
| Parametros totales | 42 (W1 [8,2], b1 [8], W2 [2,8], b2 [2]); todos float64 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; no procesa secuencias) |
| Tipos de cuantizacion | No disponible (pesos float64 sin cuantizar) |
| Idiomas soportados | No disponible (clasificador numérico, sin capacidad lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy `.npz` (según la tarjeta, `moons.npz`, 1 302 bytes, SHA-256 reportado `dda50e3b293534de3f5aec01ebf9f8d6688e06069931618dfd35f01369904104`); el archivo no está verificado en el repositorio actual, catalogado como card-only |

Datos adicionales del repositorio: `library_name` numpy, tamaño del repo 0.0 GB, creado el 2026-11-26 y actualizado el 2026-12-21, pipeline no disponible. Tags relevantes: `governed-ai`, `khipu`, `szl-holdings`, `mlp`, `reference`, `test-fixture`, `szl-kind:card-only`, `szl-audit:2026-12-21`.

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa mínimo con dos entradas, una capa oculta de ocho neuronas con activación tanh y una capa de salida de dos neuronas con softmax. Los pesos son cuatro arrays float64 de formas [8,2], [8], [2,8] y [2], cargables con `numpy.load(..., allow_pickle=False)`. La implementación de carga y forward pass no se distribuye en el repositorio de Hugging Face: según la tarjeta, reside en el paquete canónico `szl_khipu` del repositorio GitHub `szl-holdings/szl-khipu`, y no se incluye `config.json` ni loader empaquetado.

El entrenamiento se describe como una ejecución en CPU con NumPy, semilla `20260721`, 400 pasos de SGD sobre el conjunto sintético de dos lunas. El recibo `TRAINING_RECEIPT.json` reporta una precisión de entrenamiento de 0,93 y una pérdida de 0,12973121797997034. La propia tarjeta aclara que estas cifras son resultados sobre el conjunto de entrenamiento y no establecen generalización en held-out ni un benchmark publicado. El ejemplo de código de la tarjeta construye un fixture nuevo en lugar de cargar el archivo publicado. La tarjeta enumera como UNAVAILABLE la medición de energía y el soporte CUDA, y etiqueta como ADVISORY, con la "Conjecture 1" abierta, la unicidad del parámetro Λ.

## Capacidades

- Clasificación binaria sobre un problema sintético de dos dimensiones (dos lunas).
- Cálculo de un forward pass puntual mediante NumPy, en caso de disponer del paquete `szl_khipu` o de reconstruir el loader.
- No es un modelo de lenguaje: no genera texto, código ni matemáticas.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingües.
- No dispone de visión, audio ni modo de razonamiento explícito.
- Su función declarada es servir como fixture de test y referencia metodológica, no como modelo desplegable.

## Casos de uso

- Auditoría de repositorios de modelos: sirve como caso de estudio de cómo documentar explícitamente la diferencia entre pesos presentes, pesos reportados y artefactos ausentes, tal como hace el propio README con la auditoría del 2026-12-21.
- Pruebas de pipelines de carga de pesos NumPy: permite validar un loader que use `numpy.load(..., allow_pickle=False)` y verifique el esquema de shapes y dtypes esperados (float64, formas [8,2], [8], [2,8], [2]).
- Ejemplo didáctico de frontera de decisión en dos dimensiones: útil para reproducir el comportamiento de un MLP pequeño con activación tanh en un problema no linealmente separable.
- Validación de procesos de recibos y checksums: el SHA-256 reportado de `moons.npz` y el recibo de entrenamiento permiten practicar flujos de trazabilidad artefacto-recibo, aunque la tarjeta advierte de que un digest sin firmar no autentica autoría.
- Integración en documentación de normas internas de gobernanza de IA: los tags `governed-ai` y las etiquetas REPORTED / UNAVAILABLE / ADVISORY se pueden usar como plantilla de clasificación de evidencia.
- Revisión de licencias y metadatos: con licencia Apache-2.0 y campos de idioma no disponibles, sirve para probar herramientas de catalogación que detectan metadatos incompletos.
- Fixture negativo en suites de test: un repositorio card-only puede usarse para comprobar que el sistema de CI de un catálogo de modelos detecta que no hay pesos cargables antes de intentar desplegar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta solo reporta métricas de entrenamiento sobre un conjunto sintético, que no deben leerse como evaluación de generalización:

| Metrica | Valor | Etiqueta en la tarjeta |
|---|---|---|
| Precisión en entrenamiento ( moons sintéticas) | 0,93 | REPORTED (no held-out) |
| Pérdida en entrenamiento ( moons sintéticas) | 0,12973121797997034 | REPORTED |
| Energía | no disponible | UNAVAILABLE |
| CUDA | no disponible | UNAVAILABLE |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo reporta 42 parámetros float64 (menos de 1 KB de pesos), por lo que el requisito real es prácticamente nulo.
- GPU recomendadas: no disponible; la tarjeta indica explícitamente que CUDA es UNAVAILABLE y que el entrenamiento se ejecutó en CPU con NumPy.
- Ejecución en GPU de consumo: no aplica, no hay implementación CUDA ni GPU descrita.
- Opciones de despliegue: no hay despliegue soportado. vLLM, llama.cpp, Ollama y TGI no aplican. La tarjeta menciona una ruta `POST /api/infer` en una demo relacionada, pero aclara que es contexto ilustrativo y que este repositorio no establece endpoint, revisión servida ni garantía de despliegue.
- Latencia y throughput: no disponible.
- Nota de auditoría: el repositorio se cataloga como `szl-kind:card-only`; según la tarjeta no contiene ni pesos ni código ejecutable, por lo que no es desplegable tal como está publicado.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (clasificadores NumPy de dos lunas publicados como fixtures de referencia). Como referencias genéricas, sin datos comparativos verificados en la búsqueda:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SZLHOLDINGS/Moons-Nano | 42 (float64) | no aplica | Apache-2.0 | Repositorio card-only, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos cargables ni código ejecutable según la auditoría del autor; cualquier uso debe partir del paquete externo `szl_khipu` o de reconstruir el loader.
- Las métricas (0,93 de precisión, ~0,13 de pérdida) son sobre el conjunto de entrenamiento y no constituyen generalización ni benchmark publicado.
- El ejemplo de código de la tarjeta entrena un fixture nuevo, no carga el archivo publicado; hay que hacer coincidir el esquema de arrays y el loader antes de usarlo.
- No es un modelo de lenguaje: no tiene capacidades generativas, multilingües, de tool calling ni de agente.
- La medición de energía y el soporte CUDA se declaran UNAVAILABLE; no se deben asumir cifras de consumo o de rendimiento en acelerador.
- La unicidad del parámetro Λ se mantiene como conjetura abierta, no como teorema.
- El digest SHA-256 reportado no está refirmado ni autentica autoría; un posible match con un recibo local solo demostraría consistencia interna del artefacto.
- La ruta `POST /api/infer` mencionada en la demo relacionada es contexto ilustrativo y no implica un endpoint servido ni garantía de despliegue.
- Licencia Apache-2.0 permite uso comercial, pero la propia tarjeta desaconseja su empleo en producción al tratarse de un test fixture.
- No hay información pública de sesgos, de ventana de contexto ni de idiomas porque el artefacto no es un modelo lingüístico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/Moons-Nano
- Snapshot inmutable de la model card: https://huggingface.co/SZLHOLDINGS/Moons-Nano/blob/77d002f9314dc0c86cd0f14e63fff60364929652/README.md
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Modelo hermano: https://huggingface.co/SZLHOLDINGS/szl-khipu
- Espacio Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Repositorio canónico en GitHub: https://github.com/szl-holdings/szl-khipu
- Evidencia revisada de la model card en GitHub: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/Moons-Nano/README.md
- Auditoría org-wide citada (referencia textual, no verificada en la búsqueda): SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
