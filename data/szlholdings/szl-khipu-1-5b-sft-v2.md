# SZLHOLDINGS/SZL-Khipu-1.5B-sft-v2

## Resumen

SZL-Khipu-1.5B-sft-v2 es un adaptador LoRA (PEFT) publicado por la organizacion SZLHOLDINGS sobre el modelo base SZLHOLDINGS/SZL-Khipu-1.5B, orientado a generacion de texto en ingles. El repositorio contiene unicamente los pesos del adaptador en formato safetensors, no los pesos completos del modelo base, por lo que su uso requiere cargar el modelo base referenciado y aplicar el adaptador. La model card lo presenta bajo el nombre de visualizacion "Amawta 1.5B-sft-v2", dentro de una familia denominada "Amawta · line C", y lo describe como un resultado de entrenamiento supervisado (SFT) de la "w33 wave" con reanudacion en r16.

El adaptador se publico el 26 de noviembre de 2026 y se actualizo el 12 de diciembre de 2026. La model card no realiza ninguna afirmacion de calidad y remite a un fichero de recibos (`model_receipt.json`) para los datos medidos del entrenamiento. Segun ese recibo, el entrenamiento consto de 200 pasos, con una perdida inicial de 13,6259 y una perdida final de 12,9681, una duracion de 150,9 segundos en una sola GPU. La variacion de la perdida es minima (ratio 0,95), lo que sugiere un ajuste muy limitado durante la ejecucion registrada.

Su relevancia actual es limitada: se trata de un adaptador de bajo perfil (41 descargas, 0 likes) con documentacion que explicita que el modelo base permanece "gated and unpromoted" mientras no se resuelva una condicion de abstencion restringida. Es util como ejemplo de publicacion con trazabilidad de recibos, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer de generacion de texto; arquitectura del base no disponible |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; tamano del repo 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 ("r16 resume") entrenado mediante ajuste supervisado (SFT) sobre el modelo base SZLHOLDINGS/SZL-Khipu-1.5B. La model card indica que el modelo base se tomo de una ruta local del volumen de entrenamiento ("local estate copy, not an HF id"), por lo que la relacion exacta con el repositorio base del Hub no esta documentada en la tarjeta. No se detalla la arquitectura interna del modelo base (tipo de transformer, atencion, normalizacion) ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO.

Los unicos datos medidos disponibles provienen de `model_receipt.json`: 200 pasos de entrenamiento, perdida inicial 13,62586784362793, perdida minima 12,88880615234375, perdida final 12,96807861328125, tiempo de ejecucion 150,9 segundos y una GPU. La reduccion de perdida es de aproximadamente el 5 % respecto al valor inicial, lo que indica un ajuste escaso. La tarjeta no documenta innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto en ingles, segun el pipeline declarado (`text-generation`).
- Ajuste de estilo o dominio mediante LoRA sobre el modelo base; la tarjeta no especifica que tarea concreta de SFT se optimizo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documentan capacidades especiales (vision, audio, modo de pensamiento con etiquetas think, etc.).
- No se documenta ninguna evaluacion cualitativa; la tarjeta declara explicitamente "no quality claims made on this card".

## Casos de uso

- Experimentacion con adaptadores LoRA: el repositorio sirve para probar el flujo de carga de un adaptador PEFT sobre el modelo base SZLHOLDINGS/SZL-Khipu-1.5B en entornos de investigacion, aunque no hay garantia de calidad del ajuste.
- Reproduccion de recibos de entrenamiento: el fichero `model_receipt.json` y la seccion de auditoria permiten verificar la trazabilidad de una ejecucion de SFT (pasos, perdida, tiempo, GPU), util para estudiar practicas de documentacion reproducible.
- Pruebas de infraestructura de despliegue PEFT: sirve como artefacto ligero para validar pipelines de carga de adaptadores en bibliotecas como `peft` o `transformers` antes de usar adaptadores mas grandes.
- Evaluacion de riesgos de modelos no promocionados: la tarjeta indica que el modelo base esta "gated and unpromoted" por una condicion de abstencion no resuelta, lo que lo convierte en un caso de estudio sobre controles de publicacion.
- Comparacion de tecnicas de ajuste: al disponer de perdidas registradas (inicial, minima y final), puede usarse como referencia en estudios sobre convergencia de LoRA con rangos bajos (r16).
- Docencia sobre licencias y gobierno de modelos: el uso de Apache 2.0 junto con etiquetas de gobierno ("measured truth doctrine") permite ilustrar como se documentan restricciones y estados de publicacion en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, y declara explicitamente que no emite afirmaciones de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador es ligero (repo de 0,0 GB), pero la VRAM depende del modelo base de 1,5 B de parametros, cuyo formato y cuantizacion no se documentan.
- GPU recomendadas: no disponible. El unico dato de hardware es que el entrenamiento se ejecuto en una sola GPU durante 150,9 segundos, sin especificar modelo.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida, no indicadas en la tarjeta.
- Opciones de despliegue: carga mediante la biblioteca `peft` (segun `library_name: peft`) sobre el modelo base en `transformers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion con alternativas.

## Limitaciones y advertencias

- La model card no emite ninguna afirmacion de calidad y remite unicamente a recibos de entrenamiento; no hay evidencia de que el adaptador mejore al modelo base.
- La perdida apenas varia durante el entrenamiento (ratio final/inicial de 0,95), lo que sugiere un ajuste muy limitado en los 200 pasos registrados.
- El modelo base figura como "UNKNOWN" en el YAML de la tarjeta y como "gated and unpromoted" por una condicion de abstencion restringida no resuelta; no se recomienda su uso en produccion.
- El modelo base se tomo de una copia local del volumen de entrenamiento, no de un identificador del Hub, lo que dificulta la reproducibilidad exacta.
- Solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad; al ser un adaptador sobre un base no evaluado, estos riesgos son desconocidos.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero las restricciones del modelo base (estado gated) deben verificarse por separado antes de cualquier despliegue.
- El recuento de parametros del Hub no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El nombre "Amawta" es una propuesta de visualizacion en un registro de nombres, no una promocion del modelo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-sft-v2
- Modelo base referenciado: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-sft-v2/blob/3f93eaa23fe9ae6ba52b44ff48d65627ea75e1a1/model_receipt.json
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
