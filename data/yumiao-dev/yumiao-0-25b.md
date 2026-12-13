# yumiao-dev/yumiao-0.25b

## Resumen

Yumiao-0.25B es un modelo de lenguaje bilingüe (chino e inglés) de 244 millones de parámetros entrenado íntegramente desde cero por el autor independiente yumiao-dev. Cubre toda la cadena: tokenizador BPE de 48.000 entradas entrenado por el propio autor, arquitectura tipo Llama, preentrenamiento, ajuste supervisado (SFT) y evaluación, todo ejecutado en un único nodo. No hay destilación ni pesos heredados de ningún checkpoint mayor.

La arquitectura es un decoder pre-norm de 24 capas con d_model 896, atención GQA de 14 cabezas de consulta y 2 de clave/valor, FFN SwiGLU de anchura 2.432, RoPE con theta 10.000 y embeddings atados a la cabeza LM. El contexto es de 2.048 tokens sin extrapolación de longitud. El preentrenamiento consumió 5.760 millones de tokens en 14.648 pasos (42,7 horas en una AMD MI300X con ROCm), y el SFT se hizo sobre 175.833 instrucciones durante 2 épocas.

Su relevancia es educativa y de reproducibilidad: cada cifra del modelo está reconciliada al parámetro y todo el pipeline es replicable. El propio autor advierte que su rendimiento en conocimiento factual y razonamiento multi-paso es prácticamente nulo (C-Eval 24,96 y CMMLU 24,93 frente a la línea base aleatoria de 25,00 en preguntas de cuatro opciones). Sirve como banco de pruebas y referencia de ingeniería, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo Llama: 24 × (RMSNorm → GQA → RMSNorm → SwiGLU), pre-norm |
| Parámetros totales | 243.985.280 (286.993.280 según safetensors, discrepancia con la model card) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens, sin extrapolación |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (datos de entrenamiento no publicados) |
| Formato de pesos | safetensors (archivo único bfloat16 de 548 MB), librería PyTorch |

## Arquitectura y entrenamiento

El modelo sigue la estructura estándar de dos residuales por bloque: `h = x + Attn(RMSNorm(x))` e `y = h + FFN(RMSNorm(h))`. La atención GQA agrupa 14 cabezas de consulta en 2 cabezas de clave/valor (ratio 7:1), con head_dim 64 y RoPE theta 10.000. El FFN SwiGLU proyecta 896 → 2.432 → 896; la anchura 2.432 equivale a ⌈8d/3⌉ redondeado a múltiplo de 128 para alineación de tensor cores. No hay biases ni dropout, RMSNorm con eps 1e-5 y la matriz de embedding (48.000 × 896) está atada a la cabeza LM, lo que ahorra 43 millones de parámetros frente a la versión desatada.

El preentrenamiento usó 5.760 millones de tokens en 14.648 pasos durante 42,7 horas en una única MI300X con ROCm. El ajuste supervisado se hizo sobre 175.833 instrucciones durante 2 épocas, con descenso de la pérdida de validación de 1,7779 a 1,6875. La arquitectura es deliberadamente idéntica a la de Qwen2.5-0.5B (misma profundidad, anchura y disposición de cabezas) para aislar el efecto de los datos y la anchura del FFN en la comparación; las diferencias son la mitad de anchura de FFN, un tercio de vocabulario y 1/16 de contexto. La caché KV con GQA ocupa 24 MiB para 2.048 tokens × 24 capas en bf16, frente a 168 MiB con MHA. No se documentan RLHF ni DPO.

## Capacidades

- Generación de texto bilingüe chino/inglés en dominios conversacionales cortos.
- Identidad y chit-chat breve: el autor indica que es lo que mejor hace.
- Aritmética de un dígito.
- Generación de texto con pipeline `text-generation`.
- No soporta tool calling ni function calling (no documentado).
- No soporta razonamiento multi-paso ni agentes.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo limitado a zh y en.

## Casos de uso

- Docencia y formación en entrenamiento de LLM: el modelo permite recorrer tokenizador, preentrenamiento y SFT con cifras verificables, útil en asignaturas de aprendizaje profundo.
- Reproducción de pipelines desde cero: sirve como referencia para validar infraestructura de entrenamiento (ROCm, MI300X) antes de escalar a modelos mayores.
- Pruebas de tokenizadores bilingües: el vocabulario BPE de 48.000 entrenado sobre zh + en permite experimentar con cobertura de idiomas en corpus pequeños.
- Benchmark de infraestructura y cuantización: con 244 M de parámetros y 548 MB en bf16, es un candidato manejable para medir latencia de vLLM, llama.cpp u Ollama en hardware modesto.
- Generación de texto corto controlada: para completar plantillas o respuestas de identidad en demos, siempre que no se requiera precisión factual.
- Investigación sobre embeddings atados y GQA: permite medir el impacto de estas decisiones a pequeña escala con una contabilidad de parámetros exacta.

## Benchmarks y rendimiento

| Benchmark | Yumiao-0.25B | Línea base aleatoria |
|---|---|---|
| C-Eval (cuatro opciones) | 24,96 | 25,00 |
| CMMLU (cuatro opciones) | 24,93 | 25,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. Los dos únicos datos publicados sitúan al modelo al nivel del azar en conocimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,6 GB en bfloat16 (548 MB de pesos) más la caché KV de 24 MiB a contexto completo; en cuantización de 8 bits rondaría 0,3 GB y en 4 bits unos 0,15 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se hizo en una AMD MI300X con ROCm.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados por el autor y requerirían conversión a GGUF u otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|
| Yumiao-0.25B | 244,0 M | 2.048 | Apache-2.0 | C-Eval 24,96 / CMMLU 24,93 (nivel azar) |
| Qwen2.5-0.5B | 494,0 M | 32.768 | Apache-2.0 | No comparable en esta ficha (sin datos del autor) |
| SmolLM2-360M | No disponible | No disponible | Apache-2.0 | No disponible |

La comparación directa con Qwen2.5-0.5B la establece el propio autor por compartir esqueleto arquitectónico; no se aportan resultados de benchmarks del modelo de Qwen en la información disponible, por lo que no se puede cuantificar la brecha de rendimiento. SmolLM2-360M se menciona como alternativa de tamaño similar, pero sin datos verificados en esta ficha.

## Limitaciones y advertencias

- Conocimiento factual nulo: los resultados en C-Eval y CMMLU están al nivel del azar; no debe usarse para preguntas de conocimiento.
- Razonamiento multi-paso inexistente según el autor.
- Degradación por repetición más allá de unos 60 tokens generados.
- Contexto muy corto (2.048 tokens) sin extrapolación de longitud.
- Solo chino e inglés; sin soporte para castellano.
- Riesgo alto de alucinación en cualquier consulta factual.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento no se publican, lo que impide auditar sesgos y composición del corpus.
- Discrepancia entre el recuento de parámetros de la model card (243.985.280) y el de safetensors (286.993.280); conviene verificar los pesos antes de integrarlos.
- No apto para producción en tareas de atención al cliente, código o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yumiao-dev/yumiao-0.25b
- Repositorio, paper o demo: no disponibles en la información proporcionada.
