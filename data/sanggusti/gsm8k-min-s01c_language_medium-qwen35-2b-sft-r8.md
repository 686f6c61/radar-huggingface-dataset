# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino con LoRA obtenido mediante SFT por reinforcement fine-tuning (RFT-SFT) sobre el modelo base Qwen/Qwen3.5-2B. Lo publica el usuario sanggusti como parte de un estudio de ajuste de preferencias nativo (`s01c_language_medium`) orientado a lenguas de bajos recursos, concretamente el idioma `min` (minangkabau, lengua regional de Indonesia). El objetivo concreto del modelo es mejorar la resolucion de problemas aritmeticos de tipo GSM8K en ese idioma sin partir de un modelo entrenado originalmente en el.

El checkpoint se entrena con 427 filas del dataset `sanggusti/gsm8k-min-rft` y se evalua con el scorer `numeric_match_locale` sobre 1319 ejemplos. El resultado principal es una mejora de +9,63 puntos de precision en `min` (de 0,2775 del base a 0,3738 del checkpoint), a cambio de una perdida de -5,76 puntos en ingles (de 0,7908 a 0,7331), lo que documenta el compromiso entre adaptacion linguistica y olvido (forgetting) del ingles.

Su relevancia es metodologica mas que de producto: sirve como evidencia reproducible de que una adaptacion LoRA de rango 16 sobre un modelo de 2B puede transferir capacidad de razonamiento matematico a un idioma de bajos recursos, y ademas publica los datos, hiperparametros y particiones de evaluacion necesarios para replicarlo o usarlo como linea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulos lineales (base Qwen/Qwen3.5-2B); adaptador LoRA r=16, alpha=32, dropout 0,05 sobre todos los modulos lineales |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base se identifica como Qwen/Qwen3.5-2B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa max_tokens 2048 en decodificacion) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; evaluacion tambien en ingles como control de olvido |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 3,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-2B mediante LoRA, no un modelo entrenado desde cero. Los modulos objetivo del adaptador son `down_proj`, `up_proj`, `in_proj_qkv`, `k_proj`, `in_proj_z`, `q_proj`, `o_proj`, `v_proj`, `out_proj`, `gate_proj`, `in_proj_a` e `in_proj_b`, es decir, todos los modulos lineales con `all-linear`. La aritmetica de atencion exacta del base no se detalla en la informacion disponible, aunque la nomenclatura de proyecciones (q/k/v, in_proj_qkv) sugiere un backbone con capas hibridas.

El entrenamiento usa 427 filas del dataset `sanggusti/gsm8k-min-rft` (revision `96d00c7...`), con cobertura de 0,427 sobre el conjunto de evaluacion, 3 epocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos, warmup ratio 0,03, `min_lr_ratio` 0), `max_grad_norm` 1,0, weight decay 0 y `train_on_inputs` activado. El metodo se etiqueta como RFT-SFT, con datos de preferencia/recompensa de un pipeline de reinforcement fine-tuning (preference-tuning), y el checkpoint corresponde a la semilla 88 dentro de la configuracion de serie `s01c_language_medium`.

## Capacidades

- Generacion de texto conversacional (`pipeline: text-generation`, `conversational` en los tags).
- Razonamiento aritmetico y resolucion de problemas de palabras tipo GSM8K en minangkabau (`min`): 0,3738 de acierto con `numeric_match_locale`.
- Generacion de razonamiento en cadena hasta 2048 tokens de decodificacion en la evaluacion.
- Mantiene parte de la capacidad matematica en ingles (0,7331 de acierto), aunque degradada respecto al base.
- No hay informacion sobre vision, audio, tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada a los dos idiomas evaluados: minangkabau e ingles.

## Casos de uso

