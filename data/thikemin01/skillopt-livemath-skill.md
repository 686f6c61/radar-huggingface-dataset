# thikemin01/skillopt-livemath-skill

## Resumen

`thikemin01/skillopt-livemath-skill` es un artefacto de reproducción experimental publicado por el usuario thikemin01 en Hugging Face, no un modelo de lenguaje entrenado. Contiene ficheros Markdown que describen "skills" (instrucciones o prompts optimizados) obtenidos mediante SkillOpt, un método de optimización de prompts/skills desarrollado por Microsoft y descrito en el paper arXiv 2605.23904. El objetivo del experimento es LiveMathematicianBench, un benchmark de razonamiento matemático.

El repositorio no aloja pesos de ningún modelo. El modelo base empleado durante la optimización fue Qwen/Qwen2.5-7B-Instruct, servido localmente con vLLM, y el artefacto resultante es el texto de la skill optimizada (`best_skill.md`), junto con la skill inicial sin entrenar (`initial_skill_s0.md`) y una variante de ablación sin presupuesto de learning rate (`best_skill_lr_unbounded.md`). La evaluación se realizó sobre un split de test de 125 ítems con decodificación greedy.

Su relevancia es limitada y de carácter metodológico: sirve como reproducción mínima de SkillOpt para investigadoras e investigadores interesados en optimización automática de instrucciones, pero no es un modelo desplegable ni una contribución de arquitectura. El repositorio no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de prompts/skills, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ficheros Markdown (`best_skill.md`, `initial_skill_s0.md`, `best_skill_lr_unbounded.md`) |

## Arquitectura y entrenamiento

El artefacto no tiene arquitectura de red neuronal propia. Se trata de una skill de texto optimizada mediante SkillOpt sobre el modelo objetivo Qwen/Qwen2.5-7B-Instruct, ejecutado en un servidor vLLM local. El proceso de optimización ajusta iterativamente el contenido de la skill (un prompt o conjunto de instrucciones) para maximizar la precisión en LiveMathematicianBench, con un presupuesto de learning rate controlado.

La reproducción evalúa tres configuraciones sobre un split de test de 125 ítems con decodificación greedy: la skill inicial `s_0` (línea base), la skill optimizada por SkillOpt y una ablación en la que se elimina el presupuesto de learning rate. El paper de referencia es arXiv 2605.23904 y el código del método está en el repositorio de Microsoft SkillOpt.

## Capacidades

- El artefacto no ejecuta inferencia por sí mismo; su función es servir como prompt o instrucción para un modelo base (Qwen2.5-7B-Instruct en el experimento original).
- Reproducción mínima del método SkillOpt sobre LiveMathematicianBench.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma nativa.
- No tiene capacidades multilingües declaradas.
- No incluye modo de razonamiento explícito ni etiquetas think.
- No incluye visión, audio ni otras modalidades.

## Casos de uso

- Reproducción de experimentos de optimización de prompts: el repositorio permite verificar los resultados del paper SkillOpt sobre LiveMathematicianBench sin reentrenar desde cero, comparando `initial_skill_s0.md` con `best_skill.md`.
- Investigación en optimización automática de instrucciones: sirve como punto de partida para extender SkillOpt a otros benchmarks o modelos base.
- Evaluación de ablaciones metodológicas: la variante `best_skill_lr_unbounded.md` permite estudiar el efecto del presupuesto de learning rate en la optimización.
- Docencia y formación en ingeniería de prompts: los tres ficheros Markdown ilustran la diferencia entre una skill inicial y una optimizada.
- Análisis de reproducibilidad: el enlace al informe completo en Hugging Face Buckets permite auditar configuraciones y resultados.
- Integración como prompt de referencia en pipelines de evaluación matemática con Qwen2.5-7B-Instruct servido con vLLM.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de 125 ítems con decodificación greedy:

| Configuracion | Precision en test (125 items) |
|---|---|
| Skill inicial (s_0, linea base) | 26,4 % |
| Skill optimizada con SkillOpt | 31,2 % |
| SkillOpt sin presupuesto de learning rate (ablacion) | 30,4 % |

La mejora de la skill optimizada frente a la línea base es de 4,8 puntos porcentuales. La ablación sin presupuesto de learning rate rinde 0,8 puntos porcentuales por debajo de la configuración completa.

## Requisitos de hardware

- El artefacto en sí no requiere GPU: son ficheros Markdown de texto.
- Para reproducir la evaluación original se necesita servir Qwen/Qwen2.5-7B-Instruct con vLLM en una GPU con VRAM suficiente para un modelo de 7 mil millones de parámetros (orientativamente 16 GB en fp16/bf16, menos con cuantización).
- GPU recomendadas para la reproducción: A100, H100 o RTX 4090; también cabe en GPUs consumer de gama alta con cuantización.
- Opciones de despliegue del modelo base: vLLM (empleado en el experimento original), llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje, por lo que no existen alternativas comparables en términos de parámetros, contexto o rendimiento. Como referencia del modelo base empleado, Qwen2.5-7B-Instruct es un transformer decoder-only de 7 mil millones de parámetros con licencia Apache 2.0 y ventana de contexto de 32 768 tokens, pero esos datos corresponden al modelo base, no a este repositorio.

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos ni configuración de inferencia.
- La licencia del repositorio no está declarada, lo que impide determinar las condiciones de uso comercial.
- Los resultados se basan en un único split de test de 125 ítems con decodificación greedy, por lo que la significación estadística es limitada.
- El repositorio tiene cero descargas y cero likes, sin evidencia de validación por parte de la comunidad.
- La evaluación depende del modelo base concreto (Qwen2.5-7B-Instruct) y de la configuración de vLLM; los resultados no son necesariamente transferibles a otros modelos.
- No se declaran sesgos, idiomas soportados ni riesgos de alucinación porque el artefacto no genera texto por sí mismo.
- El identificador del paper (arXiv 2605.23904) corresponde a una fecha futura respecto a la creación del repositorio; conviene verificar su existencia y contenido antes de citarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thikemin01/skillopt-livemath-skill
- Informe completo de la reproducción: https://huggingface.co/buckets/thikemin01/skillopt-repro
- Código de SkillOpt (Microsoft): https://github.com/microsoft/SkillOpt
- Paper de referencia: https://arxiv.org/abs/2605.23904
