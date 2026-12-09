# patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32_ILSRallturns.465.465

## Resumen

El modelo `scienceworld_Llama-3.2-3B_SRq38_bs32_ILSRallturns.465.465`, publicado por el usuario patrickamadeus en Hugging Face, es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta. Se trata de un checkpoint derivado de un proceso de entrenamiento por imitación o refuerzo sobre el entorno ScienceWorld, un banco de pruebas de razonamiento científico y ejecución de tareas en el que un agente debe completar experimentos mediante comandos de texto. El nombre del repositorio sugiere una configuración concreta: 38 pasos de rollout (SRq38), tamaño de batch 32 (bs32) y entrenamiento sobre todos los turnos de las trayectorias (ILSRallturns), con un total de 465 episodios o iteraciones.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros en formato safetensors, y hereda la licencia Llama 3.2 de Meta. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación especializado en agentes que interactúan con entornos simulados de ciencia. Su relevancia es acotada: resulta útil para quienes investigan aprendizaje por imitación, ajuste con refuerzo o agentes multi-turno sobre ScienceWorld, pero no está pensado como modelo de producción ni cuenta con documentación extensa.

La información pública disponible es mínima: la model card solo indica la licencia, el modelo base y la etiqueta "Built with Llama". No hay pipeline declarado, ni idiomas listados, ni métricas publicadas. Por tanto, esta ficha se apoya en los datos reales de safetensors y en las características conocidas del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino del modelo Instruct |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información del fine-tune; el modelo base Llama 3.2 3B-Instruct soporta 128.000 tokens |
| Tipos de cuantización | no disponible en el repo (pesos en safetensors); el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) por compatibilidad de arquitectura |
| Idiomas soportados | no disponible (heredados del modelo base, sin confirmar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención causal, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). El fine-tune no modifica la arquitectura: los 3.606.752.256 parámetros corresponden exactamente al tamaño del modelo base, por lo que se trata de un ajuste de pesos completos o de un checkpoint derivado de un entrenamiento sobre el modelo Instruct.

Según la convención de nombres del repositorio, el entrenamiento se realizó sobre el entorno ScienceWorld con un esquema de aprendizaje por imitación o refuerzo (ILSR) que emplea todos los turnos de las trayectorias ("allturns"), con 38 pasos de rollout y batch de 32, acumulando 465 episodios o iteraciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. La model card no documenta innovaciones técnicas propias más allá del ajuste sobre el entorno.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Llama 3.2 3B-Instruct.
- Ejecución de tareas de agente en entornos simulados: el ajuste está orientado a ScienceWorld, donde el modelo emite comandos de texto para manipular objetos y completar experimentos.
- Razonamiento científico básico en el contexto del entorno ScienceWorld (mezclas, mediciones, secuencias de acciones).
- Soporte de conversación multi-turno con historial de acciones y observaciones.
- Capacidades de código y matemáticas heredadas del modelo base, aunque no reforzadas por este fine-tune.
- Tool calling y function calling: no documentado en la información disponible; el modelo base Llama 3.2 3B-Instruct soporta tool calling, pero no se confirma que el fine-tune lo preserve.
- Capacidades multilingües: no documentadas; se asumen las del modelo base (principalmente inglés y otros idiomas), sin verificación.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en agentes sobre ScienceWorld: el modelo puede evaluarse como política de agente que recibe observaciones textuales del entorno y emite acciones, sirviendo para comparar variantes de entrenamiento por imitación o refuerzo.
- Reproducción de experimentos de aprendizaje por imitación: dado el nombre del checkpoint (SRq38, bs32, allturns), es útil para replicar curvas de aprendizaje y analizar el efecto del número de rollouts y del batch.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones plausibles en tareas científicas simuladas, que luego se filtran para aumentar datasets de agentes.
- Evaluación de robustez multi-turno: al haberse entrenado con todos los turnos, permite estudiar cómo degrada o mejora el rendimiento a medida que crece el historial de interacción.
- Baseline en comparativas de fine-tuning: sirve como referencia frente a otros checkpoints del mismo autor o de la comunidad sobre el mismo entorno.
- Docencia e investigación académica: adecuado para cursos o proyectos que estudien ajuste de modelos pequeños (3B) en tareas de razonamiento estructurado con entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones por tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización, y en 12-16 GB en precisión completa con contexto limitado.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes; al ser un fine-tune de Llama 3.2 3B, la conversión es directa.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SRq38_bs32_ILSRallturns.465.465 | 3,6B | no disponible (base: 128k) | Agentes en ScienceWorld | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable) | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | Propósito general, razonamiento | MIT | Hugging Face |

La comparación es orientativa: el checkpoint de patrickamadeus es un artefacto de investigación especializado, mientras que los otros son modelos de propósito general con documentación y benchmarks públicos.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe datos de entrenamiento, hiperparámetros ni evaluación, lo que dificulta la reproducibilidad.
- Especialización estrecha: el ajuste está orientado a ScienceWorld; su rendimiento fuera de ese entorno no está verificado y probablemente degrade respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar acciones u observaciones; en entornos de agente esto puede provocar bucles o acciones inválidas.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2, entrenado principalmente con datos en inglés.
- Idiomas: no confirmados; se asume un comportamiento predominantemente anglófono.
- Licencia Llama 3.2: permite uso comercial con condiciones (atribución, restricciones de uso aceptable y límite de 700 millones de usuarios mensuales para licenciatarios), pero debe revisarse antes de producción.
- Uso en producción: no recomendado sin evaluación propia; el número de descargas (30) y la ausencia de benchmarks sugieren un artefacto experimental.
- Fecha de creación: el repositorio figura creado en 2026-12-03, dato que conviene verificar por posible inconsistencia en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32_ILSRallturns.465.465
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Entorno ScienceWorld (paper): https://arxiv.org/abs/2203.00504
- Repositorio ScienceWorld: https://github.com/allenai/scienceworld
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
