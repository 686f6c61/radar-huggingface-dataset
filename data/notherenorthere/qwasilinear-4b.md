# NotHereNorThere/QwasiLinear-4B

## Resumen

QwasiLinear-4B es un experimento de investigacion publicado por el usuario NotHereNorThere que parte del checkpoint base Qwen/Qwen3.5-4B y sustituye la mayoria de sus capas de atencion completa por capas nativas Gated DeltaNet (GDN) del propio Qwen3.5. El resultado es una mezcla hibrida de 29 capas GDN y solo 3 capas de atencion completa (capas 3, 19 y 31), seguida de un ajuste fino supervisado (SFT) sobre ejemplos de conversacion generados por el profesor original. El objetivo es reducir el coste del cache KV manteniendo un comportamiento conversacional aceptable.

La motivacion tecnica es la eficiencia en inferencia: el cache KV baja de 32 KiB/token en el Qwen3.5-4B original a 12 KiB/token en BF16, una reduccion de aproximadamente 2,7 veces. El autor lo describe explicitamente como una prueba de investigacion mas que como un modelo listo para produccion, aunque senala que es capaz de mantener una conversacion. El modelo se distribuye en safetensors y GGUF bajo licencia Apache-2.0, con idioma declarado ingles.

Es relevante ahora porque explora una via practica de hibridacion atencion lineal/atencion completa sobre un modelo reciente de Qwen, con metricas publicadas de perplejidad y de recuperacion exacta, lo que permite evaluar el coste real de sustituir atencion por GDN en un modelo small de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (GDN) y atencion completa (29 GDN : 3 full attention) |
| Parametros totales | No disponible (el autor no publica recuento; el tag de parametros de Hugging Face no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publican pesos en BF16 y en formato GGUF; no se detallan variantes de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Capas de atencion completa | 3, 19 y 31 |
| Cache KV | 12 KiB/token en BF16 (frente a 32 KiB/token del Qwen3.5-4B original) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint stock de Qwen3.5-4B y reemplaza las capas de atencion completa 7, 11, 15, 23 y 27 por capas nativas Qwen3.5 Gated DeltaNet. Tras el reemplazo, la distribucion final es de 29 capas GDN frente a 3 capas de atencion completa, situadas en las capas 3, 19 y 31. Los sesgos originales `in_proj_z` e `in_proj_b` de los modulos ajustados se plegaron en sus matrices de proyeccion para que el checkpoint cargue con la implementacion stock `Qwen3_5GatedDeltaNet` con `bias=False`, lo que evita modificaciones en el codigo de inferencia de Qwen.

El ajuste posterior es un SFT sobre ejemplos de conversacion generados por el modelo profesor original, con el dataset Salesforce/wikitext citado en la model card. El autor reporta una NLL de 0,698 en el split v2 de completaciones held-out del profesor y una NLL de 2,6816 en WikiText-103, lo que supone un aumento del 9,45 % en perplejidad respecto al modelo stock. La sonda de recuperacion exacta (exact-recall probe) obtiene 3/3. No se documentan datos sobre numero de tokens de entrenamiento, composicion del dataset de SFT, ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con capacidad declarada por el autor de sostener una conversacion.
- Recuperacion exacta de informacion en pruebas acotadas (3/3 en la sonda del autor).
- Inferencia con cache KV reducido (12 KiB/token en BF16), adecuada para contextos largos con menor consumo de memoria.
- Compatible con endpoints de inferencia estandar (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue no disponible: el modelo declara unicamente ingles.

## Casos de uso

- Servicio de chat conversacional en ingles con restricciones de memoria: el cache KV de 12 KiB/token permite atender sesiones con contextos mas largos en la misma GPU que un Qwen3.5-4B stock, manteniendo turnos de conversacion generados por SFT con profesor.
- Despliegue en GPUs de gama media con vLLM o llama.cpp: al reducir el coste por token en cache, se puede aumentar el numero de peticiones concurrentes en un servidor de inferencia con presupuesto de VRAM ajustado.
- Base para experimentos de investigacion sobre hibridacion atencion lineal/atencion completa: sirve como punto de partida reproducible para medir el impacto de sustituir capas de atencion por GDN sobre perplejidad y recuperacion exacta.
- Evaluacion comparativa de perplejidad y recuperacion: util en pipelines academicos que comparan arquitecturas hibridas frente al modelo base usando WikiText-103 y sondas de recall.
- Generacion de texto en local con GGUF: los pesos en GGUF permiten ejecutar el modelo en portatiles o estaciones con llama.cpp, aunque con la advertencia de que es un experimento de investigacion.
- Prototipado de asistentes conversacionales de bajo coste en ingles, con la advertencia de validar exhaustivamente la calidad antes de pasar a produccion.

## Benchmarks y rendimiento

| Metrica | QwasiLinear-4B | Qwen3.5-4B (stock) | Diferencia |
|---|---|---|---|
| NLL held-out de completaciones del profesor (split v2) | 0,698 | No disponible | No disponible |
| WikiText-103 NLL | 2,6816 | No disponible | +9,45 % PPL |
| Sonda de recuperacion exacta | 3/3 | No disponible | No disponible |
| Cache KV BF16 | 12 KiB/token | 32 KiB/token | ~2,7x menor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El checkpoint en BF16 ocupa en torno a 8 GB en pesos para un modelo de 4B; el repo ocupa 21,1 GB en total porque incluye safetensors y GGUF. El modelo base es de 4B, por lo que se espera un consumo en torno a 9-10 GB en BF16 con cache KV pequeno.
- GPUs recomendadas: no documentadas por el autor. Por tamano, encaja en GPUs consumer con 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) en BF16, y en GPUs profesionales tipo A100 o H100 para despliegues con concurrencia.
- Compatibilidad con GPU consumer: previsiblemente si, en tarjetas con 12 GB o mas en BF16 y en tarjetas de 8 GB usando GGUF cuantizado.
- Opciones de despliegue: vLLM, llama.cpp u Ollama (via GGUF), TGI si la implementacion de Qwen3.5 GDN esta soportada. El checkpoint carga con la implementacion stock `Qwen3_5GatedDeltaNet` con `bias=False`, lo que facilita el despliegue sin cambios de codigo propios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwasiLinear-4B | No disponible (~4B, base Qwen3.5-4B) | No disponible | Hibrida 29 GDN : 3 full attention | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Qwen/Qwen3.5-4B | 4B | No disponible | Transformer con atencion completa | Apache-2.0 | Hugging Face, modelo base |
| Modelos 4B de atencion lineal/hibrida | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparativa mas directa disponible es con el Qwen3.5-4B original: QwasiLinear-4B mantiene la licencia Apache-2.0 y el formato safetensors/GGUF, reduce el cache KV a 12 KiB/token frente a 32 KiB/token y paga un coste de +9,45 % en perplejidad sobre WikiText-103. No hay datos de benchmarks estandar ni de longitud de contexto para ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo describe explicitamente como una prueba de investigacion con capacidad conversacional, no como un modelo validado para produccion.
- Perplejidad en WikiText-103 un 9,45 % peor que el modelo stock, lo que anticipa degradacion en tareas genericas de lenguaje.
- Idiomas: solo ingles declarado; no hay soporte multilingue documentado.
- Longitud de contexto: no disponible, por lo que no se puede garantizar el comportamiento en contextos largos mas alla de las pruebas del autor.
- Riesgo de alucinacion no cuantificado; sin datos de RLHF/DPO que mitiguen este comportamiento.
- Sin benchmarks estandar (MMLU, HumanEval, GSM8K) publicados, lo que impide comparar con otros modelos de la misma categoria.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de validacion en produccion y el caracter experimental del fine-tune aconsejan evaluacion exhaustiva antes de desplegar.
- Los sesgos conocidos no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NotHereNorThere/QwasiLinear-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset citado: https://huggingface.co/datasets/Salesforce/wikitext
