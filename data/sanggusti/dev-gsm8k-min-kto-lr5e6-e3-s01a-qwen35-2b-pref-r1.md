# sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias (KTO, *Kahneman-Tversky Optimisation*) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti dentro de un estudio de *native preference tuning* denominado `s01a_language_medium`. El objetivo declarado es mejorar el rendimiento en tareas de razonamiento aritmetico (GSM8K) en minangkabau (`min`), un idioma de bajos recursos de Indonesia, partiendo de un modelo Qwen de 2.000 millones de parametros.

El repositorio contiene unicamente pesos en formato safetensors con arquitectura `qwen3_5_text` (familia Qwen 3.5, transformer denso) y un tamano de 3,9 GB, lo que corresponde a un checkpoint completo de 2B en precision de 16 bits. Se trata de un *dev checkpoint* de caracter experimental (pilot/smoke run), no de un lanzamiento de produccion, con licencia MIT declarada en la model card y un unico dataset de entrenamiento de 329 filas.

Su relevancia es metodologica: documenta de forma reproducible (semilla, hiperparametros LoRA, revisiones de dataset y evaluacion con intervalos de Wilson) un experimento de preferencias sobre un idioma de bajos recursos, algo poco frecuente en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen 3.5 (`qwen3_5_text`) |
| Parametros totales | 2B (segun nombre del checkpoint y modelo base `Qwen/Qwen3.5-2B`; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo (pesos safetensors en precision nativa; admitiria cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; capacidades multilingues heredadas del base no documentadas |
| Licencia | MIT (segun frontmatter de la model card; el campo de licencia en la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base `Qwen/Qwen3.5-2B` mediante LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos lineales completos (`all-linear`), incluyendo proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y proyecciones especificas de la arquitectura Qwen 3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El metodo de optimizacion es KTO, una variante de ajuste por preferencias que no requiere pares emparejados, aplicada durante 3 epocas con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03` y `max_grad_norm=1.0`.

Los datos de entrenamiento provienen exclusivamente de `sanggusti/gsm8k-min-rft-pairs` (revision `1294e18`), con 329 filas y cobertura 0.329 sobre el split de evaluacion. El entrenamiento se realizo con `train_on_inputs=True` y semilla 11. No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases adicionales de RLHF/DPO. El nombre del checkpoint sugiere un `lr` de 5e-6 en la configuracion de serie, aunque los hiperparametros registrados en la tabla indican `0.0002`; esta discrepancia no esta aclarada en la model card.

## Capacidades

- Generacion de texto y razonamiento aritmetico en minangkabau, con evaluacion especifica en GSM8K-min.
- Razonamiento matematico en ingles heredado del base (76,88 % de precision en el split dev).
- Ajuste por preferencias (KTO) orientado a reducir respuestas no deseadas en tareas de calculo.
- Capacidades generales del base Qwen 3.5-2B (codigo, matematicas, generacion de texto): no documentadas especificamente en este checkpoint.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo `min` declarado explicitamente; el resto no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- **Investigacion en ajuste por preferencias para idiomas de bajos recursos**: el checkpoint sirve como punto de partida reproducible para comparar KTO frente a DPO/ORPO en minangkabau, con semilla, hiperparametros y revisiones de dataset fijados.
- **Evaluacion de transferencia cross-lingue**: permite medir cuanto de la mejora en GSM8K-min se transfiere a GSM8K-en (0,7688 de precision en el split dev) y estudiar el olvido catastrofico en el idioma dominante.
- **Generacion de explicaciones matematicas en minangkabau**: util para construir datasets sinteticos de problemas aritmeticos en este idioma, dado que el modelo fue entrenado sobre pares de preferencia derivados de GSM8K-min.
- **Linea base para ablaciones de hiperparametros LoRA**: el repo documenta `lora_r`, `lora_alpha`, `target_modules` y scheduler, lo que facilita reproducir y variar la configuracion en estudios comparativos.
- **Prototipado de tutores de matematicas para comunidades minangkabau**: con 2B de parametros, el modelo puede desplegarse en entornos con recursos limitados para asistencia basica en problemas de primaria, siempre que se valide la calidad en produccion.
- **Benchmark de cuantizacion**: al ser un checkpoint de 2B en safetensors, es adecuado para medir perdida de precision al cuantizar a 8 o 4 bits en tareas de razonamiento en idiomas de bajos recursos.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| min (GSM8K-min) | dev eval (fuera de la matriz) | 0,3306 [0,306; 0,356] | 1319 | no disponible | no disponible |
| en (GSM8K-en) | dev eval (fuera de la matriz) | 0,7688 [0,745; 0,791] | 1319 | no disponible | no disponible |

Los intervalos son Wilson al 95 % y el scorer es `numeric_match_locale` con temperatura 0,0 y maximo de 2048 tokens. No se publican resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 a 5 GB en fp16/bf16 para un modelo de 2B; entre 1,5 y 2,5 GB en cuantizacion de 4 bits (estimacion basada en el tamano de 2B, no verificada con el checkpoint).
- GPU recomendadas: cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; para despliegue en servidor, A100 o H100 son sobredimensionadas pero validas para lotes grandes.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM en fp16 o 3 GB en 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada), vLLM, llama.cpp, Ollama y TGI son compatibles con la arquitectura Qwen 3.5, aunque la model card solo documenta `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`dev-gsm8k-min-kto-...qwen35-2b`) | 2B | no disponible | 0,3306 (dev) | MIT | HF, 48 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | no disponible | no disponible | HF |
| Otros checkpoints de la serie `s01a_language_medium` | 2B | no disponible | no disponible | MIT (segun frontmatter) | HF (autor sanggusti) |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no disponible.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no apto para produccion sin validacion adicional.
- Precision en minangkabau de 0,3306, insuficiente para uso fiable en tareas aritmeticas reales.
- No se documentan sesgos conocidos, pero el entrenamiento con 329 filas de un unico dataset implica alto riesgo de sobreajuste y de sesgos de dominio.
- Riesgo de alucinacion elevado en matematicas, especialmente fuera del dominio de GSM8K.
- Contexto maximo no documentado; se recomienda no asumir ventanas largas.
- Discrepancia entre el nombre del checkpoint (`lr5e6`) y el hiperparametro registrado (`learning_rate=0.0002`); verificar antes de reproducir.
- La licencia MIT figura en la model card pero el campo de licencia de la ficha de HF esta vacio; confirmar antes de uso comercial.
- El idioma `min` tiene cobertura limitada (0,329 del split), lo que reduce la generalizacion a variantes dialectales.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
