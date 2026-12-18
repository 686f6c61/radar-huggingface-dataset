# pa1nz/ragpatch-circuits

## Resumen

`pa1nz/ragpatch-circuits` es un repositorio de Hugging Face publicado por el usuario pa1nz que no contiene un modelo de lenguaje entrenado, sino un conjunto de artefactos de interpretabilidad mecanicista: circuitos de atribución (EAP, *edge attribution patching*) y circuitos de *integrated gradients* (IG) extraídos de un motor denominado "folded engine" del proyecto ragpatch. Los artefactos se organizan en celdas por tarea y modelo: IOI sobre GPT-2 small, IOI sobre Qwen2.5 0.5B y MCQA sobre Qwen2.5 0.5B, cada una con 100 ejemplos de entrenamiento, batch de tamaño cinco y cinco pasos de IG.

El interés del repositorio es metodológico: documenta cómo se agrupan los lotes por longitud de token y cómo los pasos de IG se pliegan en el eje de batch, lo que permite reproducir y comparar estimadores de atribución sobre modelos pequeños. No se trata de un modelo desplegable para inferencia generativa, por lo que las secciones habituales de capacidades, casos de uso y requisitos de hardware se interpretan en el contexto de análisis de circuitos y no de servicio en producción.

El repositorio tiene un tamaño de 0.0 GB según la metadata de Hugging Face, cero descargas y cero likes, y fue creado el 7 de diciembre de 2026. La licencia y los idiomas no están declarados en la información disponible. El código asociado se encuentra en el repositorio de GitHub `Cintu07/ragpatch`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo; conjunto de circuitos de interpretabilidad (EAP e IG) sobre GPT-2 small y Qwen2.5 0.5B |
| Parámetros totales | No aplica (artefactos de atribución, no pesos de modelo) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene circuitos y tablas, no pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo, sino que produce circuitos de atribución sobre modelos preentrenados. La model card indica que los circuitos provienen del "folded engine" del repositorio ragpatch, con lotes agrupados por longitud de token y los pasos de *integrated gradients* plegados en el eje de batch. Las celdas incluidas son: IOI sobre GPT-2 small, IOI sobre Qwen2.5 0.5B y MCQA sobre Qwen2.5 0.5B. Cada celda utilizó 100 ejemplos de entrenamiento con tamaño de batch cinco y cinco pasos de IG.

La carpeta `relp` contiene circuitos de la variante *relevance patching*, que la model card describe como un estimador distinto y que, según el autor, no forma parte del envío (*submission*). Las tablas de tiempos y de paridad (*timing and parity tables*) se encuentran en el repositorio de GitHub, en `docs/results.md`, y el código en `https://github.com/Cintu07/ragpatch`. No se proporcionan detalles sobre hiperparámetros adicionales, semillas, hardware de extracción ni métricas de fidelidad de los circuitos.

## Capacidades

- Extracción de circuitos de atribución mediante EAP (*edge attribution patching*) sobre GPT-2 small y Qwen2.5 0.5B.
- Extracción de circuitos mediante *integrated gradients* con pasos de IG plegados en el eje de batch.
- Evaluación en tareas IOI (*indirect object identification*) y MCQA (*multiple choice question answering*).
- Agrupación de lotes por longitud de token para reducir el relleno (*padding*) en el cálculo de atribuciones.
- Variante adicional de *relevance patching* en la carpeta `relp`, separada del envío principal.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio, porque el repositorio no contiene un modelo generativo.

## Casos de uso

- Reproducción de experimentos de interpretabilidad: el repositorio permite replicar la extracción de circuitos EAP e IG sobre GPT-2 small y Qwen2.5 0.5B con los mismos 100 ejemplos, batch cinco y cinco pasos de IG descritos en la model card.
- Comparación de estimadores de atribución: al incluir EAP, IG y la variante de *relevance patching* en `relp`, sirve para contrastar qué estimador identifica circuitos más fieles en tareas IOI y MCQA.
- Auditoría de pipelines de atribución: las tablas de paridad en `docs/results.md` permiten verificar que la implementación plegada produce resultados equivalentes a la no plegada antes de integrarla en un flujo propio.
- Investigación sobre eficiencia de cálculo de atribuciones: la agrupación por longitud de token y el plegado de pasos de IG en el eje de batch son técnicas reutilizables en otros proyectos que calculan gradientes por ejemplo.
- Docencia y formación en interpretabilidad mecanicista: los circuitos sobre GPT-2 small y Qwen2.5 0.5B son modelos pequeños y bien estudiados, adecuados para ilustrar cómo se localizan componentes responsables de una tarea concreta.
- Base para experimentos de edición o *patching* de modelos: los circuitos extraídos pueden servir como punto de partida para probar intervenciones sobre las aristas identificadas en IOI o MCQA, siempre que se valide la fidelidad de los circuitos en el repositorio de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas de tiempos y paridad en `docs/results.md` del repositorio de GitHub, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, porque el repositorio no contiene pesos de modelo desplegables.
- GPU recomendadas: no disponibles en la información proporcionada; la extracción de circuitos sobre GPT-2 small y Qwen2.5 0.5B es viable en GPU de consumo, pero no se documenta el hardware utilizado.
- Cabe en GPU de consumo: previsiblemente sí para los modelos base (GPT-2 small y Qwen2.5 0.5B), aunque el repositorio no lo confirma.
- Opciones de despliegue: no aplica (no es un modelo para servir con vLLM, llama.cpp, Ollama o TGI); el código de extracción está en GitHub.
- Latencia y throughput estimados: no disponibles; las tablas de tiempos están en `docs/results.md` del repositorio de GitHub y no se reproducen aquí.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje, sino un conjunto de artefactos de interpretabilidad, por lo que no hay comparación directa con modelos de la misma categoría. Como referencia del sustrato sobre el que se calculan los circuitos, los modelos base son GPT-2 small (124 millones de parámetros) y Qwen2.5 0.5B (0.5 mil millones de parámetros), pero no se dispone de datos comparativos de los circuitos frente a otros repositorios de circuitos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo desplegable: no debe tratarse como un checkpoint para inferencia generativa.
- La licencia no está declarada, lo que impide determinar las condiciones de uso comercial o de redistribución de los artefactos.
- Los idiomas soportados no están declarados; las tareas IOI y MCQA se evalúan sobre modelos base cuyo comportamiento multilingüe no se documenta aquí.
- Los circuitos se extrajeron con solo 100 ejemplos de entrenamiento por celda, batch cinco y cinco pasos de IG; la fidelidad y generalización de los circuitos más allá de ese conjunto no se documenta en la información disponible.
- La carpeta `relp` contiene circuitos de un estimador distinto (*relevance patching*) que el autor excluye del envío; mezclarlos con las celdas principales puede llevar a comparaciones incorrectas.
- El repositorio tiene cero descargas y cero likes y un tamaño de 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o que el repositorio es reciente; conviene verificar el contenido antes de usarlo.
- Las tablas de tiempos y paridad están fuera de Hugging Face, en `docs/results.md` del repositorio de GitHub, y no se han podido verificar en la información proporcionada.
- No se documentan sesgos, tasas de alucinación ni restricciones de contexto porque el repositorio no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/pa1nz/ragpatch-circuits
- Repositorio de código: https://github.com/Cintu07/ragpatch
- Tablas de resultados y paridad: https://github.com/Cintu07/ragpatch (ruta `docs/results.md`)
