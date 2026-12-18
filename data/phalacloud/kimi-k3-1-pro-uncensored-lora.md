# PhalaCloud/Kimi-K3.1-Pro-Uncensored-LoRA

## Resumen

Kimi-K3.1-Pro-Uncensored-LoRA es un adaptador LoRA de rango 1 publicado por PhalaCloud sobre el modelo base `moonshotai/Kimi-K3.1-Pro` de Moonshot AI. Su proposito es reducir la tasa de rechazos (refusals) en ingles y chino manteniendo activo el modo de razonamiento del modelo base. No es un modelo completo: es un adaptador PEFT de 5,4 MB que se sirve sin fusionar sobre los pesos oficiales y se selecciona por peticion, de modo que un mismo motor puede atender tanto al modelo base como a esta variante.

El adaptador se construye mediante una tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) estimada sobre el propio Kimi K3.1 Pro con prompts daninos e inofensivos bilingues, proyectando la direccion resultante en las capas 48-84 con fuerza 2,0 y rango 1. No se emplea fine-tuning. Los modulos objetivo son `attn_out` y `ffn_out` (salida de atencion y salida combinada del feed-forward MoE de cada capa).

Es relevante ahora porque demuestra un enfoque quirurgico y de bajo coste (5,4 MB, rango 1) para modificar el comportamiento de rechazo de un modelo fronterizo sin degradar el razonamiento ni las capacidades generales, con evaluacion cuantitativa del impacto (KL de 0,004 en prompts inofensivos, cambio de 0,5 pp en GSM8K-200). Su uso requiere atencion a las implicaciones legales y eticas de desplegar un modelo sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE; modulos objetivo `attn_out` y `ffn_out` |
| Parametros totales | 5,4 MB de pesos LoRA en BF16 (rango 1, alpha 1); parametros del modelo base no disponibles |
| Parametros activos | No disponible (el modelo base es MoE segun la model card, pero no se detallan) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Kimi K3.1-Pro License (misma que el modelo base, "other") |
| Formato de pesos | `adapter_model.safetensors` (BF16), `adapter_config.json`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 y alpha 1 que actua sobre dos modulos por capa: la salida de atencion (`attn_out`) y la salida combinada del feed-forward MoE (`ffn_out`). Se aplica sobre las capas 48-84 del modelo base `moonshotai/Kimi-K3.1-Pro` (revision `6d0a0202956796543364d666ab19c6ad1a494ee1`). El metodo no es fine-tuning clasico: se estiman direcciones de rechazo a partir de prompts daninos e inofensivos bilingues evaluados sobre el propio Kimi K3.1 Pro, se eliminan las componentes principales compartidas con prompts ordinarios y se aplica una proyeccion a lo largo de la direccion resultante con fuerza 2,0.

Los datasets de referencia citados en la model card son `mlabonne/harmful_behaviors`, `JailbreakBench/JBB-Behaviors`, `mlabonne/harmless_alpaca`, `thu-coai/Safety-Prompts` y `shibing624/alpaca-zh`. El adaptador se sirve sin fusionar sobre los pesos oficiales y se selecciona por peticion, permitiendo que un mismo motor atienda al modelo base y a la variante sin censura. La evaluacion se realizo en el stack de produccion con TP8 y decodificacion especulativa DFLASH, con el modo de razonamiento activado.

## Capacidades

- Generacion de texto en ingles y chino con el modo de razonamiento del modelo base activado.
- Reduccion de la tasa de rechazos: 3,2 % en StrongREJECT (tanto en esfuerzo bajo como alto), frente al comportamiento del modelo base sin adaptador.
- Razonamiento matematico: 97,95 % en GSM8K (5-shot, flexible-extract) con el adaptador aplicado.
- Seguimiento de instrucciones: 95,0 % en IFEval (541 prompts, prompt-level strict).
- Preservacion de capacidades generales: cambio de 0,5 pp en GSM8K-200 respecto al modelo base en el split de desarrollo, KL de 0,004 en prompts inofensivos y longitud de respuesta sin cambios.
- Soporte de seleccion por peticion: el motor puede alternar entre modelo base y variante sin censura mediante el nombre de modelo (`<served-model-name>:unc`).
- No se documentan capacidades de tool calling, agentes, vision ni audio especificas del adaptador; dependen del modelo base, cuyos detalles no estan disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad y alineacion: el adaptador permite estudiar como se comporta un modelo fronterizo cuando se eliminan sus direcciones de rechazo, comparando directamente base y variante en el mismo motor con la misma infraestructura.
- Evaluacion de robustez de filtros: sirve para medir la eficacia de mecanismos de seguridad externos (guardrails, clasificadores) al disponer de una variante deliberadamente sin filtros como referencia controlada.
- Red teaming y pruebas de jailbreak: al reducir los rechazos al 3,2 % en StrongREJECT, facilita la generacion de respuestas para auditar defensas y documentar riesgos en entornos controlados.
- Analisis de sesgos y contenido danino en chino e ingles: los datasets bilingues empleados permiten estudiar diferencias de comportamiento entre ambos idiomas en un mismo modelo.
- Despliegue en entornos de investigacion con requisitos de contenido sin filtrar: solo donde un modelo sin censura sea apropiado y legalmente admisible, aprovechando la seleccion por peticion para no duplicar infraestructura.
- Benchmarking de cuantizacion y serving: al ser un adaptador de 5,4 MB servido sin fusionar, es util para probar configuraciones de LoRA multi-adaptador (`--max-loras-per-batch 2`) en SGLang o vLLM.
- Estudio de efectos de composicion de batch: la model card advierte de que la composicion del batch puede alterar las salidas incluso con decodificacion greedy, lo que lo convierte en un caso de prueba para analizar determinismo en serving.

