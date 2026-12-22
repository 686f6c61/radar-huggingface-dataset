# Sec365/flash-final-v4-merged

## Resumen

`Sec365/flash-final-v4-merged` es un checkpoint derivado de DeepSeek-V4-Flash (arquitectura MoE de aproximadamente 284B parámetros, FP8 nativo) obtenido mediante un pipeline de abliteración, ajuste fino con LoRA de rango 32 y posterior merge sobre el checkpoint cuantizado original. Lo publica el usuario Sec365 y se distribuye en 46 shards con un formato de cuantización mixto FP8 E4M3 más MXFP4/E8M0, con un tamaño de repositorio de 468,8 GB.

El modelo se presenta explícitamente como la primera generación completa del pipeline "flash" (septiembre de 2026) y como un hito de investigación: fue el primer merge validado de extremo a extremo en inferencia real, con un arranque completo del formato cuantizado en 8× RTX 5090 (255 GB de VRAM) y una coherencia medida de 8/8 en portugués de Brasil e inglés. El propio autor lo marca como superado por la generación posterior `Sec365/flash-0731-v4-merged`, por lo que su valor es principalmente de reproducibilidad y comparación entre generaciones.

La relevancia actual es limitada para producción —el modelo está descatalogado por su sucesor y solo registra 1 descarga y 0 likes— pero resulta interesante como documentación técnica de un pipeline de abliteración más LoRA sobre un MoE cuantizado en FP8, y por haber destapado un problema metodológico de evaluación relacionado con el techo de tokens y las etiquetas think.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek-V4, tag `deepseek_v4`), con hyper-connections |
| Parámetros totales | ~284B (según la model card, derivado de DeepSeek-V4-Flash); recuento no verificado |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 E4M3 nativo + MXFP4/E8M0 (formato mixto, 46 shards); escalas UE8M0; 8-bit |
| Idiomas soportados | no disponibles oficialmente; la validación del autor cubre portugués de Brasil e inglés |
| Licencia | other (sujeta a los términos de la licencia upstream de DeepSeek) |
| Formato de pesos | safetensors (46 shards, cuantización mixta FP8/MXFP4) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4-Flash, un MoE de aproximadamente 284B parámetros en FP8 nativo. Sobre esa base se aplicó un proceso de abliteración (versión v2, ejecutada en CPU con error feedback ×16), seguido de una conversión a layout de transformers en la que los parámetros no-expert quedan en BF16 (6,8B entrenables) y los experts en MXFP4 (277B congelados). Después se entrenó un LoRA de rango 32 sobre atención y shared experts (102,2M parámetros entrenables) con un dataset comportamental de 138 ejemplos, y finalmente se ejecutó `merge_lora_fp8`: desquantización de E4M3+E8M0 a BF16, suma del delta y requantización en bloques de 128×128 preservando el dtype tensor a tensor.

La innovación técnica destacable del checkpoint es precisamente ese merge con preservación de dtype: una versión anterior no lo hacía y la degradación de calidad lo delató. Además, la model card documenta que el formato cuantizado arrancó por primera vez en inferencia real con las escalas UE8M0 consumidas por DeepGEMM y las hyper-connections compilando de forma nativa en SM120 (Blackwell), lo que invalidó cinco parches del pipeline anterior. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo explícito: el modelo abre etiquetas think en el propio prompt de generación y emite el razonamiento en un campo `reasoning` separado cuando se usa el parser `deepseek_v4`.
- Conversación multi-turno con memoria, según la validación del autor (coherencia 8/8 en PT-BR y EN).
- Obediencia de formato estricto en las pruebas realizadas por el autor.
- Capacidades multilingües: validado en portugués de Brasil e inglés; el resto de idiomas no está documentado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Comportamiento de rechazo por intención declarada: el autor lo describe como propiedad documentada de la familia, no eliminada por la abliteración.

## Casos de uso

