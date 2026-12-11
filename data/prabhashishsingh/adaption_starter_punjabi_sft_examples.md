# PrabhashishSingh/adaption_starter_punjabi_sft_examples

## Resumen

`adaption_starter_punjabi_sft_examples` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario PrabhashishSingh y se ha generado con AutoScientist, la herramienta de Adaption Labs, a partir del dataset `starter_punjabi_sft_examples.jsonl`. No es un modelo completo, sino un conjunto de pesos delta que deben cargarse sobre el modelo base de Qwen para poder utilizarse.

El adaptador está pensado para especializar un modelo generalista de 4B de parámetros en tareas de dominio (legal, agricultura, ciencia, código, tecnología, empresa) con un énfasis declarado en multilingüismo, aunque el corpus de entrenamiento mezcla dominios muy distintos. El repositorio ocupa 0,4 GB, lo que es coherente con un adaptador LoRA de rango 64 sobre un modelo de 4B.

Su relevancia es limitada y muy específica: sirve como ejemplo reproducible de un flujo de ajuste fino con AutoScientist y como punto de partida para quien quiera replicar la receta (LoRA r=64, alpha=128, 3 épocas, LR 2e-4) sobre Qwen3.5-4B. No hay pipeline declarado, cero descargas y cero likes, y la evaluación publicada es muy escasa (un único win rate del 37 % frente al modelo base en el dominio "general"), por lo que no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de transformers) |
| Idiomas soportados | multilingual (declarado; el dataset se llama "punjabi" pero no se detalla cobertura) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only de 4B de parámetros. El entrenamiento es SFT con LoRA de rango 64 y alpha 128, dropout 0,05, sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se usan 3 épocas, batch size máximo, LR 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,05, weight decay 0,01, max_grad_norm 1 y `train_on_inputs=false` (solo se calcula pérdida sobre las respuestas). El formato de datos es de chat.

El corpus de entrenamiento consta de 33.215 filas con la siguiente distribución por dominio: legal 37 %, agricultura 24 %, ciencia 8 %, código 6 %, tecnología 6 %, corporate-business 6 %, how-to 4 %, writing-editing-communication 4 %, matemáticas 2 %, academic-education 2 %, language 1 %, governance 0 %. No se especifica el número de tokens totales ni la composición lingüística exacta (punyabí frente a otros idiomas), ni si hubo etapas de RLHF o DPO posteriores. La innovación técnica declarada es el uso del pipeline AutoScientist de Adaption para orquestar el ajuste, no una arquitectura novedosa.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno en formato chat, heredadas del base Qwen3.5-4B.
- Especialización declarada en dominios legal y agrícola (61 % combinado del corpus), con menor peso en ciencia, código y tecnología.
- Capacidades multilingües declaradas por el tag `multilingual`; el nombre del dataset sugiere foco en punyabí, pero la model card no detalla la cobertura real por idioma.
- Razonamiento y matemáticas: presentes en el corpus con peso bajo (2 % matemáticas), por lo que la especialización en esta área es marginal.
- Tool calling / function calling: no declarado en la model card; dependería de las capacidades del base.
- Modo thinking, visión o audio: no declarados.
- Capacidad de agentes multi-paso: no declarada.

## Casos de uso

- Ajuste fino reproducible como plantilla: sirve para que un equipo replique el pipeline de AutoScientist sobre Qwen3.5-4B con sus propios datos, usando esta configuración LoRA (r=64, alpha=128, 3 épocas) como referencia de hiperparámetros.
- Experimentación académica sobre SFT multilingüe: útil para estudiar cómo un adaptador de 0,4 GB modifica el comportamiento de un base de 4B en dominios concretos sin reentrenar el modelo completo.
- Prototipado de asistentes legales de bajo coste: el 37 % del corpus es legal, por lo que el adaptador puede emplearse en demos internas de consulta documental jurídica, siempre con revisión humana.
- Asistencia en dominio agrícola: con un 24 % del corpus dedicado a agricultura, puede probarse en prototipos de consulta técnica para ese sector.
- Base para merges y evaluaciones comparativas: al ser un adaptador PEFT estándar, se puede fusionar (`merge_and_unload`) y comparar frente al base en pipelines de evaluación propios.
- Ejemplo didáctico de despliegue PEFT: útil para mostrar cómo cargar un adaptador con `transformers` + `peft` y servirlo con `pipeline` en entornos de formación.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| general | 37 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es un win rate del 37 % en el dominio "general" frente al modelo base, lo que indica que el adaptador pierde frente al base en esa categoría según la propia evaluación del autor.

## Requisitos de hardware

- El adaptador pesa 0,4 GB, pero la inferencia requiere cargar el base Qwen3.5-4B completo.
- VRAM estimada para el base en FP16/BF16: en torno a 8-9 GB (4B parámetros × 2 bytes más overhead de activaciones y KV cache); con cuantización de 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para uso local en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4 bits, y en 12-16 GB en FP16.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload` para acelerar la inferencia), vLLM o TGI tras fusionar el adaptador, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_starter_punjabi_sft_examples | LoRA sobre 4B | no disponible | other | Hugging Face (0 descargas) | Adaptador SFT, evaluación mínima |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | según Qwen | Hugging Face | Modelo generalista; supera al adaptador en win rate general (37 %) |
| Adaptadores PEFT de la comunidad sobre Qwen | variable | heredado del base | variable | Hugging Face | Sin benchmarks comparables publicados |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Evaluación muy limitada: solo se publica un win rate del 37 % en dominio general, inferior al base; no hay métricas por dominio ni benchmarks estándar.
- Riesgo de sobreajuste a los dominios del corpus (legal y agricultura) y de degradación en tareas generales, como sugiere el propio win rate.
- Riesgo de alucinación inherente a un modelo de 4B ajustado con SFT; no se documentan mitigaciones.
- Idiomas: el tag `multilingual` no especifica cobertura real; el nombre del dataset sugiere punyabí, pero no se confirma el alcance lingüístico.
- Licencia `other`: no se detallan términos de uso comercial; hay que consultar la licencia del base Qwen3.5-4B y del adaptador antes de usarlo en producción.
- Sin pipeline declarado, cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validación externa.
- El adaptador no es autónomo: requiere el modelo base y la librería PEFT para funcionar.
- La fecha de creación del repositorio (2026-12-11) y el nombre del base (Qwen3.5-4B) no se pueden verificar con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PrabhashishSingh/adaption_starter_punjabi_sft_examples
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
- PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
