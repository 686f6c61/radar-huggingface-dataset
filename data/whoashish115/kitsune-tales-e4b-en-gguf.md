# whoashish115/Kitsune-Tales-E4B-EN-GGUF

## Resumen

Kitsune-Tales-E4B-EN-GGUF es la version cuantizada en formato GGUF del modelo Kitsune-Tales-E4B-EN, un modelo de generacion de texto afinado para escritura creativa, novelas ligeras y fantasia en ingles. Lo desarrolla el usuario whoashish115 y se distribuye bajo licencia Apache 2.0. Los pesos completos del modelo base suman 7.463.013.674 parametros, lo que lo situa en la categoria de modelos de aproximadamente 7B a 8B.

El modelo esta construido sobre una arquitectura de tipo Gemma 4 (segun los tags del repositorio) y se ofrece en dos cuantizaciones GGUF: Q4_K_M (5,30 GB) y Q8_0 (7,97 GB), generadas con llama.cpp en el commit `7fe450e`. El interes practico de esta ficha es que permite ejecutar un modelo afinado para narrativa en hardware de consumo mediante llama.cpp, sin necesidad de GPU de datacenter.

El repositorio tiene 944 descargas y 0 likes en el momento de la consulta, con un tamano total de 13,3 GB. La model card advierte explicitamente de que las metricas de evaluacion publicadas corresponden al modelo bf16 fusionado, no a los ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Gemma 4 (segun tags del repositorio; detalles internos no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Kitsune-Tales-E4B-EN, un modelo de aproximadamente 7,46B de parametros etiquetado como `gemma4` en los tags del repositorio, lo que indica que parte de la familia Gemma 4. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion o si emplea tecnicas como atencion lineal o decodificacion especulativa.

El proceso de entrenamiento documentado incluye una fase de ajuste supervisado (SFT) sobre un dataset propio de fantasia en ingles, publicado como `whoashish115/Kitsune-Tales-EN-Fantasy-SFT`. Existe tambien un adaptador LoRA (`Kitsune-Tales-E4B-EN-LoRA`) y un informe tecnico en el repositorio de GitHub del autor. No se especifica en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a GGUF se realizo con llama.cpp commit `7fe450e` y se verifico con pruebas basicas en CPU.

## Capacidades

- Generacion de texto en ingles orientada a escritura creativa, novelas ligeras y fantasia.
- Generacion de narrativa de formato largo: el ejemplo de uso de la model card emplea `-n 900` tokens de salida.
- Conversacion multi-turno en formato chat de Gemma 4 (etiquetas `turn` de sistema, usuario y modelo).
- Inferencia en CPU mediante llama.cpp, sin requerir GPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Generacion de novelas ligeras y ficcion por capitulos: el modelo esta afinado especificamente sobre un dataset de fantasia en ingles, por lo que puede producir prosa narrativa coherente con el estilo del genero usando el formato de chat de Gemma 4 y prompts de sistema para fijar personajes y tono.
- Prototipado de historias interactivas: al ejecutarse en llama.cpp sobre CPU, permite desplegar un motor de ficcion interactiva en portatiles o servidores sin GPU, con la cuantizacion Q4_K_M (5,30 GB) como opcion mas ligera.
- Asistencia a escritores en fase de borrador: generacion de escenas, dialogos y descripciones de mundo en ingles con control de temperatura (`--temp 0.8 --top-p 0.95 --top-k 50`) para ajustar la creatividad.
- Generacion de contenido de fantasia para juegos de rol de mesa: el modelo puede redactar trasfondos de personajes, descripciones de localizaciones y tramas secundarias a partir de un prompt de sistema con el lore de la campana.
- Experimentacion academica con ajuste fino de modelos Gemma 4: el repositorio publica el dataset SFT, el LoRA y el informe tecnico, lo que permite reproducir o extender el pipeline de afinado sobre la misma base.
- Despliegue en entornos con restricciones de hardware: la version Q8_0 (7,97 GB) ofrece una calidad cercana al modelo bf16 para maquinas con 8-16 GB de RAM, mientras que Q4_K_M reduce el requisito a unos 6 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de evaluacion del modelo fusionado se midieron sobre la version bf16 y no sobre los ficheros GGUF, pero no incluye dichas cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ocupa 5,30 GB en disco y Q8_0 ocupa 7,97 GB; con overhead de contexto y KV cache, se recomienda al menos 8 GB de RAM para Q4_K_M y 12 GB para Q8_0.
- GPU recomendadas: no se especifican en la informacion disponible; al ser un modelo de ~7,5B en GGUF, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores, y en GPU de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para Q4_K_M y 12 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (verificado en CPU por el autor), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en endpoints gestionados.
- Latencia y throughput estimados: no disponibles. El autor solo indica que las cuantizaciones se probaron en CPU sin reportar velocidades.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-EN-GGUF | 7,46B | no disponible | Apache 2.0 | GGUF | Afinado para fantasia y novela ligera en ingles |
| Kitsune-Tales-E4B-EN (bf16) | 7,46B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base fusionado del que derivan los GGUF |
| Kitsune-Tales-E4B-EN-LoRA | no disponible | no disponible | no disponible | LoRA | Adaptador sobre el modelo base |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria (por ejemplo, otros modelos Gemma 4 afinados o modelos de ~7B para escritura creativa). La informacion proporcionada no incluye modelos comparables con metricas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El ajuste fino esta sesgado hacia fantasia y novela ligera, por lo que su rendimiento en dominios tecnicos, codigo o matematicas no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente a los modelos generativos de ~7B; no se han publicado evaluaciones de fidelidad factual.
- Las metricas de evaluacion del modelo fusionado no se han medido sobre los ficheros GGUF, por lo que la calidad real de las cuantizaciones puede diferir de la reportada para bf16.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4; conviene revisar las condiciones de la licencia base de Gemma antes de uso comercial en produccion.
- El repositorio tiene 0 likes y 944 descargas, con poca validacion comunitaria; se recomienda evaluar la calidad de salida antes de integrarlo en produccion.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-GGUF
- Modelo base: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN
- LoRA: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-LoRA
- Dataset SFT: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-EN-Fantasy-SFT
- Demo (Space): https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- Sitio web: https://kitsune-tales-qwen.vercel.app
- GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe tecnico: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- W&B: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
