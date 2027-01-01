# SLM-Records/SurjoLabs__Surjo-50m

## Resumen

Surjo-50M es un modelo de lenguaje autoregresivo de 53,8 millones de parámetros desarrollado por SurjoLabs, construido sobre la arquitectura propietaria Gen-3 Surjo. Combina atención lineal Gated DeltaNet-2 (GDN-2) con atención completa XSA (Subtractive Attention) en un núcleo recurrente con pesos compartidos que se ejecuta en dos pasadas, alcanzando una profundidad computacional efectiva de 18 capas con la huella de memoria y la latencia de un modelo físico de 10 capas.

El modelo está preentrenado sobre 20.000 millones de tokens con una mezcla que prioriza texto general (60% FinePhrase, 20% DCLM), matemáticas (10% FineMath) y código Python (10% Cornstack Python), con una ventana de contexto de 1024 tokens durante el preentrenamiento y 2048 tokens como máximo. Su vocabulario es de 32.768 tokens con BPE personalizado y embeddings atados a la proyección de salida.

Es relevante para la investigación en arquitecturas híbridas eficientes: demuestra que un modelo de menos de 60 millones de parámetros puede incorporar mecanismos de atención lineal con kernels fusionados (Flash Linear Attention) y atención completa en las capas de frontera, ofreciendo un punto de partida reproducible y con licencia Apache 2.0 para experimentar con modelos recurrentes de bajo coste. No obstante, el modelo es únicamente de preentrenamiento base: para conversación e instrucciones existe una variante SFT separada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente: GDN-2 (atención lineal) + XSA (atención completa subtractiva) |
| Parámetros totales | 53.794.224 (~53,8 M) |
| Parámetros activos | No disponible (no es MoE; el núcleo recurrente comparte pesos en 2 pasadas) |
| Longitud de contexto | 1024 tokens en preentrenamiento; 2048 máximo |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el modelo no documenta variantes GGUF/int4/int8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `trust_remote_code` y código personalizado) |
| Capas físicas | 10 (1 prelude + 8 en el tronco recurrente + 1 coda) |
| Profundidad efectiva | 18 capas (2 pasadas recurrentes) |
| Dimensión oculta | 512 |
| Dimensión intermedia | 1536 |
| Configuración de atención | GQA: 8 cabezas de consulta, 4 cabezas KV; dimensión de cabeza 64 |
| Atención lineal | GDN-2 (K: 64, V: 64, 8 cabezas V) |
| Vocabulario | 32.768 tokens (BPE personalizado, embeddings atados) |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura Gen-3 Surjo es un transformer híbrido con un patrón de tres bloques. La capa 0 (prelude) es una capa de atención completa con proyección subtractiva de valores (XSA) que ancla el contexto. El tronco recurrente (capas 1 a 8) se ejecuta dos veces con pesos compartidos y se organiza en dos grupos intercalados de 3 capas de atención lineal GDN-2 seguidas de 1 capa de atención completa XSA (es decir, el patrón GDN-2, GDN-2, GDN-2, XSA repetido dos veces). La capa 9 (coda) es una capa final de atención completa XSA. Las capas GDN-2 usan kernels recurrentes troceados y fusionados mediante Flash Linear Attention (FLA). La proyección de salida comparte pesos con la capa de embeddings de 32.768 tokens.

El preentrenamiento consume 20.000 millones de tokens en 20.000 pasos a aproximadamente 1 millón de tokens por paso y una longitud de secuencia de 1024 tokens. La mezcla de datos es 60% FinePhrase, 20% DCLM, 10% FineMath y 10% Cornstack Python. El optimizador es híbrido: Muon con learning rate máximo de 0,02 y AdamW con learning rate máximo de 0,0036. No se documenta RLHF, DPO ni ninguna otra etapa de ajuste por preferencias; la variante alineada para instrucciones se publica por separado como Surjo-50M-SFT-Only.

## Capacidades

- Generación de texto autoregresiva en inglés, con ventana de 1024 tokens en preentrenamiento y hasta 2048 tokens como máximo.
- Capacidad básica de razonamiento lingüístico y sentido común, reflejada en los benchmarks de PIQA y HellaSwag.
- Aritmética elemental y razonamiento matemático de nivel bajo-medio (ArithMark-3, datos de FineMath).
- Generación de código Python (10% del corpus de preentrenamiento).
- Procesamiento de secuencias con mecanismos de atención lineal que reducen el coste por token frente a la atención cuadrática, gracias a GDN-2 y FLA.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso dirigido ni modo de razonamiento explícito.
- No es multimodal: no hay visión, audio ni capacidades de otro tipo.
- Es un modelo base (preentrenado): no está ajustado para seguir instrucciones ni para conversación; para ello el autor remite a Surjo-50M-SFT-Only.

## Casos de uso

- Investigación en arquitecturas recurrentes eficientes: el modelo sirve como banco de pruebas reproducible (Apache 2.0, 53,8 M de parámetros) para comparar atención lineal GDN-2 frente a atención completa XSA con pocos recursos de GPU.
- Completado de texto y prototipado de lenguaje en inglés: con 20.000 millones de tokens de corpus general, puede generar continuaciones plausibles en tareas de baja exigencia y contexto corto (≤1024 tokens) para validar pipelines de inferencia.
- Experimentación con pesos compartidos y profundidad efectiva: permite estudiar el efecto de dos pasadas de un tronco recurrente de 8 capas sobre la calidad frente a un modelo de 10 capas sin recurrencia.
- Base para fine-tuning con SFT: al ser un base model de 53,8 M con embeddings atados y vocabulario de 32.768 tokens, es un punto de partida barato para afinar tareas concretas de dominio (clasificación, extracción, generación restringida) en inglés.
- Benchmarking de kernels FLA y despliegue personalizado: útil para medir latencia y throughput de TensorRT/perfilado con código remoto y kernels de atención lineal en entornos de desarrollo.
- Educación y divulgación técnica: por su tamaño reducido y su código custom, es adecuado para explicar en un curso o taller cómo se implementa un híbrido GDN-2 + XSA y para inspeccionar tensores y capas.
- No es adecuado para producción interactiva en inglés con conversación multi-turno ni para tareas de tool calling, agentes o razonamiento complejo: esas capacidades no están documentadas para este checkpoint base.

