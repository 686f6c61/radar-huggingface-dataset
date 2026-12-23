# SZLHOLDINGS/KHIPU-R2-estate-sft-v1

## Resumen

KHIPU-R2-estate-sft-v1 (nombre de visualizacion propuesto: Amawta R2-estate-sft-v1) es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base SZLHOLDINGS/KHIPU-R2. Se trata de un ajuste fino supervisado (SFT) generado a partir de una "cosecha" de volumen de entrenamiento del estate del autor (oleada w33, reanudacion r16), publicado el 26 de noviembre de 2026. No es un modelo completo: es un adaptador PEFT que debe cargarse sobre su base para poder ejecutarse.

El artefacto es relevante no por sus capacidades, que la propia model card declara no evaluar ("no quality claims made on this card"), sino como ejemplo de publicacion con trazabilidad: el repositorio incluye un `model_receipt.json` con el estado medido del entrenamiento (200 pasos, perdida inicial 13,59, perdida final 13,05, tiempo de ejecucion 159 s, 1 GPU). La perdida apenas se movio durante el run (ratio 0,96), lo que sugiere un ajuste practicamente nulo.

La informacion disponible es muy escasa: no se documentan arquitectura, numero de parametros, longitud de contexto ni datos de entrenamiento del modelo base. El unico idioma declarado en los metadatos es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre modelo base SZLHOLDINGS/KHIPU-R2; arquitectura del base no disponible) |
| Parametros totales | no disponible (el recuento de parametros del Hub figura como no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA (libreria `peft`, pipeline `text-generation`) que se aplica sobre el modelo base SZLHOLDINGS/KHIPU-R2. La model card indica que el origen del base es una ruta local de un volumen de entrenamiento del estate, no un identificador de Hugging Face, y que no se publican detalles de la arquitectura del base. El adaptador ocupa 0,0 GB en el repositorio, coherente con un LoRA de rango bajo.

El entrenamiento registrado en `model_receipt.json` consta de 200 pasos, con perdida inicial de 13,5910, perdida minima de 12,9833 y perdida final de 13,0534, en 159 segundos sobre 1 GPU. La relacion perdida final / perdida inicial es 0,96, es decir, la perdida apenas descendio. No se documenta composicion del dataset, numero de tokens, uso de RLHF/DPO ni innovaciones tecnicas. La propia card advierte de que no se hace ninguna afirmacion de calidad.

## Capacidades

- Generacion de texto: heredada del modelo base, que no esta documentado.
- Ajuste SFT sobre un volumen de datos del estate del autor; el alcance concreto de ese ajuste no se describe.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado en metadatos.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponible.
- No se documenta ninguna capacidad verificada adicional.

## Casos de uso

- Evaluacion de trazabilidad de artefactos de IA: el repositorio sirve como caso de estudio de publicacion con recibos medidos (`model_receipt.json`) y auditoria de etiquetas VERIFIED/FAILED/UNKNOWN; util para equipos que disenan pipelines de governance de modelos.
- Pruebas de carga de adaptadores PEFT: permite validar flujos de carga de LoRA sobre un base local en entornos de investigacion antes de aplicar adaptadores a modelos reales.
- Reproduccion de experimentos de SFT a baja escala: con 200 pasos y 159 s en 1 GPU, el recibo documenta un protocolo minimo reproducible para comparar configuraciones de entrenamiento.
- Auditoria de deriva de perdida: el ratio 0,96 entre perdida final e inicial es un indicador util para detectar runs de ajuste fino que no convergen y descartarlos antes de desplegarlos.
- Formacion interna sobre gobernanza de modelos: ejemplo de model card que separa explicitamente afirmaciones de calidad de datos medidos, util como plantilla para documentacion tecnica.
- Integracion en pipelines de evaluacion automatizada: el adaptador puede cargarse en un arnes de evaluacion junto a su base para comprobar si el ajuste aporta alguna mejora medible frente al base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se hacen afirmaciones de calidad. El unico dato de rendimiento medido es el del entrenamiento: 200 pasos en 159 s sobre 1 GPU, con perdida de 13,59 a 13,05.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base SZLHOLDINGS/KHIPU-R2, cuyo tamano no se documenta y cuyo recuento de parametros figura como no verificado.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no se puede determinar sin conocer el base.
- Opciones de despliegue: carga mediante la libreria `peft` sobre el modelo base; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El unico dato de computo es el del entrenamiento (1 GPU, 159 s para 200 pasos).

## Comparativa con modelos similares

No disponible: no se conocen adaptadores comparables de la misma familia ni modelos de referencia en la informacion proporcionada. El propio autor mantiene el modelo base "gated and unpromoted" segun la nota de registro de la card.

## Limitaciones y advertencias

- La perdida apenas se movio durante el entrenamiento (ratio 0,96), por lo que es probable que el adaptador no aporte mejora apreciable sobre el base; no hay evaluacion que lo contradiga ni que lo confirme.
- El modelo base no esta identificado por un ID de Hugging Face (procede de una ruta local del estate), lo que dificulta la reproducibilidad y la carga directa.
- No se documentan arquitectura, parametros, contexto ni datos de entrenamiento del base; cualquier estimacion de recursos es especulativa.
- Idioma limitado a ingles segun metadatos; no se declara soporte de castellano.
- La card advierte de que el nombre "Amawta" es solo una propuesta de visualizacion y que el modelo sigue sin promocionar mientras persista una condicion de abstencion restringida no resuelta.
- Licencia apache-2.0 en el adaptador; las condiciones del modelo base no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/KHIPU-R2-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/KHIPU-R2-estate-sft-v1/blob/ddf2d0d3903d0e7e054b47ec5ce64e39751f7fb1/model_receipt.json
- Modelo base referenciado: https://huggingface.co/SZLHOLDINGS/KHIPU-R2
- Imagen de auditoria de recibos: https://huggingface.co/SZLHOLDINGS/KHIPU-R2-estate-sft-v1/resolve/main/assets/receipts-audit/receipts-2026-11-26.png
