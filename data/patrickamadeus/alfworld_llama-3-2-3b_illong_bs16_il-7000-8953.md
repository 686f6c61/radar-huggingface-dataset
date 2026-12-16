# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.7000.8953

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el benchmark ALFWorld (tareas domésticas de TextWorld). Lo publica el usuario de Hugging Face `patrickamadeus` como parte del proyecto `imagined-experience`, en la rama `repro/srreal`, brazo `IL` (imitation learning) con la variante `ILlong`. El modelo está pensado para ejecutar tareas de agente textuales en entornos tipo ALFWorld, no como un asistente generalista.

El checkpoint corresponde al paso 7.000 de una planificación de 8.953 pasos con batch efectivo de 16, es decir, 5,25 épocas sobre 21.335 filas expertas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). El autor reporta una tasa de éxito de 69,5 en 128 episodios del split `seen` de ALFWorld, evaluados con 50 pasos, temperatura 0,4 y semillas 1000+. Es relevante porque documenta de forma reproducible (hashes de dataset, commit de git y configuración exacta en `resume/`) cómo el ajuste fino supervisado con datos expertos acotados rinde en tareas de planificación con acciones discretas.

Arquitectura Llama 3.2 de 3.606.752.256 parámetros totales, contexto de entrenamiento de 4.096 tokens y pesos en safetensors. Licencia `llama3.2`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible (heredados del modelo base, sin declaración explícita) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 7.000 de 8.953 (snapshot intermedio) |
| Batch efectivo | 16 filas por paso |
| Epocas sobre datos expertos | 5,25 (21.335 filas) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `Llama-3.2-3B-Instruct`, un transformer decoder-only denso con 3.606.752.256 parámetros. No hay cambios arquitectónicos declarados: se conserva la pila de atención y MLP del modelo base, con la misma tokenización y ventana de contexto efectiva de 4.096 tokens empleada durante el SFT.

El entrenamiento se realizó con LlamaFactory en modo SFT, learning rate 1e-5, planificación coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits y semilla 0. Los datos son 21.335 filas expertas de ALFWorld procedentes de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), lo que implica un régimen de imitación supervisada sobre trayectorias de referencia, sin RLHF ni DPO declarados. El checkpoint publicado es el paso 7.000 de una planificación de 8.953 pasos, por lo que no es el modelo final de la etapa: es una instantánea intermedia. La reproducibilidad se apoya en `resume/`, que contiene la configuración exacta, hashes del dataset y commit de git del repositorio `patrickamadeus/imagined-experience`.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento, heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld: el modelo produce acciones discretas (por ejemplo, `go to`, `take`, `put`, `open`) a partir de observaciones del entorno.
- Planificación multi-paso en episodios de hasta 50 pasos, según la evaluación reportada por el autor.
- Seguimiento de instrucciones en formato chat, al estar inicializado desde la variante Instruct del modelo base.
- Capacidad multilingüe: no disponible como dato explícito; se asume la del modelo base.
- Tool calling y function calling: no documentados específicamente para este checkpoint.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Evaluación de agentes en ALFWorld: el checkpoint sirve como política de referencia para medir la tasa de éxito en el split `seen` con los ajustes del autor (128 episodios, 50 pasos, temperatura 0,4, semillas 1000+), lo que permite comparar contra otras políticas IL o RL.
- Investigación en imitation learning: al estar documentados los hashes del dataset, el commit y la configuración, se puede reproducir el entrenamiento y analizar la curva de aprendizaje en el paso 7.000 frente al paso final 8.953.
- Generación de trayectorias expertas sintéticas: el modelo puede producir secuencias de acciones sobre entornos TextWorld para aumentar datos de entrenamiento de otros agentes.
- Prototipado de entornos de tareas domésticas: útil para validar pipelines de evaluación de agentes (por ejemplo, con `verl-agent`) antes de escalar a modelos mayores.
- Estudio de ajuste fino con datos acotados: con 21.335 filas y 5,25 épocas, es un caso práctico para analizar sobreajuste y saturación de la recompensa en SFT de agentes.
- Análisis de robustez a temperatura: la evaluación a temperatura 0,4 permite estudiar la sensibilidad de la política a la estocasticidad en la decodificación.
- No se recomienda como asistente conversacional general: el ajuste está orientado a un dominio estrecho y puede degradar capacidades generales del modelo base.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| ALFWorld (split `seen`) | Tasa de éxito | 69,5 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint paso 7.000 de 8.953 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantización 8 bits: en torno a 4 GB de pesos; en 4 bits (si se generan cuantizaciones GGUF o AWQ), alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servir en producción con vLLM y lotes concurrentes; RTX 4090 24 GB para desarrollo y evaluación.
- Compatibilidad con GPU de consumo: sí; cabe en RTX 3090/4090 en bf16 con margen, y en GPUs de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama (previa conversión a GGUF), además de transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong (este) | 3,6 B | 4.096 | Agente ALFWorld (SFT sobre datos expertos) | llama3.2 | Hugging Face, 22 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (modelo base) | Asistente generalista | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente ajustados con RL sobre ALFWorld (por ejemplo, variantes de `verl-agent`) | Variable | Variable | Agente ALFWorld con RL | Según base | Repositorios de investigación |

No se dispone de resultados comparativos publicados en la información proporcionada para otros agentes ALFWorld con los mismos ajustes de evaluación; la comparación con el modelo base es cualitativa (dominio estrecho frente a generalista) y no se han medido aquí benchmarks generales del checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 7.000 de 8.953), no el modelo final de la etapa; su rendimiento puede diferir del de la convergencia.
- Entrenado exclusivamente con 21.335 filas expertas de ALFWorld: el dominio es muy estrecho y es probable la degradación de capacidades generales del modelo base (alucinación en preguntas abiertas, menor calidad conversacional).
- Riesgo de sobreajuste al conjunto de entrenamiento tras 5,25 épocas; la tasa de éxito de 69,5 se reporta solo en el split `seen`, sin datos del split `unseen`.
- No hay evaluación multilingüe ni de sesgos publicada para este checkpoint.
- Licencia `llama3.2`: sujeta a la Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de desplegar.
- El autor no publica el estado del optimizador ni el checkpoint final; la reproducibilidad depende de `resume/` en el repositorio de GitHub.
- No se documentan capacidades de tool calling, visión ni audio; no deben asumirse.
- El pipeline de Hugging Face no está definido, por lo que el uso directo con `pipeline()` puede requerir configuración manual.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.7000.8953
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de datos expertos: https://huggingface.co/datasets/osunlp/early-experience
