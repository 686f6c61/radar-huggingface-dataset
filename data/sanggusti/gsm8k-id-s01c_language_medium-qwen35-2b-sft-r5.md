# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino con LoRA (SFT/RFT) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Su objetivo es mejorar el razonamiento aritmetico en indonesio (`id`) y, por transferencia entre lenguas del mismo grupo, en otras lenguas indonesicas de bajos recursos (ban, bjn, jv, min, su), a partir del conjunto de datos `sanggusti/gsm8k-id-rft` (807 filas).

El modelo pertenece a un estudio academico de "preferencia nativa" (native-preference-tuning) en el que se comparan distintas configuraciones de entrenamiento; esta ficha corresponde a la configuracion `s01c_language_medium`, metodo RFT-SFT con LoRA, semilla 55. Es un artefacto de investigacion, no un modelo listo para produccion, con marcadas mejoras medidas respecto al base en el benchmark GSM8K traducido a indonesio (hasta +7,28 puntos en sundanés) sin degradar el rendimiento en ingles.

Su relevancia actual radica en que demuestra que un ajuste fino ligero (LoRA, r=16) sobre un modelo de 2B puede mejorar de forma consistente el razonamiento matematico en lenguas de bajos recursos, con ganancias que se transfieren a lenguas relacionadas no vistas durante el entrenamiento. El repositorio ocupa 3,9 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo `qwen3_5_text`) con adaptadores LoRA fusionados o aplicados sobre el modelo base |
| Parametros totales | No disponible de forma verificada; el conteo esta sin verificar y no se debe inferir del tamano del repo. El modelo base es Qwen/Qwen3.5-2B (2B nominales, segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como lengua objetivo; evaluado tambien en ban, bjn, jv, min, su e ingles (`en`). La model card declara `language: [id]` |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`); tamano del repo 3,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre `Qwen/Qwen3.5-2B`, una arquitectura transformer de tipo decoder-only (`qwen3_5_text`) orientada a generacion de texto con soporte conversacional. El adaptador LoRA emplea rango 16, alpha 32, dropout 0.05 y modulos objetivo de tipo lineal en todo el modelo (`all-linear`), incluyendo proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) asi como modulos `in_proj_*` y `out_proj`, lo que sugiere que el backbone incorpora bloques de atencion híbridos o de tipo state-space.

El entrenamiento es de tipo RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre `sanggusti/gsm8k-id-rft`, con 807 filas y cobertura 0,807, durante 3 epocas. Hiperparametros: batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0 y `train_on_inputs` activado. No se menciona RLHF, DPO ni otra fase de alineacion adicional. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura 0,0 y un maximo de 2048 tokens de decodificacion.

## Capacidades

- Generacion de texto conversacional y razonamiento aritmetico en indonesio, evaluado sobre GSM8K traducido a varias lenguas.
- Resolucion de problemas matematicos de varios pasos con respuesta final numerica (evaluado con `numeric_match_locale`).
- Transferencia cero-shot a lenguas indonesicas relacionadas: báli (ban), banjar (bjn), javanés (jv), minangkabau (min) y sundanés (su).
- Mantenimiento del rendimiento en ingles (evaluado como comprobación de olvido catastrofico).
- Formato instruccional/conversacional derivado del modelo base Qwen (chat template de Qwen).
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Evaluacion academica de transferencia entre lenguas indonesicas: usar el checkpoint como linea base frente a otros ajustes de la serie `s01c_language_medium` para medir el impacto de LoRA-SFT en lenguas de bajos recursos.
- Procesamiento de problemas matematicos escolares en indonesio: el modelo resuelve problemas de tipo GSM8K con exactitud del 69,83% en `id` (frente al 66,19% del base), adecuado para prototipos de tutoria matematica.
- Investigacion sobre olvido catastrofico: validar que el ajuste en `id` no degrada el ingles (0,8014 frente a 0,7908 del base), util como control en experimentos de multilingüismo.
- Generacion de conjuntos sinteticos de problemas matematicos en lenguas indonesias: usar el modelo para producir enunciados y soluciones en `ban`, `bjn`, `jv`, `min` o `su` como paso previo a filtrado manual.
- Linea base para experimentos de destilacion: un modelo de 2B ajustado con LoRA sirve como referencia compacta frente a modelos mayores para estudiar la relacion coste-calidad en idiomas de bajos recursos.
- Prototipado de asistentes de calculo en deploy local: gracias a su tamano reducido, puede ejecutarse en GPU de consumo para demos offline en entornos con poca conectividad.
- Comparacion de configuraciones de entrenamiento: al pertenecer a una serie con semillas y configuraciones controladas, permite reproducir resultados y analizar varianza entre ejecuciones.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos Wilson al 95%, n=1319 en todas las condiciones. Delta = checkpoint menos base en puntos de exactitud.

| Benchmark | Condicion | Exactitud del checkpoint | Base | Delta |
|---|---|---|---|---|
| ban | pivot indonesio (entrenado en `id`) | 0,2115 [0,190; 0,234] | 0,1827 | +2,88 |
| bjn | pivot indonesio (entrenado en `id`) | 0,3920 [0,366; 0,419] | 0,3450 | +4,70 |
| en | regresion en ingles (comprobacion de olvido) | 0,8014 [0,779; 0,822] | 0,7908 | +1,06 |
| id | nativo (lengua de entrenamiento y evaluacion) | 0,6983 [0,673; 0,722] | 0,6619 | +3,64 |
| id (pro1) | nativo en la reinstanciacion pro1 | 0,6581 [0,632; 0,683] | 0,6096 | +4,85 |
| jv | pivot indonesio (entrenado en `id`) | 0,3033 [0,279; 0,329] | 0,2350 | +6,82 |
| min | pivot indonesio (entrenado en `id`) | 0,3063 [0,282; 0,332] | 0,2775 | +2,88 |
| su | pivot indonesio (entrenado en `id`) | 0,3169 [0,292; 0,343] | 0,2441 | +7,28 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B nominales; una estimacion orientativa de inferencia en FP16 rondaria los 4-5 GB, pero no debe tomarse como dato del autor, ya que el recuento de parametros esta sin verificar y no se debe inferir del tamano del repo (3,9 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado por el autor; por su tamano nominal (2B), seria esperable que cupiese en GPUs de consumo con 8 GB o mas en cuantizacion de 4 bits, pero no hay datos publicados.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (s01c_language_medium, RFT-SFT LoRA, r5) | Base 2B, LoRA r=16 | No disponible | 0,6983 | MIT | Hugging Face (85 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B nominales | No disponible | 0,6619 | No disponible en la informacion | Hugging Face |
| id (pro1) reinstanciacion | Base 2B, LoRA r=16 | No disponible | 0,6581 | MIT | No disponible |
| Otras configuraciones de la serie `s01c_language_medium` | Base 2B, LoRA r=16 | No disponible | No disponible | MIT (presumible) | No disponible |

No se dispone de datos para comparar con modelos de referencia externos (Llama, Mistral, Gemma u otros) en GSM8K indonesio; la informacion proporcionada solo permite comparar con el modelo base y con la reinstanciacion `pro1` de la misma serie.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact" y remite a los informes del estudio para conocer el alcance; no esta pensado para produccion.
- Exactitud absoluta moderada: en indonesio la exactitud es 0,6983, y en lenguas relacionadas como báli cae a 0,2115, lo que limita su uso fiable en esos idiomas.
- Sin datos declarados sobre sesgos, toxicidad ni alucinacion; el ajuste se centra solo en aritmetica de GSM8K y puede degradar otras capacidades en indonesio no evaluadas.
- Contexto y cuantizaciones no documentados, lo que impide planificar despliegues con requisitos estrictos de memoria o longitud de entrada.
- Evaluacion unicamente con un scorer de coincidencia numerica (`numeric_match_locale`); no hay evaluacion de calidad de la cadena de razonamiento.
- No se ha verificado el recuento de parametros (tag de aviso activo) ni los requisitos de hardware; las estimaciones de despliegue deben validarse empiricamente.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero se recomienda revisar tambien los terminos del modelo base `Qwen/Qwen3.5-2B`, no incluidos en la informacion proporcionada.
- No se declara soporte de tool calling, agentes ni modo de razonamiento explicito; no asumir estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Conjuntos de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-id , https://huggingface.co/datasets/sanggusti/gsm8k-en , https://huggingface.co/datasets/sanggusti/gsm8k-ban , https://huggingface.co/datasets/sanggusti/gsm8k-bjn , https://huggingface.co/datasets/sanggusti/gsm8k-jv , https://huggingface.co/datasets/sanggusti/gsm8k-min , https://huggingface.co/datasets/sanggusti/gsm8k-su , https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
- Repositorio del estudio y documentacion: no disponible
