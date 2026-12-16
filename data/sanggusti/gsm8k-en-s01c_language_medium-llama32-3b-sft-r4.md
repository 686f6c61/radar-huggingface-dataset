# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativas (configuración `s01c_language_medium`). El modelo se ha entrenado sobre el dataset `sanggusti/gsm8k-en-rft` (914 filas) con el método RFT-SFT y semilla 44, con el objetivo de mejorar el razonamiento aritmético en inglés sobre el benchmark GSM8K.

Se trata de un artefacto de investigación de 3B parámetros con adaptadores LoRA fusionados o aplicados sobre la base Llama 3.2 3B Instruct, y su interés radica en documentar el efecto del ajuste en un idioma concreto (`en`) y su transferencia a otros idiomas (indonesio, javanés, minangkabau y sundanés) como anclas de evaluación. El repositorio ocupa 6,5 GB y usa pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con adaptadores LoRA sobre capas lineales |
| Parametros totales | no disponible (modelo base de 3B; recuento no verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | ingles (`en`) como idioma de entrenamiento; evaluado como ancla en `id`, `jv`, `min`, `su` |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre esa base se aplica un ajuste fino supervisado (SFT) con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y modulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa `batch_size=4`, `learning_rate=2e-4`, programacion coseno con `warmup_ratio=0.03`, 3 epocas y `weight_decay=0.0`, con `train_on_inputs=True`.

El dataset de entrenamiento es `sanggusti/gsm8k-en-rft` (revision `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0,914. El metodo se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT), orientado a mejorar la resolucion de problemas aritmeticos de GSM8K en ingles. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y resolucion de problemas aritmeticos de tipo GSM8K (razonamiento paso a paso de varias lineas).
- Razonamiento multi-paso orientado a matematicas escolares.
- Capacidad multilingue limitada: el modelo se evalua como ancla en ingles sobre datasets en indonesio (`id`), javanes (`jv`), minangkabau (`min`) y sundanes (`su`), con rendimiento bajo en esos idiomas.
- Hereda las capacidades conversacionales y de instrucciones del base Llama 3.2 3B Instruct (formato chat).
- Soporte de tool calling / function calling: no documentado especificamente para este checkpoint (heredado del base, no verificado).
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.

## Casos de uso

- Evaluacion de investigacion en ajuste por preferencias: el checkpoint sirve como punto de medida en un estudio de RFT-SFT sobre GSM8K, permitiendo comparar el efecto de la configuracion `s01c_language_medium` frente a la base.
- Prototipos de resolucion de problemas matematicos escolares en ingles: el modelo alcanza 0,7506 de exactitud en GSM8K en ingles, adecuado para experimentos academicos de razonamiento aritmetico.
- Estudio de transferencia cross-lingue: al evaluarse como ancla en indonesio, javanes, minangkabau y sundanes, permite analizar la degradacion del razonamiento matematico al cambiar de idioma.
- Generacion de cadenas de razonamiento para destilacion: las salidas del modelo pueden usarse como datos sinteticos de razonamiento en ingles para entrenar modelos mas pequenos.
- Banco de pruebas de tecnicas de cuantizacion: con 3B parametros y 6,5 GB en safetensors, es un candidato manejable para validar pipelines de cuantizacion y despliegue en `transformers`.
- Analisis de alineacion y sesgo en modelos pequenos: permite estudiar como un ajuste LoRA acotado sobre GSM8K afecta al comportamiento del base en otras tareas e idiomas.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95 %. La referencia base aparece como "?" en la model card, por lo que no se puede calcular el delta.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | nativo | 0,7506 [0,727, 0,773] | 1319 | no disponible | no disponible |
| id | ancla en ingles | 0,6020 [0,575, 0,628] | 1319 | no disponible | no disponible |
| jv | ancla en ingles | 0,2373 [0,215, 0,261] | 1319 | no disponible | no disponible |
| min | ancla en ingles | 0,2654 [0,242, 0,290] | 1319 | no disponible | no disponible |
| su | ancla en ingles | 0,2441 [0,222, 0,268] | 1319 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con un base de 3B parametros, en fp16 se situaria en torno a 6-7 GB, pero el recuento de parametros no esta verificado y el repo ocupa 6,5 GB en safetensors.
- GPU recomendadas: no documentadas por el autor. Por tamano del base, GPUs con 8-16 GB de VRAM (por ejemplo RTX 4090, A10, L4) serian suficientes en fp16; no confirmado.
- Cabe en consumer GPU: previsiblemente si, en GPUs con 8 GB o mas en fp16, o menos con cuantizacion; no verificado.
- Opciones de despliegue: `transformers` (libreria declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama 3.2 3B Instruct + LoRA RFT-SFT) | 3B (base) | no disponible | 0,7506 | MIT (segun model card) | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | no disponible | no disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) | no disponible | no disponible | no disponible | Hugging Face (autor `sanggusti`) |

No se dispone de datos comparativos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Rendimiento muy bajo en idiomas distintos del ingles (0,2373 en javanes, 0,2441 en sundanes, 0,2654 en minangkabau), lo que desaconseja su uso multilingue.
- Riesgo de alucinacion en razonamiento aritmetico fuera de la distribucion de GSM8K; no se documentan evaluaciones en otros benchmarks.
- Licencia MIT declarada en la model card, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria, cuyas condiciones pueden aplicar al uso comercial; verificar antes de produccion.
- La model card no indica la longitud de contexto efectiva ni el recuento de parametros verificado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El campo de licencia en los metadatos de Hugging Face aparece como "no disponible", en contradiccion con la model card (MIT); conviene confirmar la licencia aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
