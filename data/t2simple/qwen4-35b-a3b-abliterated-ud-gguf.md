# T2SIMPLE/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

T2SIMPLE/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF de tipo "dynamic" (UD, Unsloth Dynamic) del modelo Qwen4-35B-A3B en su variante "abliterated", un ajuste que elimina o reduce los mecanismos de rechazo del modelo base para producir respuestas sin filtrado de contenido. El modelo se deriva del repositorio base unsloth/Qwen4-35B-A3B-GGUF y esta pensado para su uso con llama.cpp y otros motores compatibles con GGUF.

La nomenclatura indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, orientada a tareas de razonamiento, contexto largo y entrada de imagen y texto (pipeline image-text-to-text). El repositorio ocupa 272,4 GB e incluye, segun la model card, nueve niveles de cuantizacion y un adaptador LoRA "P3" activo.

Es relevante para desarrolladores e investigadores que necesitan ejecutar localmente un modelo MoE de gran tamano con cuantizacion agresiva, y para equipos de red-teaming que requieren variantes sin alineamiento de seguridad para evaluar robustez. La licencia declarada es Apache-2.0, aunque el caracter "abliterated" implica implicaciones eticas y legales que conviene revisar antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; pipeline image-text-to-text |
| Parametros totales | 35B (segun nomenclatura del ID; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura del ID; sin verificar) |
| Longitud de contexto | No disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dynamic UD, 9 niveles (etiquetas: UD, GSQ, Strata, Basalt, Swift) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos (MoE) con un total declarado de 35B parametros y 3B activos, lo que permite inferencia con coste computacional cercano a un modelo denso de 3B pese a almacenar 35B. El pipeline declarado es image-text-to-text, por lo que el modelo base admite entradas multimodales de imagen y texto. La model card menciona etiquetas de razonamiento y contexto largo, pero no detalla la dimension exacta de la ventana de contexto.

El proceso de "abliteration" se aplica sobre el modelo base para reducir los comportamientos de rechazo, normalmente mediante cirugia de pesos en las direcciones de activacion asociadas a la negativa a responder. La cuantizacion UD (Unsloth Dynamic) asigna precision variable por capa o tensor, y la model card indica tecnicas de "tensor-transplant" y un adaptador LoRA "P3" activo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Soporte declarado de contexto largo (sin cifra concreta).
- Modo de razonamiento (etiquetas think) segun las etiquetas de la model card.
- Comportamiento "uncensored" por el ajuste abliterated: menor tasa de rechazo ante solicitudes sensibles.
- Uso previsto en red-teaming y evaluacion de seguridad.
- Soporte de cuantizacion en nueve niveles GGUF para distintos presupuestos de memoria.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para generar respuestas que un modelo alineado rechazaria, permitiendo a equipos de seguridad probar filtros y clasificadores de contenido con entradas adversarias realistas.
- Investigacion sobre alineamiento y abliteration: permite comparar el comportamiento del modelo base frente a la variante sin filtrado para medir el efecto de la cirugia de pesos en distintas tareas.
- Inferencia local en hardware de consumo: al ser MoE con 3B activos y estar cuantizado en GGUF, puede ejecutarse en GPUs de gama alta de consumo mediante llama.cpp con un coste por token reducido.
- Generacion de texto multilingue en ingles y chino: adecuado para tareas de traduccion o generacion en esos dos idiomas en entornos locales sin conexion.
- Procesamiento de imagen y texto: el pipeline image-text-to-text permite descripcion de imagenes o preguntas visuales en aplicaciones de analisis de documentos o capturas.
- Experimentacion con cuantizacion dinamica: los nueve niveles UD permiten estudiar el compromiso entre calidad y memoria en un mismo modelo.
- Prototipado de asistentes de razonamiento con contexto largo: util para pruebas internas de resumen de documentos extensos, siempre que se valide la ventana real de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el recuento de parametros no esta confirmado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. El repositorio completo ocupa 272,4 GB, pero cada nivel de cuantizacion individual es mucho menor.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado; la arquitectura MoE con 3B activos sugiere viabilidad en GPUs de gama alta de consumo con cuantizaciones bajas, pero no hay datos verificados.
- Opciones de despliegue: llama.cpp (formato GGUF); otros motores compatibles con GGUF no estan documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| T2SIMPLE/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | No disponible | Apache-2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos (sin verificar) | No disponible | Apache-2.0 | GGUF en Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | No disponible | Apache-2.0 | GGUF en Hugging Face |

El modelo base de Unsloth es la referencia directa sin abliteration; la variante de SC117 aparece enlazada en la model card como origen de la familia abliterated. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- El ajuste abliterated reduce los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion propio de los modelos de lenguaje; no hay datos de evaluacion que lo cuantifiquen.
- Soporte de idiomas limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta especificada pese a la etiqueta "long-context".
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.
- La licencia Apache-2.0 es permisiva, pero el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales segun la jurisdiccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni garantias de mantenimiento.
- La model card esta dominada por maquetacion HTML y enlaces a variantes; la documentacion tecnica es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/T2SIMPLE/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante referenciada en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
