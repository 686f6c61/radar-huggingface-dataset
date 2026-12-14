# root-sys-n/Mima-Bilge-9B-LoRA

## Resumen

Mima-Bilge-9B-LoRA es un adaptador LoRA en turco publicado por el usuario independiente root-sys-n bajo el proyecto comunitario Mima. No es un modelo completo, sino un ajuste fino de bajo rango que se aplica sobre el modelo instruct `merterbak/Kivilcim-Bilge-9B-Instruct-TR`, el cual a su vez deriva del modelo base `BILGEM-AI/Bilge-9B-base` desarrollado por TÜBİTAK BİLGEM. El adaptador se entrenó con una pipeline de dos etapas, QLoRA SFT seguida de DPO con doble adaptador, sobre un conjunto de 849 conversaciones y pares de preferencia en turco de temática cívica, histórica, constitucional, de derechos humanos, filosófica y técnica general.

El modelo subyacente es de tipo `Qwen3ForCausalLM` con 9B parámetros, 36 capas y un vocabulario turco de 144K tokens. El adaptador tiene rango 16, alpha 32 y 504 tensores distribuidos en las 36 capas, apuntando a los módulos de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Se distribuye tanto en formato PEFT (`adapter_model.safetensors`, F32) como en un GGUF F16 listo para `llama.cpp`.

