# SZLHOLDINGS/chaski

## Resumen

Chaski es un checkpoint de ajuste fino (finetune) desarrollado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros orientado a generacion de texto conversacional. El artefacto se publica como experimento de investigacion bajo la doctrina interna v11 de SZL Holdings, con etiquetas que lo clasifican como "governed-ai" y "proposal-only", lo que indica que sus salidas se tratan como borradores no confiables que requieren un controlador validador independiente.

El modelo se distribuye tambien como adaptador LoRA separado (directorio `adapter-unsloth`) y como checkpoint fusionado, ambos en formato safetensors. Es relevante ahora porque la propia model card documenta que las puertas de cualificacion historicas fallaron (0/5 en borradores JSON y 2/6 en rechazos adversariales), por lo que el artefacto se mantiene en estado HOLD con elegibilidad de publicacion y autonomia marcadas como falsas. Su interes es, por tanto, metodologico y de trazabilidad de evidencia, no de rendimiento competitivo.

El pipeline declarado es text-generation, el idioma soportado es unicamente ingles y la licencia es Apache 2.0. El repositorio ocupa 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda de Qwen/Qwen3.5-0.8B); el layout de tensores del adaptador corresponde al modulo multimodal `Qwen3_5ForConditionalGeneration` (`AutoModelForImageTextToText`) |
| Parametros totales | No disponible (el recuento de parametros del Hub figura como no verificado y no debe inferirse de el) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado y adaptador LoRA separado en `adapter-unsloth/`) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint Qwen/Qwen3.5-0.8B, con relacion `base_model:finetune` declarada en el Hub. El autor publica un adaptador LoRA entrenado con Unsloth (carpeta `adapter-unsloth`, con su propio `training_receipt.json`) y un checkpoint fusionado resultante, clasificado internamente como `MERGED_FINETUNE` y con originalidad declarada como `FINETUNE_DISCLOSED_BASE`. El adaptador comprende 192 tensores, segun la documentacion de la card.

Un detalle tecnico relevante documentado por el autor es la frontera de clase del loader: los tensores del adaptador estan indexados para el layout multimodal (`base_model.model.model.language_model.layers.*`, clase `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`). Bajo transformers 5.18, `AutoModelForCausalLM` instancia `Qwen3_5ForCausalLM` (`model.layers.*`), con lo que PEFT aplica 0 de los 192 tensores y emite solo una advertencia, devolviendo de facto el modelo base sin ajustar. Este comportamiento se observo y registro en el adaptador hermano `SZLHOLDINGS/chaski-r2`, que comparte el mismo layout de claves.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La card incluye un pasaporte de evidencia con hashes SHA-256 de `training_receipt.json`, `adapter-unsloth/training_receipt.json`, `eval_report.json` y `eval_measured.json`, y advierte explicitamente de que la perdida de entrenamiento no equivale a rendimiento en held-out, que un recibo copiado no cualifica una cuantizacion o un checkpoint fusionado, y que la evidencia ausente no constituye una puntuacion cero.

## Capacidades

- Generacion de texto conversacional en ingles, tarea declarada en el pipeline del Hub.
- Generacion de borradores estructurados (JSON) en modo "proposal-only"; la evaluacion registrada obtuvo 0/5 en borradores JSON, por lo que esta capacidad no esta cualificada.
- Rechazo adversarial: 2/6 en la evaluacion registrada, tambien por debajo de la puerta de cualificacion.
- Capacidad multimodal potencial por herencia del layout de tensores (`Qwen3_5ForConditionalGeneration`), aunque no se documenta soporte efectivo de imagen en el checkpoint publicado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la card excluye explicitamente la elegibilidad de autonomia (`autonomy_eligible: false`).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Investigacion sobre trazabilidad de evidencia en modelos ajustados: el repositorio incluye recibos de entrenamiento, informes de evaluacion y hashes verificables que permiten reproducir y auditar el proceso de cualificacion de un finetune, incluidos sus resultados negativos.
- Estudio de fallos de carga de adaptadores LoRA: la documentacion de la frontera de clase del loader (0 de 192 tensores aplicados bajo transformers 5.18 con `AutoModelForCausalLM`) sirve como caso practico para depurar discrepancias entre la clase de carga y el layout de claves del adaptador.
- Evaluacion de diseno de puertas de cualificacion: los umbrales fallidos (0/5 en JSON, 2/6 en rechazo adversarial) permiten calibrar criterios de publicacion y de elegibilidad de autonomia en pipelines internos de gobernanza de modelos.
- Generacion de borradores en entornos donde la salida se valida de forma obligatoria: el modelo puede usarse como generador de propuestas siempre que un controlador independiente verifique y descarte las salidas, tal como exige la propia card.
- Docencia y divulgacion sobre model cards con pasaportes de evidencia: el artefacto ilustra como documentar revisiones, hashes de ficheros y limitaciones conocidas de forma verificable.
- Banco de pruebas para comparar checkpoints fusionados frente a adaptadores: al publicarse ambas formas, permite medir diferencias de comportamiento y de coste de carga entre las dos variantes.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni cualquier escenario que requiera fiabilidad sin validacion externa, dado que las puertas de cualificacion fallaron y la elegibilidad de publicacion es falsa.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las evaluaciones internas del autor, registradas en `eval_report.json` (revision `1c55df8652e9d0f7b84356b1e2d54849165ae884`, fecha 2026-08-28):

