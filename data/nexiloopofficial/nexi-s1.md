# nexiloopofficial/nexi-s1

## Resumen

NEXI-S1 es un modelo de decisiones tipadas desarrollado por nexiloopofficial: un scorer de atención sobre opciones que, dado un objetivo y K acciones candidatas tipadas, puntúa cada candidato y puede abstenerse cuando el objetivo queda fuera de la distribución de entrenamiento. Se trata de un transformer encoder-only de unos 1,14 millones de parámetros, con vocabulario hash de 4096 palabras y sin dependencia de tokenizer, pensado para ejecutarse en tiempo real sobre CPU.

Su función principal es sustituir heurísticos simples de solapamiento léxico en bucles de control de agentes informáticos (computer-use agents, CUA) y delegar decisiones por paso a un modelo local de 2 ms por forward pass, en lugar de consultar un LLM multimodolar en la nube con latencias de varios segundos por paso. El repositorio y la model card describen dos versiones: una v1 centrada en episodios de navegador y una v2 (2026-12-27) que añade 16 episodios de control de aplicaciones de escritorio (menús, diálogos, selectores de ficheros, pestañas, scroll/zoom, renombrar, papelera, imprimir, undo y portapapeles), así como filas de abstención más difíciles.

Es relevante ahora porque los agentes de escritorio y navegador requieren decidir cientos de acciones por tarea, y la latencia del decisor condiciona el coste y la viabilidad de bucles cerrados. NEXI-S1 demuestra que un clasificador muy pequeño, entrenado sobre distribución sintética, puede alcanzar una precisión de elección y una precisión/recall de abstención cercanas al 100 % en dicha distribución con coste computacional despreciable, aunque el propio autor advierte de que dicha métrica no constituye una comparación justa con APIs de decisión de frontera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (scorer de atención sobre opciones) |
| Parámetros totales | 1.136.002 (v1) / ~1,14 M (v2) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en PyTorch `.pt`; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (vocabulario hash de 4096 palabras, sin tokenizer) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`s1_v1.pt`, `s1_v2.pt`); los pesos no se distribuyen en git y se regeneran con los scripts de entrenamiento del repositorio |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only que recibe un objetivo textual y un conjunto de K acciones candidatas tipadas (por ejemplo, `{"id": "b1", "action": "click", "label": "Log in button"}`) y produce una distribución de probabilidad sobre los candidatos más una probabilidad de abstención. En lugar de un tokenizer BPE o SentencePiece, utiliza un vocabulario hash de 4096 palabras, lo que elimina dependencias externas y simplifica el despliegue. La API expuesta devuelve un diccionario con `choice`, `probs`, `abstain_prob` y `abstained`, lo que facilita integrar la abstención como una rama explícita del planificador.

El entrenamiento es enteramente sintético y separable según la model card. La v1 se entrenó aproximadamente 33 minutos sobre 8 núcleos de CPU; la v2 se entrenó en 72 segundos sobre 8 núcleos de CPU, incorporando los episodios de navegador de la v1 más 16 episodios de control de aplicaciones de escritorio y filas adicionales de abstención con objetivos no servibles. La model card no detalla si hubo RLHF, DPO ni otras fases de ajuste; no hay información sobre composición exacta del dataset, número de tokens de entrenamiento ni regularizadores aplicados. El autor reconoce explícitamente que la distribución es sintética y separable y que los resultados al 100 % en held-out son válidos solo dentro de esa distribución.

## Capacidades

- Puntuación de acciones candidatas tipadas: dada una meta y K candidatos, ordena y selecciona la opción más probable.
- Abstención ante objetivos fuera de la distribución (OOD), con precisión y recall medidos de 1,0 en v1 y v2.
- Decisiones de control de aplicaciones de escritorio en v2 (menús, diálogos, selectores de ficheros, pestañas, scroll/zoom, renombrar, papelera, imprimir, undo, portapapeles).
- Decisiones de control de navegador (heredadas de v1).
- Inferencia en CPU en tiempo real: 2,10 ms de media y 2,28 ms en p95 en forward pass con batch 1 (v2).
- Integración como componente de un bucle de agente CUA con latencia de decisión por debajo de 300 ms en el bucle completo.
- Sin capacidad de generación de texto libre, razonamiento abierto, código, matemáticas, visión ni audio documentada.
- Sin soporte documentado de tool calling ni de agentes multi-paso fuera de su papel como scorer dentro de un bucle externo.
- Soporte multilingüe no disponible (vocabulario hash de 4096 palabras).

