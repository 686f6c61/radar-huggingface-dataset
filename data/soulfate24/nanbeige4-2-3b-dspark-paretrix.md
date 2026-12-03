# Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix

## Resumen

Nanbeige4.2-3B-DSpark-Paretrix es una colección de cuantizaciones GGUF de precisión mixta generada por Soulfate24 sobre el modelo base Nanbeige/Nanbeige4.2-3B, incorporando el módulo de decodificación especulativa DSpark del modelo Nanbeige/Nanbeige4.2-3B-DSpark. No se trata de un modelo entrenado desde cero, sino de un artefacto de compresión: aplica la metodología Paretrix, un esquema de cuantización empírico y consciente de las activaciones que asigna distintos tipos de cuantización a cada clase de tensor en función de su impacto medido sobre los logits de referencia en BF16.

El interés de esta ficha reside en que documenta un caso práctico de cuantización híbrida orientada a Pareto: en lugar de aplicar una única familia de bits a toda la red (como Q4_K_M o Q5_K_M estándar), Paretrix mueve cada clase de tensor de forma aislada, mide la degradación resultante (PPL, KLD, RMS Δp, top-p) y planifica cada nivel mediante un problema de mochila exacto. El resultado son variantes con nombres como Fidelity-48pc, Precision-42pc o Nano-27pc, cada una con un compromiso distinto entre tamaño en disco y fidelidad respecto al modelo original.

El modelo base pertenece a la familia Nanbeige 4.2, con 4.169.800.704 parámetros totales según los safetensors del repo (pese a la denominación comercial "3B"), y está orientado a generación de texto conversacional en inglés y chino bajo licencia Apache 2.0. Esta ficha se centra en las características del artefacto cuantizado y en las del modelo subyacente tal como se documentan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.2-3B); el repo contiene cuantizaciones GGUF más un módulo draft DSpark para decodificación especulativa |
| Parámetros totales | 4.169.800.704 |
| Parámetros activos | no disponible (no se documenta que sea MoE) |
| Longitud de contexto | no disponible (el régimen de veredicto de los benchmarks se midió a 4096×8) |
| Tipos de cuantización | GGUF de precisión mixta: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y variantes Paretrix Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería declarada: transformers; motor de cuantización: llama.cpp / gguf-py) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.2-3B es un transformer decoder-only de 4.169.800.704 parámetros totales según los safetensors publicados en el repo. No se dispone en la información proporcionada de detalles sobre la composición del dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron fases de RLHF o DPO. El modelo está etiquetado como conversacional (pipeline text-generation) y soporta inglés y chino.

La innovación técnica del artefacto es la metodología Paretrix de cuantización. Se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure); para cada una, cada clase de tensor se mueve de forma aislada a cada tipo de cuantización y se mide contra los logits de referencia en BF16. Con esas mediciones, un problema de mochila exacto planifica cada nivel, y un duelo en el régimen de veredicto (contexto 4096×8, build 12420 de llama.cpp) decide si el plan sustituye al campeón. El repo incluye además el módulo draft DSpark, que habilita decodificación especulativa: un modelo borrador pequeño propone tokens que el modelo principal verifica, reduciendo la latencia de generación. Los tags indican 25 dominaciones estrictas de Pareto en el conjunto medido.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Decodificación especulativa mediante el módulo draft DSpark incluido en el repo.
- Cuantizaciones de precisión mixta con distintos compromisos tamaño/fidelidad, seleccionables según el presupuesto de memoria.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Despliegue en hardware de gama baja: la variante Femto-21pc (1769 MiB) permite ejecutar un modelo de 4.169 millones de parámetros en GPUs consumer con poca VRAM o en CPU, a costa de un KLD de 0.5085 frente a BF16.
- Servicio conversacional en chino e inglés: el modelo base está entrenado para ambos idiomas, por lo que las variantes Quality-36pc o Compact-33pc pueden servir chatbots bilingües con un tamaño en disco de 2.7-2.9 GiB.
- Aceleración de inferencia con decodificación especulativa: el módulo DSpark permite reducir la latencia por token en despliegues con llama.cpp, útil en aplicaciones interactivas donde el tiempo hasta el primer token y la velocidad de generación importan.
- Evaluación de técnicas de cuantización: investigadores pueden comparar las variantes Paretrix contra las stock (Q8_0, Q6_K-imx, IQ4_XS-imx) usando las métricas publicadas (PPL, KLD, RMS Δp, top-p) para estudiar el impacto de la precisión mixta.
- Prototipado rápido en entornos con restricciones de almacenamiento: la variante Pico-24pc (2004 MiB) permite iterar sobre prompts y flujos conversacionales sin necesidad de GPU dedicada.
- Integración en pipelines de llama.cpp: al ser GGUF nativo, las variantes se pueden cargar directamente en llama.cpp, Ollama u otros runners compatibles sin conversión adicional.