Su relevancia es acotada pero concreta: ofrece una vía ligera para especializar un modelo turco de 9B en registro cívico y conversacional sin reentrenar el modelo completo, y lo hace con un repositorio de solo 0,3 GB. El interés práctico está en el ecosistema Bilge (modelo turco de referencia) y en la disponibilidad de un adaptador GGUF que se puede cargar sobre el modelo base cuantizado en `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), adaptador LoRA sobre modelo base |
| Parametros totales | 9B (modelo base); adaptador LoRA con r=16, 504 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de `llama.cpp` usa `-c 8192`) |
| Tipos de cuantizacion | Adaptador en F32 (PEFT) y F16 (GGUF); el modelo base admite cuantizaciones GGUF (ej. Q4_K_M) y 4-bit NF4 |
| Idiomas soportados | Turco (tr) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License Agreement, Apache 2.0 + términos adicionales) |
| Formato de pesos | `safetensors` (PEFT), `gguf` (LoRA F16 para `llama.cpp`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de tipo Qwen3 con 9B parámetros, 36 capas y vocabulario turco de 144K tokens. El ajuste se realizó con QLoRA de 4 bits en formato NF4, cómputo en `fp16`, optimizador `paged_adamw_8bit` y gradient checkpointing, sobre una única GPU T4. La configuración LoRA usa r=16, alpha=32, dropout 0,05 y ataca los siete módulos de proyección de atención y MLP en las 36 capas.

El entrenamiento tuvo dos etapas. La primera fue SFT durante 2 épocas con `lr=1.5e-4`, schedule coseno, `max_length=768` y batch efectivo de 8. La segunda fue DPO durante 1 época con `lr=5e-5`, `beta=0.1` y doble adaptador de referencia (`dpo_train` frente a `sft_ref` congelado), también con batch efectivo de 8. El dataset consta de 849 conversaciones turcas deduplicadas y filtradas por calidad, con respuestas objetivo de unas 86 palabras de media, más pares `chosen`/`rejected` para la fase de preferencias. No se documentan innovaciones arquitectónicas propias: el valor está en el pipeline de ajuste y en la distribución conjunta de pesos PEFT y GGUF.

## Capacidades

- Generación de texto conversacional en turco con registro cívico, histórico, constitucional, de derechos humanos y filosófico.
- Razonamiento y respuesta a preguntas de dominio general y técnico, heredado del modelo base instruct.
- Conversación multi-turno mediante plantilla de chat Jinja embebida (`apply_chat_template` o `--jinja` en `llama.cpp`).
- Ajuste de preferencias orientado a respuestas más alineadas con el conjunto DPO del proyecto Mima.
- Despliegue dual: PEFT sobre el modelo base con `transformers`/`peft`, o LoRA GGUF sobre el modelo base cuantizado en `llama.cpp`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistencia conversacional en turco sobre temas cívicos e institucionales: el adaptador se entrenó con conversaciones de temática constitucional y de derechos humanos, por lo que encaja en asistentes de consulta divulgativa con verificación humana posterior.
- Prototipado de chatbots turcos de bajo coste: al ser un adaptador de 0,3 GB sobre un base de 9B, permite iterar especializaciones sin reentrenar el modelo completo en una sola T4.
- Despliegue en local con `llama.cpp`: el GGUF F16 del adaptador se carga sobre `Kivilcim-Bilge-9B-Instruct-TR-GGUF:Q4_K_M` con `llama-server`, útil para entornos sin GPU de datacenter.
- Investigación en alineación y DPO: la configuración de doble adaptador (`dpo_train` frente a `sft_ref`) sirve como referencia reproducible para experimentos de preferencias en turco.
- Generación de material educativo y divulgativo en turco: respuestas de ~86 palabras de media, adecuadas para fichas breves, FAQ o resúmenes de conceptos jurídicos e históricos.
- Evaluación comparativa de adaptadores LoRA turcos: al publicar pesos PEFT y GGUF junto con tokenizer y configuración, facilita la reproducibilidad en estudios de fine-tuning de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador PEFT ocupa 0,3 GB en el repositorio; el modelo base de 9B debe cargarse aparte y domina el consumo de memoria.
- Entrenamiento documentado en una única GPU T4 con QLoRA de 4 bits NF4 y `paged_adamw_8bit`.
- Inferencia del base en 4 bits NF4: aproximadamente 5-6 GB de VRAM para los pesos, más overhead de contexto y activaciones; el adaptador añade una fracción mínima.
- Inferencia del base en `fp16`: en torno a 18 GB de VRAM, lo que requiere GPU de 24 GB o superior (RTX 3090/4090, A10, L4, A100, H100).
- En `llama.cpp` con cuantización Q4_K_M el base cabe en GPUs de consumo de 8 GB o más, y puede ejecutarse en CPU con memoria RAM suficiente.
- Opciones de despliegue: `transformers` + `peft` (con `BitsAndBytesConfig`), `llama.cpp`/`llama-server` con `--lora` y `--jinja`, y potencialmente otros runners compatibles con LoRA GGUF.
- Ajustes recomendados de muestreo: `temperature=0.6`, `top_p=0.9`, `repetition_penalty=1.0`; contexto de ejemplo en `llama.cpp` de 8192 tokens.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mima-Bilge-9B-LoRA | 9B (base) + LoRA r=16 | no disponible | Turco | `bilge-community-1.0` | safetensors PEFT, GGUF LoRA | Adaptador comunitario sobre Bilge-9B |
| merterbak/Kivilcim-Bilge-9B-Instruct-TR | 9B | no disponible | Turco | no disponible en la informacion | safetensors, GGUF | Modelo base instruct del adaptador |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | Turco | no disponible en la informacion | safetensors | Modelo base original de TÜBİTAK BİLGEM |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `merterbak/Kivilcim-Bilge-9B-Instruct-TR` para funcionar.
- El autor advierte de posibles inexactitudes factuales o de fechas; los hechos históricos y jurídicos deben verificarse de forma independiente.
- Entrenado únicamente en turco; no se documenta calidad en otros idiomas.
- Dataset de ajuste pequeño (849 ejemplos), lo que limita la cobertura de dominios y puede inducir sobreajuste al registro del corpus.
- Repositorio sin descargas ni likes en el momento de la consulta y de creación reciente; madurez y validación externa limitadas.
- Licencia `bilge-community-1.0` con términos adicionales sobre Apache 2.0: el despliegue y la redistribución deben cumplir la sección 8 de uso aceptable y las leyes aplicables, incluida la divulgación de contenido generado por IA cuando se requiera.
- El proyecto Mima es una release comunitaria independiente y no está avalada, certificada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM; las salidas no representan posiciones de dichas entidades.
- Existe política de marca (`TRADEMARK.md`) que puede restringir el uso del nombre Bilge en productos derivados.
- No se documentan mitigaciones específicas de sesgos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root-sys-n/Mima-Bilge-9B-LoRA
- Modelo base instruct: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- GGUF del modelo base: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF
- Licencia Bilge: https://bilge.gov.tr/license
