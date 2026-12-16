# ronke21/rlcl-Qwen2.5-1.5B-cyber-s123

## Resumen

`ronke21/rlcl-Qwen2.5-1.5B-cyber-s123` es un ajuste fino (fine-tune) del modelo base Qwen2.5-1.5B, publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`, `cyber`), se trata de un experimento de investigación sobre aprendizaje continuo o mitigación de olvido catastrófico (catastrophic forgetting) mediante RLCL (probablemente *Reinforcement Learning with Continual Learning* o una variante similar) aplicado a un dominio ciberseguridad, con adaptadores LoRA fusionados en los pesos finales.

El modelo conserva la arquitectura Qwen2 del base (transformer decoder-only de 1.543.714.304 parámetros, unos 1,5B) y el pipeline de generación de texto conversacional. Es relevante únicamente como artefacto de investigación: no hay model card descriptiva, no se declaran idiomas ni licencia, y el acceso está restringido (gated), lo que limita su uso práctico y su reproducibilidad.

Al estar construido sobre Qwen2.5-1.5B, hereda las características técnicas del base (contexto largo de 32.768 tokens, tokenizador multilingüe, soporte de tool calling en la familia Qwen2.5), pero no hay información publicada que confirme qué capacidades se preservan tras el ajuste ni qué grado de olvido se ha producido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune con LoRA fusionado |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del fine-tune (el base Qwen2.5-1.5B soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo; no hay GGUF publicados) |
| Idiomas soportados | No disponibles (el base Qwen2.5 es multilingüe, pero el fine-tune no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 3,1 GB, pesos en precisión completa) |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |
| Tags relevantes | rlcl, forgetting, lora-merged, conversational, text-generation-inference |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B: un transformer decoder-only con atención causal, RoPE, GQA y normalización RMSNorm, con 1.543.714.304 parámetros. Sobre ese base se ha aplicado un ajuste fino con LoRA que posteriormente se ha fusionado en los pesos (`lora-merged`), de modo que el checkpoint resultante es un modelo denso estándar de 1,5B parámetros, cargable con `transformers` sin adaptadores adicionales.

El nombre del repositorio (`rlcl-Qwen2.5-1.5B-cyber-s123`) y los tags (`rlcl`, `forgetting`, `cyber`) sugieren un experimento de aprendizaje continuo o de mitigación de olvido catastrófico en el dominio de ciberseguridad, posiblemente con un método denominado RLCL y una semilla o configuración `s123`. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles del algoritmo RLCL. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`, heredado del base Qwen2.5-1.5B.
- Razonamiento y código: capacidades propias del base Qwen2.5-1.5B, aunque no hay evaluación publicada que confirme su preservación tras el fine-tune.
- Soporte de tool calling y function calling: el base Qwen2.5 lo soporta; el fine-tune no lo documenta explícitamente.
- Capacidades multilingües: el base Qwen2.5 cubre más de 29 idiomas; el fine-tune no declara idiomas.
- Modo de razonamiento con etiquetas think: no documentado en este fine-tune.
- Capacidades específicas de ciberseguridad: presumibles por el nombre del repositorio, pero no verificadas ni documentadas.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como checkpoint experimental para comparar curvas de retención de capacidades del base frente a las adquiridas en el dominio ciberseguridad, gracias a los tags `rlcl` y `forgetting`.
- Reproducción de experimentos de aprendizaje continuo: al estar fusionado el LoRA, se puede cargar directamente con `transformers` para replicar evaluaciones del método RLCL con la semilla `s123`.
- Evaluación de ajustes de dominio en modelos pequeños: útil como caso de estudio de cómo un fine-tune de 1,5B parámetros afecta a tareas generales (MMLU, HumanEval) frente a tareas específicas de ciberseguridad.
- Generación de texto en entornos con restricciones de VRAM: con 1,5B parámetros y pesos safetensors de 3,1 GB, cabe en GPUs consumer de 8 GB en fp16 y en 4-6 GB con cuantización de 4 bits, lo que permite desplegarlo en estaciones de trabajo modestas para pruebas.
- Base para nuevos fine-tunes de dominio: al ser un checkpoint denso estándar, puede servir como punto de partida para experimentos posteriores de ajuste en ciberseguridad o en otros dominios.
- Análisis comparativo de métodos de mitigación de olvido: comparar este checkpoint con otros fine-tunes del mismo base (por ejemplo, variantes con y sin RLCL) para medir el impacto del método en benchmarks estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,1 GB en fp16 (pesos de 1,5B parámetros a 2 bytes), ~1,6 GB en cuantización de 8 bits, ~0,9-1,2 GB en cuantización de 4 bits (los pesos en 4 bits de Qwen2.5-1.5B suelen rondar 1 GB, más overhead de KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes y sobradas.
- Cabe en GPU consumer: sí, en GPUs de 6-8 GB (GTX 1660, RTX 2060, RTX 3060, RTX 4060) en fp16; en GPUs de 4 GB con cuantización de 4 bits.
- Opciones de despliegue: `transformers` (librería nativa del repo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No hay GGUF publicado, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,5B, en una RTX 4090 se esperan decenas de tokens por segundo en fp16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-1.5B-cyber-s123 | 1,5B | No disponible (base: 32.768) | No disponible | Gated | Fine-tune experimental de ciberseguridad |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 (según el base) | Pública | Modelo base oficial, con model card completa |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 (según el base) | Pública | Variante instruct oficial, evaluada en benchmarks |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Pública | Alternativa de tamaño similar de Hugging Face |

La comparativa se limita a modelos de la misma familia y tamaño; no hay datos de rendimiento del fine-tune para comparar objetivamente. Frente al base oficial, este checkpoint pierde la documentación de licencia, idiomas y benchmarks, y añade una restricción de acceso (gated).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tune de dominio ciberseguridad, puede heredar sesgos del base y añadir sesgos específicos del dataset de ajuste, que no se describe.
- Riesgo de alucinación: no evaluado; los fine-tunes de dominio sin evaluación publicada suelen incrementar el riesgo de respuestas plausibles pero incorrectas en temas fuera del dominio de ajuste.
- Limitaciones de contexto o idioma: el fine-tune no declara idiomas ni contexto; aunque el base soporta 32.768 tokens y más de 29 idiomas, no hay garantía de que el ajuste preserve esas capacidades.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido; además, el acceso es gated y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, no hay model card descriptiva, no se documenta el dataset de entrenamiento ni el método RLCL, y no hay benchmarks. No es recomendable para uso en producción sin una evaluación propia exhaustiva.
- Posible olvido catastrófico: el propio tag `forgetting` sugiere que el ajuste puede degradar capacidades generales del base; conviene evaluar MMLU, HumanEval y GSM8K antes de reutilizarlo.
- Repo de 3,1 GB para 1,5B parámetros: coherente con pesos en fp32 o con archivos adicionales de optimizador; conviene inspeccionar el repo antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-cyber-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Variante instruct del base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
