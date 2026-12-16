# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado con KTO (Kahneman-Tversky Optimization) para mejorar el razonamiento aritmetico en indonesio sobre el conjunto de datos GSM8K traducido (`sanggusti/gsm8k-id-rft-pairs`), dentro de un estudio denominado "native-preference-tuning" con configuracion `s01c_language_medium`.

El artefacto es de investigacion y sirve para medir el efecto de ajustar preferencias en un idioma de bajos recursos sin degradar el rendimiento en ingles. Segun la evaluacion reportada por el autor, el checkpoint mejora la precision en indonesio en +1,74 puntos (0,6619 a 0,6793) y en ingles en +0,76 puntos (0,7908 a 0,7983) frente al modelo base, sobre 1319 ejemplos por idioma.

Su relevancia es metodologica mas que de producto: documenta hiperparametros completos, fija revisiones de datasets y publica intervalos de confianza Wilson al 95 % para cada metrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no inferir) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) y, por herencia del base, ingles |
| Licencia | MIT (segun la model card; el campo de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 orientado a texto. Sobre el se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los modulos lineales, incluyendo proyecciones de atencion y de MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) y proyecciones especificas de la arquitectura (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que sugiere presencia de mecanismos de atencion con estado recurrente o hibridos en el base.

El entrenamiento usa KTO (`loss_type=kto`) con `beta=0.1`, un ratio de aprendizaje de 5e-6, scheduler coseno con `warmup_ratio=0.03` y `scheduler_num_cycles=0.5`, 3 epocas, batch efectivo de 8 (batch 4 con acumulacion 2), `max_grad_norm=1.0`, `weight_decay=0.0` y `max_length=3072`. Se entrena sobre las entradas (`train_on_inputs=True`) con 388 filas del dataset `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), una cobertura declarada de 0,388. La semilla es 33.

## Capacidades

- Generacion de texto en indonesio e ingles, con enfasis en problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos en formato de cadena de razonamiento, evaluado con `numeric_match_locale` a temperatura 0,0 y 2048 tokens maximos de generacion.
- Herencia de las capacidades del base Qwen3.5-2B; el autor no documenta capacidades adicionales especificas del checkpoint.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso generico: no disponible.
- Capacidades multilingues: limitadas a indonesio e ingles segun la evaluacion publicada.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de metodos de ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 33, revisiones fijadas) para medir si KTO sobre un dataset pequeno mejora el razonamiento aritmetico en indonesio sin degradar el ingles.
- Investigacion sobre olvido catastrofico multilingue: la evaluacion dual (en/id) permite cuantificar el desplazamiento de rendimiento entre idiomas tras el ajuste.
- Generacion de soluciones paso a paso a problemas de aritmetica escolar en indonesio: el modelo puede producir cadenas de razonamiento con respuesta numerica final, evaluables mediante coincidencia numerica localizada.
- Base para experimentos de destilacion o RFT: al estar entrenado sobre pares de preferencia generados por RFT (`gsm8k-id-rft-pairs`), sirve como referencia para estudiar la calidad de esos pares.
- Prototipado de tutores matematicos en indonesio: con 3.9 GB de repo y un base de 2B, es viable desplegarlo en hardware modesto para pruebas de concepto de resolucion de problemas de primaria y secundaria.
- Analisis de sensibilidad a hiperparametros de LoRA: la configuracion completa publicada (`lora_r`, modulos objetivo, `beta`, ciclos del scheduler) permite replicar y variar el ajuste en estudios comparativos.

## Benchmarks y rendimiento

Evaluacion del autor con el scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos Wilson al 95 %:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7983 [0,776; 0,819] | 1319 | 0,7908 | +0,76 |
| id | KTO nativo en indonesio | 0,6793 [0,654; 0,704] | 1319 | 0,6619 | +1,74 |

Los deltas estan expresados en puntos de precision (checkpoint menos base). No se han publicado resultados de MMLU, HumanEval, GSM8K en ingles estandar ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repo no esta verificado y el autor no publica cifras; no debe inferirse del tamano de 3.9 GB.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo declara `library_name: transformers` y pesos en safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3 | no disponible (base Qwen3.5-2B) | no disponible (entrenamiento 3072) | 0,6793 (n=1319) | MIT (model card) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0,6619 (n=1319) | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base en la misma particion de evaluacion; no hay datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para su alcance; no esta pensado como modelo de produccion.
- Dataset de entrenamiento muy pequeno: 388 filas con cobertura 0,388 sobre el conjunto de pares de preferencia, lo que limita la generalizacion fuera del dominio GSM8K.
- Riesgo de alucinacion en razonamiento aritmetico fuera de distribucion: no se han publicado evaluaciones de robustez, calibracion ni tasas de error por tipo de problema.
- Cobertura idiomatica restringida a indonesio e ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base Qwen3.5-2B antes de cualquier uso comercial.
- Sin informacion sobre sesgos, filtrado de seguridad, requisitos de hardware ni compatibilidad con motores de inferencia optimizados.
- El recuento de parametros del repositorio no esta verificado; no deben derivarse de el estimaciones de VRAM ni de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Datasets de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-en y https://huggingface.co/datasets/sanggusti/gsm8k-id
- Paper, blog, repositorio de codigo y demos: no disponible en la informacion proporcionada.
