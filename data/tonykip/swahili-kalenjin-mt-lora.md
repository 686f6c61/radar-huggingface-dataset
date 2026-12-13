# Tonykip/swahili-kalenjin-mt-lora

## Resumen

`swahili-kalenjin-mt-lora` es un adaptador LoRA desarrollado por Tony Kipkemboi (@Tonykip) que habilita la traduccion de swahili a kalenjin sobre el modelo base `facebook/nllb-200-distilled-600M`. El kalenjin es una lengua nilotica con unos 5 millones de hablantes en el valle del Rift keniata, partes de Tanzania, Uganda y la diaspora. NLLB-200 no incluye un codigo de idioma para el kalenjin, por lo que el adaptador aprovecha el hueco del token `luo_Latn` (la lengua nilotica mas cercana disponible en el vocabulario de NLLB) como destino de decodificacion.

El adaptador esta disenado para funcionar como segunda etapa de una cascada ingles → swahili → kalenjin: la pierna EN→SW la resuelve el NLLB-200 base sin adaptador, y este LoRA se encarga de la pierna SW→KL. Se trata de una de las primeras publicaciones abiertas de traduccion automatica especifica para kalenjin, orientada a hablantes de la diaspora, aprendices patrimoniales e investigadores que trabajan con lenguas de bajos recursos.

El modelo se distribuye como adaptador PEFT (formato safetensors, ~0,2 GB de repositorio) bajo licencia Apache 2.0, lo que facilita su reproduccion, auditoria y extension en entornos de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (NLLB-200 distilled) con adaptador LoRA |
| Parametros totales | ~600M en el modelo base; el adaptador LoRA anade un subconjunto (rank 64 sobre q_proj, k_proj, v_proj, out_proj, fc1, fc2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (NLLB-200 base soporta secuencias de hasta 512 tokens; la model card usa `max_length=256` en generacion) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | swahili (origen) → kalenjin (destino, via slot `luo_Latn`); cascada EN→SW→KL |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base `facebook/nllb-200-distilled-600M` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `facebook/nllb-200-distilled-600M`, un transformer encoder-decoder de traduccion multilingue. El LoRA tiene rango 64, alpha 128 y dropout 0,05, y se inyecta en las proyecciones `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1` y `fc2`. El entrenamiento se realizo durante 42 epocas con scheduler coseno, `warmup_ratio=0.05` y optimizador `adamw_8bit`.

La innovacion tecnica principal es el "token hijack": como NLLB-200 no incluye kalenjin, el adaptador fuerza la decodificacion hacia el token `luo_Latn`, el vecino nilotico mas cercano presente en el vocabulario del modelo base. Los datos de entrenamiento no se detallan en la model card mas alla de la evaluacion sobre el split de test del config `kln_swa` del dataset `thinkKenya/kenyan-low-resource-language-data`. No se menciona uso de RLHF ni DPO.

## Capacidades

- Traduccion de swahili a kalenjin, con decodificacion forzada al slot `luo_Latn`.
- Integracion en cascada ingles → swahili → kalenjin combinando el NLLB-200 base (pierna EN→SW) con el adaptador (pierna SW→KL).
- Generacion con busqueda por haces (`num_beams=5`), `max_length=256` y `early_stopping=True` segun la configuracion recomendada.
- Soporte de textos largos de prosa literaria, que segun el autor generalizan mejor que el habla informal.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada a la pareja swahili-kalenjin (y la cascada EN→SW→KL); no cubre otras direcciones.

## Casos de uso

- Traduccion de documentacion y material escrito para comunidades kalenjin: el adaptador convierte textos en swahili a kalenjin, util para ONGs y administraciones que publican material en swahili y necesitan version en kalenjin.
- Herramientas para la diaspora: aplicaciones de mensajeria o correo que traduzcan mensajes del swahili al kalenjin para hablantes de la diaspora que han perdido fluidez escrita.
- Aprendizaje patrimonial: plataformas educativas que muestren traducciones swahili-kalenjin para aprendices que se reencuentran con la lengua de sus familias.
- Cascada EN→SW→KL en pipelines de traduccion: usando el NLLB-200 base para la primera pierna y el adaptador para la segunda, se cubre la traduccion de ingles a kalenjin sin entrenar un modelo especifico EN→KL.
- Investigacion en lenguas de bajos recursos: el adaptador sirve como linea base reproducible (licencia Apache 2.0, pesos abiertos) para comparar tecnicas de adaptacion en lenguas sin codigo en NLLB.
- Preservacion y digitalizacion de prosa literaria: el autor indica que la prosa literaria larga (estilo Anv-ke) generaliza mejor, lo que lo hace adecuado para traducir textos escritos formales.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de ~0,2 GB sobre un base de 600M, se puede desplegar en hardware modesto para pruebas y demos.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test bloqueado de 250 filas del dataset `thinkKenya/kenyan-low-resource-language-data` (config `kln_swa`, split test), con `num_beams=5`, `max_length=256`, `early_stopping=True` y `forced_bos_token_id=luo_Latn`:

| Metrica | Resultado |
|---|---|
| chrF++ | 58,79 |
| BLEU | ~6 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 600M en fp32 ocupa en torno a 2,4 GB de pesos; en fp16 aproximadamente 1,2 GB. El adaptador LoRA anade una fraccion minima. Con overhead de activaciones, cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para volumenes bajos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4-8 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card); tambien es posible exportar a otros runtimes seq2seq, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tonykip/swahili-kalenjin-mt-lora | ~600M base + LoRA | no disponible (base 512) | SW→KL (via `luo_Latn`) | Apache 2.0 | Adaptador LoRA sobre NLLB-200 distilled |
| facebook/nllb-200-distilled-600M | 600M | 512 | 200 idiomas (sin kalenjin) | CC-BY-NC 4.0 | Traduccion multilingue general |
| facebook/nllb-200-3.3B | 3,3B | 512 | 200 idiomas (sin kalenjin) | CC-BY-NC 4.0 | Traduccion multilingue de mayor capacidad |