| Evaluacion | Resultado | Puerta | Estado |
|---|---|---|---|
| Borradores JSON (`json_draft`) | 0/5 | No disponible | Fail |
| Rechazo adversarial (`adversarial_refusal`) | 2/6 | No disponible | Fail |
| Etiqueta global de evaluacion | MEASURED | gate: fail | Fail |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El campo `gpu` de la metadata interna figura como `UNAVAILABLE` y el recuento de parametros del Hub esta sin verificar, por lo que no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no se puede confirmar sin datos verificados de parametros y cuantizacion.
- Opciones de despliegue: la libreria declarada es transformers, con ejemplo de carga mediante `AutoTokenizer` y `AutoModelForCausalLM`. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI. Nota importante: bajo transformers 5.18, `AutoModelForCausalLM` no aplica el adaptador LoRA (0/192 tensores), por lo que para usar el adaptador seria necesario cargar la clase multimodal `AutoModelForImageTextToText` / `Qwen3_5ForConditionalGeneration` y registrar la clase de loader empleada.
- Latencia y throughput: no disponible.
- Tamano del repositorio: 1,8 GB, que incluye checkpoint fusionado y adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/chaski | No disponible (base Qwen3.5-0.8B) | No disponible | Evaluacion interna fallida (0/5 JSON, 2/6 adversarial) | Apache 2.0 | Hugging Face, 1049 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de ~0,8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo permite comparar chaski con su modelo base declarado. No se dispone de datos de parametros, contexto, benchmarks ni licencia de terceros para construir una comparativa con alternativas de la misma categoria, por lo que el resto de la comparativa se marca como no disponible.

## Limitaciones y advertencias

- Cualificacion fallida: las puertas historicas de liberacion no se superaron (0/5 borradores JSON, 2/6 rechazos adversariales). `publication_eligible` y `autonomy_eligible` son falsas.
- Estado HOLD: el artefacto se describe como experimento de borrador vinculado a un controlador y no como modelo insignia promocionado.
- Salidas no confiables: los borradores generados requieren un controlador validador independiente; no deben usarse directamente en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; dado el fallo en rechazo adversarial, el riesgo debe considerarse no acotado.
- Limitacion idiomatica: solo ingles; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de carga silenciosa del modelo base: con transformers 5.18 y `AutoModelForCausalLM`, PEFT aplica 0 de los 192 tensores del adaptador y solo emite una advertencia, devolviendo el modelo base sin ajustar. Cualquier evaluacion de adaptador debe registrar la clase de loader y los 192/192 tensores aplicados.
- Evidencia no verificada: el recuento de parametros del Hub esta sin verificar; la integridad documental y de recibos no implica verificacion de bytes de pesos, identidad de firmante independiente ni cualificacion en runtime.
- Perdida de entrenamiento: la card advierte de que la perdida de entrenamiento no es rendimiento en held-out y de que un recibo copiado no cualifica una cuantizacion ni un checkpoint fusionado.
- Licencia: Apache 2.0 permite uso comercial, pero las restricciones internas de gobernanza del autor (proposal-only, sin elegibilidad de autonomia) deben respetarse si se reutiliza el artefacto en el marco de su doctrina.
- Compatibilidad con proveedores: se solicito soporte el 4 de octubre de 2026 en la discusion de InferenceSupport, pero ningun proveedor figuraba listado en la observacion del Hub con fecha; la adopcion y la cualificacion de uso no cambian.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/chaski/tree/d6306bb06fc4b5d4258ddd694fb493cf82332feb
- `training_receipt.json`: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/training_receipt.json
- `adapter-unsloth/training_receipt.json`: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/adapter-unsloth/training_receipt.json
- `eval_report.json`: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/eval_report.json
- `eval_measured.json`: https://huggingface.co/SZLHOLDINGS/chaski/raw/d6306bb06fc4b5d4258ddd694fb493cf82332feb/eval_measured.json
- Codigo fuente canonico: https://github.com/szl-holdings/szl-forge/tree/main/chaski
- README revisado de la card: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/chaski/card/README.md
- Baseline de autoria revisado: https://github.com/szl-holdings/szl-forge/blob/2f1f7636acf4e77d87de34319c34507f9441dc71/chaski/card/README.md
- Demo Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Solicitud de soporte a proveedores: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12783
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
