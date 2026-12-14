# SZLHOLDINGS/salad-khipu-scholar-4b-v2

## Resumen

Amawta scholar-4b-v2 (identificador de repositorio `SZLHOLDINGS/salad-khipu-scholar-4b-v2`) es un adaptador LoRA de tipo PEFT entrenado mediante SFT sobre el modelo base Qwen/Qwen3-4B y publicado por SZLHOLDINGS. El repositorio contiene unicamente los pesos del adaptador (0,3 GB), no un modelo completo, por lo que su uso requiere cargar Qwen3-4B y aplicar el adaptador encima. La model card lo describe como un artefacto de entrenamiento de la linea C de la familia "Amawta", con el nombre mostrado "Amawta" (voz quechua para sabio o maestro) propuesto en el registro de nombres de Chakana.

El modelo esta en estado TRAINED-UNEVALUATED segun la propia documentacion del autor: no existen recibos de evaluacion publicados y la model card declara explicitamente que no se realizan afirmaciones de rendimiento (enfoque "fail-closed"). El dataset asociado es `SZLHOLDINGS/khipu-scholar-eval-v1`. La licencia declarada es Apache 2.0 y el pipeline es text-generation.

Su relevancia actual es limitada y debe enmarcarse como artefacto experimental de investigacion: no hay benchmarks, no hay datos de idiomas soportados y la propia card advierte de que el proyecto Khipu permanece "gated" y sin promover mientras no se resuelva una condicion de abstencion restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-4B |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B; no declarada en la card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con SFT (supervised fine-tuning) usando las librerias `transformers` y `trl` sobre el modelo base Qwen/Qwen3-4B. El repositorio solo contiene los pesos del adaptador (0,3 GB), por lo que la arquitectura efectiva es la del transformer Qwen3-4B con las matrices de bajo rango inyectadas en las capas que el adaptador modifica. No se especifican en la informacion disponible el rango del LoRA, las capas objetivo, la tasa de aprendizaje ni la configuracion de entrenamiento.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El unico dataset referenciado es `SZLHOLDINGS/khipu-scholar-eval-v1`, cuyo contenido no se describe. La model card incluye una seccion de auditoria de recibos ("Receipts") que declara explicitamente que no se encontro ningun recibo de entrenamiento con perdida registrada, por lo que la afirmacion "TRAINED" queda marcada como UNKNOWN. No se documenta ninguna innovacion tecnica destacable (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Ajuste de estilo o dominio mediante LoRA sobre Qwen3-4B; las capacidades concretas del adaptador no estan documentadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- No se documenta modo de razonamiento ni etiquetas think, vision, audio ni otras modalidades.
- Estado declarado: TRAINED-UNEVALUATED, sin recibos de evaluacion.

## Casos de uso

- Experimentacion academica con adaptadores LoRA: el repositorio sirve como ejemplo reproducible de un flujo SFT con `trl` sobre Qwen3-4B; un investigador puede cargar el adaptador con `peft` y comparar su comportamiento frente al modelo base en tareas de dominio.
- Prototipado de ajuste de estilo conversacional: al ser un adaptador pequeno (0,3 GB), permite probar variaciones de estilo o tono sin duplicar los pesos completos del modelo base, lo que reduce el coste de almacenamiento y de iteracion en entornos de investigacion.
- Evaluacion de pipelines de auditoria de modelos: la propia card incluye un mecanismo de recibos y comprobacion de afirmaciones ("claim check") que puede usarse como caso practico para estudiar trazabilidad y verificacion de artefactos de entrenamiento.
- Docencia sobre PEFT y SFT: el artefacto es adecuado para demostrar como se estructura un adaptador LoRA, como se referencia el modelo base en el YAML y como se carga con la libreria `peft`.
- Base para futuras evaluaciones: dado que el autor declara que no hay recibos de evaluacion, el modelo puede servir como punto de partida para que terceros ejecuten benchmarks propios sobre el adaptador y publiquen resultados.
- Integracion en entornos de investigacion con presupuesto de GPU limitado: al requerir solo el adaptador junto al modelo base de 4B, puede desplegarse en GPUs de consumo para pruebas cualitativas, siempre que se asuma la ausencia de garantias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "None found" en la seccion de resultados medidos y marca el estado como TRAINED-UNEVALUATED.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general del modelo base Qwen3-4B (no confirmada en la card), la inferencia en fp16 rondaria los 8-10 GB y en cuantizacion de 4 bits los 3-4 GB, mas el adaptador (0,3 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado por la documentacion; dependeria del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el flujo natural es cargar Qwen3-4B con `transformers` y aplicar el adaptador con `peft`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador, por lo que la comparativa se limita a caracteristicas estructurales frente al modelo base y a otros adaptadores de la misma familia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-khipu-scholar-4b-v2 (este) | Adaptador LoRA sobre Qwen3-4B | No disponible | Sin evaluar | Apache 2.0 | Publico en Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Publico en Hugging Face |
| Otros adaptadores LoRA sobre Qwen3-4B | Variable | Heredado del base | No disponible | Variable | Publicos en Hugging Face |

No se identifican en la informacion proporcionada alternativas concretas con datos comparables.

## Limitaciones y advertencias

- Estado TRAINED-UNEVALUATED: no hay recibos de evaluacion ni de entrenamiento con perdida registrada; la propia card marca la afirmacion "TRAINED" como UNKNOWN.
- Riesgo de alucinacion: no evaluado; al no existir benchmarks, no puede acotarse.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no puede asumirse cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe verificarse por separado antes de produccion.
- La card advierte de que el proyecto Khipu permanece "gated" y sin promover mientras no se resuelva una condicion de abstencion restringida.
- El repositorio contiene solo el adaptador; no es un modelo autonomo y requiere descargar Qwen3-4B.
- No se documentan requisitos de hardware, cuantizacion ni opciones de despliegue en produccion.
- La model card incluye abundante contenido promocional y de auditoria interna (graficos, recibos, leaderboards) que no aporta evidencia de rendimiento verificable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-khipu-scholar-4b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Organizacion en GitHub: https://github.com/szl-holdings
- Dataset referenciado: https://huggingface.co/datasets/SZLHOLDINGS/khipu-scholar-eval-v1
- Manifiesto holo: https://huggingface.co/SZLHOLDINGS/salad-khipu-scholar-4b-v2/blob/48068ccd619688c90c569f40ef7e00d8e8676e05/holo/holo-manifest-v1-1.json