- Investigacion sobre transferencia linguistica en lenguas de bajos recursos: el modelo sirve como linea base reproducible para medir cuanto razonamiento aritmetico se transfiere al minangkabau con un LoRA de rango 16 sobre un base de 2B, usando las particiones publicadas (`gsm8k-min@d468efb6`, `gsm8k-min-pro1@8734bdeb`).
- Estudio del olvido (forgetting) del ingles: la evaluacion `gsm8k-en@675872dd` permite cuantificar el coste de -5,76 puntos en ingles al especializar el modelo, util para disenar estrategias de mezcla de datos en futuros experimentos.
- Prototipado de tutores de aritmetica escolar en minangkabau: dado el tamano reducido del base (2B) y la licencia MIT, puede ejecutarse en local para generar soluciones paso a paso de problemas de primaria en ese idioma.
- Evaluacion comparativa de metodos de ajuste LoRA: los hiperparametros completos y las semillas permiten repetir el experimento y comparar RFT-SFT con otros enfoques sobre el mismo dataset de 427 filas.
- Analisis de sensibilidad a la re-instanciacion de datos: la comparativa entre `min` nativo (0,3738) y la condicion `pro1` (0,3260) sirve para estudiar cuan dependientes son las ganancias de la variante concreta del conjunto de evaluacion.
- Uso como punto de partida para estudios de destilacion o adaptacion a otras lenguas regionales de Indonesia: el adaptador es pequeno y separado del base, lo que facilita reutilizar el protocolo en otros idiomas.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Dato de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7331 [0,709; 0,756] | 1319 | 0,7908 | -5,76 | `sanggusti/gsm8k-en@675872dd` |
| min | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,3738 [0,348; 0,400] | 1319 | 0,2775 | +9,63 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la re-instanciacion pro1 | 0,3260 [0,301; 0,352] | 1319 | 0,2418 | +8,42 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

Scorer `numeric_match_locale`, temperatura de decodificacion 0,0, max_tokens 2048 e intervalos de Wilson al 95 %. Los deltas se expresan en puntos porcentuales de precision respecto al modelo base fijado en la misma particion.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo pesa 3,9 GB y el modelo base es Qwen/Qwen3.5-2B, por lo que la inferencia en precision completa y en cuantizaciones de 8 y 4 bits deberia requerir del orden de pocos GB, pero no hay datos verificados en la ficha para concretar cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: no disponible de forma verificada; por tamano del base (2B) es previsible que quepa en GPU de consumo de gama media-alta, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: libreria `transformers` (formato safetensors) es la unica indicada en la informacion disponible; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en min (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT) | No disponible (base 2B) | No disponible | 0,3738 (nativo); 0,3260 (pro1) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B segun el identificador | No disponible | 0,2775 (nativo); 0,2418 (pro1) | No disponible | Hugging Face |
| Alternativas de otros adaptadores LoRA para lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han localizado en la informacion proporcionada otros modelos comparables de la misma categoria con datos cuantitativos.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que se trata de un resultado de estudio y remite a los informes del proyecto para el alcance valido.
- Precision absoluta baja en el idioma objetivo: 0,3738 implica que mas del 60 % de los problemas GSM8K en minangkabau se resuelven incorrectamente, incluso con decodificacion greedy.
- Olvido del ingles: la precision en GSM8K en ingles cae 5,76 puntos respecto al base (de 0,7908 a 0,7331), por lo que no es recomendable como modelo generalista bilingue.
- Sensibilidad a la instanciacion del conjunto: la diferencia entre `min` (0,3738) y `min (pro1)` (0,3260) muestra una variacion de 4,78 puntos segun la version del set de evaluacion, lo que advierte contra lecturas demasiado optimistas de las ganancias.
- Cobertura de entrenamiento parcial: el dataset tiene 427 filas, con cobertura 0,427 sobre la evaluacion, lo que limita la generalizacion fuera de la distribucion de esos problemas.
- No hay informacion sobre sesgos, alucinacion, seguridad ni rendimiento fuera de tareas aritmeticas GSM8K; no debe asumirse calidad conversacional general.
- Licencia MIT declarada para el adaptador; las condiciones del modelo base Qwen deben verificarse por separado antes de un uso comercial.
- Idiomas: solo `min` e ingles estan evaluados; el comportamiento en otros idiomas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjuntos de evaluacion citados en la model card: `sanggusti/gsm8k-en@675872dd`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-min-pro1@8734bdeb` (repositorios del autor en Hugging Face)
- Articulos, blogs, repositorios o demos adicionales: no disponibles en la informacion proporcionada
