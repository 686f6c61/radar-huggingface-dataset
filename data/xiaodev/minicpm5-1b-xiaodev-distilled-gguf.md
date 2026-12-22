# XiaoDev/MiniCPM5-1B-XiaoDev-Distilled-GGUF

## Resumen

MiniCPM5-1B-XiaoDev-Distilled-GGUF es una distribucion cuantizada en formato GGUF del modelo destilado MiniCPM5-1B-XiaoDev-Distilled, publicado por el usuario XiaoDev. Se trata de una adaptacion de la familia MiniCPM5-1B de OpenBMB, con aproximadamente 1.080 millones de parametros, orientada a generacion de texto conversacional en chino e ingles. El modelo base combina destilacion desde varios modelos profesores (segun el propio nombre del repositorio: Xing4.1, Dots3, Opus4.7, DeepSeekV4.1, SenseNova6.8 y AtriaDawn) sobre el esqueleto MiniCPM5-1B.

La relevancia de esta ficha reside en que ofrece tres variantes de cuantizacion (Q8_0, Q5_K_M e IQ4_XS) generadas de forma independiente a partir del mismo GGUF F16, con metricas publicadas de velocidad de decodificacion y de acuerdo con la referencia BF16. Esto permite desplegar un modelo de ~1B parametros en hardware de consumo con latencias muy bajas (hasta 265,5 tok/s en la variante IQ4_XS segun el autor) manteniendo una fidelidad razonable respecto al modelo sin cuantizar.

El modelo se publica bajo licencia Apache 2.0, con soporte declarado para chino e ingles, y esta etiquetado como compatible con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en MiniCPM5-1B (detalles de capas y atencion no disponibles) |
| Parametros totales | 1.080.632.832 (~1,08B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, IQ4_XS (generadas desde un mismo GGUF F16) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 3,3 GB con las tres variantes) |

## Arquitectura y entrenamiento

El modelo es una version cuantizada del checkpoint XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, que a su vez parte de MiniCPM5-1B de OpenBMB. El nombre del checkpoint base sugiere un proceso de destilacion de conocimiento desde multiples modelos profesores hacia el modelo MiniCPM5-1B, aunque la model card no detalla el dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: las tres variantes se generaron de forma independiente a partir del mismo GGUF F16, conservando los embeddings de tokens en F16 y los pesos de normalizacion en F32. La variante Q8_0 usa Q8_0 en capas lineales y en la cabeza de salida con una escala por cada 32 pesos; Q5_K_M emplea Q5_K para la mayoria de pesos y la cabeza de salida, Q8_0 para las proyecciones K/V y Q6_K para las proyecciones down del feed-forward; IQ4_XS usa IQ4_XS para la mayoria de pesos, Q5_K para proyecciones V y tres proyecciones down del feed-forward, e IQ4_NL para la cabeza de salida.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento y respuesta a instrucciones derivados del proceso de destilacion del modelo base.
- Capacidad de generacion de codigo y matematicas inferida del entrenamiento del modelo base, aunque no se documenta explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Chat local en hardware de consumo: la variante IQ4_XS, con 265,5 tok/s de velocidad de decodificacion segun el autor, permite ejecutar un asistente conversacional en tiempo real en GPU consumer o incluso en CPU con llama.cpp, manteniendo un acuerdo del 70,41% con la referencia BF16.
- Atencion al cliente automatizada en chino e ingles: el modelo puede gestionar conversaciones multi-turno en ambos idiomas con un coste computacional muy bajo, adecuado para despliegues en edge o entornos con recursos limitados.
- Clasificacion y enrutado de consultas: con ~1B parametros y baja latencia, el modelo es apto para tareas de preprocesado como deteccion de intencion o etiquetado de tickets antes de pasar a un modelo mayor.
- Generacion de texto en aplicaciones moviles o embebidas: el formato GGUF y las variantes Q5_K_M e IQ4_XS permiten integrar el modelo en aplicaciones de escritorio o moviles mediante llama.cpp u Ollama.
- Prototipado rapido de pipelines de NLP: la variante Q8_0, con un 100% de acuerdo con BF16 en las metricas publicadas, sirve como sustituto fiel del modelo sin cuantizar para validar flujos antes de desplegar el modelo completo.
- Experimentacion academica con destilacion y cuantizacion: el repositorio documenta el proceso de cuantizacion y las metricas de fidelidad, lo que lo convierte en un caso de estudio util para investigar el impacto de distintas estrategias de cuantizacion en modelos pequenos.
- Generacion de resumenes y reescritura de texto: tareas de procesamiento de lenguaje natural de proposito general en chino e ingles donde el coste por token es critico.

## Benchmarks y rendimiento

La model card publica metricas de velocidad de decodificacion y de fidelidad respecto a BF16 para las tres variantes de cuantizacion:

| Metrica | Q8_0 | Q5_K_M | IQ4_XS |
|---|---|---|---|
| Velocidad de decodificacion (tok/s) | 113,8 | 183,9 | 231,2 (hasta 265,5) |
| Acuerdo de eleccion con BF16 | 100% | 95,75% | 85,20% (70,41% en el peor caso) |
| Perplejidad / KL / acuerdo top-token | Publicado en grafica, valores numericos no disponibles | Publicado en grafica, valores numericos no disponibles | Publicado en grafica, valores numericos no disponibles |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para Q8_0, 0,8 GB para Q5_K_M y 0,6-0,7 GB para IQ4_XS, considerando los ~1,08B parametros mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Compatible con endpoints de Hugging Face segun los metadatos.
- Latencia y throughput estimados: 113,8 tok/s (Q8_0), 183,9 tok/s (Q5_K_M) y 231,2-265,5 tok/s (IQ4_XS) segun las graficas publicadas por el autor; el hardware de referencia no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev-Distilled-GGUF | ~1,08B | No disponible | Apache 2.0 | GGUF | Tres variantes de cuantizacion con metricas de fidelidad publicadas |
| MiniCPM5-1B (OpenBMB) | ~1B | No disponible | No disponible en esta ficha | No disponible | Modelo base original de OpenBMB |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | Safetensors, GGUF | Alternativa de tamano similar con soporte multilingue amplio |
| Llama-3.2-1B-Instruct | ~1,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | Safetensors, GGUF | Alternativa de tamano similar, licencia mas restrictiva |

Los datos de MiniCPM5-1B original y de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo destilado de multiples profesores y entrenado principalmente en chino e ingles, es probable que herede sesgos de esos datos.
- Riesgo de alucinacion: presente como en cualquier modelo de ~1B parametros; la cuantizacion agresiva (IQ4_XS) reduce el acuerdo con BF16 al 70,41% en el peor caso, lo que puede aumentar errores en tareas sensibles.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; no hay informacion sobre la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los profesores de destilacion pueden tener sus propias condiciones que conviene verificar antes de produccion.
- Caveats para produccion: las metricas de velocidad se publicaron sin especificar el hardware de referencia; la variante IQ4_XS prioriza latencia sobre fidelidad; el modelo tiene pocas descargas (552) y cero likes, por lo que su validacion comunitaria es limitada.
- El nombre del checkpoint base incluye referencias a modelos propietarios (Opus4.7, DeepSeekV4.1) cuya relacion exacta con el proceso de destilacion no se detalla en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/XiaoDev/MiniCPM5-1B-XiaoDev-Distilled-GGUF
- Modelo base: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- MiniCPM5-1B de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-1B
