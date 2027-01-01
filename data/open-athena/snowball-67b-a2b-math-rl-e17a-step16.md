# open-athena/Snowball-67B-A2B-Math-RL-E17a-Step16

## Resumen

Snowball-67B-A2B-Math-RL-E17a-Step16 es un checkpoint de investigacion publicado por open-athena dentro de la campana experimental Snowball, ejecutada sobre la infraestructura Marin. El modelo pertenece a una familia de tipo Mixture-of-Experts (etiqueta `grug_moe`) de 67B de parametros totales y aproximadamente 2B activos (nomenclatura A2B), entrenada especificamente con aprendizaje por refuerzo para tareas de matematicas competitivas.

Este checkpoint concreto corresponde al paso 16 del brazo E17a del experimento de math-RL. Es relevante porque documenta un estado de router con sesgo congelado y deriva cero, un detalle tecnico importante: otros repositorios de nombre similar de la campana contienen exportaciones con router mutable que colapsan en inferencia. Su utilidad practica es limitada fuera de ese contexto de investigacion.

No es una version de produccion: el propio autor advierte de que se trata de un artefacto de investigacion no evaluado de forma exhaustiva, pensado para preservar la integridad de la reproducibilidad de una fila concreta en la tabla de resultados del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `grug_moe`, campana Marin); detalle de capas no disponible |
| Parametros totales | 67B (segun nomenclatura del checkpoint; recuento no verificado) |
| Parametros activos | ~2B (segun sufijo A2B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (con `model.safetensors.index.json`, `config.json` y tokenizer) |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos (MoE) identificado con la etiqueta `grug_moe` dentro de la infraestructura de entrenamiento Marin. El nombre del checkpoint indica 67B de parametros totales y 2B activos por token, aunque el propio repositorio advierte de que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de esta cifra.

El entrenamiento se realizo con refuerzo (RL) sobre tareas de matematicas: el pipeline registrado es `reinforcement-learning`, y el checkpoint corresponde al paso 16 del brazo `E17a` del experimento rlvrmath. La innovacion tecnica destacada es la gestion del router: se congela el sesgo del router (frozen router bias) con deriva cero, lo que garantiza que el modelo no colapse en inferencia. El autor advierte explicitamente de que otros repositorios de nombre parecido (`laion/rl-snowball-*`) contienen exportaciones con router mutable que si colapsan, y no deben sustituir a este artefacto. No se dispone de informacion sobre numero de tokens de entrenamiento ni composicion del dataset.

## Capacidades

- Generacion de texto orientada a razonamiento matematico (entrenamiento RL especificamente en matematicas competitivas).
- Resolucion de problemas tipo competicion: AIME24, MATH-500 y OlympiadBench son los entornos de evaluacion registrados.
- Razonamiento multi-paso implicito en problemas de matematica (seleccionado por su rendimiento en MATH_EVALS.md).
- No hay informacion sobre soporte de tool calling ni function calling.
- No hay informacion sobre capacidades de agentes.
- No hay informacion sobre capacidades multilingues (idiomas no disponibles).
- No hay informacion sobre vision ni audio.

## Casos de uso

- Reproducibilidad de investigacion en RL para matematicas: preservar este checkpoint exacto permite reproducir la fila reportada en la tabla de resultados del experimento (paso 16, brazo E17a), junto con su archivo de evidencias.
- Analisis de dinamica de router en MoE: al mantener el sesgo del router congelado con deriva cero, sirve como referencia controlada para estudiar fallos de router en otros checkpoints de la misma campana.
- Evaluacion comparativa de metodos de RL: puede usarse como linea base frente a otros brazos o pasos del experimento Snowball midiendo AIME24, MATH-500 y OlympiadBench.
- Investigacion sobre tecnicas de cuantizacion: permite estudiar como la cuantizacion afecta a un modelo MoE de 67B con 2B activos (aunque no hay datos publicados de cuantizacion especifica).
- Estudio de sesgos en modelos de razonamiento matematico: su condicion de artefacto de investigacion permite analizar comportamientos y sesgos en tareas de competicion sin riesgo de despliegue accidental.
- Documentacion de campanas de entrenamiento: junto con el archivo de evidencias, sirve como registro reproducible de configuración, tokenizer y shards de pesos del paso 16.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| AIME24 (held-out) | 15.33 |
| MATH-500 (held-out) | 75.60 |
| OlympiadBench (held-out) | 19.67 |

Estos son los tres resultados held-out registrados para el checkpoint. El autor no aporta comparaciones numericas con otros modelos dentro de la informacion disponible, y la model card remite a `MATH_EVALS.md` en el archivo de evidencias para las caveats de evaluacion.

## Requisitos de hardware

- El repositorio avisa explicitamente de que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros no verificado (67B/A2B). Por tanto, la VRAM estimada para inferencia no esta disponible de forma fiable.
- El tamano del repositorio es de 134.2 GB, dato que puede orientar sobre el espacio de almacenamiento necesario.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (dadas las dimensiones y la advertencia del autor, no hay dato concluyente).
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E17a-Step16 | 67B totales / ~2B activos (no verificado) | no disponible | AIME24 15.33 / MATH-500 75.60 / OlympiadBench 19.67 | openmdw-1.1 | Hugging Face (open-athena) |
| Repositorios `laion/rl-snowball-*` (mencionados en la model card) | no disponible | no disponible | no disponible; exportaciones con router mutable que colapsan | no disponible | Hugging Face |

No se proporcionan datos suficientes para comparar con otros modelos de matematicas o MoE de referencia, por lo que la comparativa fuera de la campana Snowball figura como no disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card declara que no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; su uso en produccion es bajo responsabilidad del usuario.
- Dependencia critica del router: el utilidad del checkpoint depende de conservar el sesgo del router congelado con deriva cero; exportaciones con router mutable de nombre similar colapsan en inferencia y no deben sustituirlo.
- Integridad de ficheros: se deben conservar juntos `config.json`, los ficheros del tokenizer y todos los shards listados en `model.safetensors.index.json`.
- Idiomas no disponibles: no hay informacion sobre cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar uso con contextos largos con datos publicados.
- Recuento de parametros no verificado: no debe usarse 67B/A2B para dimensionar hardware de forma confiable.
- Riesgo de alucinacion y sesgos: no hay documentacion sobre este aspecto en la informacion disponible.
- Licencia openmdw-1.1: es necesario revisar sus condiciones para uso comercial, ya que los detalles no estan incluidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E17a-Step16
- Issue del experimento Marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencias (dataset): https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