## Benchmarks y rendimiento

| Benchmark | Puntuación |
|---|---|
| PIQA | 63,11% |
| ARC-Easy | 44,99% |
| ArithMark-3 | 37,90% |
| HellaSwag | 31,37% |
| ARC-Challenge | 25,94% |
| Int Index | 16,40 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible; la tabla anterior recoge únicamente las evaluaciones del propio autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 53,8 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 108 MB; en float32, unos 215 MB. El estado de secuencia de atención lineal y la ventana de contexto de 1024-2048 tokens añaden una cantidad reducida de activaciones, por lo que el modelo cabe en prácticamente cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 2060, RTX 3060, RTX 4090, A100, H100, aunque las GPU de gama alta no son necesarias. También es viable en CPU con float32, según el propio ejemplo de uso del autor.
- Cabe en GPU consumer: sí, sin cuantización y en todas las generaciones modernas (por ejemplo GTX 1050 Ti, RTX 3050, RTX 4060, RTX 4090). No se han publicado pesos cuantizados GGUF, int8 ni int4.
- Opciones de despliegue: el autor documenta Hugging Face `transformers` con `trust_remote_code=True`, `accelerate` y la librería Flash Linear Attention instalada desde GitHub (`git+https://github.com/fla-org/flash-linear-attention`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información disponible, y el código personalizado y los kernels FLA complican la compatibilidad con motores estándar.
- Latencia y throughput: no disponibles. El autor afirma que el perfil de latencia y memoria corresponde al de un modelo físico de 10 capas, pero no publica cifras medidas.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada datos de modelos comparables de la misma categoría (SLM de ~50 M con arquitectura híbrida recurrente) ni resultados de benchmarks de terceros que permitan comparar. Se indica "no disponible" en lugar de inventar comparativas.

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surjo-50M (este modelo) | 53,8 M | 1024 (máx. 2048) | Híbrida GDN-2 + XSA | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Surjo-50M-SFT-Only | No disponible | 2048 | No disponible | No disponible | Hugging Face (enlace citado por el autor) |
| Otros SLM comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base preentrenado, no ajustado por instrucciones: no seguirá órdenes ni mantendrá una conversación coherente de forma fiable; para conversación debe usarse la variante SFT.
- Ventana de contexto muy limitada: 1024 tokens durante el preentrenamiento y 2048 como máximo; las tareas que requieran documentos largos o conversaciones multi-turno extensas quedan fuera de su alcance.
- Solo inglés: el vocabulario está entrenado en inglés y no hay soporte multilingüe documentado; el rendimiento en castellano o en otros idiomas será deficiente.
- Riesgo de alucinación: con 53,8 M de parámetros y 20.000 millones de tokens de entrenamiento, el modelo tiene poca capacidad de memoria factual y de razonamiento; no es fiable como fuente de hechos.
- Capacidades muy bajas en los benchmarks: HellaSwag 31,37% y ARC-Challenge 25,94% están cerca de los niveles de azar en tareas de sentido común y razonamiento; no debe usarse en producción para decisión o generación crítica sin supervisión.
- Sin soporte documentado de tool calling, agentes ni multi-step reasoning; no hay justificaciones para integrarlo en pipelines de CI/CD o sistemas agentivos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener avisos de atribución y no garantiza que el código personalizado (`custom_code`) funcione en todos los entornos; el usuario debe instalar dependencias externas (Flash Linear Attention) desde repositorios no estables.
- Requiere `trust_remote_code=True`: ejecutar código remoto del repositorio implica un riesgo de seguridad en producción; debe revisarse y fijarse a un commit concreto.
- Repositorio recién creado y sin tracción: 0 descargas y 0 likes en la consulta; la documentación del autor (model card) no está verificada por terceros.
- El identificador del modelo en la model card (`SurjoLabs/Surjo-50m`) difiere del identificador del repositorio en el Hub (`SLM-Records/SurjoLabs__Surjo-50m`), lo que puede causar errores en scripts de descarga; debe verificarse la ruta correcta antes de usar.
- No se documentan análisis de sesgos; al estar entrenado con corpus como DCLM/FinePhrase en inglés, hereda los sesgos de esas fuentes sin mitigación conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SurjoLabs__Surjo-50m
- Variante ajustada por instrucciones citada por el autor: https://huggingface.co/SurjoLabs/Surjo-50m-SFT-Only
- Librería Flash Linear Attention (dependencia FLA): https://github.com/fla-org/flash-linear-attention
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de la librería de atención lineal: https://github.com/fla-org/flash-linear-attention
- Cita sugerida por el autor (BibTeX): `@software{surjo50m2026, author = {SurjoLabs}, title = {Surjo-50M: Hybrid Recurrent Language Model}, year = {2026}, url = {https://huggingface.co/SurjoLabs/Surjo-50m}}`
- Paper de Gated DeltaNet: no disponible en la información proporcionada
- Blog o paper de SurjoLabs: no disponible en la información proporcionada
