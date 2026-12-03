# Premittapir/tiny-storry-51m

## Resumen

tiny-storry-51m es un modelo de lenguaje causal de tipo LLaMA entrenado desde cero por el desarrollador independiente Premittapir para generar cuentos infantiles sencillos en alemán. Con apenas 56,2 millones de parámetros totales (50.966.400 según la model card), se posiciona como un modelo de escala "tiny" orientado a entornos con recursos muy limitados, desde Raspberry Pi hasta microcontroladores con llama.cpp.

El modelo sigue la estela de la familia TinyStories: entrenar modelos pequeños con datos sintéticos y vocabulario restringido para que adquieran coherencia narrativa básica pese a su reducido tamaño. En este caso la adaptación es al alemán, usando dos datasets derivados de TinyStories en ese idioma y un tokenizador SentencePiece BPE de 8192 entradas con byte_fallback.

Su relevancia práctica es doble: por un lado sirve como banco de pruebas para investigación en scaling laws y currículos de datos en modelos por debajo de 100M de parámetros; por otro, demuestra que es posible ejecutar generación de texto coherente en hardware de gama muy baja (el autor reporta 31-38 tokens por segundo en una Raspberry Pi 3). No compite con modelos de propósito general: es una herramienta especializada, de dominio estrecho y contexto muy corto (256 tokens).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaMA-style causal LM (RMSNorm, SwiGLU, RoPE, embeddings atados) |
| Parámetros totales | 56.209.280 (safetensors); 50.966.400 según model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | alemán |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | GGUF (F16, Q8_0, Q4_K_M); safetensors en el repo |
| Capas | 9 |
| Dimensión oculta | 640 |
| Dimensión FFN | 1792 |
| Cabezas de atención | 10 (head_dim 64) |
| Vocabulario | 8192 (SentencePiece BPE, byte_fallback) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo LLaMA con 9 capas, dimensión oculta 640, FFN de 1792 y 10 cabezas de atención de dimensión 64. Incorpora las innovaciones habituales de esta familia: normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atado de embeddings de entrada y salida. El tokenizador es un SentencePiece BPE de 8192 tokens con byte_fallback, lo que garantiza cobertura de cualquier cadena UTF-8 aunque el vocabulario sea reducido.

El entrenamiento se realizó sobre dos conjuntos de datos en alemán derivados de TinyStories: fabi2347/TinyStoriesGerman (unas 1,63 millones de historias tras filtrado) y SkySyrup/tinystories_german (subconjunto de calidad, unas 168 000 historias). Se reservaron 1400 historias para validación mediante hash, sin contaminación con el conjunto de entrenamiento. El modelo vio 1,175 mil millones de tokens en dos pasadas sobre los datos, con 55 903 pasos, AdamW con learning rate 3e-4, batch de 64, 2000 pasos de warmup y decaimiento coseno. La pérdida final fue de 1,15 en entrenamiento y 1,31 en validación. El entrenamiento completo se llevó a cabo en una GTX 1070 de 8 GB en 22 horas. No se menciona uso de RLHF, DPO ni ninguna etapa de alineación posterior; es un modelo base ajustado únicamente por modelado de lenguaje.

## Capacidades

- Generación de texto narrativo breve en alemán, específicamente cuentos infantiles con estructura simple (planteamiento, desarrollo y cierre del tipo "Das Ende").
- Coherencia local a nivel de frase y párrafo corto dentro de su dominio; el ejemplo de la model card muestra continuidad razonable en un cuento de pocas líneas.
- Manejo de vocabulario cotidiano alemán (familia, juegos, objetos domésticos) gracias al corpus TinyStories.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo "thinking", visión, audio ni otras modalidades.
- Capacidad multilingüe nula: entrenado exclusivamente en alemán.
- No apto para instrucciones: es un modelo base, no un modelo chat.

## Casos de uso

