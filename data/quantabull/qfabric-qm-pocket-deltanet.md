# QuantaBull/qfabric-qm-pocket-deltanet

## Resumen

qfabric-qm-pocket-deltanet es un modelo de red neuronal desarrollado por QuantaBull, publicado en Hugging Face bajo el identificador `QuantaBull/qfabric-qm-pocket-deltanet`. Por sus etiquetas y nomenclatura, se orienta a química cuántica, potenciales de red neuronal (neural network potentials), simulaciones QM/MM y descubrimiento de fármacos, integrado en el ecosistema propietario qfabric y con componentes relacionados con SQD (posiblemente sample-based quantum diagonalization). No es un modelo de lenguaje generativo, sino una red especializada de dominio científico.

El dato más relevante es su tamaño: 655.953 parámetros según los pesos en safetensors, lo que lo sitúa en la categoría de modelos muy compactos, típicos de potenciales interatómicos o correctores de energía/fuerza en simulaciones moleculares. El repositorio es de acceso restringido (gated) y se distribuye bajo la licencia `quantabull-partner-evaluation-license`, lo que condiciona su uso a evaluación por socios.

La información pública disponible es muy limitada: no se especifican arquitectura exacta, contexto, idiomas ni resultados de benchmarks. Esta ficha recoge los datos verificables y marca explícitamente como "no disponible" todo aquello que no puede confirmarse a partir de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qfabric_qm_pocket_deltanet`; presumiblemente red neuronal para química cuántica, sin confirmar) |
| Parametros totales | 655.953 |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio científico, no lingüístico) |
| Licencia | quantabull-partner-evaluation-license |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo. La etiqueta `qfabric_qm_pocket_deltanet` sugiere un componente de tipo delta network (posiblemente DeltaNet o una variante propietaria) dentro del marco qfabric, orientado a modelar interacciones en bolsillos (pockets) moleculares en contextos de química cuántica. El reducido número de parámetros (655.953) es coherente con una red especializada de potencial o corrección, no con un modelo de propósito general.

Tampoco se han publicado datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Dado el dominio (química cuántica y QM/MM), es probable que el entrenamiento se base en datos de estructuras moleculares, energías y fuerzas, pero esto no puede confirmarse con la información disponible. No consta ninguna innovación técnica documentada públicamente.

## Capacidades

- Modelado de dominio científico orientado a química cuántica y potenciales de red neuronal, según las etiquetas del repositorio.
- Posible aplicación en flujos QM/MM y descubrimiento de fármacos (etiquetas `qm-mm` y `drug-discovery`).
- Integración en el ecosistema qfabric y con componentes SQD, según las etiquetas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no es un modelo lingüístico).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Cálculo de potenciales interatómicos en simulaciones moleculares: el modelo, por su tamaño compacto y su orientación a química cuántica, podría emplearse para aproximar energías o fuerzas en dinámicas moleculares, reduciendo el coste frente a métodos de primeros principios.
- Refinamiento QM/MM de complejos proteína-ligando: su etiqueta `qm-mm` sugiere uso como corrector o potencial en regiones cuánticas de sistemas mixtos, aunque su aplicabilidad concreta no está documentada.
- Cribado virtual en descubrimiento de fármacos: podría integrarse en pipelines de evaluación de afinidad o estabilidad de candidatos, siempre que se valide su comportamiento en el dominio objetivo.
- Prototipado en el ecosistema qfabric: útil para equipos que ya trabajan con las herramientas de QuantaBull y necesitan un componente de red compacto para experimentación.
- Investigación en métodos híbridos cuántico-clásicos: su asociación con SQD lo hace candidato para explorar flujos de diagonalización basada en muestras, aunque sin documentación pública que lo confirme.
- Evaluación por socios: dado el acceso restringido y la licencia de evaluación para partners, el caso de uso inmediato es la validación interna por parte de organizaciones autorizadas antes de cualquier despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 655.953 parámetros en precisión FP32, el peso ronda los 2,6 MB; en FP16, aproximadamente 1,3 MB. La VRAM real dependerá del framework y de los datos de entrada, no disponibles.
- GPU recomendadas: cualquier GPU moderna es sobradamente suficiente por tamaño; no se especifican requisitos oficiales.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros, cualquier GPU consumer (incluso integradas) podría alojarlo, aunque el rendimiento real depende del pipeline científico asociado.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, podría cargarse con PyTorch estándar; no consta soporte documentado para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente aquí).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con modelos comparables. Por categoría (potenciales de red neuronal para química cuántica) existirían alternativas como ANI, SchNet o MACE, pero no se han proporcionado datos que permitan comparar parámetros, contexto, rendimiento o licencia de forma rigurosa. Se indica, por tanto: no disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso a usuarios autorizados.
- Licencia `quantabull-partner-evaluation-license`: restringe el uso a evaluación por socios; no se garantiza permiso para uso comercial general. Es imprescindible revisar los términos completos antes de cualquier despliegue.
- Documentación pública muy escasa: no hay información sobre arquitectura, datos de entrenamiento ni validación, lo que impide evaluar su fiabilidad.
- Riesgo de extrapolación fuera de dominio: al ser un modelo especializado y pequeño, su comportamiento fuera del ámbito de entrenamiento (química cuántica/QM-MM) es incierto.
- Sin benchmarks publicados: no hay evidencia pública de precisión, sesgos o robustez.
- Posibles sesgos derivados de los datos de entrenamiento: no documentados, pero probables en cualquier modelo científico entrenado con datasets limitados.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, atención al cliente ni tareas lingüísticas.
- Fecha de creación en el repositorio (2026-12-04) y ausencia de descargas o likes: modelo reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/QuantaBull/qfabric-qm-pocket-deltanet
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
