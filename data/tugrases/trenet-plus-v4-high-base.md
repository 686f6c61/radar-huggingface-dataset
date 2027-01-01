# Tugrases/trenet-plus-v4-high-base

## Resumen

trenet+-v4-high-base es un modelo de lenguaje base en turco entrenado desde cero por Tugrases. Cuenta con 115,5 millones de parametros y una arquitectura decoder-only Transformer propia denominada `trenet4`, con 19 capas, dimension 704, 11 cabezas de atencion y FFN con activacion ReLU². Se ha preentrenado con 12 mil millones de tokens de texto turco general (web, corpus, material educativo, matematicas, pregunta-respuesta y algo de codigo).

El modelo no es un modelo de chat: esta disenado para continuar texto, no para mantener conversaciones. Para uso conversacional el autor remite a la variante `trenet-plus-v4-high`. Su relevancia radica en ser un ejercicio de entrenamiento from-scratch para turco con licencia MIT, util como base para fine-tuning o para investigar modelos pequenos en idiomas de recursos medios.

Su ventana de contexto es de 2.048 tokens y el tokenizador es un BPE byte-level turco de 8.192 tokens. El repositorio pesa aproximadamente 231 MB en float16 y el modelo no se carga con la libreria `transformers` estandar, sino con el codigo propio incluido en la carpeta `trenet/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `trenet4`: decoder-only Transformer, 19 capas, 704 de dimension, 11 cabezas, FFN ReLU² |
| Parametros totales | 115.520.582 (115,5 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer decoder-only propia (`trenet4`) con 19 capas, dimension de modelo 704, 11 cabezas de atencion y una capa feed-forward con activacion ReLU². El tokenizador es un BPE byte-level de 8.192 tokens disenado para turco. Los identificadores especiales incluyen `<|endoftext|>` (id 0, frontera de documento), `<|user|>` (id 3) y `<|assistant|>` (id 4).

El entrenamiento se realizo durante 45.776 pasos con el optimizador Muon, sobre 12 mil millones de tokens (aproximadamente 10.900 millones de tokens unicos) con contexto de 2.048 tokens. La composicion del corpus incluye texto web y de corpus en turco general, texto educativo, matematicas, pares de pregunta-respuesta y una cantidad menor de codigo. Ningun dominio se repitio mas de 1,3 veces de media. El autor no publica el detalle del conjunto de datos ni si hubo fases de RLHF o DPO (aparentemente se trata de un modelo puramente de preentrenamiento).

## Capacidades

- Generacion de texto en turco por continuacion de prompt (modelo base, sin formato de chat obligatorio).
- Modelado de lenguaje y juicio gramatical en turco (buen rendimiento en TurBLiMP).
- Capacidad limitada de razonamiento y conocimiento del mundo: los benchmarks de comprension y conocimiento dan resultados cercanos al azar.
- No es un modelo de chat; el autor indica explicitamente que no debe usarse para conversacion directa.
- No dispone de soporte documentado de tool calling, function calling, agentes ni multi-step reasoning.
- No dispone de capacidades de vision ni audio.
- Idiomas: solo turco.

## Casos de uso

- Fine-tuning para tareas especificas de turco: al ser un modelo base con licencia MIT y 115 millones de parametros, se puede ajustar en una sola GPU consumer para clasificacion de texto, extraccion de informacion o generacion controlada.
- Autocompletado y continuacion de texto en turco: sirve como base para sistemas de escritura asistida o generacion de borradores donde se requiera un modelo pequeno y desplegable localmente.
- Investigacion linguistica y evaluacion de modelos pequenos en turco: el autor publica resultados en TurBLiMP, XCOPA-TR, HellaSwag-TR y otros, lo que facilita su uso como referencia en estudios comparativos de idiomas de recursos medios.
- Generacion de datos sinteticos en turco: puede usarse para producir continuaciones de texto que alimenten pipelines de aumentacion de datos, siempre con revision humana por el riesgo de alucinacion.
- Prototipado educativo: al no requerir `transformers` y poder ejecutarse en CPU, es adecuado para ensenar conceptos de inferencia y fine-tuning con modelos de menos de 200 MB.
- Generacion de texto en entornos con recursos muy limitados: con 231 MB en float16 y la posibilidad de ejecutarse en CPU, cabe en dispositivos sin GPU para tareas de continuacion de texto no criticas.

## Benchmarks y rendimiento

Resultados con lm-eval (definiciones oficiales, 0-shot):

| Tarea | Precision (%) | Azar (%) |
|---|---:|---:|
| TurBLiMP (juicio gramatical, media de 16 fenomenos) | 91,4 | 50 |
| XCOPA-TR | 58,4 | 50 |
| HellaSwag-TR | 31,0 | 25 |
| ARC-Easy-TR | 43,0 | 25 |
| ARC-Challenge-TR | 21,9 | 25 |
| Belebele-TR | 24,3 | 25 |
| TurkishMMLU (media de 9 materias) | 19,1 | 20 |

Resultados con el codigo de evaluacion propio del proyecto (0-shot / 5-shot; en Belebele-TR y TurkishMMLU las opciones no se incluyen en el prompt, por lo que no son comparables con los resultados oficiales):

| Tarea | 0-shot | 5-shot |
|---|---:|---:|
| XCOPA | 58,0 | 58,6 |
| HellaSwag | 32,3 | 31,3 |
| WinoGrande | 51,0 | 51,8 |
| ARC-C | 26,8 | 25,9 |
| ARC-E | 38,3 | 44,5 |
| PIQA | 62,0 | 62,3 |
| Belebele | 32,0 | 32,0 |
| TurkishMMLU | 19,1 | 20,8 |
| Media | 39,9 | 40,9 |

El propio autor resume que el modelo ha aprendido bien la gramatica turca, pero que en tareas de conocimiento y razonamiento se queda cerca del nivel de azar.

## Requisitos de hardware

- VRAM estimada: aproximadamente 231 MB en float16 para los pesos; menos de 1 GB en la practica incluyendo tokenizador y buffers de inferencia.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (incluso integradas) y funciona en CPU sin GPU.
- Opciones de despliegue: el autor distribuye un `generate.py` propio y requiere PyTorch 2.5 o superior, `tokenizers`, `safetensors` y `huggingface_hub`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el modelo no se carga con `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados por el autor frente a otros modelos de la misma categoria. Como referencia de categoria (modelos base pequenos multilingues o en idiomas de recursos medios), podrian considerarse alternativas como modelos tipo GPT-2 small o pequenos modelos entrenados from-scratch en otros idiomas, pero no se ha facilitado informacion de rendimiento comparable. Por tanto, la comparativa concreta con parametros, contexto, benchmarks y licencia de alternativas: no disponible.

## Limitaciones y advertencias

- No es un modelo de chat: el autor advierte explicitamente que genera continuaciones y puede producir texto incorrecto o inapropiado.
- Riesgo alto de alucinacion: el propio autor muestra un ejemplo de continuacion inventada sobre Turquia en la model card.
- Rendimiento cercano al azar en tareas de conocimiento y razonamiento (TurkishMMLU 19,1; ARC-Challenge 21,9; Belebele 24,3).
- Ventana de contexto corta (2.048 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo turco; no se documenta soporte multilingue.
- No se publica el detalle del conjunto de datos de entrenamiento ni de posibles filtrados, lo que dificulta evaluar sesgos.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero al ser un modelo base sin alineacion conviene aplicar filtros de seguridad aguas arriba en produccion.
- Compatibilidad limitada: no se integra con `transformers`, lo que exige usar el codigo del autor en la carpeta `trenet/`.

## Enlaces

- Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v4-high-base
- Variante conversacional: https://huggingface.co/Tugrases/trenet-plus-v4-high
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
