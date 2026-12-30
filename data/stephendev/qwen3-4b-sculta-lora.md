# StephenDev/qwen3-4b-sculta-lora

## Resumen

`qwen3-4b-sculta-lora` es un ajuste fino mediante SFT (Supervised Fine-Tuning) del modelo `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, publicado por el usuario StephenDev en Hugging Face. El modelo base es una versión cuantizada a 4 bits (bnb-4bit) del Qwen3-4B-Instruct-2507, la variante instruct de 4.000 millones de parámetros de la familia Qwen3 de Alibaba, preparada por Unsloth para entrenamiento eficiente en memoria. El ajuste se ha realizado con TRL y Unsloth, lo que sitúa el resultado dentro del ecosistema estándar de fine-tuning con Transformers.

La relevancia de este modelo es limitada y de alcance personal o experimental: el repositorio no documenta el dataset de entrenamiento, el propósito del ajuste, los idiomas cubiertos ni la licencia efectiva (la model card incluye un campo `licence: license` sin valor concreto). No es un modelo publicado por un laboratorio reconocido ni ha sido validado con benchmarks.

El repositorio ocupa 7,6 GB y contiene pesos en formato safetensors compatibles con `transformers`, con etiquetas que indican `sft`, `trl`, `unsloth` y `endpoints_compatible`. Se trata, por tanto, de un artefacto de fine-tuning reciente (creado el 19 de diciembre de 2026 y actualizado el 29 de diciembre de 2026) con escasa tracción (0 descargas, 2 likes), lo que aconseja tratarlo con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B-Instruct-2507 (arquitectura Qwen3 con atención densa y decodificación autoregresiva) |
| Parametros totales | 4B (según el nombre del modelo base; no detallado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible para este ajuste; el base Qwen3-4B-Instruct-2507 ofrece contexto nativo de hasta 262 144 tokens (32K por defecto), pero no se confirma en la model card |
| Tipos de cuantizacion | Punto de partida es bnb-4bit; los pesos publicados son safetensors (cuantización/disponibilidad de GGUF no confirmada) |
| Idiomas soportados | No disponibles (heredados presumiblemente del base Qwen3, multilingüe, pero no documentado en la card) |
| Licencia | No disponible (campo `licence: license` sin valor concreto) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de un checkpointer cuantizado a 4 bits (`unsloth-bnb-4bit`) del `Qwen3-4B-Instruct-2507`, un transformer denso de 4.000 millones de parámetros. Sobre esa base se ha aplicado un ajuste fino supervisado (SFT) con TRL 1.20.0 y Unsloth, que actúa como framework de entrenamiento eficiente en memoria (típicamente mediante LoRA o QLoRA cuando el modelo base está cuantizado a 4 bits, aunque la model card no especifica el método exacto de PEFT).

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo mezcla de datos adicionales, ni si se aplicó RLHF, DPO u otras fases de alineamiento posteriores al SFT. Tampoco se describen innovaciones técnicas propias. La model card es la plantilla autogenerada por TRL, sin sección de dataset ni de resultados de evaluación.

Las versiones del framework registradas son TRL 1.20.0, Transformers 5.24.1, PyTorch 2.14.1 con CUDA 130, Datasets 5.0.1 y Tokenizers 0.23.3. estas versiones son inusualmente altas (Transformers 5.x) y conviene verificar compatibilidad con el entorno de destino antes de cargar el modelo.

## Capacidades

- Generación de texto instructiva, heredada del base Qwen3-4B-Instruct-2507.
- Razonamiento de dominio general y matemáticas básicas (capacidad del modelo base, no evaluada tras el ajuste).
- Generación y análisis de código (capacidad del base, no evaluada específicamente).
- Soporte de conversación multi-turno mediante el chat template de Qwen3.
- Soporte de etiquetas think (modos de razonamiento del base Qwen3), aunque no se confirma que se hayan preservado tras el SFT.
- Capacidades multilingües heredadas, sin documentar en la model card.
- Compatibilidad con `transformers.pipeline("text-generation")` según el ejemplo de la card.
- Etiqueta `endpoints_compatible`, lo que sugiere compatibilidad con Hugging Face Inference Endpoints.

## Casos de uso

- Prototipado de un asistente conversacional especializado: cargar el modelo con `pipeline("text-generation")` y probar prompts del dominio sobre el que se haya ajustado, aprovechando el chat template de Qwen3.
- Evaluación de fine-tuning con TRL en un entorno controlado: usar el repositorio como ejemplo reproducible de un pipeline SFT con Unsloth y TRL, útil para equipos que validan herramientas de PEFT.
- Investigación sobre el efecto de SFT en modelos cuantizados a 4 bits: comparar el comportamiento del ajuste frente al base no ajustado en tareas específicas de evaluación.
- Generación de texto en aplicaciones internas de bajo riesgo: asistentes de resumen o reformulación en dominios acotados donde el coste de errores es bajo y hay validación humana.
- Experimentación con endpoints gestionados: al estar marcado como `endpoints_compatible`, puede desplegarse como demo rápida en Hugging Face Inference Endpoints.
- Generación de código y consultas técnicas como base de pruebas: reutilizar el pipeline de la card para scripts de pruebas unitarias, completando validación posterior en CI, siempre que se evalúe el impacto del ajuste en la calidad de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar basado en un checkpointer bnb-4bit, la inferencia en 4 bits requiere aproximadamente 2,5–3,5 GB de VRAM para los pesos, más overhead de activaciones y KV cache (dependiente de la longitud de contexto).
- GPU recomendadas: GPU consumer con ≥8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) son suficientes en 4 bits; A10, L4 y A100 también son adecuadas.
- Cabe en consumer GPU: sí, en 4 bits cabe en RTX 3060, 4060 Ti, 4070 y 4090. En 8 bits o fp16 necesitaría más VRAM (8 GB y ~8–10 GB respectivamente).
- Opciones de despliegue: transformers con `bitsandbytes`, vLLM (si se exporta en formato bnb), llama.cpp/Ollama (requiere convertir a GGUF, no se confirma disponibilidad), TRL para reentrenamiento, y Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles. Para un modelo de 4B en 4 bits en una RTX 4090 se espera un throughput de decenas de tokens por segundo, pero no hay mediciones publicadas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Evaluación | Disponibilidad |
|---|---|---|---|---|---|
| `StephenDev/qwen3-4b-sculta-lora` | 4B (dense) | no disponible | no disponible | no disponible | Hugging Face |
| `Qwen/Qwen3-4B-Instruct-2507` (base oficial) | 4B (dense) | 262 144 tokens (nativo) | Apache 2.0 | Publicados por Qwen | Hugging Face |
| `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit` (base cuantizado) | 4B (dense) | idéntico al oficial | Apache 2.0 (heredada) | No aplica (cuantización) | Hugging Face |
| `google/gemma-3-4b-it` | 4B (dense) | 128K | Gemma Terms (uso comercial restringido) | Publicados por Google | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B (dense) | 128K | Llama 3.2 Community License | Publicados por Meta | Hugging Face |

El modelo comparado más cercano es el `Qwen/Qwen3-4B-Instruct-2507` original, que ofrece documentación completa, licencia Apache 2.0 y benchmarks publicados. Este ajuste no ha aportado métricas propias y no declara cambios en contexto ni en licencia, por lo que no es directamente comparable en rendimiento con los modelos oficiales.

## Limitaciones y advertencias

- Licencia indeterminada: la model card contiene `licence: license` sin valor, lo que impide confirmar si se permite uso comercial. Antes de cualquier uso en producción hay que contactar con el autor o verificar el linaje (base Qwen3 con Apache 2.0, presumiblemente, pero no confirmado en el ajuste).
- Dataset y propósito no documentados: no se sabe qué datos se usaron en el SFT, lo que impide evaluar sesgos introducidos por el ajuste ni la calidad del dominio objetivo.
- No hay resultados de evaluación ni benchmarks: cualquier afirmación sobre rendimiento carece de respaldo empírico.
- Riesgo de alucinación: heredado del base Qwen3-4B-Instruct-2507 y potencialmente acentuado por un SFT no evaluado.
- Longitud de contexto no confirmada para el ajuste: aunque el base soporta hasta 262 144 tokens, la cuantización y el SFT pueden haber afectado este comportamiento.
- Idiomas no documentados: no se puede asumir que el ajuste conserve la cobertura multilingüe del base.
- Versiones de framework muy recientes (Transformers 5.24.1, TRL 1.20.0): puede requerir entornos actualizados y no ser compatible con stack de producción más antiguo.
- Repositorio con 0 descargas y 2 likes: sin evidencia comunitaria de uso ni validación externa.
- Marca `endpoints_compatible` no garantiza que el modelo haya sido probado en Inference Endpoints; conviene testearlo.
- Sin confirmación de exportación a GGUF, vLLM ni Ollama: el despliegue en estos runtime puede requerir conversión manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StephenDev/qwen3-4b-sculta-lora
- Modelo base en Hugging Face (unsloth, bnb-4bit): https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Documentación de TRL: https://github.com/huggingface/trl
- Documentación de Unsloth: https://github.com/unslothai/unsloth
