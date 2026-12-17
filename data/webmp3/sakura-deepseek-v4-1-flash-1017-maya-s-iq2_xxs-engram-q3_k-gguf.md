# webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF

## Resumen

Sakura DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF es un empaquetado GGUF cuantizado del checkpoint DeepSeek-V4.1-Flash-1017, publicado por el usuario webmp3 sobre el backbone Maya-S de peasantsmith. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con aproximadamente 748.500 millones de parametros totales en los metadatos del Hub, orientado a generacion de texto conversacional en ingles y chino.

La particularidad de este paquete es que mantiene intacto el backbone cuantizado a IQ2_XXS y solo sustituye las tablas de busqueda Engram (capas 1 y 14) por cuantizacion Q3_K, reduciendo el conjunto principal de 339,478 GB a 262,676 GB (un 22,62 % menos). El autor advierte explicitamente de que no se ha realizado una prueba de inferencia completa, por lo que no hay garantia de calidad de generacion, perplexidad ni velocidad para este paquete exacto.

Es relevante porque permite descargar y ejecutar localmente una variante de un modelo fronterizo de DeepSeek en un formato GGUF de 6 shards, a costa de una cuantizacion muy agresiva del backbone y de un runtime especifico (Project Maya) con un parche Q3_K aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tablas Engram; backbone tipo transformer segun el checkpoint DeepSeek-V4.1-Flash-1017 |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone IQ2_XXS; tablas Engram Q3_K (GGML type 11, 110 bytes por fila de 256 valores); Q6_K en el upstream Maya-S |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards numerados, 262,676 GB / 244,636 GiB) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1017 (revision `1bae0e1088993b9b82de08f59de5be5a34e42170`) y del backbone intermedio peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF (revision `b9e25f34b53806b24e5b18085de6ed5967ad9ed5`). Se desconoce el detalle del entrenamiento original (tokens, composicion del dataset, RLHF/DPO) porque la model card de este paquete no lo documenta.

La innovacion tecnica de este release es la sustitucion de las tablas Engram por Q3_K. Las capas Engram son las capas 1 y 14, con 384.006.168 y 384.016.682 filas respectivamente (768.022.850 filas totales), 256 valores por fila y un payload Q3 total de 84.482.513.500 bytes. Los expertos enrutados no se podan, reentrenan ni recuantizan; los 4 shards del backbone, incluido el tokenizador y los metadatos, se copian tal cual con identidad SHA-256 LFS verificada. El mapeo de tokens derivado del tokenizador, las constantes de hash, los tamanos de bucket y los metadatos de direccionamiento se compararon con el layout fuente. Las muestras de 192 filas Q3 (incluidas filas medias y finales) coinciden con fixtures congelados, pero la model card advierte que las muestras no prueban identidad completa del payload Q6 original.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Arquitectura MoE con enrutamiento de expertos (sin poda en este paquete).
- Tablas Engram para recuperacion de memoria/contexto a traves de busqueda por filas.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con mucha VRAM/RAM: el paquete de 262,676 GB permite cargar el modelo en servidores con ~256-300 GB de memoria combinada, algo inviable con el checkpoint safetensors original de ~510,297 GB.
- Experimentacion con cuantizacion extrema MoE: investigadores que quieran comparar el efecto de IQ2_XXS en el backbone frente a Q6_K o Q4_K, usando las tablas Engram Q3_K como variable controlada.
- Chat conversacional bilingue en/zh en entornos aislados: el tag `conversational` y los idiomas en/zh lo hacen adecuado para prototipos de asistente en ingles y chino sin depender de APIs externas.
- Evaluacion de runtimes alternativos: el paquete esta pensado para Project Maya (revision `ffe2e5e53fd5254e7f3492a20e8ad2b51b26a197`) con el parche `maya-v1.1.22-q3.patch`, por lo que sirve para validar compilacion CUDA/HIP y decodificacion Q3_K en GPU.
- Reproducibilidad y auditoria de releases: el autor publica `build-manifest.json` y `compatibility-check.json` con hashes de cada archivo y comprobaciones de cabeceras, utiles para pipelines de verificacion de artefactos.
- Base para fine-tuning o destilacion sobre un backbone compacto: al ser MIT y estar en GGUF, se puede usar como punto de partida para adaptaciones en entornos con recursos limitados, siempre que se valide la calidad primero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha realizado prueba de inferencia completa, ni mediciones de calidad de generacion, perplexidad, velocidad o encaje en hardware para este paquete exacto. Los benchmarks del upstream no son mediciones de este release.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el conjunto principal pesa 262,676 GB (244,636 GiB); se necesita al menos esa cantidad de memoria combinada GPU+RAM, mas overhead de runtime y contexto. La model card advierte que el tamano de archivo no es consumo de RAM/VRAM ni prueba de que quepa en una maquina concreta.
- GPU recomendadas: no disponibles en la informacion proporcionada; el runtime Project Maya soporta CUDA y HIP, pero la compilacion HIP, la ejecucion en Windows y la carga completa del modelo no se han probado.
- Cabe en consumer GPU: no; 244,636 GiB excede cualquier GPU de consumo (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: Project Maya (revision `ffe2e5e53fd5254e7f3492a20e8ad2b51b26a197`) con el parche Q3_K incluido; llama.cpp, vLLM, Ollama o TGI no estan confirmados para este paquete.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K | 748,5 B (metadatos Hub) | no disponible | sin benchmarks publicados | MIT | GGUF, 262,676 GB |
| peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF (upstream) | no disponible | no disponible | sin benchmarks publicados en esta ficha | no disponible | GGUF, 339,478 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (oficial) | no disponible | no disponible | no disponible | no disponible | safetensors, ~510,297 GB |

El paquete Sakura reduce un 22,62 % el tamano frente al upstream Maya-S, a costa de cuantizar las tablas Engram a Q3_K; no hay datos de calidad comparativa entre ambos.

## Limitaciones y advertencias

- No se ha probado la inferencia completa del paquete: no hay garantia de calidad de generacion, perplexidad ni velocidad.
- La cuantizacion IQ2_XXS del backbone es extremadamente agresiva y puede degradar notablemente la calidad frente al checkpoint oficial en safetensors.
- La etiqueta Q3_K se refiere solo a las tablas Engram, no al modelo completo; el backbone sigue en IQ2_XXS.
- Requiere un runtime especifico (Project Maya en una revision concreta) con un parche Q3_K aplicado; llama.cpp, Ollama, vLLM y TGI no estan confirmados.
- Compilacion HIP, ejecucion en Windows y carga completa del modelo no estan verificadas.
- El modelo solo declara soporte para ingles y chino; otros idiomas pueden degradarse.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero habituales en modelos de este tipo.
- Licencia MIT permite uso comercial, pero la responsabilidad de validar calidad y seguridad recae en el usuario.
- El repo ocupa 262,7 GB y requiere descarga y almacenamiento considerables.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
- Modelo base directo: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF/tree/b9e25f34b53806b24e5b18085de6ed5967ad9ed5
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime Project Maya: https://github.com/mw00/project-maya/tree/ffe2e5e53fd5254e7f3492a20e8ad2b51b26a197
- Variante Sakura Maya-S Engram Q3_K (input congelado): https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