## Casos de uso

- Agentes de escritorio locales: NEXI-S1 v2 se emplea como decisor por paso sobre el árbol de accesibilidad (AX) de una aplicación de escritorio, seleccionando entre acciones candidatas como pulsar un menú, activar un diálogo o rellenar un campo, con latencia de 2 ms por forward pass, lo que reduce la dependencia de APIs en la nube durante el bucle.
- Automatización de tareas repetitivas de ofimática: el modelo puntúa acciones como renombrar un fichero, enviarlo a la papelera, imprimir o deshacer, a partir de una descripción textual de la meta y de la lista de acciones disponibles, integrándose en scripts que ya recogen el AX-tree de la plataforma.
- Agentes de navegación sobre DOM: sobre las tareas heredadas de la v1, el scorer elige entre botones, enlaces y campos candidatos extraídos del árbol de accesibilidad, con precisión de elección de 1,0000 en held-out n=1000.
- Abstención segura en planificadores: cuando el objetivo no corresponde a ninguna acción útil de la pantalla actual, NEXI-S1 devuelve `abstained=True` con precisión y recall de 1,0 en la distribución medida, lo que permite escalar la decisión a un LLM de frontera o pedir aclaración al usuario en lugar de elegir arbitrariamente.
- Control de paneles de administración con acciones tipadas: cualquier flujo en el que el sistema pueda enumerar K candidatos con `action` y `label` (aprobar solicitudes, cambiar de pestaña, exportar datos) puede beneficiarse del scorer como capa de bajo coste.
- Evaluación y benchmarking de buclas CUA: la model card referencia el benchmark `nexi-cua/bench_cua.py` con 12 tareas DOM, donde S1 obtiene 75 % frente al 67 % del baseline heurístico de solapamiento léxico, y gana las tres tareas de paráfrasis; es utilizable como baseline reproductible para investigadores que comparen decisores locales.
- Filtrado previo de acciones en robots o interfaces: en entornos con acciones discretas y bien tipadas (tabs, menús, operaciones de fichero) el modelo puede cribar rápidamente un conjunto grande de candidatos antes de pasar a una verificación más costosa.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor, medidos el 2026-11-24 y el 2026-12-27 sobre conjunto held-out con semilla disjunta (n=1000 para v1 y n=1350 para v2).

| Métrica | v1 | v2 |
|---|---|---|
| Parámetros | 1.136.002 | ~1.136.002 |
| `choice_accuracy` | 1,0000 | 0,9972 |
| Precisión de abstención | 1,0 | 1,0 |
| Recall de abstención | 1,0 | 1,0 |
| ECE | 0,0232 | 0,0427 |
| Latencia de inferencia (batch 1) | no medida | 2,10 ms media / 2,28 ms p95 |
| Latencia de decisión en bucle CUA | ~300 ms | no disponible |
| Tiempo de entrenamiento (8 CPU) | ~33 min | 72 s |

