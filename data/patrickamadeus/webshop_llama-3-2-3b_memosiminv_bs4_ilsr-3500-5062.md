# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3500.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3500.5062 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación procedente de una ejecución de entrenamiento identificada como NR_RUN=srrwsmemoqinv, con el brazo experimental "MemoSimInv", dentro de la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulados) con batch size 4 y algún esquema de refuerzo o aprendizaje por imitación (ILSR).

El checkpoint corresponde al paso 3.500 de un calendario total de 5.062 pasos, por lo que no es un modelo final sino un estado intermedio de entrenamiento. El autor indica explícitamente que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git. Esto lo convierte en un artefacto de reproducibilidad más que en un modelo listo para producción.

Por su naturaleza (3.212.749.824 parámetros, licencia llama3.2, sin descargas ni likes, creado en diciembre de 2026) y por la ausencia de model card sustantiva más allá de los metadatos de entrenamiento, debe considerarse un modelo de nicho para investigación en agentes y entornos simulados, no una alternativa generalista a Llama 3.2 3B Instruct. No se han publicado resultados de benchmarks ni detalles sobre la composición del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero el ajuste fino no documenta cambios) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base, sin documentar en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 3.500 de 5.062 |
| Run / brazo experimental | NR_RUN=srrwsmemoqinv, arm MemoSimInv, branch repro/srreal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con 3.212.749.824 parámetros. El checkpoint no modifica la arquitectura, sino que aplica un ajuste fino supervisado (o un esquema híbrido de imitación/refuerzo, a juzgar por las siglas ILSR del nombre) sobre el modelo instruct original. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en este ajuste.

El autor documenta únicamente los metadatos de la ejecución: run NR_RUN=srrwsmemoqinv, brazo MemoSimInv, batch size 4, rama repro/srreal del repositorio imagined-experience, y checkpoint en el paso 3.500 de 5.062. El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir la ejecución. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las propias del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones (instruction following) y mantener formato de chat, presumiblemente conservada tras el ajuste fino.
- Orientación a tareas de agente en entornos simulados de compra (WebShop), según se deduce del nombre del repositorio y del checkpoint.
- Soporte de tool calling / function calling: no documentado en esta ficha; depende de lo que conserve el ajuste respecto al modelo base.
- Razonamiento multi-paso y planificación en entornos interactivos: plausible por el contexto de entrenamiento, pero no verificado ni documentado.
- Capacidades multilingües: no disponibles; no se documenta qué idiomas conserva tras el ajuste.
- Modo thinking explícito, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes para entornos WebShop: el checkpoint sirve como punto de partida o de comparación en experimentos de compra simulada, ya que fue entrenado específicamente en ese dominio según el nombre y el repositorio de origen.
- Reproducibilidad de experimentos: al incluir el directorio `resume/` con configuración, hashes de dataset y commit de git, permite replicar la ejecución NR_RUN=srrwsmemoqinv y comparar el estado del paso 3.500 con otros brazos experimentales.
- Estudio de dinámica de entrenamiento: al ser un checkpoint intermedio (paso 3.500 de 5.062), es útil para analizar la evolución de las capacidades del modelo a lo largo del ajuste fino.
- Baseline en evaluación de métodos de imitación o refuerzo (ILSR): puede emplearse como referencia frente a otros brazos del mismo repositorio (MemoSimInv frente a alternativas).
- Fine-tuning posterior sobre tareas de decisión secuencial: al partir de un modelo de 3B parámetros, es viable continuar el ajuste en hardware de consumo con cuantización o LoRA.
- Prototipado de asistentes de compra en entornos controlados: útil para validar pipelines de agente (observación, acción, recompensa) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos (3,21B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 7 y 9 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4,5 GB; en 4 bits: alrededor de 2-3 GB (estimaciones teóricas, no verificadas con este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, etc.) y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al publicarse solo safetensors, requiere conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3500.5062 | 3,21B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, instrucciones generales |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128k tokens | llama3.2 | Hugging Face | Alternativa más ligera para hardware limitado |
| Qwen2.5-3B-Instruct | 3,09B | 32k tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.062, por lo que no representa el estado final del entrenamiento y su calidad puede ser inferior a la de un modelo completamente entrenado.
- Ausencia de model card sustantiva: no se documentan datos de entrenamiento, composición del dataset, hiperparámetros ni evaluación, lo que dificulta valorar su comportamiento real.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K) ni en WebShop.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros y potencialmente agravado por un ajuste fino de dominio estrecho.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste, que no se especifica.
- Idiomas: no se documenta qué idiomas conserva tras el ajuste; el ajuste de dominio puede degradar el multilingüismo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Uso en producción: no recomendado sin evaluación previa, dado que es un artefacto de investigación con cero descargas y sin validación externa.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la máquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3500.5062
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
