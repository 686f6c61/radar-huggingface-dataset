# yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fobv-epoch1

## Resumen

PEAR-LIBERO-objrel-L48-swap-Fobv-epoch1 es un checkpoint de investigacion de robotica publicado por el usuario yyuanuw en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) en bf16 del modelo mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo base de 27.356.728.560 parametros construido sobre la familia Qwen3.5 (segun las etiquetas del repositorio) y orientado a tareas de robotica manipulativa en el conjunto de benchmarks LIBERO.

El modelo incorpora una cabeza de prediccion de relaciones entre objetos en la capa 48 y una perdida de acciones (RS action loss) entrenada sobre un subconjunto seleccionado de filas de eventos de fallo (12.578 filas, F_obv). El objetivo cientifico declarado es la obtencion de negativos off-policy mediante aprendizaje de observacion de relaciones entre objetos, dentro del marco PEAR aplicado a LIBERO.

Es relevante ahora por su caracter experimental: forma parte de un par de checkpoints (junto a PEAR-LIBERO-objrel-L48-swap-Fsur-epoch1) disenados como test de intercambio (swap test) para comparar subconjuntos de datos de fallo emparejados por tamano de bin y suite. No obstante, el repositorio no incluye las etiquetas de razonamiento estandar ni una model card completa con licencia, idiomas o benchmarks, por lo que su uso en produccion no es recomendable sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5`) con cabeza de prediccion de relaciones entre objetos en la capa 48 |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 nativo (checkpoint en bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un backbone de la familia Qwen3.5 con 27,36 B de parametros, sobre el que se realiza un ajuste fino completo en precision bf16. Sobre la arquitectura base se anade una cabeza especifica de prediccion de relaciones entre objetos situada en la capa 48, asi como una perdida de acciones (RS action loss), lo que vincula la salida del modelo tanto con la prediccion de acciones robotica como con la observacion de relaciones entre objetos del entorno.

El entrenamiento es un SFT offline con learning rate 1.67e-6, batch size 32 y semilla 1234, realizado durante 1 epoca sobre 12.719 rollouts propios (de los cuales 2.815 son exitosos). El subconjunto empleado en esta variante, F_obv, consta de 12.578 filas de eventos de fallo consideradas "obvias" por el modelo de relaciones entre objetos (rango de sorpresa condicional <= 0.3), emparejadas por tamano de bin y suite con el subconjunto F_sur de la variante hermana. Se declara explicitamente que no se usaron datos de LIBERO-Plus ni LIBERO-PRO durante el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento general heredados del backbone Qwen3.5 (27,36 B).
- Prediccion de acciones robotica en tareas LIBERO (RS action loss).
- Prediccion de relaciones entre objetos mediante la cabeza dedicada en la capa 48.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan modos de razonamiento, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje off-policy para robotica: el checkpoint sirve como pieza en el diseno experimental PEAR sobre LIBERO para generar y analizar negativos off-policy a partir de rollouts fallidos.
- Test de intercambio (swap test) de subconjuntos de datos de fallo: al estar emparejado con Fsur-epoch1, permite comparar el efecto de conjuntos F_obv frente a F_sur manteniendo el tamano de bin y la suite constantes.
- Analisis de la sorpresa condicional del modelo de relaciones entre objetos: util para estudiar que eventos de fallo resultan "obvios" (rango <= 0.3) frente a los sutiles.
- Evaluacion de cabezas auxiliares en capas intermedias: sirve como caso de estudio para el diseno de cabezas de prediccion en la capa 48 del backbone.
- Reproduccion de experimentos de ajuste fino completo sobre Qwen3.5 de 27 B: aporta una receta concreta (lr 1.67e-6, batch 32, semilla 1234, 1 epoca) sobre 12.719 rollouts.
- Generacion de lineas base para comparar politicas de robotica en LIBERO: util como referencia experimental para nuevos metodos que reutilicen rollouts fallidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54,7 GB solo de pesos (coincide con el tamano del repositorio), mas memoria para el contexto y las activaciones; no disponible una cifra oficial.
- GPU recomendadas: GPU de 80 GB (A100, H100, H200) para cargar los pesos completos en bf16; configuraciones multi-GPU como alternativa.
- Cabe en GPU de consumo: no en su forma nativa bf16. Las cuantizaciones a 8 o 4 bits (no documentadas por el autor) podrian aproximarse a rangos de 27 GB / 14 GB, fuera de la mayoria de GPUs de consumo; no disponible una verificacion oficial.
- Opciones de despliegue: no disponible; el autor no documenta vLLM, llama.cpp, Ollama ni TGI. Al ser safetensors bf16, seria necesario convertirlo o cuantizarlo para esos entornos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-swap-Fobv-epoch1 | 27,36 B | no disponible | no disponible | research checkpoint |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (base) | ~27 B | no disponible | no disponible | publicado en Hub |
| PEAR-LIBERO-objrel-L48-swap-Fsur-epoch1 (hermano) | ~27 B | no disponible | no disponible | research checkpoint |

No disponible informacion de otros modelos comparables de la misma tarea (LIBERO) en los datos proporcionados.

## Limitaciones y advertencias

- Es un checkpoint de investigacion (research checkpoint); no se declara apto para uso en produccion.
- Licencia no disponible: no se puede confirmar su uso comercial.
- Idiomas no disponibles: no se documentan capacidades multilingues.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Longitud de contexto no publicada: limita su integracion en aplicaciones de contexto largo.
- Entrenado unicamente sobre 12.719 rollouts propios (2.815 exitosos) y sin LIBERO-Plus/PRO: riesgo de sobreajuste y de generalizacion limitada a otras suites.
- El par Fobv/Fsur esta disenado para un test controlado; usarlo fuera de ese marco puede llevar a conclusiones erroneas.
- No hay evidencia publicada de benchmarks ni comparativas de rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y las fechas de creacion y actualizacion son del mismo dia, lo que sugiere un checkpoint recien publicado y no validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fobv-epoch1
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Checkpoint hermano (mencionado en la model card): PEAR-LIBERO-objrel-L48-swap-Fsur-epoch1 (sin URL proporcionada)
