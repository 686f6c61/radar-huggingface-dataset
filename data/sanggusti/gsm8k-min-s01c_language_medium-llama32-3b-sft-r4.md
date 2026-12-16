# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino mediante LoRA y SFT del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` en el marco de un estudio denominado "native-preference-tuning" (serie `s01c_language_medium`). El objetivo declarado es adaptar un modelo de 3B parametros a la resolucion de problemas aritmeticos del conjunto GSM8K traducidos al idioma minangkabau (codigo `min`), una lengua de bajos recursos de Indonesia.

El modelo se entrena sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas, revision fijada) con LoRA de rango 16 sobre todos los modulos lineales de atencion y MLP, durante 3 epocas y con una tasa de aprendizaje de 2e-4. La evaluacion publicada reporta una precision de 0,3965 (intervalo de Wilson al 95 %: 0,370-0,423) sobre 1319 ejemplos del split `sanggusti/gsm8k-min`, con decodificacion greedy (temperatura 0,0) y un maximo de 2048 tokens generados.

Su relevancia es fundamentalmente academica: sirve como artefacto reproducible de un estudio comparativo de tecnicas de preferencia y SFT en lenguas de bajos recursos, con semilla 44 y configuracion de serie documentada. No esta pensado como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino con LoRA |
| Parametros totales | No disponible (modelo base Llama-3.2-3B-Instruct; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Minangkabau (`min`) como idioma de entrenamiento declarado; el modelo base soporta multilingue, pero no se detalla la cobertura tras el ajuste |
| Licencia | MIT (segun la model card; la ficha de Hugging Face no la mostraba) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atencion causal estandar. Sobre el se aplica un ajuste fino supervisado (SFT) con LoRA de rango 16, `lora_alpha` 32 y `lora_dropout` 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa `batch_size` 4, tasa de aprendizaje 2e-4 con scheduler coseno, `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0, 3 epocas y `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft` (427 filas, revision `96d00c7c...`), una version en minangkabau de GSM8K orientada a razonamiento aritmetico con cadenas de pensamiento. El metodo se etiqueta como "RFT-SFT" (rejection fine-tuning seguido de SFT) dentro de un estudio mas amplio de preferencia nativa. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el idioma de entrenamiento (`min`) y, por herencia del modelo base, en otros idiomas, aunque sin garantias tras el ajuste.
- Razonamiento aritmetico de varios pasos orientado a problemas tipo GSM8K, con cadenas de pensamiento.
- Resolucion de problemas verbales de matematicas escolares en minangkabau.
- Capacidad de instruccion heredada de Llama-3.2-3B-Instruct (seguimiento de instrucciones basicas), aunque el ajuste puede degradarla fuera del dominio de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.
- Capacidades multilingues: limitadas al idioma de entrenamiento (`min`) y al ingles heredado del base; no hay evaluacion publicada fuera de `min`.

## Casos de uso

- Investigacion reproducible en procesamiento de lenguas de bajos recursos: el checkpoint sirve como punto de comparacion en estudios sobre SFT y tecnicas de preferencia aplicadas a minangkabau, con configuracion y semilla documentadas.
- Evaluacion de metodos de ajuste (LoRA, RFT-SFT): util para medir el efecto de hiperparametros como rango LoRA, `lora_alpha` o numero de epocas sobre la precision en GSM8K-min.
- Generacion de explicaciones matematicas en minangkabau: el modelo produce cadenas de razonamiento paso a paso en dicho idioma, aprovechables como material didactico o corpus sintetico.
- Creacion de datasets sinteticos de entrenamiento: las salidas del modelo pueden filtrarse y reutilizarse para ampliar el corpus `gsm8k-min-rft` en iteraciones posteriores.
- Linea base para comparativas de modelos pequenos (3B) en tareas de razonamiento aritmetico multilingue, frente a Llama-3.2-3B-Instruct sin ajustar u otros checkpoints de la misma serie.
- Prototipado de asistentes educativos en minangkabau: con supervision humana y validacion de respuestas, puede emplearse en demos de tutoria matematica para hablantes de esa lengua.
- Analisis de transferencia linguistica: estudiar cuanto conocimiento aritmetico del modelo base se conserva al adaptarlo a una lengua de bajos recursos con solo 427 ejemplos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3965 [0,370, 0,423] | 1319 | no disponible (`?`) | no disponible (`?`) | `sanggusti/gsm8k-min@d468efb6` |

El scorer empleado es `numeric_match_locale` (coincidencia numerica con normalizacion local), con decodificacion a temperatura 0,0 y maximo de 2048 tokens. Los intervalos son de Wilson al 95 %. La model card no reporta la precision del modelo base en el mismo split ni el delta, por lo que no es posible cuantificar la mejora atribuible al ajuste. No hay resultados publicados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio es de 6,5 GB, lo que sugiere pesos en precision completa o mixta del modelo base de 3B mas adaptadores. Como referencia orientativa del base Llama-3.2-3B, en fp16 rondaria 6-7 GB y en cuantizacion de 4 bits unos 2-3 GB, pero estos valores no estan confirmados para este checkpoint.
- GPU recomendadas: no documentadas en la informacion proporcionada. Por tamano del base, cabria en GPUs consumer con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) en fp16 o cuantizado; en A100/H100 para entrenamiento o lotes grandes.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion, aunque no hay datos oficiales.
- Opciones de despliegue: `transformers` (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA SFT sobre Llama-3.2-3B-Instruct) | 3B (base) + LoRA r=16 | No disponible | 0,3965 (n=1319) | MIT | Hugging Face, 93 descargas, 1 like |
| Llama-3.2-3B-Instruct (base) | 3B | No disponible en la info | No reportado en la model card | Llama 3.2 Community License | Hugging Face oficial |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) | No disponible | No disponible | MIT (segun convencion de la serie) | Hugging Face (autor `sanggusti`) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no esta validado para uso en produccion.
- Riesgo de alucinacion: como todo modelo de 3B ajustado con 427 ejemplos, puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente fuera del dominio GSM8K.
- Cobertura idiomatica limitada: entrenado unicamente en `min`; el rendimiento en otros idiomas no esta evaluado y puede degradarse respecto al base.
- Precision modesta: 0,3965 en GSM8K-min indica que mas de la mitad de los problemas evaluados no se resuelven correctamente; no es adecuado para aplicaciones donde la exactitud aritmetica sea critica sin verificacion.
- Sin datos del modelo base de referencia en la misma evaluacion: no se puede confirmar si el ajuste mejora o degrada el rendimiento respecto a Llama-3.2-3B-Instruct.
- Licencia: la model card declara MIT, pero el modelo base Llama-3.2-3B-Instruct tiene su propia licencia de comunidad con restricciones de uso comercial y de atribucion que probablemente se heredan; conviene verificar antes de un uso comercial.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni integraciones documentadas con servidores de inferencia, lo que complica el despliegue en entornos de produccion.
- Recuento de parametros no verificado en la ficha de Hugging Face; el tamaño real de los pesos debe confirmarse descargando el repositorio.
- Sin informacion sobre sesgos, datos de entrenamiento completos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-min
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
