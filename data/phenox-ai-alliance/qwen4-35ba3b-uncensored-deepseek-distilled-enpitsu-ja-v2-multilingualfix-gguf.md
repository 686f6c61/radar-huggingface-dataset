# PhenoX-AI-Alliance/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-MultilingualFix-GGUF

## Resumen

Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-MultilingualFix-GGUF es un paquete de cuantizaciones GGUF publicado por PhenoX-AI-Alliance sobre el modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El paquete integra una cadena de ajustes: un fine-tune DPO sin censura y destilado de DeepSeek (soyaakinohara), una base japonesa (yasono-enpitsu Enpitsu-JA-v2) y una LoRA de correccion multilingue de rango 37 aplicada sobre `lm_head` con escala 1.0 antes de cuantizar.

Su relevancia practica es que ofrece artefactos listos para Ollama y Google Colab en dos perfiles de hardware: `Q8_0` en dos shards para A100 de 80 GB con contexto de hasta 256k tokens, e `IQ3_S` en un unico archivo con matriz de importancia EN+JA para L4 de 24 GB. Ademas incluye un proyector de vision BF16 opcional (`mmproj`), lo que habilita entrada multimodal.

El modelo esta orientado a conversacion en japones e ingles, con soporte de modo de razonamiento mediante etiquetas think, tool calling y uso como agente de codigo. La licencia declarada es Apache-2.0 y los unicos idiomas listados en los metadatos son `ja` y `en`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B en la nomenclatura del modelo |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | Hasta 262.144 tokens (256k) segun la configuracion de Ollama y la model card |
| Tipos de cuantizacion | Q8_0 (dos shards), IQ3_S (archivo unico), BF16 (proyector de vision) |
| Idiomas soportados | Japones (`ja`) e ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas `imatrix.dat` para calibracion) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos derivado de Qwen4-35B-A3B, con 42 capas y tablas N-gram/PLE de aproximadamente 10,7 GiB que en el perfil L4 se mapean a memoria del sistema. El modelo combina una base japonesa (Enpitsu-JA-v2-BF16), un fine-tune DPO sin censura destilado de DeepSeek (soyaakinohara), una variante upstream `nokeepai/Qwen4-35B-A3B-Unbound` y la base original `Qwen/Qwen4-35B-A3B`.

