# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.500.1160

## Resumen

`scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.500.1160` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, entrenado por el usuario patrickamadeus para la resolución de tareas de agente en el entorno ScienceWorld. El modelo forma parte de un experimento de investigación sobre auto-reflexión (self-reflection, "Early Experience") en agentes basados en modelos de lenguaje, y se distribuye como un checkpoint intermedio del entrenamiento: concretamente el paso 500 de una programación de 1.160 pasos.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso, 3.606.752.256 parámetros reales según safetensors) y no introduce cambios estructurales; la intervención se limita al ajuste de pesos mediante SFT supervisado sobre trayectorias expertas y filas de reflexión liberadas por el proyecto Early Experience. El contexto de entrenamiento se fijó en 4.096 tokens, aunque la ventana nativa del modelo base es mayor.

Su relevancia es acotada y experimental: no es un modelo de propósito general, sino un artefacto de investigación reproducible que documenta una ablación concreta (brazo SR, batch efectivo 32) y un resultado medido en ScienceWorld (69,5 % de éxito en 200 juegos de test de AgentGym). Resulta útil para quien quiera reproducir o auditar el experimento, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; ventana nativa del base no especificada en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de `Llama-3.2-3B-Instruct`: un transformer decoder-only denso con atención por grupos (GQA en el base), activaciones SwiGLU y normalización RMSNorm. No hay modificaciones arquitectónicas; el checkpoint es un ajuste fino completo de todos los pesos (no LoRA ni adaptadores). El entrenamiento se realizó con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima 4.096 tokens y semilla 0.

Los datos de la etapa 1 (`ILSRallturns`) combinan 2.038 trayectorias expertas liberadas del dataset `osunlp/early-experience` (scienceworld/expert_sft.jsonl), tratando cada turno del asistente como objetivo, más 35.065 filas de reflexión liberadas (scienceworld/reflection_sft.jsonl). En total, 37.103 filas, lo que equivale a 0,43 épocas en el paso 500. El checkpoint publicado es un snapshot intermedio: la programación completa es de 1.160 pasos y el estado del optimizador no se incluye (permanece en la máquina de entrenamiento). El directorio `resume/` del repo contiene la configuración exacta, hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente multi-paso en el entorno ScienceWorld (manipulación de objetos, experimentos científicos simulados).
- Auto-reflexión: el brazo SR entrena sobre filas de reflexión, de modo que el modelo está expuesto a patrones de revisión de sus propias acciones.
- Seguimiento de instrucciones conversacionales multi-turno (cada turno del asistente es un objetivo de entrenamiento en `ILSRallturns`).
- Soporte de tool calling / function calling: no documentado específicamente para este checkpoint; se hereda del base sin verificación en la model card.
- Capacidades multilingües: no evaluadas ni documentadas para este ajuste.
- Modo thinking explícito: no disponible; no se mencionan etiquetas think en la model card.

## Casos de uso

- Reproducción de experimentos de agentes: sirve para replicar el resultado de 69,5 % de éxito en ScienceWorld con el brazo SR y comparar contra otras ablaciones del mismo proyecto (por ejemplo, brazos sin reflexión).
- Investigación en auto-reflexión: permite estudiar cómo el entrenamiento sobre filas de reflexión afecta al comportamiento del agente en tareas de planificación de varios pasos.
- Auditoría de checkpoints intermedios: al ser un snapshot en el paso 500 de 1.160, es útil para analizar la curva de aprendizaje y la evolución de capacidades a mitad de entrenamiento.
- Baseline para ajustes finos en entornos simulados: sirve como punto de partida para SFT sobre otros benchmarks de agentes (ALFWorld, TextCraft) con la misma receta de LlamaFactory.
- Evaluación de agentes en entornos científicos simulados: adecuado para pruebas controladas de razonamiento procedimental donde el contexto cabe en 4.096 tokens.
- Docencia y divulgación: ejemplo reproducible de pipeline completo (datos, configuración, checkpoint, métrica) para cursos sobre fine-tuning de agentes.
- No recomendado para atención al cliente, generación de código en producción ni despliegues comerciales generales: el ajuste está especializado en ScienceWorld y no se han evaluado esas capacidades.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 juegos de test y 139 no vistos) | Tasa de éxito, 30 rondas, temperatura 0,4 (D-84) | 69,5 (checkpoint en el update 500 de 1.160) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones estándar para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2 GB (no se publican GGUF, pero es convertible con herramientas estándar).
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) para inferencia en bf16 con holgura; RTX 3090/4080 (16-24 GB) también suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB en 8 bits y en GPUs de 8 GB en 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Transformers con `accelerate`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3,6 B | 4.096 (entrenamiento) | Agentes ScienceWorld, auto-reflexion | llama3.2 | Hugging Face (23 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Proposito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Proposito general, multilingue | Apache 2.0 | Hugging Face (oficial) |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | Proposito general, razonamiento | MIT | Hugging Face (oficial) |

La comparación directa con los modelos base es engañosa: este checkpoint está especializado en un único entorno y su métrica (69,5 % en ScienceWorld) no es trasladable a benchmarks generales. Frente a los alternativos, pierde ventana de contexto y versatilidad, pero gana en la tarea concreta para la que fue entrenado.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 1.160; no es el modelo final de la programación y puede mejorar con más entrenamiento.
- Especialización estrecha: entrenado exclusivamente sobre ScienceWorld; su rendimiento fuera de ese entorno no está evaluado y probablemente sea inferior al del base.
- Ventana de contexto limitada a 4.096 tokens durante el entrenamiento, muy por debajo de los 128 K del Llama 3.2 3B Instruct original.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de calibración para este checkpoint.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset Early Experience, sin análisis específico.
- Licencia llama3.2: impone restricciones de uso comercial, obligaciones de atribución ("Built with Llama") y límites de escala (100 millones de usuarios mensuales) según los términos de Meta; revisar antes de cualquier despliegue.
- Idiomas: no se documenta soporte multilingüe para este ajuste; el entrenamiento se realizó sobre datos en inglés.
- Reproducibilidad: el estado del optimizador no se publica, por lo que reanudar el entrenamiento exactamente desde el paso 500 requiere reconstruirlo a partir de la configuración en `resume/`.
- Uso en producción: no recomendado sin evaluación adicional en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.500.1160
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