## Benchmarks y rendimiento

Métricas de cuantización publicadas en la model card (PPL medida con el modelo base como referencia; ΔPPL respecto a BF16):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4229 | 31.6031 | +1.6930 | 0.0154 | 3.13% | 95.5% |
| Fidelity-48pc | 3822 | 31.6890 | +1.7788 | 0.0206 | 3.36% | 94.6% |
| Precision-42pc | 3364 | 31.7653 | +1.8552 | 0.0360 | 4.57% | 92.3% |
| Q6_K-imx (stock) | 3266 | 31.9481 | +2.0380 | 0.0451 | 4.86% | 92.1% |
| Quality-36pc | 2911 | 31.6094 | +1.6992 | 0.0579 | 5.56% | 89.8% |
| Q5_K_M-imx (stock) | 2849 | 32.1203 | +2.2101 | 0.0719 | 5.98% | 89.3% |
| Compact-33pc | 2685 | 32.0544 | +2.1443 | 0.0796 | 6.44% | 88.3% |
| Mini-30pc | 2456 | 32.1541 | +2.2440 | 0.1209 | 7.81% | 85.7% |
| IQ4_XS-imx (stock) | 2268 | 32.6725 | +2.7624 | 0.1971 | 9.76% | 82.2% |
| Nano-27pc | 2231 | 33.0817 | +3.1716 | 0.1746 | 9.42% | 82.7% |
| Pico-24pc | 2004 | 34.8452 | +4.9350 | 0.2915 | 11.87% | 76.4% |
| IQ3_M-imx (stock) | 1985 | 33.2823 | +3.3722 | 0.4923 | 15.06% | 71.5% |
| Femto-21pc | 1769 | 33.8955 | +3.9854 | 0.5085 | 15.42% | 68.6% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1769 MiB (Femto-21pc) y 4229 MiB (Q8_0) solo para los pesos; añadir overhead de contexto KV según la ventana configurada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las variantes pequeñas; las variantes de 4 GiB requieren 6-8 GB para dejar margen al contexto. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, las variantes Mini-30pc (2456 MiB), Nano-27pc (2231 MiB), Pico-24pc (2004 MiB) y Femto-21pc (1769 MiB) caben en GPUs de 4 GB o menos; las variantes de 2.7-3.4 GiB requieren 6 GB o más.
- Opciones de despliegue: llama.cpp (build 12420 referenciada en los benchmarks), gguf-py, y runners compatibles con GGUF (Ollama, etc.). La librería declarada es transformers, aunque el formato de pesos es GGUF.
- Latencia y throughput: no se publican cifras de tokens por segundo en la información disponible; la decodificación especulativa con DSpark está orientada a reducirlas, pero sin datos numéricos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.2-3B-DSpark-Paretrix (Precision-42pc) | 4.169.800.704 | no disponible | GGUF mixto | apache-2.0 | Hugging Face, 4114 descargas |
| Nanbeige4.2-3B-DSpark (base) | no disponible | no disponible | safetensors/GGUF | apache-2.0 | Hugging Face |
| Q6_K-imx stock (misma base) | 4.169.800.704 | no disponible | GGUF uniforme | apache-2.0 | Hugging Face |
| IQ4_XS-imx stock (misma base) | 4.169.800.704 | no disponible | GGUF uniforme | apache-2.0 | Hugging Face |

La comparativa relevante es interna al propio repo: frente a Q6_K-imx stock (3266 MiB, KLD 0.0451), la variante Precision-42pc ocupa 3364 MiB con KLD 0.0360, y Quality-36pc ocupa 2911 MiB con KLD 0.0579. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El artefacto es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base Nanbeige4.2-3B, que no se documentan en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; las cuantizaciones agresivas (Pico-24pc, Femto-21pc) incrementan la divergencia respecto a BF16 (KLD 0.2915 y 0.5085 respectivamente) y pueden amplificar errores.
- Las métricas de calidad se midieron en un régimen concreto (contexto 4096×8, build 12420 de llama.cpp); el comportamiento puede diferir con otras ventanas de contexto o versiones del runtime.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento aceptable en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y del módulo DSpark por separado.
- El repo ocupa 69.8 GB, lo que implica descargar múltiples variantes si no se selecciona una concreta.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no deben asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo base con draft DSpark: https://huggingface.co/Nanbeige/Nanbeige4.2-3B-DSpark
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
