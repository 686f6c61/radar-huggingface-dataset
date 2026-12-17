# wakamex/looped-lens-waka-mx

## Resumen

`wakamex/looped-lens-waka-mx` es un adaptador de interpretabilidad mecanística (un "restart map" de rango 128) desarrollado por el usuario wakamex sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo generativo independiente, sino un artefacto de investigación que se aplica en una visita intermedia concreta (v36) del grafo de cómputo de Inkling-2-Mini para estudiar si los estados residuales intermedios contienen información decodificable de la respuesta final en tareas de razonamiento multi-salto.

El trabajo investiga una pregunta concreta del reto Looped Lens Challenge de NDIF: si los adaptadores de reinicio aprendidos decodifican el estado intermedio local o, por el contrario, redirigen el cómputo posterior. La conclusión del autor es que los mapas estándar actúan como "function vectors" condicionados por familia de tarea, no como lentes, y propone un objetivo de entrenamiento con intercambio contrafactual (swap objective) que induce lectura genuina del estado donante.

Es relevante para investigadores en interpretabilidad de transformers con bucles recurrentes (looped transformers) y para quienes trabajan con arquitecturas de visitas repetidas, ya que documenta un caso de ilusión de interpretabilidad y un método de control experimental reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador afín de rango 128 (`M(h) = h + (h X) Y + z`) aplicado sobre un transformer con bucle recurrente (Inkling-2-Mini, 48 visitas) |
| Parametros totales | No disponible (rango 128 sobre dimensión residual no especificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No disponible (tamaño del repo: 0.0 GB) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` despliega 48 aplicaciones de capa ("visitas"): un preludio de 6 capas (v0-v5), tres pasadas sobre un núcleo recurrente de 12 capas (v6-v17, v18-v29, v30-v41, con reinicios de sub-bloque de 6 capas en v6, v12, v18, v24, v30 y v36) y una coda de 6 capas (v42-v47, con salida en v48). La capa física 12 aparece en v12, v24 y v36.

El adaptador investigado es un mapa de reinicio compartido de rango 128 que se aplica en la visita v36 sobre el último token del prompt (posición de lectura), sustituyendo el estado no editado `h_v` por `h'_v`; las visitas restantes se ejecutan sin edición. El checkpoint principal (`s2500`) se entrenó durante 2.500 pasos con entropía cruzada en la salida (v48) sobre prompts multi-salto sin intercambio. Un segundo checkpoint independiente (`rs20`, del equipo lcb0b) se entrenó devolviendo un tensor nuevo en lugar de modificar el estado en sitio. El autor documenta además un experimento de intervención en tiempo de entrenamiento: 600 pasos con un objetivo de intercambio contrafactual 50/50, partiendo de una edición de salida nula (pesos de salida a cero, proyección de entrada inicializada desde `s2500` y actualizada conjuntamente).

## Capacidades

- No es un modelo de propósito general: es un artefacto de interpretabilidad, no un generador de texto desplegable.
- Aplicación de ediciones controladas sobre el estado residual en una visita específica (v36) de Inkling-2-Mini.
- Evaluación de lectura de respuesta intermedia en tareas de razonamiento multi-salto (métrica Top-10 sobre el primer token de la respuesta intermedia no verbalizada).
- Controles experimentales: constante global única, media leave-one-family-out (LOFO), media family-LOO, intercambio contrafactual entre prompts y máscaras de atención post-edición (first + self, self-only).
- Entrenamiento con objetivo de intercambio contrafactual que induce lectura del estado donante.
- No dispone de tool calling, capacidades de agente, multilingüismo ni modos de razonamiento propios.

## Casos de uso

- Investigación en interpretabilidad mecanística: aplicar el mapa en v36 y comparar la precisión Top-10 frente a controles (constante global, LOFO) para determinar si un adaptador decodifica estado local o redirige atención aguas abajo.
- Auditoría de "ilusiones de interpretabilidad": replicar el experimento de intercambio contrafactual (parchear el estado editado del prompt A en el forward del prompt B) para verificar si la salida sigue al host o al donante.
- Estudio de arquitecturas con bucle recurrente: analizar los reinicios de norma en fronteras de bloque y el desvanecimiento de la coda en las 48 visitas de Inkling-2-Mini.
- Diseño de objetivos de entrenamiento alternativos: reutilizar el objetivo de intercambio 50/50 para entrenar adaptadores que lean genuinamente el estado donante en lugar de explotar atajos constantes.
- Validación de metodologías de sonda lineal: comparar la sonda Tuned Lens (0.184 en v36) con adaptadores de reinicio para calibrar qué mide cada técnica.
- Reproducción de resultados del reto NDIF Looped Lens Challenge: verificar las cifras reportadas (0.874 en dev para `s2500`, 0.757 para `rs20`) bajo cada convención de escritura.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del autor (precisión Top-10 en 515 prompts de desarrollo, visita v36):

| Control en v36 | Ours (in-place) | Independent (new-tensor) |
|---|---|---|
| Sin mapa (salida sin editar) | 0.045 | 0.045 |
| Edición propia `M(h_36(x))` | 0.874 | 0.757 |
| Constante global única `E[h'_36]` | 0.852 | 0.724 |
| Constante family-LOO | 0.938 | 0.806 |
| Intercambio contrafactual (497 pares) | 0.855 mismo / 0.706 host cruzado vs 0.054 donante | 0.758 mismo / 0.518 host cruzado vs 0.030 donante |
| Todo post-edición enmascarado (first + self / self-only) | 0.233 / 0.175 | 0.183 / 0.146 |

Otros datos reportados: sonda lineal directa (Tuned Lens) de 0.184 en v36; el entrenamiento con objetivo de intercambio durante 600 pasos reduce el atajo constante de 0.852 a 0.309 en dev e induce lectura del estado donante (0.316 dev; 0.374 en prompts no vistos, frente a 0.270 de contexto host), manteniéndose bajo atención de prompt bloqueada (0.306 dev, 0.378 no vistos frente a 0.002 host). En el conjunto de evaluación del reto, los envíos multi-mapa alcanzan 0.9375-0.9400 de precisión Top-10.

## Requisitos de hardware

- No disponible: la información proporcionada no incluye requisitos de VRAM, GPU recomendadas ni opciones de despliegue.
- El tamaño del repositorio es de 0.0 GB, lo que sugiere que los pesos del adaptador no están publicados en el repo o son de tamaño despreciable.
- Para ejecutar el adaptador es necesario cargar el modelo base `thinkingmachines/Inkling-2-Mini`, cuyos requisitos de hardware no se detallan en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Visita | Precisión Top-10 (dev) | Licencia |
|---|---|---|---|---|
| `s2500` (Ours, in-place) | Mapa de reinicio rango 128 | v36 | 0.874 | MIT |
| `rs20` (Independent, new-tensor) | Mapa de reinicio rango 128 | v36 | 0.757 | No disponible |
| Tuned Lens (sonda lineal) | Sonda lineal directa | v36 | 0.184 | No disponible |
| Constante global única | Vector constante | v36 | 0.852 | No disponible |

No se dispone de comparativas con otros modelos base de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El artefacto es un adaptador de investigación, no un modelo desplegable en producción; no genera texto de forma autónoma.
- Los mapas de reinicio estándar explotan un atajo de familia (function vectors) que infla la precisión aparente; el autor lo califica de ilusión de interpretabilidad.
- La convención de escritura (in-place vs new-tensor) cambia drásticamente el rendimiento: `s2500` cae a 0.060 si se escribe como tensor nuevo.
- El objetivo de intercambio contrafactual solo se validó durante 600 pasos y en la visita v36; el alcance y las limitaciones se remiten a la sección 7 de la model card, no incluida en la información disponible.
- No hay datos sobre sesgos, alucinación, cobertura idiomática ni restricciones de uso comercial más allá de la licencia MIT.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB; la disponibilidad efectiva de los pesos no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/wakamex/looped-lens-waka-mx
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencias citadas en los tags (arXiv): 2303.08112, 2502.05171, 2401.06102, 2607.15495, 2307.09476, 2310.15916, 1909.03368, 2507.02199, 2311.17030, 2310.15213, 2609.01924
