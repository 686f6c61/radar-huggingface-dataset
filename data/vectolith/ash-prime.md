# vectolith/ash-prime

## Resumen

ASH PRIME es un adaptador LoRA de rango 16 entrenado sobre Qwen/Qwen3-8B (commit fijado de la release Qwen3-8B-Instruct-2507) por el desarrollador independiente vectolith (Ganiyu). No es un modelo completo, sino un ajuste fino de estilo e identidad: su objetivo declarado es imponer una voz de asistente "directa y basada en evidencia" (respuesta primero, razonamiento después, una sola advertencia relevante, sin cifras inventadas) y hacer que el modelo se identifique como "Ash Prime". El adaptador pesa 174,7 MB y se distribuye en formato PEFT/safetensors.

El entrenamiento se realizó sobre un corpus de identidad de 1700 registros en inglés, 3 épocas, 1275 pasos completos, en una única GPU Colab T4 con precisión fp16 y una longitud máxima de secuencia de 1024 tokens. La pérdida final registrada es de 0,00015 en el paso 1275 (media de los últimos 20 pasos registrados: 0,0742), un valor que el propio autor advierte que indica saturación de la capa de identidad, no calidad general.

Es relevante ahora como ejemplo de adaptador de estilo de bajo coste sobre un modelo base Apache-2.0, y como caso práctico de las limitaciones de este tipo de ajustes: no añade conocimiento, no corrige errores de razonamiento del base, solo se entrenó en inglés y no se reclama ninguna puntuación de benchmark. El repositorio incluye los tres últimos checkpoints con estados del optimizador y el log de entrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B; r=16, alpha=32, dropout=0.05, 7 módulos de proyección, tarea CAUSAL_LM |
| Parametros totales | Adaptador: 174.655.536 bytes en safetensors (aprox. 87 M parámetros en fp16); modelo base: 8B (no incluido en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | La del modelo base Qwen3-8B; el entrenamiento usó secuencias de 1024 tokens y el autor advierte de que no debe asumirse comportamiento de contexto largo |
| Tipos de cuantizacion | El adaptador se distribuye sin cuantizar (safetensors); para llama.cpp se convierte a GGUF f16 mediante `convert_lora_to_gguf.py` y se aplica sobre un base cuantizado (ejemplo del autor: Q4_K_M) |
| Idiomas soportados | Inglés (corpus de entrenamiento solo en inglés); el multilingüismo del base no se ve reforzado por el adaptador |
| Licencia | Apache-2.0 (adaptador, Copyright 2026 Ganiyu / vectolith); obra derivada de Qwen/Qwen3-8B, también Apache-2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors` + `adapter_config.json`); sin GGUF publicado para v0.1.0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0.05 aplicado a 7 módulos de proyección del transformer Qwen3-8B, configurado como CAUSAL_LM mediante PEFT. El tokenizador y la plantilla de chat se toman sin cambios del modelo base. El repositorio incluye además una carpeta `4b-legacy/` con un run anterior sobre Qwen/Qwen3-4B-Instruct-2507 que no forma parte de la versión 0.1.0 y tiene un base distinto.

El entrenamiento consistió en una sola ejecución sobre el corpus `training/identity-v2-sft.jsonl` (1700 registros), 3 épocas, 1275 pasos completos, batch 4 con acumulación de gradiente 2 (efectivo 8), longitud máxima 1024, learning rate 1e-4 con 10 pasos de calentamiento, precisión fp16 en una Colab T4 y semilla 1337. Tiempo total: 28.644 s (477 min). La pérdida pasó de 5,3877 en el paso 1 a 0,00015 en el 1275. No se documenta RLHF, DPO ni ninguna innovación de decodificación; el pipeline y la elección del profesor se describen en el repositorio `distillation-lab`. Los pesos se sincronizaron cada 10 pasos por si la VM se reclamaba; tras finalizar se reconstruyó la release desde el checkpoint final, se verificó y se eliminaron 130 checkpoints intermedios (63,4 GB), conservando ckpt-01260, ckpt-01270 y ckpt-01275 con sus estados del optimizador.

## Capacidades

- Generación de texto conversacional con un estilo impuesto: respuesta primero, razonamiento después, una advertencia que cambia la decisión y sin cifras inventadas.
- Identidad fija: responde a preguntas de identidad con "Ash Prime".
- Herencia de las capacidades del base Qwen3-8B (razonamiento, código, matemáticas, tool calling), sin que el adaptador las añada ni las mejore.
- Soporte de plantilla de chat propia (`chat_template.jinja`) usada durante el entrenamiento.
- Integración con `transformers` + `peft` y con `llama.cpp` mediante conversión manual del adaptador a GGUF y `--lora-scaled`.
- Capacidades multilingües: solo inglés en entrenamiento; el resto de idiomas depende del base y no está validado.
- No incluye visión, audio ni modo de razonamiento extendido propio.

## Casos de uso

- Asistente conversacional con tono controlado: útil cuando se necesita una voz consistente y concisa (respuesta directa, sin rodeos) sobre un base ya capable, aplicando el adaptador con `PeftModel.from_pretrained` en un servicio de chat.
- Prototipado rápido de personalidad de marca: al ser un adaptador de 174,7 MB, se puede cargar y descargar sobre el base sin duplicar los 8B de pesos, lo que facilita comparar variantes de estilo en un mismo despliegue.
- Despliegue en local con llama.cpp: convertir el adaptador a GGUF f16 y aplicarlo sobre Qwen3-8B en Q4_K_M permite ejecutar el modelo con el estilo Ash Prime en hardware de consumo, con `--jinja` para la plantilla de chat.
- Evaluación de adaptadores de identidad en investigación: el repositorio incluye log completo de entrenamiento (130 filas), tres checkpoints con estados del optimizador y transcripciones de evaluación, lo que sirve como caso de estudio reproducible de sobreajuste a un corpus pequeño.
- Base para ajustes posteriores de estilo: al ser Apache-2.0 y un derivado declarado, se puede fusionar con el base y volver a ajustar manteniendo LICENSE y NOTICE, declarando los cambios.
- Filtro de respuestas con "una advertencia": en flujos donde se quiere que el asistente señale un único riesgo relevante por respuesta en lugar de enumerar condicionales, el adaptador impone ese patrón de forma explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no reclama ninguna puntuación de benchmark: la transcripción en `eval/run42-outputs.json` no tiene calificaciones por rúbrica y la evaluación v2 descrita en `eval/GRADING.md` no se ha ejecutado. El único dato cuantitativo publicado es la curva de pérdida del entrenamiento (5,3877 en el paso 1; 0,00015 en el 1275; media de los últimos 20 pasos registrados: 0,0742), que el propio autor advierte que no debe interpretarse como medida de calidad general.

## Requisitos de hardware

- VRAM para inferencia: el adaptador requiere el base Qwen3-8B completo. En fp16, aproximadamente 16 GB de VRAM para los pesos más overhead de activaciones; en cuantización Q4_K_M, alrededor de 5-6 GB.
- GPU recomendadas: A100 o H100 para fp16 con lotes grandes; RTX 4090 (24 GB) para fp16 con lote moderado; RTX 3090/4080 (16-24 GB) para fp16 ajustado o cuantizado.
- Cabe en GPU de consumo: sí, con el base cuantizado (Q4_K_M o similar) en tarjetas de 8-12 GB; el adaptador en sí ocupa 174,7 MB.
- Opciones de despliegue: `transformers` + `peft` (referencia del autor), `llama.cpp`/`llama-server` con `--lora-scaled` y `--jinja`, y por extensión cualquier stack compatible con PEFT (vLLM y TGI requieren verificar soporte de adaptadores LoRA en la versión concreta; no documentado por el autor).
- Latencia y throughput: no disponibles. El único dato de cómputo publicado es el tiempo de entrenamiento (28.644 s en una T4 para 1275 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Rendimiento benchmark | Disponibilidad |
|---|---|---|---|---|---|---|
| vectolith/ash-prime | Adaptador LoRA sobre 8B (174,7 MB) | El del base; entrenado a 1024 | Adaptador de estilo/identidad | Apache-2.0 | No reclamado | Hugging Face + GitHub release |
| Qwen/Qwen3-8B (base) | 8B | El declarado por Qwen para Qwen3-8B (no disponible en la información proporcionada) | Modelo completo | Apache-2.0 | No disponible en la información proporcionada | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la información proporcionada | Modelo completo (base del run legacy) | Apache-2.0 | No disponible en la información proporcionada | Hugging Face |

La comparación relevante es contra el propio base: el adaptador no cambia parámetros, contexto ni licencia, solo el estilo y la identidad. Frente a un fine-tuning completo del mismo base, el adaptador reduce el artefacto distribuible de ~16 GB a 174,7 MB, a costa de requerir el base por separado y de no poder modificar conocimiento.

## Limitaciones y advertencias

- Es un adaptador de identidad y estilo: no añade conocimiento ni corrige errores de razonamiento o factuales del base.
- Entrenado solo con registros en inglés; el comportamiento en otros idiomas no está validado.
- Secuencias de entrenamiento de 1024 tokens: no debe asumirse que el comportamiento de contexto largo del base se conserva con el adaptador.
- El comportamiento de seguridad es el heredado del base, sin cambios por parte del adaptador.
- Riesgo de alucinación: el adaptador impone "no inventar cifras" como estilo, pero no garantiza corrección factual; la alucinación del base persiste.
- Comportamiento conocido a verificar antes de producción: ante una pregunta poco especificada puede formular una pregunta aclaratoria en lugar de comprometerse con una respuesta.
- La pérdida final extremadamente baja (0,00015) indica saturación del corpus de identidad; el autor recomienda juzgar por comportamiento, no por la curva de pérdida.
- Licencia: Apache-2.0, pero al ser obra derivada de Qwen/Qwen3-8B, cualquier redistribución de pesos fusionados, conversiones GGUF o nuevos fine-tunes debe conservar LICENSE y NOTICE y declarar los cambios.
- El corpus de entrenamiento no se distribuye y su licencia está sin definir; hay que revisar cada profesor en `training/manifest.json` antes de redistribuir los registros.
- `4b-legacy/` deriva de Qwen/Qwen3-4B-Instruct-2507, no del base de 8B, y no forma parte de v0.1.0.
- No hay GGUF publicado para v0.1.0; la conversión con `convert_lora_to_gguf.py` corre a cargo del usuario.
- El repositorio ocupa 65,5 GB por los checkpoints y estados del optimizador conservados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vectolith/ash-prime
- Release v0.1.0 (notas y evaluación): https://github.com/vectolith/ash-prime/releases/tag/ash-prime-v0.1.0
- Repositorio del release, evaluación y scripts: https://github.com/vectolith/ash-prime
- Pipeline y elección del profesor: https://github.com/vectolith/distillation-lab
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
