# OrkhonAI/Orkhon-Bilge-gemma3-27b-translate-MLX-4bit

## Resumen

Orkhon-Bilge-gemma3-27b-translate-MLX-4bit es una conversion a formato MLX y cuantizacion a 4 bits del modelo Bilge-gemma3-27B-translate, desarrollado originalmente por TÜBİTAK BİLGEM a partir de Gemma 3 27B mediante preentrenamiento continuado y ajuste fino orientado a traduccion turco-ingles. La conversion la firma OrkhonAI, un tercero que no ha reentrenado los pesos: unicamente los ha transformado para su ejecucion en Apple Silicon. El resultado son 27.009.346.304 parametros almacenados con aproximadamente 4,5 bits por peso en un repositorio de 15,2 GB.

El modelo resuelve un problema concreto: ejecutar un traductor de 27B en hardware de Apple (chips M-series) sin necesidad de GPU dedicada, manteniendo el pipeline de traduccion bilingue turco-ingles del modelo original. Es relevante para desarrolladores que trabajan en local sobre macOS y necesitan un traductor de calidad media-alta con un consumo de memoria contenido (unos 15,4 GB en pico segun las mediciones del autor).

Se trata de un derivado de Gemma, por lo que hereda la licencia Gemma y las restricciones adicionales de TÜBİTAK BİLGEM. La model card advierte explicitamente de que es una conversion de terceros no avalada ni probada por los autores originales, y de que la entrada de imagen del modelo base no esta incluida: estos ficheros son solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 27B), conversion MLX |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (aproximadamente 4,5 bits por peso) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use + TÜBİTAK Bilge Additional Terms |
| Formato de pesos | safetensors (MLX), cuantizacion 4-bit |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 3 27B, un transformer decoder-only de Google. Sobre esa base, TÜBİTAK BİLGEM aplico preentrenamiento continuado y ajuste fino para especializarlo en traduccion turco-ingles, dando lugar a Bilge-gemma3-27B-translate. OrkhonAI no ha reentrenado nada: ha convertido los pesos sin modificar de la revision `e9e6fcf` del modelo base a MLX y los ha cuantizado a 4 bits para Apple Silicon, con mlx-lm 0.32.2.

La innovacion tecnica de esta ficha es la propia conversion: empaquetado MLX de 4,5 bits por peso que reduce el modelo a 15,2 GB, con un tokenizer re-guardado por mlx-lm cuyo vocabulario y tablas de merge son identicos al original (solo cambia la serializacion de `added_tokens`). El autor verifico la equivalencia del tokenizer sobre 1.168 lineas y 18.096 tokens de texto variado (codigo, URLs, numeros largos, CRLF, scripts mixtos) sin encontrar divergencias en los ids. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Traduccion bidireccional turco-ingles, con el prompt del modelo original indicando el idioma destino como `Turkish` o `English`.
- Generacion de texto general en turco e ingles, heredada de Gemma 3 27B.
- Traduccion de frases idiomaticas y refranes, aunque con calidad irregular (la propia model card advierte de que el idioma ingles se filtro en una traduccion de expresion idiomatica).
- Manejo de texto con numeros, fechas, URLs y codigo dentro de la traduccion.
- No incluye entrada de imagen: los ficheros son solo texto, aunque el modelo base Gemma 3 sea multimodal.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues fuera del par turco-ingles: no disponible.

## Casos de uso

- Traduccion local en macOS: ejecutar el modelo con mlx-lm sobre un Mac con chip M-series para traducir documentos turco-ingles sin enviar datos a la nube, aprovechando los 15,4 GB de memoria pico medidos.
- Traduccion de documentacion tecnica: el modelo maneja codigo, URLs y numeros dentro del texto, lo que lo hace util para traducir READMEs, manuales de API y guias de instalacion entre turco e ingles.
- Localizacion de interfaces y textos de producto: traducir cadenas de UI y mensajes de error en lotes con temperatura 0 para obtener salidas deterministas y revisables.
- Traduccion de correspondencia y actas administrativas: el ejemplo de la model card sobre un comunicado de presupuesto sugiere utilidad en textos institucionales turcos, aunque requiere revision humana.
- Preprocesado de corpus para investigadores: convertir articulos o datasets turcos a ingles en local antes de alimentar otros pipelines, sin depender de APIs externas.
- Prototipado de asistentes bilingues: usar el modelo como motor de traduccion dentro de un asistente conversacional turco-ingles en un Mac de desarrollo.
- Traduccion de expresiones idiomaticas con supervision: util como primer borrador en traduccion literaria o periodistica, siempre con revision manual por los fallos documentados con modismos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion para estos ficheros cuantizados en la informacion disponible. El autor indica explicitamente que no midio la calidad de traduccion de la version MLX y remite a la model card del modelo original para las puntuaciones del modelo en precision completa.

