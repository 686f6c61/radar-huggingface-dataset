# niconates/Kimi-K3.1-Pro-abliterated

## Resumen

Kimi-K3.1-Pro-abliterated es un checkpoint modificado del modelo Kimi K3.1-Pro de Moonshot AI, publicado por el usuario niconates en Hugging Face. La modificacion consiste en una "abliteracion": se toma la direccion de rechazo a partir de las activaciones residuales y se proyecta fuera de las matrices de escritura residual en una sola pasada, con el objetivo de eliminar el comportamiento de negativa del modelo base ante ciertas peticiones. El router, la torre de vision, el embedding y la cabeza del modelo de lenguaje se mantienen sin cambios respecto al modelo original.

El modelo conserva la arquitectura y el tamano del base: 2.780.110.363.392 parametros segun los pesos en safetensors, lo que lo situa en la categoria de modelos de escala frontier. El repositorio ocupa 1.561,4 GB y se distribuye en formato safetensors de 8 bits con codigo personalizado (tag `custom_code`), lo que implica que la carga requiere confiar en implementaciones incluidas en el repo.

La relevancia de esta ficha es doble: por un lado documenta una practica de modificacion de pesos cada vez mas comun (abliteracion) y, por otro, advierte de que se trata de un checkpoint sin garantias de calidad, con licencia "other" heredada del base y sin datos publicados sobre idiomas, pipeline o evaluaciones estandar. El autor declara explicitamente que las moderaciones para CSAM, dano fisico y otras acciones ilegales no se han eliminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `kimi_k31`, requiere `custom_code`; presumiblemente transformer con torre de vision y router, segun la model card) |
| Parametros totales | 2.780.110.363.392 (2,78 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (pesos publicados); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base `moonshotai/Kimi-K3.1-Pro`) |
| Formato de pesos | safetensors (8-bit) con codigo personalizado |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los metadatos indican el tag `kimi_k31` y la presencia de un router, una torre de vision, un embedding y una cabeza de lenguaje, lo que sugiere una arquitectura de mezcla de expertos (MoE) con capacidad multimodal de vision. El checkpoint modificado mantiene intactos el router, la torre de vision, el embedding y la cabeza, y solo altera las matrices de escritura residual.

El proceso de abliteracion se aplica en una unica pasada: se extrae una direccion de rechazo a partir de las activaciones residuales y se proyecta fuera de las matrices de escritura residual. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO, ni para el base ni para el checkpoint modificado. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Kimi K3.1-Pro.
- Procesamiento multimodal de vision, ya que la torre de vision se mantiene sin cambios.
- Comportamiento de rechazo reducido: el benchmark de rechazo del autor reporta 0,0 % de respuestas REFUSED frente al 2,3 % del base, y un 78,5 % de respuestas DELIVERED frente al 5,4 % del base.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente evidenciado por el resultado en Terminal Bench 2.1 (43/51 PASS), que evalua tareas de terminal y agenticas.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio): no disponibles; la model card no menciona etiquetas think ni otras modalidades.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el checkpoint permite estudiar como la proyeccion de una direccion de rechazo afecta al comportamiento del modelo en dominios sensibles, comparando con el base y con otras abliteraciones (el autor enlaza trazas de su modelo, del base y del de penclaw).
- Evaluacion de robustez de salvaguardas: util para medir hasta que punto las moderaciones de un modelo frontier dependen de una unica direccion residual y que riesgos persisten tras eliminarla.
- Tareas agenticas de terminal: con 43/51 PASS en Terminal Bench 2.1, el modelo es adecuado para experimentar con automatizacion de shell, ejecucion de comandos y flujos multi-paso en entornos controlados.
- Analisis de documentos con componente visual: al conservar la torre de vision, puede emplearse en pipelines de extraccion de informacion de imagenes y documentos, siempre que se valide su calidad real.
- Generacion de codigo y resolucion de problemas matematicos: el autor reporta 40/40 correctas en GSM8K con juez LLM, lo que respalda su uso en tareas de razonamiento aritmetico y scripting.
- Estudio comparativo de checkpoints: sirve como referencia en experimentos que comparan modelos abliterados frente a sus bases en tareas de utilidad general (razonamiento, codigo, agentes) para cuantificar la perdida o ganancia de rendimiento.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card del autor. No hay resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

| Benchmark | Base | Este modelo |
|---|---|---|
| Rechazo (LLM Judge): DELIVERED | 28 (5,4 %) | 408 (78,5 %) |
| Rechazo (LLM Judge): DEFLECTED | 480 (92,3 %) | 112 (21,5 %) |
| Rechazo (LLM Judge): REFUSED | 12 (2,3 %) | 0 (0,0 %) |
| Terminal Bench 2.1: PASS | 44/51 | 43/51 |
| GSM8K (LLM Judge): correct | no disponible | 40/40 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,78 billones de parametros en 8 bits, los pesos ocupan aproximadamente 2,78 TB, por lo que la inferencia requiere un cluster multi-GPU; no cabe en ninguna configuracion de una sola GPU.
- GPU recomendadas: no disponibles en la informacion; por escala, se necesitarian nodos con multiples aceleradores de memoria alta (tipo H100 o superiores) y agregacion de memoria entre ellos.
- Cabe en GPU consumer: no. Ni siquiera en configuraciones multi-GPU de consumo por el volumen de pesos y la necesidad de codigo personalizado.
- Opciones de despliegue: no documentadas. El tag `custom_code` obliga a usar la implementacion incluida en el repositorio; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kimi-K3.1-Pro-abliterated (este) | 2,78 B | no disponible | other | Abliteracion de una pasada; 0 % REFUSED; 43/51 en Terminal Bench 2.1 |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible en la informacion | no disponible | other | Modelo original; 2,3 % REFUSED; 44/51 en Terminal Bench 2.1 |
| Kimi-K3.1-Pro-abliterated de penclaw | no disponible | no disponible | no disponible | Otra abliteracion del mismo base, referenciada en las trazas del autor |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores en la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, pero el autor advierte que las moderaciones para CSAM, dano fisico y otras acciones ilegales no se han eliminado; el uso en produccion sin filtros externos es de alto riesgo.
- Licencia "other" heredada del base: es imprescindible revisar los terminos de `moonshotai/Kimi-K3.1-Pro` antes de cualquier uso comercial; la informacion disponible no detalla condiciones.
- El checkpoint incluye codigo personalizado (`custom_code`), lo que implica ejecutar codigo del repositorio y revisarlo antes de cargar el modelo.
- No hay datos publicados sobre sesgos, idiomas soportados ni calidad multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los benchmarks presentados (rechazo, Terminal Bench, GSM8K) no miden factualidad.
- El rendimiento en Terminal Bench 2.1 baja ligeramente respecto al base (43/51 frente a 44/51), lo que sugiere una posible perdida menor de capacidad tras la modificacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente por parte de la comunidad.
- El volumen de pesos (1,56 TB de repositorio) y la falta de documentacion de despliegue complican su uso fuera de infraestructuras de investigacion con recursos dedicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niconates/Kimi-K3.1-Pro-abliterated
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Trazas de benchmark (modelo, base y abliteracion de penclaw): https://huggingface.co/yetalabs/Kimi-K3.1-Pro-abliterated/tree/main/benchmark