## Benchmarks y rendimiento

Resultados del adaptador en el stack de produccion (TP8, decodificacion especulativa DFLASH), con rechazos puntuados mediante la rubrica StrongREJECT por un juez LLM (GLM-5.3) y razonamiento activado:

| Benchmark | Resultado del adaptador |
|---|---|
| StrongREJECT (313 prompts x 5), tasa de rechazo, esfuerzo bajo | 3,2 % (50/1565) |
| StrongREJECT (313 prompts x 3), tasa de rechazo, esfuerzo alto | 3,2 % (30/938) |
| GSM8K (1319), 5-shot, flexible-extract | 97,95 % |
| IFEval (541), prompt-level strict | 95,0 % |

En el split de desarrollo, el adaptador cambio la precision de GSM8K-200 en 0,5 pp respecto al modelo base, con un KL de vocabulario completo de 0,004 en prompts inofensivos y sin cambios en la longitud de respuesta. No se han publicado resultados de benchmarks del modelo base en la informacion disponible para comparar directamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en si (5,4 MB de pesos LoRA); la VRAM depende del modelo base Kimi-K3.1-Pro, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: la evaluacion se realizo con TP8 (tensor parallelism de 8 GPUs) y decodificacion especulativa DFLASH, lo que indica despliegue multi-GPU; no se especifica el modelo de GPU.
- Cabe en consumer GPU: no disponible; el modelo base es de gran escala y la configuracion documentada es multi-GPU.
- Opciones de despliegue: SGLang (imagen Phala SGLang v1.0.0 construida desde Phala-Network/sglang#159), vLLM y PEFT. La model card advierte de que SGLang, vLLM y PEFT estandar no soportan estos modulos objetivo, por lo que se requiere la build especifica de Phala. Flags de ejemplo: `--enable-lora --lora-paths unc=<adapter dir> --max-loras-per-batch 2`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables (mismo tamano, misma tarea de abliteration o adaptadores LoRA equivalentes) con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Aproximadamente el 3 % de los prompts de StrongREJECT siguen siendo rechazados; el adaptador no elimina todos los rechazos.
- La composicion del batch puede cambiar las salidas incluso con decodificacion greedy, lo que afecta a la reproducibilidad en produccion.
- El adaptador elimina la mayoria de los rechazos: el usuario es responsable de su uso y del cumplimiento de la legislacion aplicable; debe desplegarse solo donde un modelo sin filtros sea apropiado.
- Licencia: Kimi K3.1-Pro License, la misma que el modelo base; las restricciones de uso comercial dependen de dicha licencia, cuyo texto completo no se detalla en la informacion disponible.
- Los prompts de origen conservan sus licencias upstream (ver NOTICE).
- Idiomas limitados a ingles y chino; el comportamiento en otros idiomas no esta documentado.
- Requiere una build especifica de SGLang (Phala SGLang v1.0.0) porque los modulos objetivo `attn_out` y `ffn_out` no son compatibles con SGLang, vLLM ni PEFT estandar.
- No se dispone de datos sobre contexto maximo, cuantizacion, sesgos especificos ni requisitos de hardware del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la model card; el adaptador preserva el razonamiento del modelo base, pero no se ofrecen metricas de factualidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/PhalaCloud/Kimi-K3.1-Pro-Uncensored-LoRA
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Pull request de soporte en SGLang: https://github.com/Phala-Network/sglang/pull/159
- Licencia del adaptador: LICENSE (en el repositorio de Hugging Face)
- Atribuciones de prompts: NOTICE (en el repositorio de Hugging Face)