Benchmark downstream `nexi-cua/bench_cua.py`, 12 tareas DOM: NEXI-S1 75 % frente al baseline heurístico de solapamiento léxico 67 %; S1 gana las tres tareas de paráfrasis y falla tres tareas registradas en `nexi-cua/results/s1_bench.json`. No se han publicado comparativas numéricas con Jev, TypeSafe ni APIs de decisión de frontera; la model card indica explícitamente que esos números no equivalen a dichas comparaciones.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el modelo tiene 1,14 M de parámetros y la model card reporta 2,10 ms medios por forward pass con batch 1; cabe en cualquier portátil moderno con varios núcleos.
- No requiere GPU dedicada; A100, H100 o RTX 4090 no aplican como requisito, y el autor no reporta configuraciones GPU.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ); el formato es PyTorch `.pt` y la carga se hace con `torch.load(..., map_location="cpu", weights_only=True)`.
- No hay integraciones documentadas con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- En bucle completo, la latencia de decisión en un bucle CUA es de en torno a 300 ms; el autor advierte de que el coste dominante es la recolección del árbol AX (decenas de milisegundos por plataforma) más la actuación, no el forward pass.
- Tiempo de entrenamiento reproducible: ~33 min (v1) y ~72 s (v2) sobre 8 núcleos de CPU.
- No se dispone de mediciones de throughput con batch > 1 ni de latencia bajo carga concurrente.

## Comparativa con modelos similares

No se dispone de resultados de benchmark públicos que permitan comparar NEXI-S1 numéricamente con otras alternativas de decisor local. La model card menciona Jev, TypeSafe y APIs de decisión de frontera como referencia, pero explícitamente aclara que el held-out al 100 % no prueba paridad con ellos y que sería necesario un benchmark público de decisiones o una evaluación OSWorld propia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI-S1 | 1,14 M | no disponible | choice_accuracy 0,9972 (v2), abstain 1,0/1,0, ECE 0,0427 | Apache 2.0 | Hugging Face (pesos no en git, se regeneran) |
| Baselines heurísticos (`nexi-cua/bench_cua.py`) | — | no aplica | 67 % en 12 tareas DOM | — | en el mismo repositorio |
| Jev / TypeSafe | no disponible | no disponible | no disponible | no disponible | no disponible |
| LLMs de frontera con computer use | no disponible | no disponible | no disponible | no disponible | APIs comerciales |

## Limitaciones y advertencias

- Distribución de entrenamiento sintética y separable: el 100 % de acierto en held-out es válido solo sobre esa distribución y no debe interpretarse como rendimiento en tareas reales de escritorio o navegador.
- La precisión de elección baja ligeramente entre v1 y v2 (1,0000 → 0,9972) y la calibración empeora (ECE 0,0232 → 0,0427) al añadir tareas de escritorio y abstenciones más difíciles; conviene recalibrar si se despliega en producción.
- Los pesos no están incluidos en el repositorio: para usar el modelo es obligatorio ejecutar los scripts de entrenamiento del código del autor con la semilla y los datos correspondientes, sin garantía de reproducibilidad exacta.
- No hay información sobre número de tokens de entrenamiento, composición del dataset, ni procedimientos de seguridad como RLHF o DPO.
- El soporte de idiomas no está documentado; el vocabulario hash de 4096 palabras puede degradar el comportamiento ante entradas no inglesas o ante vocabulario fuera del rango hash esperado.
- No soporta generación de texto libre, tool calling ni razonamiento abierto; solo puntúa accioness candidatas predefinidas.
- La latencia real de un bucle agente no es la de 2 ms del forward pass, sino la latencia de recolección del AX-tree y de la actuación, que depende de la plataforma y puede ser de decenas de milisegundos o más.
- Licencia Apache 2.0: permite uso comercial y modificación, pero la ausencia de documentación de sesgos y de comportamiento fuera de distribución traslada al integrador la carga de evaluar riesgos.
- Con 0 descargas y 0 likes en el repositorio al momento de la consulta, el modelo no cuenta con validación externa publicada.
- No se ha validado frente a OSWorld ni frente a benchmarks públicos estándar; el autor mismo indica que la evaluación queda pendiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nexiloopofficial/nexi-s1
- Referencias internas citadas en la model card: `s1/model.py` (clase `S1`), `s1/data_v2.py`, `s1/train_v2.py`, `s1_v1.pt`, `s1_v2.pt`, `nexi-cua/bench_cua.py`, `nexi-cua/results/s1_bench.json`, `docs/GLIDE-CUA-PLAN.md`
