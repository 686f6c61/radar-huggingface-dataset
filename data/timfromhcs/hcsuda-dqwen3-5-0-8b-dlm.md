# timfromhcs/hcsuda-dqwen3.5-0.8B-dlm

## Resumen

hcsuda-dqwen3.5-0.8B-dlm es un experimento de investigación publicado por el usuario timfromhcs en Hugging Face. Se presenta como un modelo de lenguaje de difusión (diffusion-language-model) construido sobre el modelo base UT-IFML/dQwen3.5-0.8B-Base, un transformer de 0,8 mil millones de parámetros derivado de la familia Qwen3.5. El modelo añade etiquetas específicas de su autor (hcsuda, tool-call, step-sweep, bounded-micro-step) que describen su metodología de entrenamiento y evaluación.

Es importante subrayar que el propio autor lo describe explícitamente como un "bounded toy-fixture experiment", es decir, un experimento acotado sobre datos sintéticos de juguete, y no como un modelo de difusión completo. No se publicó el binario del adaptador (adapter.pt); solo están disponibles la model card bilingüe (inglés y alemán), metrics.json y benchmark.json. El entrenamiento se realizó únicamente en CPU con un fragmento de 32×32 de la matriz de embeddings del modelo base.

Su relevancia es, por tanto, metodológica y no práctica: documenta un protocolo reproducible de barrido de pasos (step sweep) con una regla pre-registrada de selección de checkpoint, además de un validador de llamadas a herramientas con envoltorio JSON canónico. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser de tokens enmascarados (diffusion-language-model) sobre un fragmento de embeddings de un transformer base; no es un modelo de difusión completo |
| Parametros totales | No disponible (el adaptador entrenado no se publicó; el modelo base declara 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y alemán (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el autor indica que adapter.pt no se publicó; solo texto: model card, metrics.json, benchmark.json) |

## Arquitectura y entrenamiento

La arquitectura declarada es un modelo de lenguaje de difusión basado en denoising de tokens enmascarados. Sin embargo, el alcance real es mucho menor: se tomó un fragmento de 32×32 de la matriz `model.embed_tokens.weight` del modelo base UT-IFML/dQwen3.5-0.8B-Base (revisión `a3005b4546bfa4840e9120b24c3f64171a8f3db4`) para inicializar un denoiser minúsculo, y se entrenó un delta acotado mediante SGD sobre fixtures sintéticos. No hubo entrenamiento del modelo completo ni ajuste por instrucciones (instruction tuning), ni RLHF ni DPO.

La innovación metodológica destacable es el barrido de pasos de difusión 64 → 32 → 16 → 8 con una regla de selección pre-registrada: escoger el menor número de pasos cuya NLL quede dentro del 5 % de la mejor. Solo 64 pasos cumplió el criterio, por lo que se seleccionó ese checkpoint. El entrenamiento y la evaluación se ejecutaron solo en CPU, con torch 2.7.1 y safetensors 0.8.0, en la rama `feat/v29-platform-lane`. El autor indica explícitamente que no se usó Vulkan, ni un modelo de 9B, ni entrenamiento en la nube.

## Capacidades

- Generación de texto: no verificada más allá de los fixtures sintéticos de juguete; no hay evidencia de generación de texto libre.
- Llamadas a herramientas (tool calling): implementa un envoltorio JSON canónico con campos `tool`, `arguments`, `lang` y `trace_id`, restringido a una lista de permitidos y sin acceso a shell en crudo.
- Validación de esquema: el validador aceptó 1 caso válido y rechazó 6 casos inválidos en las pruebas documentadas.
- Adherencia de idioma: valores de 1,0 en inglés y alemán sobre los fixtures de juguete, para los cuatro recuentos de pasos.
- Razonamiento multi-paso y agentes: no disponible; no hay evidencia más allá del protocolo de llamadas a herramientas.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Estudio de protocolos de selección de checkpoint: sirve como ejemplo reproducible de barrido de pasos con regla pre-registrada (NLL frente a número de pasos), útil para investigadores que diseñan experimentos de difusión de lenguaje.
- Referencia para validación de tool calls: el envoltorio JSON canónico con lista de permitidos y el validador (1 aceptado, 6 rechazados) pueden reutilizarse como patrón de diseño en pipelines que necesiten restringir las llamadas a herramientas de un modelo.
- Docencia y divulgación: por su tamaño reducido y su ejecución en CPU, es adecuado para demostrar conceptos de denoising de tokens enmascarados y de evaluación con fixtures sintéticos.
- Reproducción de experimentos: los scripts `hcs_v32_train.py`, `hcs_v32_sweep.py` y `hcs_v32_bench.py` permiten replicar el flujo completo en una máquina sin GPU.
- Evaluación de robustez de esquemas JSON: el conjunto de casos válidos e inválidos documentado puede emplearse para probar validadores propios de llamadas a herramientas.
- Comparación de metodologías de selección: útil para contrastar reglas de selección de checkpoint (por NLL, por calidad de fixture o por coste computacional) en experimentos de difusión a pequeña escala.

## Benchmarks y rendimiento

Los únicos datos publicados son la NLL en el conjunto de retención (held-out) para cada recuento de pasos del barrido, sobre fixtures sintéticos de juguete:

| Pasos de difusion | NLL held-out | Seleccionado |
|---|---|---|
| 64 | 2,956753 | Sí (mejor NLL) |
| 32 | 3,125579 | No |
| 16 | 3,241472 | No |
| 8 | 3,312099 | No (misma calidad de fixture, mayor NLL) |

En cuanto a las métricas de calidad sobre fixtures (validez de esquema, exactitud de tool call JSON y adherencia en inglés y alemán), el autor reporta 1,0 en los cuatro recuentos de pasos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador entrenado no se publicó y el experimento se ejecutó solo en CPU.
- GPU recomendadas: no aplica según la información disponible; el autor indica explícitamente CPU only.
- Compatibilidad con GPU de consumo: no verificada; no hay pesos publicados para probar.
- Opciones de despliegue: no disponibles (no hay GGUF, safetensors del adaptador ni artefacto servible). Los scripts de reproducción requieren torch 2.7.1 y safetensors 0.8.0 en un entorno virtual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base UT-IFML/dQwen3.5-0.8B-Base (0,8B, Apache-2.0) sería la referencia natural, pero no se han facilitado sus especificaciones completas ni sus resultados de benchmarks. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| hcsuda-dqwen3.5-0.8B-dlm | No disponible (base 0,8B) | No disponible | Apache-2.0 | Solo textos (adapter.pt no publicado) |
| UT-IFML/dQwen3.5-0.8B-Base | 0,8B (declarado) | No disponible | Apache-2.0 (heredada) | No disponible en la informacion |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de difusión completo ni un modelo listo para producción: el autor lo califica de "bounded toy-fixture experiment".
- Los pesos del adaptador (adapter.pt) no se publicaron; solo están disponibles textos (model card, metrics.json, benchmark.json). No es posible ejecutar el modelo tal cual desde el repositorio.
- El entrenamiento se realizó sobre fixtures sintéticos de juguete con un fragmento de 32×32 de los embeddings; no hay evidencia de capacidades sobre texto real.
- No hubo entrenamiento del modelo completo ni ajuste por instrucciones, por lo que no cabe esperar comportamiento de asistente.
- Las métricas de 1,0 en validez de esquema y adherencia de idioma se refieren exclusivamente a los fixtures de juguete y no deben extrapolarse.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas: solo se declaran inglés y alemán; no hay soporte documentado de castellano.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de pesos publicados limita cualquier uso práctico.
- El modelo base dQwen3.5 se cita con el arXiv 2609.20751 (AntonXue et al.); conviene verificar la vigencia y el contenido de esa referencia antes de reutilizar el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timfromhcs/hcsuda-dqwen3.5-0.8B-dlm
- Modelo base: https://huggingface.co/UT-IFML/dQwen3.5-0.8B-Base
- Paper citado del modelo base (dQwen3.5, AntonXue et al.): arXiv 2609.20751
- Scripts de reproducción citados en la model card: `scripts/hcs_v32_train.py`, `scripts/hcs_v32_sweep.py`, `scripts/hcs_v32_bench.py` (rama `feat/v29-platform-lane`; no se proporciona URL directa)
