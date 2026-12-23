# SZLHOLDINGS/finance-r2

## Resumen
Llamk'aq finance-r2 es un adaptador LoRA (PEFT) de tipo rsLoRA entrenado sobre el modelo base Qwen3.5-0.8B de 0,8 mil millones de parametros, desarrollado por SZL Holdings dentro de su familia de adaptadores verticales "Llamk'aq" (linea E). El adaptador esta orientado al dominio financiero ("Finance lane") y se ha entrenado con QLoRA sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft mas turnos verticales gobernados, con una politica explicita de "fail-closed" y de no inventar cifras (UNKNOWN sobre numeros inventados).

El repositorio no contiene pesos completos sino un adaptador PEFT en formato safetensors que debe cargarse junto al modelo base declarado en el YAML de la tarjeta. El entrenamiento se documento con recibos auditables (schema szl.training_receipt.v2, estado MEASURED) que registran 59 filas, 120 pasos y una perdida de entrenamiento de 0,6858. La tarjeta indica de forma explicita que la finalizacion del entrenamiento no constituye aprobacion de despliegue y que el modelo no esta desplegado.

Es relevante ahora porque ejemplifica una tendencia creciente: adaptadores LoRA pequenos y auditables sobre modelos base compactos (sub-1B) para verticales reguladas, con trazabilidad de recibos y evaluaciones de humo, en lugar de fine-tunings completos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B) + adaptador LoRA rsLoRA |
| Parametros totales | 0,8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el entrenamiento uso QLoRA; no se detallan formatos de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) mediante LoRA con configuracion rsLoRA de rango 8 y alpha 16, cubriendo la superficie completa de atencion y MLP: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo con QLoRA (Unsloth) con semilla 20260721.

Los datos de entrenamiento provienen del dataset SZLHOLDINGS/szl-1-doctrine-sft (revision 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) mas turnos verticales gobernados de la linea financiera. El recibo registra 59 filas, 120 pasos y una perdida de entrenamiento de 0,6858. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el enfoque diferencial es la trazabilidad (recibos con hash sha256 y auditoria de afirmaciones) y la politica fail-closed.

## Capacidades
- Generacion de texto conversacional orientada al dominio financiero.
- Ajuste de comportamiento sobre el modelo base mediante el adaptador LoRA (no anade capacidades nuevas fuera del base).
- Politica declarada de no inventar cifras: responde UNKNOWN ante datos no conocidos ("UNKNOWN over invented numbers").
- Soporte de tool calling y function calling: no disponible (depende del modelo base, no documentado en la tarjeta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso
- Asistente interno de consultas financieras: el adaptador puede ajustar las respuestas del modelo base a la doctrina y terminologia de la linea financiera, con la politica fail-closed para evitar cifras inventadas en contextos donde la exactitud es critica.
- Clasificacion y triaje de consultas financieras: al estar afinado sobre turnos verticales gobernados, puede usarse para enrutar o etiquetar consultas dentro de un pipeline de atencion financiera.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,8B, permite experimentar en una GPU de consumo sin necesidad de infraestructura de gran escala.
- Evaluacion de metodologias auditables: sirve como caso de estudio de entrenamiento con recibos verificables (training_receipt.unsloth.json, smoke-eval-r1.json) para equipos que necesitan trazabilidad en modelos regulados.
- Generacion de borradores de respuestas sujetas a revision humana: el modelo puede producir borradores financieros que un revisor valida antes de su uso, aprovechando la politica de no inventar datos.
- Investigacion sobre adaptadores verticales pequenos: util para comparar el efecto de rsLoRA rango 8 sobre modelos sub-1B en dominios especializados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta solo incluye una evaluacion de humo (evaluations/smoke-eval-r1.json, schema szl.training_smoke_eval/v2) con salidas medidas pero sin puntuaciones declaradas ("no scores claimed").

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 0,8B en precision completa se situaria en torno a 2-4 GB, y menos con cuantizacion, pero la tarjeta no lo especifica.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base (0,8B), aunque no se documenta.
- Opciones de despliegue: carga mediante transformers + peft (quickstart de la tarjeta); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SZLHOLDINGS/finance-r2 | 0,8B (base) + adaptador LoRA | no disponible | Apache-2.0 | Adaptador vertical financiero auditable |
| unsloth/Qwen3.5-0.8B | 0,8B | no disponible | no disponible | Modelo base sin ajuste vertical |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | no disponible | Modelo base oficial referenciado en el recibo |

No se dispone de datos de rendimiento comparativo ni de otros adaptadores verticales equivalentes en la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador no esta desplegado y su despliegue esta condicionado a revision del propietario y a una evaluacion sustantiva; la finalizacion del entrenamiento no implica aprobacion.
- No se han publicado benchmarks ni puntuaciones de evaluacion; solo existe una evaluacion de humo sin puntuaciones.
- El dataset de entrenamiento tiene solo 59 filas y 120 pasos, lo que limita la cobertura y generalizacion del ajuste.
- Riesgo de alucinacion: aunque la tarjeta declara una politica fail-closed y de no inventar cifras, no hay evidencia cuantitativa publicada que la respalde.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-0.8B, cuya licencia no se detalla en la tarjeta.
- El estado de "publication_eligible" figura como UNKNOWN.
- El nombre "Llamk'aq" es solo de visualizacion (quechua, propuesto en un registro de nombres); el ID del repositorio no cambia.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/finance-r2
- Repositorio de receta/control: https://github.com/szl-holdings/szl-vertical-forge
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/finance-r2/blob/55caa787e8ce83067d503cb34212559e5c0ae4c3/adapter-unsloth/training_receipt.json
- Evaluacion de humo: https://huggingface.co/SZLHOLDINGS/finance-r2/blob/55caa787e8ce83067d503cb34212559e5c0ae4c3/evaluations/smoke-eval-r1.json
- Recibo Unsloth: https://huggingface.co/SZLHOLDINGS/finance-r2/blob/55caa787e8ce83067d503cb34212559e5c0ae4c3/training_receipt.unsloth.json
