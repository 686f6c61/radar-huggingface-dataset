# SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF

## Resumen

SLT-0.8B-0.2B-MOE (publicado bajo el identificador SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF) es un modelo de lenguaje de arquitectura MoE de tipo phimoe, desarrollado por SLT-AI, con aproximadamente 0,8 mil millones de parámetros totales y unos 0,2 mil millones activos (2 de 8 expertos por token). Es la versión cuantizada a GGUF con matriz de importancia (imatrix) del modelo base SLT-AI/SLT-0.8B-0.2B-MOE-safetensors, en su revisión `f85ba529` del 30 de diciembre de 2026.

El modelo está orientado a generación de texto conversacional en ruso e inglés y a su despliegue en entornos con recursos muy limitados: sus cuantizaciones de equilibrio calidad/tamaño (Q4_K_M con 516 MiB e IQ4_XS con 439 MiB) caben en CPU o en GPU de consumo. Es relevante ahora porque ilustra dos tendencias simultáneas: modelos MoE de menos de 1.000 millones de parámetros y un ecosistema de cuantización que exige correcciones específicas en llama.cpp para que la arquitectura phimoe se ejecute de forma fiel.

La ficha describe específicamente el repositorio GGUF (descargas registradas en la plataforma: 11.689; 1 like en el momento de la consulta), con cuantizaciones desde IQ1_S hasta Q8_0, además de F16, BF16 y F32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo phimoe (4 capas, hidden size 2048, GQA 16/4, 8 expertos, top-2 por token) |
| Parámetros totales | Aproximadamente 0,8B |
| Parámetros activos | Aproximadamente 0,2B |
| Longitud de contexto | No disponible (las mediciones de perplejidad usan contexto de 512 tokens) |
| Tipos de cuantización | GGUF: F32, BF16, F16, IQ1_S, IQ1_M, TQ1_0, TQ2_0, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, IQ4_XS, Q4_K_M, Q8_0 (todas las cuantizadas con imatrix; la model card también cita el rango completo IQ1_S a Q8_0) |
| Idiomas soportados | Ruso y inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura phimoe con mezcla de expertos: 4 capas, dimensión oculta de 2048, atención con GQA 16/4 y enrutamiento que activa 2 de 8 expertos por token, lo que da aproximadamente 0,2B parámetros activos sobre 0,8B totales. La model card detalla tres discrepancias detectadas entre la implementación de phimoe en llama.cpp (comprobada en el commit `2342220`, del 29 de diciembre de 2026) y la referencia de `transformers`: uso de RMSNorm en lugar de LayerNorm con bias; enrutamiento softmax con normalización top-2 en lugar de sparsemixer; y un factor de escala RoPE (`attn_factor`) de 1,190238 calculado por fórmula longrope frente a `short_mscale = long_mscale = 1,243163` configurado en el modelo. La tercera se corrige en los metadatos GGUF; las dos primeras requieren aplicar el parche `slt-phimoe-llama.cpp.patch` y recompilar llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni si se empleó RLHF o DPO. Las cuantizaciones se generaron con imatrix calculada sobre un corpus de calibración ampliado, y la model card recomienda Q4_K_M (516 MiB) o IQ4_XS (439 MiB) como mejor equilibrio entre tamaño y calidad. El identificador del repositorio incluye el término "Working-Smart-FT", pero no se documenta el procedimiento de ajuste fino en la información disponible.

## Capacidades

- Generación de texto conversacional multilingüe en ruso e inglés.
- Razonamiento y respuesta a instrucciones dentro de las limitaciones propias de un modelo de 0,2B parámetros activos.
- Plantilla de chat propia: `<|user|>\n...<|end|>\n<|assistant|>\n`, con token de fin `<|end|>` (id 32007) y sin token BOS.
- Cuantizaciones escalonadas desde 2,87 bits por peso (IQ1_S) hasta 32 bits (F32), pensadas para ajustarse a cualquier presupuesto de memoria.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el pipeline de text-generation de transformers.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en ruso para entornos sin GPU: con Q4_K_M (516 MiB) el modelo funciona en CPU con llama.cpp, adecuado para chat local, pruebas de concepto y herramientas de escritorio con requisitos de memoria mínimos.
- Prototipado de aplicaciones MoE a escala reducida: sirve para estudiar enrutamiento de expertos, efectos de la cuantización imatrix y su impacto en la perplejidad sin necesidad de infraestructura de centro de datos.
- Evaluación de infraestructura de inferencia con cuantizaciones extremas: permite comparar IQ1_S (2,87 bits/peso, PPL 45,52 en ruso) frente a IQ2_M (PPL 36,06) y decidir el punto de equilibrio en dispositivos con límites estrictos de memoria.
- Investigación sobre parches en llama.cpp: el modelo y el parche `slt-phimoe-llama.cpp.patch` constituyen un banco de pruebas reproducible para validar la fidelidad de la implementación phimoe frente a `transformers`.
- Generación de texto en inglés y ruso en aplicaciones con privacidad local: al ejecutarse en modelo GGUF de tamaño reducido, los datos no salen del equipo, lo que encaja en flujos de trabajo con datos sensibles.
- Calibración y cuantización de modelos MoE: los archivos F16/BF16/F32 (1.531,8 y 3.062,3 MiB) y los datos de perplejidad publicados sirven como material de referencia para reproducir procesos de cuantización con imatrix.