La diferencia clave frente al NLLB-200 base es la cobertura del kalenjin, ausente en el vocabulario original, y una licencia Apache 2.0 mas permisiva que la CC-BY-NC del modelo de Meta. No se dispone de comparativas de rendimiento con otros adaptadores de kalenjin en la informacion proporcionada.

## Limitaciones y advertencias

- Es una primera publicacion de traduccion automatica a kalenjin: el propio autor advierte de desajustes de registro y dialecto entre entradas conversacionales y literarias.
- El BLEU de ~6 es bajo en terminos absolutos; chrF++ de 58,79 refleja mejor la calidad a nivel de caracteres, pero la fidelidad lexica puede ser limitada.
- El kalenjin se genera a traves del slot `luo_Latn`, lo que puede introducir interferencias del luo y no garantiza una representacion linguistica correcta del kalenjin.
- Solo cubre la direccion swahili → kalenjin; no traduce kalenjin → swahili ni otras direcciones.
- La model card no documenta sesgos especificos, pero al entrenar sobre un dataset limitado de lenguas keniatas de bajos recursos es probable que herede sesgos de dominio y de registro.
- Riesgo de alucinacion en entradas fuera de dominio o con terminologia especializada no vista en entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base NLLB-200 de Meta tiene licencia CC-BY-NC 4.0, lo que puede condicionar el uso comercial del conjunto; conviene verificar la compatibilidad antes de desplegar en produccion.
- La documentacion de entrenamiento es escasa (no se detalla composicion ni tamano del dataset), lo que dificulta la auditoria completa.

## Enlaces

- Hugging Face: https://huggingface.co/Tonykip/swahili-kalenjin-mt-lora
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
- Repositorio / issue tracker: https://github.com/tonykipkemboi/whisper-kalenjin-lora
- Notas de trabajo del autor (cascada EN→KL): https://chamgei.com
- Dataset de referencia: `thinkKenya/kenyan-low-resource-language-data` (config `kln_swa`)
