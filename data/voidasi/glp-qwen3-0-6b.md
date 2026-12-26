# VOIDASI/glp-qwen3-0.6b

## Resumen

`VOIDASI/glp-qwen3-0.6b` no es un modelo de lenguaje: es un vector de direccionamiento en tiempo de ejecucion (runtime steering) en formato GLP (GGUF Layer Projection) asociado al modelo base `Qwen/Qwen3-0.6B` de Alibaba. El repositorio no contiene pesos del modelo, sino un vector de proyeccion de capas que se aplica sobre el residual stream de las capas 1 a 27 del modelo base para modificar su comportamiento sin reentrenarlo ni cuantizarlo.

El mecanismo es una intervencion de activaciones: en cada capa listada se aplica `h <- h - alpha * (h . d) d`, proyectando la representacion residual sobre la direccion `d` del vector con un factor `alpha` configurable (por defecto 1.0). El vector ocupa unos pocos cientos de KB (rango 1, anchura 1024) y solo afecta al modelo mientras esta cargado en el servidor de inferencia.

Su relevancia es metodologica: demuestra un flujo de trabajo de edicion de comportamiento en inferencia (weightless steering) compatible con un modelo de 0.6B, con verificacion de integridad via SHA-256 y un contrato de especificacion versionado (spec version 1). Es un artefacto experimental con 0 descargas y 1 like en el momento de la consulta, por lo que su evaluacion independiente es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de steering GLP (GGUF Layer Projection) sobre Qwen/Qwen3-0.6B; no es un transformer ni un MoE |
| Parametros totales | No aplica (el artefacto no contiene pesos; el modelo base Qwen3-0.6B tiene ~0.6 mil millones). Metadatos del Hub: 27.648 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en el repositorio; heredada del modelo base Qwen3-0.6B |
| Tipos de cuantizacion | No aplica al vector; el formato es GGUF (proyeccion de capas, no cuantizacion de pesos) |
| Idiomas soportados | No disponible (depende del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (GLP vector; no contiene pesos del modelo) |

Datos del contrato GLP del autor:

| Campo | Valor |
|---|---|
| Modelo base | Qwen/Qwen3-0.6B |
| Revision base | unpinned |
| Modo | project |
| Punto de enganche | residual_stream_post_layer |
| Version de especificacion | 1 |
| Capas | 1..27 (27 capas) |
| Rango | 1 |
| Anchura | 1024 |
| Alpha por defecto | 1.0 |
| SHA-256 | 06ee332ebb1d4140678a32ff33bd15bfa5a61edfcb4dceb4d0534c409dde5d2c |

## Arquitectura y entrenamiento

El artefacto es un vector de steering de rango 1 y anchura 1024 definido sobre el residual stream posterior a cada capa (hook `residual_stream_post_layer`) de las 27 capas de Qwen3-0.6B. La aplicacion es una proyeccion ortogonal desplazada con signo negativo y factor `alpha`: `h <- h - alpha * (h . d) d`. El modo declarado es `project`, y la especificacion se versiona como `v1`.

No se documenta en el repositorio el procedimiento de obtencion del vector: no hay informacion sobre dataset, metodo de extraccion (por ejemplo, diferencias de activaciones entre pares contrastivos, fine-tuning de direccion o aprendizaje supervisado de la direccion), numero de tokens, ni si hubo etapas de RLHF o DPO. El autor tampoco publica la evaluacion emparejada mencionada en el README ("Review the provenance and the paired evaluation before serving it"), por lo que no hay evidencia reproducible del efecto buscado ni de posibles efectos colaterales.

Una innovacion practica destacable es el desacoplamiento total entre artefacto de comportamiento y pesos: el vector pesa unos cientos de KB, se valida con SHA-256 y se carga por variable de entorno (`WEIGHTLESS_STEER_PATH`) en el servidor de inferencia, con un adaptador vLLM o un servidor generico `deploy/glp-universal/serve.py` para arquitecturas sin adaptador. Esto permite activar y desactivar el comportamiento sin redistribuir el checkpoint base.

## Capacidades

- Redireccion de comportamiento en tiempo de inferencia sobre Qwen3-0.6B, sin reentrenamiento: la direccion del residual stream se modifica capa a capa segun el vector.
- Aplicacion selectiva a 27 capas del modelo base, con control fino mediante el parametro `alpha` (1.0 por defecto).
- Carga y descarga dinamica por variable de entorno, lo que permite comparar el modelo con y sin steering en la misma instancia.
- Verificacion de integridad del artefacto mediante SHA-256 y un contrato de especificacion versionado.
- Generacion de texto, razonamiento, codigo, matematicas, tool calling o multilingue: **no verificables a partir del repositorio**; el modelo base Qwen3-0.6B aporta esas capacidades, pero el autor no documenta que el vector las preserve ni que las mejore.
- No aplica: no es un modelo, no tiene modo de pensamiento propio, vision ni audio.
- No se indica soporte de function calling ni de agentes por parte del artefacto GLP.

## Casos de uso

- **Investigacion en interpretabilidad y steering:** aplicar el vector sobre un servidor vLLM de Qwen3-0.6B y comparar activaciones y salidas con y sin `WEIGHTLESS_STEER_PATH`, para medir el efecto de una proyeccion de rango 1 en 27 capas. El reducido tamano del modelo base permite ejecutar experimentos de barrido de `alpha` en GPU consumer.
- **Ajuste de estilo o registro en un pipeline existente:** cargar el vector en `serve.sh` para producir respuestas con un registro distinto sin tocar el checkpoint base; al ser un fichero de cientos de KB, se puede versionar y desplegar con el mismo pipeline de artefactos que la configuracion.
- **Pruebas de robustez de codigo de inferencia:** usar el vector como carga controlada para validar rutas de hook (`residual_stream_post_layer`, capas 1..27) de adaptadores vLLM o del servidor `deploy/glp-universal/serve.py`, comprobando que la inyeccion de activaciones no rompe las salidas.
- **Validacion de formato GLP:** herramienta `voidai glp validate glp-qwen3-0.6b.gguf` para integrar en CI y verificar SHA-256, numero de capas y anchura antes de servir; util para equipos que adopten el formato como estandar de artefactos de steering.
- **Experimentos educativos sobre edicion de activaciones:** con Qwen3-0.6B en una GPU consumer se puede ilustrar el efecto de una proyeccion `h <- h - alpha (h . d) d` sobre logits y logprobs sin coste de entrenamiento.
- **Desarrollo de adaptadores GLP para nuevas arquitecturas:** el repo remite a `deploy/glp-universal/serve.py` para arquitecturas sin adaptador vLLM, por lo que sirve como caso de prueba para implementar el soporte del contrato version 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluacion emparejada (con y sin vector) sobre MMLU, HumanEval, GSM8K u otras tareas, ni datos de latencia o throughput. Cualquier comparacion numerica de rendimiento del modelo base debe consultarse en la model card de `Qwen/Qwen3-0.6B`, no en este artefacto.

## Requisitos de hardware

- VRAM: el vector GLP es de unos cientos de KB y se aloja en memoria del proceso; los requisitos de VRAM vienen integramente del modelo base Qwen3-0.6B, no del artefacto. El modelo base, con ~0.6B parametros, cabe holgadamente en GPU consumer de 8-16 GB en precision completa y en 4-8 GB en cuantizaciones de 4-8 bits.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060/4060 8 GB, RTX 4070, RTX 4090) sirve para el modelo base; A100/H100 no aportan ventaja a esta escala salvo por concurrencia en servidor.
- Cabe en consumer GPU: si, al depender solo del modelo base.
- Despliegue: adaptador vLLM con carga por `WEIGHTLESS_STEER_PATH=glp-qwen3-0.6b.gguf deploy/production-8b/serve.sh`; `deploy/glp-universal/serve.py` para arquitecturas sin adaptador; `voidai glp validate` para verificacion previa del fichero.
- Latencia y throughput: no disponibles; el coste adicional del vector es una proyeccion de rango 1 por capa y por token, despreciable frente al coste de la atencion, pero sin mediciones publicadas.