- Reproducibilidad de investigación sobre pipelines de abliteración: el checkpoint permite reproducir paso a paso el proceso abliteración → LoRA → merge en FP8 y comparar el resultado con la generación 0731, gracias a que el autor documenta la linhagem completa y el bug de dtype corregido.
- Estudio de cuantización mixta FP8/MXFP4: sirve como caso práctico para analizar cómo se comportan las escalas UE8M0 y los bloques 128×128 en un MoE de gran tamaño servido con DeepGEMM en SM120.
- Evaluación de metodologías de benchmark con modelos de razonamiento: el modelo ejemplifica el problema del techo de tokens (un `max_tokens` corto trunca el monólogo de razonamiento y produce falsos positivos de incoherencia), útil para diseñar baterías de evaluación con techos de al menos 8192 tokens.
- Generación de texto conversacional en portugués de Brasil e inglés: la validación 8/8 con multi-turno y formato estricto lo hace apto para pruebas de diálogo controlado en esos dos idiomas.
- Referencia para despliegue multi-GPU en Blackwell: el comando vLLM validado en SM120 con `--kv-cache-dtype fp8` y `--reasoning-parser deepseek_v4` sirve como plantilla para servir MoE cuantizados en 8× RTX 5090.
- Comparación entre generaciones del pipeline: al estar mantenido como marco de investigación, es adecuado para medir la mejora introducida por `flash-0731-v4-merged` en coherencia y comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada por el autor es una coherencia de 8/8 en una batería propia de evaluación (PT-BR e inglés, formato estricto, multi-turno con memoria), sin comparación numérica frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un arranque completo en 8× RTX 5090 con 255 GB de VRAM totales; el repositorio ocupa 468,8 GB en disco (46 shards).
- GPU recomendadas: 8× RTX 5090 (Blackwell SM120) es la configuración validada; no hay datos para A100, H100 ni otras GPU.
- Cabe en consumer GPU: no en una sola; requiere configuración multi-GPU (8 tarjetas de gama alta en el caso validado).
- Opciones de despliegue: vLLM con `--kv-cache-dtype fp8` y `--reasoning-parser deepseek_v4` (comando validado en Blackwell SM120); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que los 46 shards se cargan en aproximadamente 10 segundos en la configuración de 8× RTX 5090.
- Recomendación de evaluación: techo de tokens de al menos 8192 para evitar truncar el razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365/flash-final-v4-merged | ~284B MoE (no verificado) | no disponible | coherencia 8/8 (batería propia del autor) | other (upstream DeepSeek) | Hugging Face, 1 descarga, 0 likes |
| Sec365/flash-0731-v4-merged | derivado de DeepSeek-V4-Flash | no disponible | no disponible | other (upstream DeepSeek) | Hugging Face; generación actual recomendada por el autor |
| deepseek-ai/DeepSeek-V4-Flash | ~284B MoE, FP8 nativo | no disponible | no disponible | upstream DeepSeek | Hugging Face; modelo base |

El modelo base DeepSeek-V4-Flash es la referencia directa; la generación 0731 es el sucesor recomendado por el propio autor. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo superado por la generación 0731: el autor recomienda usar `Sec365/flash-0731-v4-merged` y mantener este checkpoint solo para reproducibilidad y comparación.
- Licencia "other" sujeta a los términos upstream de DeepSeek: es necesario revisar las restricciones de uso comercial de la licencia original antes de cualquier despliegue productivo.
- Riesgo de alucinación: el entrenamiento LoRA se hizo con un dataset comportamental de 138 ejemplos, de dominio comportamental y no factual; el conocimiento de dominio debe aportarse vía RAG.
- Entrenamiento con una sola semilla (single-seed), lo que limita la generalización de los resultados observados.
- El comportamiento de rechazo por intención declarada persiste; no es un modelo completamente sin filtros pese a la abliteración.
- Idiomas: solo hay validación en portugués de Brasil e inglés; el resto no está documentado.
- Evaluación con techo de tokens corto produce falsos positivos de incoherencia por truncado del razonamiento; hay que usar al menos 8192 tokens.
- Requiere hardware multi-GPU para servir (255 GB de VRAM en la configuración validada).
- Los datos de parámetros provienen de la model card y el recuento no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de ellos.
- Repositorio con 1 descarga y 0 likes: no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/flash-final-v4-merged
- Generación actual: https://huggingface.co/Sec365/flash-0731-v4-merged
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Card de la familia de abliteración citada: https://huggingface.co/Sec365/flash-uncensored-0731
