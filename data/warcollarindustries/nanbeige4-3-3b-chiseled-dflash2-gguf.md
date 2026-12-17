# WarCollarIndustries/Nanbeige4.3-3B-Chiseled-DFlash2-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-DFlash2-GGUF es un repositorio de modelos borrador (draft models) en formato GGUF destinados a decodificación especulativa con el modelo principal Nanbeige4.3-3B-Chiseled-GGUF. Lo publica WarCollarIndustries como espejo sin modificar de dos releases de Nanbeige LLM Lab bajo licencia Apache 2.0, con hashes SHA-256 idénticos a los ficheros originales. No es un modelo autónomo: no puede responder prompts por sí solo y su única función es proponer tokens que el modelo principal verifica.

El repositorio incluye dos cuantizaciones del draft DFlash2 (Q4_K_M de 514 MB y Q6_K de 720 MB) pensadas para emparejarse con distintas cuantizaciones del modelo principal Chiseled. La relevancia práctica es que permite acelerar la inferencia de un modelo de 3B en llama.cpp mediante decodificación especulativa sin necesidad de reentrenamiento específico.

Los metadatos del Hub indican 872.445.184 parámetros en los pesos completos del modelo base y un tamaño total de repositorio de 1,2 GB. No se dispone de información sobre arquitectura interna, idiomas soportados ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificación especulativa DFlash2) |
| Parametros totales | 872.445.184 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 4096`) |
| Tipos de cuantizacion | GGUF: Q4_K_M (514 MB) y Q6_K (720 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo borrador DFlash2 en la información proporcionada. Por la naturaleza del repositorio, se trata de un draft model diseñado para decodificación especulativa: propone varios tokens candidatos por paso y el modelo principal (Nanbeige4.3-3B-Chiseled) los verifica en paralelo, aceptando o rechazando cada uno. El parámetro `--spec-draft-n-max 7` del ejemplo de llama.cpp sugiere que se pueden proponer hasta 7 tokens por iteración.

Los ficheros son espejos sin modificar de los releases de Nanbeige LLM Lab, con hashes SHA-256 coincidentes con los originales. El autor declara explícitamente que no se realizó reentrenamiento específico para Chiseled. No hay datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa (no genera respuestas completas por sí solo).
- Emparejamiento con el modelo principal Nanbeige4.3-3B-Chiseled-GGUF en llama.cpp.
- Compatibilidad con llama.cpp en builds que soporten los tipos `nanbeige` y `draft-dflash2` (el ejemplo cita el build 13171).
- Soporte de decodificación especulativa con hasta 7 tokens propuestos por paso (`--spec-draft-n-max 7`).
- No dispone de capacidad de tool calling, agentes, visión, audio ni razonamiento multi-paso de forma autónoma, al no ser un modelo generativo completo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Aceleración de inferencia local en llama.cpp: emparejar el draft Q4_K_M con el modelo principal Chiseled en Q3_K_M o Q4_K_M, o el draft Q6_K con Chiseled Q6_K_XL, para reducir la latencia de generación mediante decodificación especulativa verificada.
- Despliegue en equipos con VRAM limitada: el draft Q4_K_M ocupa solo 514 MB, por lo que puede coexistir con el modelo principal en GPUs de consumo sin agotar memoria.
- Servidores de chat con `llama-server`: usar el ejemplo documentado (`llama-server -m ... -md ... --spec-type draft-dflash2 --spec-draft-n-max 7 -ngl 99 -np 1 -c 4096`) para servir conversaciones con contexto de 4096 tokens.
- Evaluación de pipelines de decodificación especulativa: probar distintas parejas draft/principal para medir la tasa de aceptación de tokens en un hardware concreto (el autor reporta pruebas de 96 tokens generados con aceptación de tokens borrador).
- Integración en entornos de desarrollo con presupuesto de memoria ajustado: al ser ficheros GGUF pequeños, se pueden distribuir junto al modelo principal en imágenes de contenedor o repositorios de despliegue.
- Experimentación con cuantizaciones mixtas: comparar el impacto de Q4_K_M frente a Q6_K del draft en el throughput final del sistema completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta que cada emparejamiento generó 96 tokens y aceptó tokens borrador en una prueba local corta con llama.cpp build 13171, sin cifras de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada para el draft: 514 MB (Q4_K_M) o 720 MB (Q6_K), adicionales a la memoria del modelo principal.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo usa `-ngl 99` (descarga completa de capas a GPU).
- Cabe en GPU de consumo: sí, por el tamaño reducido del draft, siempre que quede margen tras cargar el modelo principal.
- Opciones de despliegue: llama.cpp (build con soporte `nanbeige` y `draft-dflash2`, probado con build 13171); para Chiseled FP16 con vLLM se indica usar el draft Safetensors de Nanbeige.
- Latencia y throughput estimados: no disponibles; el autor indica que la velocidad real depende del hardware y la carga de trabajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-DFlash2-GGUF (este) | 872.445.184 (base) | no disponible | Draft GGUF para decodificación especulativa | Apache 2.0 | Hugging Face (espejo) |
| Nanbeige4.3-3B-Dflash2-GGUF (upstream) | no disponible | no disponible | Draft GGUF original | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-Dflash2 (Safetensors) | no disponible | no disponible | Draft Safetensors para vLLM | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-Chiseled-GGUF | no disponible | no disponible | Modelo principal a verificar | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El draft no puede responder prompts por sí solo; requiere siempre un modelo principal compatible.
- No se realizó reentrenamiento específico para Chiseled: el rendimiento depende de la compatibilidad entre draft y modelo principal.
- Requiere un build de llama.cpp que soporte los tipos `nanbeige` y `draft-dflash2`; builds más antiguos no cargarán el modelo.
- Las pruebas reportadas son muy limitadas (96 tokens generados en local), por lo que no hay garantías de ganancia de velocidad en todos los workloads.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo principal Chiseled y del upstream Nanbeige antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled-DFlash2-GGUF
- Modelo principal Chiseled GGUF: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF
- Chiseled FP16: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Upstream Nanbeige4.3-3B-Dflash2-GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF/tree/45d094369a6b9a069431a3b2dd83dcb8bd4d32fc
- Draft Safetensors de Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