- Generación de cuentos infantiles para aplicaciones educativas offline: el modelo cabe en 40 MB (Q4_K_M) y puede ejecutarse en una Raspberry Pi 3 a 31-38 tokens por segundo, lo que permite integrarlo en juguetes o dispositivos sin conexión que narren historias cortas en alemán.
- Prototipado de pipelines de generación de texto en investigación: con 51M de parámetros y un entrenamiento reproducible (55 903 pasos, hiperparámetros documentados), sirve como baseline para estudiar currículos de datos, tokenizadores o efectos del filtrado de calidad en modelos pequeños.
- Pruebas de despliegue con llama.cpp en hardware embebido: los GGUF F16, Q8_0 y Q4_K_M permiten validar flujos de cuantización, benchmarking de latencia y consumo de memoria en dispositivos de gama baja antes de escalar a modelos mayores.
- Generación de datasets sintéticos de cuentos en alemán: dado su dominio estrecho y su bajo coste computacional, puede producir borradores masivos de historias cortas que luego se filtren o se usen como aumentación de datos para modelos mayores.
- Enseñanza de fundamentos de LLM: el modelo es lo bastante pequeño para inspeccionar pesos, atención y embeddings en un portátil, lo que lo hace útil en cursos o talleres donde se explica el funcionamiento interno de un transformer.
- Aplicaciones de entretenimiento con restricciones de memoria extrema: en entornos donde no cabe ni un modelo de 1B, tiny-storry-51m ofrece generación de texto temática a cambio de aceptar contexto de 256 tokens y calidad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdida de entrenamiento (1,15) y validación (1,31), además de una métrica de throughput en Raspberry Pi 3 (31-38 tokens por segundo). No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de calidad narrativa.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 200 MB en F16 (107 MB de pesos más overhead de contexto de 256 tokens), unos 100 MB en Q8_0 y unos 80 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM; el modelo se entrenó en una GTX 1070 de 8 GB, pero para inferencia sobra con hardware mucho menor. Funciona también en CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas y placas como Raspberry Pi 3 (validado por el autor a 31-38 tokens por segundo).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. No se menciona soporte para vLLM ni TGI, que no están orientados a modelos de este tamaño.
- Latencia y throughput: 31-38 tokens por segundo en Raspberry Pi 3 según el autor; no se proporcionan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-storry-51m | 56,2M | 256 | Alemán | CDLA-Sharing-1.0 | Hugging Face (GGUF + safetensors) |
| TinyStories original (Microsoft) | ~1M-33M según variante | 512 típicamente | Inglés | MIT (código y modelos publicados) | Hugging Face |
| Modelos TinyStories en alemán de la comunidad (p. ej. fabi2347, SkySyrup) | variable, no disponible | no disponible | Alemán | variable | Hugging Face |

La comparación directa con alternativas en alemán es difícil porque los datasets de origen (fabi2347/TinyStoriesGerman y SkySyrup/tinystories_german) no publican necesariamente checkpoints comparables con las mismas métricas. Frente al TinyStories original de Microsoft, la diferencia principal es el idioma (alemán frente a inglés) y el contexto más corto (256 frente a 512 tokens). No se dispone de datos de benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Contexto muy corto (256 tokens): no admite conversaciones multi-turno ni documentos largos; cualquier prompt que exceda esa longitud se truncará.
- Modelo base sin alineación: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes o repetitivas fuera de su dominio de cuentos infantiles.
- Riesgo de alucinación y de contenido inapropiado: al entrenarse solo con cuentos, puede generar texto sin sentido o mezclar elementos de forma extraña; no hay filtros de seguridad ni moderación incorporados.
- Sesgos: el corpus TinyStories tiende a reflejar roles y escenarios estereotipados de cuentos infantiles occidentales; no se ha documentado ningún análisis de sesgo.
- Licencia CDLA-Sharing-1.0: permite uso comercial y modificación, pero exige compartir las modificaciones bajo la misma licencia; conviene revisar los términos exactos antes de integrarlo en productos propietarios.
- Idioma único: no responde en castellano ni en otros idiomas; su uso fuera del alemán producirá resultados degradados.
- Sin garantías de calidad en producción: la pérdida de validación de 1,31 indica un ajuste limitado; el modelo es adecuado para demos y experimentación, no para aplicaciones donde la corrección del texto sea crítica.
- Fecha de creación inusual (2026-11-28 según los metadatos): conviene verificar la procedencia y el estado del repositorio antes de confiar en él para uso a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Premittapir/tiny-storry-51m
- Dataset fabi2347/TinyStoriesGerman: https://huggingface.co/datasets/fabi2347/TinyStoriesGerman
- Dataset SkySyrup/tinystories_german: https://huggingface.co/datasets/SkySyrup/tinystories_german
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Paper original de TinyStories (Eldan y Li, Microsoft Research): https://arxiv.org/abs/2305.07759