Sobre esos pesos se fusiono una LoRA de correccion multilingue de rango 37 sobre `lm_head` con escala 1.0 en precision BF16 antes de cuantizar. La cuantizacion `IQ3_S` se genero con una matriz de importancia calibrada en ingles y japones (`imatrix.dat`), manteniendo las cabezas `hc_*` en BF16 y el bloque `blk.40` en Q4_K/Q8_0. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con ajuste DPO orientado a reducir rechazos (modelo sin censura).
- Modo de razonamiento activable mediante etiquetas think, con parametros de muestreo diferenciados para Thinking ON y Thinking OFF.
- Tool calling y function calling, con renderizador y parser `qwen4` en Ollama para separar correctamente el bloque de razonamiento.
- Uso como agente de codigo y exploracion multi-archivo, especialmente en el perfil A100 con contexto de 256k.
- Capacidad multimodal opcional mediante el proyector de vision BF16 (`mmproj`, aproximadamente 0,84 GiB).
- Generacion de codigo y edicion localizada de codigo en japones.
- Contexto largo de hasta 262.144 tokens, con advertencia del autor sobre bucles en generaciones muy extensas (2.000-8.000+ caracteres).

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones multi-turno con hasta 256k tokens de contexto, lo que permite mantener el historial completo de una sesion larga sin truncar y con un ajuste DPO que reduce respuestas evasivas.
- Agente de codigo sobre repositorios completos: en A100 con `Q8_0` y `num_ctx 262144`, el modelo puede indexar y razonar sobre bases de codigo extensas, usando tool calling para leer y editar archivos en varios pasos.
- Edicion localizada de codigo en entornos con GPU de 24 GB: la cuantizacion `IQ3_S` cabe en una L4 y permite tareas de chat tecnico y parches puntuales, aunque la exploracion multi-archivo es mas lenta que en A100.
- Asistente de razonamiento con modo Thinking ON: para tareas de matematicas, analisis o planificacion donde se requiere una cadena de razonamiento explicita, con `temperature 0.7`, `top_p 0.90` y `presence_penalty 0.8`.
- Despliegue local con Ollama: el `Modelfile` proporcionado con `RENDERER qwen4`, `PARSER qwen4` y tokens de parada `<|im_start|>`, `<|im_end|>`, `<|endoftext|>` permite servir el modelo en estaciones de trabajo sin infraestructura adicional.
- Procesamiento de documentos con imagenes: el proyector `mmproj` BF16 habilita entrada visual para tareas de descripcion o extraccion de informacion de capturas y documentos escaneados.
- Generacion creativa y conversacional sin filtros: el ajuste sin censura lo hace adecuado para escritura de ficcion o dialogos donde los modelos alineados rechazan contenido, siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para `Q8_0`: aproximadamente 55,9 GiB en dos shards; requiere A100 High-RAM de 80 GB para contexto completo de 256k con Flash Attention y cache KV `q8_0`.
- VRAM para `IQ3_S`: aproximadamente 16,2 GiB con contexto de 64k en L4 de 24 GB, con las tablas N-gram/PLE (aproximadamente 10,7 GiB) mapeadas a RAM del sistema y las 42 capas en GPU.
- Proyector de vision: aproximadamente 0,84 GiB adicionales en BF16.
- GPU recomendadas: A100 80 GB (perfil Q8_0, contexto largo y agentes de codigo), L4 24 GB (perfil IQ3_S, chat y ediciones locales). No se documenta soporte en GPU de consumo tipo RTX 4090 en la informacion disponible.
- Despliegue: Ollama (v0.40+ recomendado) con `RENDERER qwen4` y `PARSER qwen4`; Google Colab (A100 High-RAM o L4); fusion de shards con `llama-gguf-split --merge`.
- Latencia y throughput: no disponibles; la model card solo indica que la exploracion multi-archivo con agentes es significativamente mas lenta en L4 `IQ3_S` que en A100 `Q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-MultilingualFix-GGUF | 35B totales / ~3B activos | 256k | Apache-2.0 | GGUF en Hugging Face (400 descargas) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache-2.0 | Pesos base en Hugging Face |
| yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16 | 35B totales / ~3B activos | no disponible | no disponible | BF16 en Hugging Face |
| soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2 | 35B totales / ~3B activos | no disponible | Apache-2.0 | Pesos en Hugging Face |

Los tres modelos comparables comparten la misma arquitectura base MoE de Qwen4-35B-A3B; la diferencia de esta ficha es el empaquetado GGUF con cuantizaciones calibradas, la fusion de la LoRA multilingue y la configuracion lista para Ollama y Colab. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los rechazos del modelo; el operador debe aplicar sus propias politicas de contenido en produccion.
- La model card upstream marca el modelo como experimental para generaciones muy largas (2.000-8.000+ caracteres) por riesgo de bucles; se recomienda `repeat_last_n 128` y `presence_penalty` ajustado.
- Los parametros de muestreo por defecto de Qwen4 (`temperature=1.0`, `top_p=0.95`, `min_p=0.0`) no producen fluidez optima en japones ni resistencia a bucles en contexto largo; hay que usar los valores recomendados.
- `presence_penalty` no es un `PARAMETER` soportado en `Modelfile` de Ollama; debe pasarse desde el cliente API.
- Los idiomas soportados declarados son solo japones e ingles; el rendimiento en castellano no esta documentado.
- La cuantizacion `IQ3_S` introduce perdida de precision frente a `Q8_0` y degrada la velocidad en tareas agenticas multi-archivo.
- El repo pesa 89,3 GB y el `Q8_0` esta dividido en dos shards que deben fusionarse con `llama-gguf-split --merge` antes de importar en Ollama.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero los modelos base y LoRA fusionados deben verificarse individualmente por sus condiciones de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhenoX-AI-Alliance/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-MultilingualFix-GGUF
- Fine-tune DPO upstream: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2
- Base japonesa: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16
- LoRA multilingue fusionada: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub del autor: https://github.com/PhenoX-AI-Alliance
- GitHub Sponsors: https://github.com/sponsors/PhenoX-AI-Alliance
