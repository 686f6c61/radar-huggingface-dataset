# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti dentro de un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`). El objetivo concreto es mejorar el rendimiento en razonamiento aritmetico de tipo GSM8K en una lengua de bajos recursos etiquetada como `su` (indonesio-su), partiendo de un conjunto de datos de 345 filas derivado de `sanggusti/gsm8k-su-rft-pairs`.

El modelo se publica como adaptador LoRA (rango 16, alpha 32, todos los modulos lineales) entrenado con el metodo KTO, con una tasa de aprendizaje de 5e-06, 3 epocas y longitud maxima de 3072 tokens. El resultado reportado por el autor es una mejora de +6,52 puntos de exactitud en la evaluacion nativa `su` (0,2441 en base frente a 0,3093 en el checkpoint, n=1319) sin degradacion apreciable en ingles (0,7908 frente a 0,7930, delta +0,23).

Es relevante ahora porque documenta de forma reproducible el impacto del ajuste por preferencias en lenguas de bajos recursos sobre un modelo de 2B parametros: incluye pines de revision del dataset, hiperparametros completos, intervalos de confianza de Wilson y evaluacion de regresion en ingles, lo que facilita auditar si el ajuste mejora el idioma objetivo a costa de olvidar capacidades generales. El repo pesa 3,9 GB y tiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | no disponible (modelo base Qwen3.5-2B; alcance del recuento sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE declarado) |
| Longitud de contexto | 3072 tokens durante el entrenamiento (contexto maximo nativo del base: no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF en la informacion disponible) |
| Idiomas soportados | `su` declarado en la model card; evaluacion tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo que cubren proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) ademas de proyecciones internas de un bloque recurrente o hibrido (`in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`, `out_proj`), lo que indica que el base incorpora componentes lineales/recurrentes junto con atencion. El ajuste se realiza con KTO (`loss_type: kto`, `beta: 0,1`), un metodo de optimizacion por preferencias que no requiere pares emparejados.

Los datos provienen del dataset `sanggusti/gsm8k-su-rft-pairs` en la revision `3dd765e0105497c49c4352713cac1dffc24f576e`, con 345 filas y una cobertura declarada de 0,345. El entrenamiento usa batch efectivo de 4 (batch por dispositivo 2 x acumulacion 2), learning rate 5e-06, scheduler coseno con warmup del 3 % y 0,5 ciclos, `max_grad_norm` 1,0, weight decay 0,0, `train_on_inputs: true` y 3 epocas, con `max_length` de 3072 y semilla 44. No se documenta el numero total de tokens de entrenamiento ni composicion de dataset adicional.

## Capacidades

- Generacion de texto con razonamiento matematico de tipo GSM8K, especialmente tras el ajuste por preferencias en `su`.
- Resolucion de problemas aritmeticos de varios pasos, con evaluacion directa sobre `sanggusti/gsm8k-su@f1708e79` y regresion en `sanggusti/gsm8k-en@675872dd`.
- Conversacion multi-turno basicamente orientada a texto (tag `conversational`).
- Capacidades generales heredadas del base Qwen3.5-2B: generacion de texto y codigo en ingles (no verificadas con benchmarks propios en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso generico: no disponible como capacidad verificada.
- Capacidades multilingues: limitadas al dominio declarado `su` mas ingles como idioma de referencia.
- Capacidad especial: ajuste KTO de preferencias nativas; no se declara modo thinking, vision ni audio.

## Casos de uso

- Evaluacion comparativa de metodos de preferencia en lenguas de bajos recursos: usar el checkpoint junto al base `Qwen/Qwen3.5-2B` sobre el mismo split de `gsm8k-su` (n=1319) para medir el delta de exactitud (+6,52 puntos) con intervalos de Wilson.
- Investigacion en ajuste LoRA de rango bajo: reproducir la configuracion (r=16, alpha=32, lr=5e-06, 3 epocas) como linea base de referencia para otros idiomas o datasets antes de escalar el presupuesto de datos.
- Estudio de olvido catastrofico y regresion de idioma: usar la evaluacion en ingles (0,7908 base frente a 0,7930 checkpoint) como comprobacion de que el ajuste en `su` no degrada el rendimiento en ingles.
- Generacion sintetica de pasos intermedios para aritmetica escolar: el modelo puede producir cadenas de razonamiento en `su` con temperatura 0,0 para extraccion determinista y posterior filtrado por `numeric_match_locale`.
- Prototipo de asistente educativo numerico en entornos de bajos recursos: con 2B parametros y adaptador LoRA, puede desplegarse en infraestructura modestar para resolver ejercicios de aritmetica elemental en el idioma objetivo.
- Auditoria de gramatica de datos KTO: usar el checkpoint entrenado con 345 filas y cobertura 0,345 como ejemplo de dataset pequeno para estudiar el efecto del numero de muestras de preferencia en el rendimiento final.
- Referencia de linea base en un estudio comparativo de metodos (SFT/RFT/KTO/DPO) sobre el mismo dataset y base, siempre que se respete el contexto maximo de 3072 tokens.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| `en` | Regresion en ingles, checkpoint KTO | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 | `sanggusti/gsm8k-en@675872dd` |
| `su` | KTO nativo | 0,3093 [0,285; 0,335] | 1319 | 0,2441 | +6,52 | `sanggusti/gsm8k-su@f1708e79` |

Metodologia declarada: scorer `numeric_match_locale` como primario, decoding con temperatura 0,0, max tokens 2048 e intervalos de confianza de Wilson al 95 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo ocupa 3,9 GB y el modelo base es de 2B parametros; el autor no publica mediciones de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible como dato verificado; el tamano del repo (3,9 GB) sugiere que la inferencia en precision nativa requeriria mas de 4 GB de VRAM, pero no hay mediciones publicadas.
- Opciones de despliegue: compatible con `transformers` (libreria declarada) y con endpoints compatibles (`endpoints_compatible` en los tags); no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento relevante |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4` | base 2B + LoRA (r=16) | 3072 tokens (entrenamiento) | MIT | Hugging Face, 143 descargas | `su` 0,3093; `en` 0,7930 |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | no disponible en la informacion | Hugging Face | `su` 0,2441; `en` 0,7908 |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible |

El unico comparable documentado es el propio modelo base, que actua como referencia fijada ("pinned base") en la misma particion de evaluacion. No se dispone de datos de otros modelos ajustados para `su` ni de alternativas de 2B con la misma tarea.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo califica como "research artifact" y remite a los informes del estudio para el alcance.
- Rendimiento absoluto bajo en `su`: exactitud de 0,3093 con intervalo [0,285; 0,335] sobre 1319 ejemplos, insuficiente para uso en produccion sin verificacion adicional.
- Dataset de entrenamiento muy pequeno: 345 filas y cobertura 0,345, lo que incrementa el riesgo de sobreajuste al dominio aritmetico concreto de GSM8K.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de deteccion de alucinaciones fuera de la tarea aritmetica.
- Idiomas: solo se declara `su`; el comportamiento en otras lenguas distintas de `en` no esta verificado.
- Licencia MIT: permisiva para uso comercial, pero sin garantias explicitas; conviene verificar las condiciones del modelo base `Qwen/Qwen3.5-2B`, no disponibles en la informacion proporcionada.
- Tamano de parametros sin verificar: la ficha advierte que el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Revision del dataset de entrenamiento: `3dd765e0105497c49c4352713cac1dffc24f576e`
- Series config: `configs/series/s01c_language_medium.yaml` (no disponible como URL publica)
- Study ledger: `docs/experiments.md` seccion 3 (no disponible como URL publica)