| Metrica | Valor |
|---|---|
| Velocidad de generacion | 30 tokens/s |
| Memoria pico | 15,4 GB |
| Hardware medido | Mac Studio, M2 Ultra, 128 GB |
| Calidad de traduccion (BLEU, COMET, etc.) | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 15,4 GB en pico para la cuantizacion 4-bit, segun la medicion del autor.
- Hardware recomendado: Apple Silicon con al menos 24-32 GB de memoria unificada; el autor lo probo en un Mac Studio M2 Ultra de 128 GB.
- Cabe en GPU de consumo: no aplica directamente, ya que el formato es MLX (Apple Silicon); para GPUs NVIDIA o AMD habria que usar la build GGUF del mismo autor.
- Opciones de despliegue: mlx-lm (probado con la version 0.32.2); para otras plataformas, la build GGUF en OrkhonAI/Orkhon-Bilge-gemma3-27b-translate-GGUF permite llama.cpp u Ollama.
- Latencia y throughput: 30 tokens/s en M2 Ultra con 128 GB; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Orkhon-Bilge-gemma3-27b-translate-MLX-4bit | 27,0B | no disponible | tr, en | Gemma + terminos Bilge | MLX 4-bit |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | 27B | no disponible | tr, en | Gemma + terminos Bilge | safetensors (precision completa) |
| OrkhonAI/Orkhon-Bilge-gemma3-27b-translate-GGUF | 27B | no disponible | tr, en | Gemma + terminos Bilge | GGUF |
| Gemma 3 27B (original de Google) | 27B | no disponible | multilingue | Gemma Terms of Use | safetensors, GGUF, MLX |

La comparativa se limita a variantes del mismo modelo porque no se dispone de datos de rendimiento que permitan contrastarlo con otros traductores de tamano similar.

## Limitaciones y advertencias

- Conversion de terceros: TÜBİTAK BİLGEM no creo, probo ni avala estos ficheros; el autor lo declara explicitamente.
- Calidad de traduccion no medida en la version cuantizada: la cuantizacion a 4 bits puede degradar la salida respecto al modelo en precision completa, y no hay evaluacion que lo cuantifique.
- Fallos con expresiones idiomaticas: la model card documenta que en una traduccion se colo el idioma ingles dentro de la frase turca ("kedi gibi"), por lo que los modismos requieren revision manual.
- Solo texto: la capacidad de vision del Gemma 3 original no esta incluida en estos ficheros.
- Cobertura limitada a turco e ingles; no hay datos sobre otros idiomas.
- Restricciones de licencia: se aplican los Gemma Terms of Use, la Gemma Prohibited Use Policy y los TÜBİTAK Bilge Additional Terms for Gemma-based models; el uso comercial esta condicionado a esas condiciones y conviene revisarlas antes de desplegar.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, pero inherente a un modelo de lenguaje de 27B; en traduccion se manifiesta como omisiones o invenciones de contenido.
- Longitud de contexto no especificada en la informacion disponible, lo que impide garantizar el comportamiento en documentos largos.
- Sin descargas ni likes en el momento de la consulta: ecosistema minimo y sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrkhonAI/Orkhon-Bilge-gemma3-27b-translate-MLX-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Build GGUF del mismo autor: https://huggingface.co/OrkhonAI/Orkhon-Bilge-gemma3-27b-translate-GGUF
- Licencia Bilge: https://bilge.gov.tr/license
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