## Comparativa con modelos similares

| Criterio | glp-qwen3-0.6b (VOIDASI) | Qwen3-0.6B (Alibaba) | Qwen3-0.6B + LoRA | Vectores de estilo tipo CAI/steering |
|---|---|---|---|---|
| Tipo | Vector de steering GLP, sin pesos | Checkpoint completo | Adaptador de pesos | Vector de activaciones generico |
| Parametros | 0 (artefacto); Hub: 27.648 | ~0.6B | LoRA tipico: millones | No disponible |
| Contexto | El del modelo base | El del modelo base | El del modelo base | El del modelo base |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | variable |
| Formato | GGUF (GLP, spec v1) | safetensors / GGUF | safetensors | no disponible |
| Flujo de despliegue | vLLM adaptado + `WEIGHTLESS_STEER_PATH` | vLLM, llama.cpp, Ollama | PEFT/vLLM | depende del framework |
| Evaluacion publicada | No disponible | Si, en su model card | Habitual en repos populares | escasa |

La comparacion relevante es con el modelo base sin modificar: el vector solo se diferencia por el hook de activacion. Frente a un LoRA, el vector no modifica pesos y es otro orden de magnitud menos pesado, pero no hay datos para comparar eficacia.

## Limitaciones y advertencias

- **No es un modelo:** no debe registrarse como checkpoint, no se puede servir sin Qwen3-0.6B y no funciona con otros modelos base (el contrato fija `base_model: Qwen/Qwen3-0.6B` y 27 capas de anchura 1024).
- **Revision base sin fijar (`unpinned`):** si los pesos de Qwen3-0.6B se actualizan, la direccion `d` puede dejar de corresponder a las activaciones reales y el efecto del vector volverse impredecible. Convendria fijar una revision concreta.
- **Sin evaluacion emparejada publicada:** no hay evidencia de que el vector produzca el comportamiento pretendido ni de que no degrade calidad, coherencia o seguridad. El propio README pide revisar la procedencia y la evaluacion antes de servir, lo que sugiere un estado experimental.
- **Riesgo de alucinacion y sesgos:** desconocido; no se caracteriza el efecto del vector sobre tasas de alucinacion ni sobre sesgos. El steering puede amplificar sesgos preexistentes del modelo base.
- **Sensibilidad a `alpha`:** valores altos de un factor de proyeccion sobre 27 capas pueden colapsar la representacion residual; no hay rangos seguros documentados.
- **Idiomas y contexto:** no especificados para el artefacto; heredados del modelo base y no evaluados con el vector activo.
- **Licencia:** Apache-2.0 permite uso comercial del artefacto, pero hay que verificar tambien la licencia del modelo base y la obligacion de atribucion.
- **Madurez y comunidad:** 0 descargas y 1 like en el momento de la consulta; no hay issues, paper ni benchmark asociados. Adecuado para experimentacion, no para produccion sin evaluacion propia.
- **Compatibilidad de despliegue:** fuera de vLLM con adaptador o `deploy/glp-universal/serve.py`, no hay soporte documentado en llama.cpp, Ollama o TGI nativos para este formato.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VOIDASI/glp-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