## Benchmarks y rendimiento

No hay benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí aporta perplejidad en ruso medida con `llama-perplexity` (compilación parcheada) sobre un texto retenido de la Wikipedia en ruso, con contexto de 512 tokens:

| Cuantización | Bits/peso | Tamaño (MiB) | PPL (ru) | Δ frente a F16 | Valoración |
|---|---:|---:|---:|---:|---|
| F16 | 16,01 | 1531,8 | 33,66 ± 0,70 | 0,00 | máximo calidad |
| BF16 | 16,01 | 1531,8 | 33,67 ± 0,70 | +0,01 | máximo calidad |
| F32 | 32,01 | 3062,3 | 33,65 ± 0,70 | -0,01 | referencia |
| IQ2_M | 3,48 | 332,5 | 36,06 ± 0,74 | +2,40 | pérdidas pequeñas |
| Q3_K_M | 4,34 | 415,3 | 34,36 | no disponible | uso general |
| IQ1_S | 2,87 | 274,1 | 45,52 ± 0,91 | +11,86 | pérdidas fuertes |
| TQ1_0 | 3,14 | 300,0 | 1311,38 ± 20,29 | +1277,73 | no usar (basura) |
| TQ2_0 | 3,35 | 320,3 | 1313,47 ± 20,30 | +1279,81 | no usar (basura) |

El resto de variantes (IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S) no tienen PPL medida en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según el archivo: desde 274 MiB (IQ1_S) y 439 MiB (IQ4_XS) hasta 516 MiB (Q4_K_M); 1.531,8 MiB para F16/BF16 y 3.062,3 MiB para F32, más el overhead de la ventana de contexto.
- Al ser un MoE con 0,2B parámetros activos y pesos de unos cientos de MiB en cuantizaciones de 4 bits, cabe en cualquier GPU de consumo (por ejemplo, RTX 2060 o superiores) y también en CPU; no se requiere A100 ni H100.
- Opciones de despliegue: llama.cpp (obligatoriamente con el parche `slt-phimoe-llama.cpp.patch`), `llama-cli` con `-st`, y conversión a partir de los safetensors del modelo base; la etiqueta `endpoints_compatible` indica compatibilidad con endpoints. No se menciona compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. Los únicos datos de rendimiento son las cifras de perplejidad indicadas arriba.

## Comparativa con modelos similares

No se dispone de datos comparativos de terceros en la información proporcionada. Como referencia interna del propio repositorio, las alternativas reales son otras cuantizaciones del mismo modelo:

| Alternativa | Parámetros activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-0.8B-0.2B-MOE F16 | aprox. 0,2B | no disponible | PPL ru 33,66 | Apache-2.0 | GGUF en el mismo repositorio |
| SLT-0.8B-0.2B-MOE Q4_K_M | aprox. 0,2B | no disponible | no disponible | Apache-2.0 | GGUF, 516 MiB |
| SLT-0.8B-0.2B-MOE IQ2_M | aprox. 0,2B | no disponible | PPL ru 36,06 | Apache-2.0 | GGUF, 332,5 MiB |
| SLT-0.8B-0.2B-MOE TQ1_0 | aprox. 0,2B | no disponible | PPL ru 1311,38 | Apache-2.0 | no recomendado |

Comparativas frente a modelos de otros desarrolladores: no disponible.

## Limitaciones y advertencias

- llama.cpp estándar produce logits incorrectos con esta arquitectura: sin el parche `slt-phimoe-llama.cpp.patch` (por las discrepancias en LayerNorm y en el enrutamiento sparsemixer) el texto generado resulta incoherente.
- Las cuantizaciones TQ1_0 y TQ2_0 se describen en la propia model card como "no usar" por su perplejidad superior a 1.300 en ruso.
- IQ1_S presenta pérdidas fuertes (Δ +11,86 de PPL frente a F16) y solo se recomienda bajo límites estrictos de memoria; IQ2_M es el mínimo razonable con pérdidas pequeñas.
- Con 0,2B parámetros activos, la capacidad de razonamiento, la precisión factual y la resistencia a la alucinación son bajas en comparación con modelos de escala mayor; no se recomienda para tareas críticas sin verificación humana.
- Cobertura lingüística limitada a ruso e inglés; no hay datos sobre otros idiomas.
- La longitud de contexto no está documentada; las mediciones publicadas se hicieron con 512 tokens, por lo que no hay garantías sobre ventanas más largas.
- La licencia Apache-2.0 permite uso comercial y modificación, pero no se detallan restricciones adicionales ni condiciones sobre el modelo base.
- No hay datos de sesgos ni de evaluaciones de seguridad en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF
- Modelo base (safetensors): https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-safetensors
- Parche de llama.cpp: `slt-phimoe-llama.cpp.patch` (archivo dentro del repositorio GGUF)
