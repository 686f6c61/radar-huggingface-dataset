# SZLHOLDINGS/terra-r2

## Resumen

terra-r2 (nombre de visualizacion Llamk'aq terra-r2) es un adaptador LoRA de tipo PEFT publicado por SZL Holdings sobre el modelo base unsloth/Qwen3.5-0.8B. No se trata de un modelo completo, sino de un conjunto de pesos delta (adapter_model.safetensors y adapter_config.json) que debe cargarse junto al modelo base para su uso. El autor lo encuadra dentro de una familia denominada Llamk'aq (linea E) y de una vertical de dominio llamada terra-vertical o a11oy-estate, orientada a turnos conversacionales gobernados.

El adaptador se entrena con QLoRA y rsLoRA de rango 8 y alpha 16 sobre las proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) del modelo base, con un dataset propio (SZLHOLDINGS/szl-1-doctrine-sft) de solo 59 filas y 120 pasos de entrenamiento. La model card es explicitamente conservadora: declara que el modelo no esta desplegado, que la finalizacion del entrenamiento no equivale a aprobacion de despliegue y que cualquier puesta en produccion queda condicionada a revision del propietario y a una evaluacion sustantiva.

Su relevancia practica es limitada y muy especifica: sirve como ejemplo de adaptador pequeno con trazabilidad de entrenamiento (receipts con hashes sha256, revisiones de dataset y modelo base, y un smoke eval sin puntuaciones declaradas) y como pieza de un pipeline de forja de verticales. No es un modelo generalista ni compite en benchmarks abiertos; su interes esta en la disciplina de reproducibilidad y en el dominio acotado para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer decoder-only (Qwen3.5-0.8B); PEFT |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 0.8B (cifra no verificada en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento se describe como QLoRA, lo que implica cuantizacion del base durante el entrenamiento, pero no se detallan formatos de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only (Qwen3.5-0.8B, revision 2fc06364715b967f1860aea9cf38778875588b17). La configuracion LoRA es rsLoRA con rango 8 y alpha 16, cubriendo las siete proyecciones lineales principales de atencion y MLP. El entrenamiento se realizo con Unsloth (QLoRA) con semilla 20260721, empaquetado automatico (auto packing) y un total de 120 pasos sobre 59 filas del dataset SZLHOLDINGS/szl-1-doctrine-sft (revision 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) mas turnos verticales gobernados. La perdida de entrenamiento registrada es 0.7501, marcada como MEASURED en el receipt szl.training_receipt.v2.

No se documentan innovaciones arquitectonicas propias (ni atencion lineal, ni decodificacion especulativa, ni mezcla de expertos). El valor tecnico esta en el aparato de trazabilidad: receipts con esquema versionado, hashes sha256, revisiones fijadas de base y dataset, y un smoke eval (szl.training_smoke_eval/v2) que registra salidas medidas sin reclamar puntuaciones. No se especifica si hubo RLHF, DPO u otra fase de alineamiento posterior al SFT.

## Capacidades

- Generacion de texto conversacional en el dominio de la vertical declarada (terra-vertical / a11oy-estate), segun la model card.
- Respuesta multi-turno gobernada: el autor menciona "governed vertical turns" en el dataset de entrenamiento.
- Comportamiento "fail-closed" declarado como etiqueta, sin especificacion tecnica de como se implementa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue especifica.
- No se documenta vision, audio ni modo de razonamiento explicito (etiquetas think).
- Al ser un adaptador sobre Qwen3.5-0.8B, hereda las capacidades del base, pero la informacion disponible no las detalla ni las evalua.

## Casos de uso

- Prototipado de asistentes de dominio inmobiliario: el adaptador esta entrenado sobre turnos de la vertical a11oy-estate, por lo que puede usarse para experimentar con respuestas acotadas a ese dominio antes de invertir en un modelo mayor.
- Investigacion sobre trazabilidad de entrenamiento: sirve como referencia de como documentar un run de QLoRA con receipts verificables (hashes, revisiones, perdida medida) y un smoke eval sin metricas infladas.
- Base para iteraciones de la forja de verticales: el repositorio GitHub szl-vertical-forge actua como plano de control de la receta, de modo que el adaptador puede reproducirse o extenderse con nuevos turnos gobernados.
- Evaluacion de adaptadores de muy bajo coste: con 59 filas y 120 pasos, es un caso de estudio de que senal aporta un SFT minimo y donde falla, util para calibrar expectativas antes de escalar datos.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del adaptador facilita su incorporacion en productos propietarios, siempre que se respete la licencia del modelo base.
- Educacion y formacion tecnica: permite mostrar de forma practica el flujo transformers + peft para cargar un adaptador LoRA y comparar su comportamiento con el base sin adaptador.
- Pruebas de integracion en pipelines PEFT: util para validar tooling interno de carga de adaptadores, versionado de artefactos y verificacion de hashes en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento registrado es la perdida de entrenamiento (train_loss = 0.7501) y la existencia de un smoke eval que, segun el propio autor, registra salidas medidas sin reclamar puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Al tratarse de un adaptador sobre un modelo base de escala 0.8B, la huella dominante es la del base; en cuantizacion de 4 bits cabria en GPUs de consumo con 6-8 GB, pero esta estimacion no procede de la informacion proporcionada.
- GPU recomendadas: no disponibles en la documentacion del autor.
- Cabe en GPU de consumo: probablemente si, dado el tamano del base, pero sin confirmacion documental; verificar empiricamente.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| terra-r2 (este) | Adaptador LoRA sobre Qwen3.5-0.8B | Base ~0.8B (no verificado) | No disponible | Apache 2.0 | Hugging Face, 92 descargas |
| Modelo base unsloth/Qwen3.5-0.8B | Modelo completo | ~0.8B | No disponible | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genericos sobre modelos pequenos | Adaptador PEFT | Variable | Heredado del base | Variable | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables evaluados en la misma tarea (vertical inmobiliaria gobernada) en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no esta desplegado y que la finalizacion del entrenamiento no constituye aprobacion de despliegue; el uso en produccion queda condicionado a revision del propietario y a una evaluacion sustantiva.
- Entrenamiento con solo 59 filas y 120 pasos: riesgo alto de sobreajuste y de generalizacion muy limitada fuera del dominio de la vertical.
- No hay benchmarks publicados; no es posible afirmar superioridad ni paridad frente al modelo base en ninguna tarea.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La etiqueta "fail-closed" no viene acompanada de especificacion tecnica, por lo que no debe asumirse un comportamiento de seguridad verificado.
- Al ser un adaptador, requiere cargar el modelo base; la licencia y las restricciones del base (no detalladas aqui) se aplican adicionalmente a la Apache 2.0 del adaptador.
- El nombre de visualizacion (Llamk'aq) esta en estado "proposed" en un registro de nombres del autor; el identificador de repositorio no cambia.
- El repositorio figura con 0.0 GB de tamano reportado, coherente con un adaptador, pero conviene verificar la integridad de los artefactos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/terra-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/terra-r2/blob/2147e3ce66836e0ef3e2cff359d71cc9df4dc37e/adapter-unsloth/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/terra-r2/blob/2147e3ce66836e0ef3e2cff359d71cc9df4dc37e/evaluations/smoke-eval-r1.json
- Receipt Unsloth: https://huggingface.co/SZLHOLDINGS/terra-r2/blob/2147e3ce66836e0ef3e2cff359d71cc9df4dc37e/training_receipt.unsloth.json
- Receta y plano de control: https://github.com/szl-holdings/szl-vertical-forge
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
