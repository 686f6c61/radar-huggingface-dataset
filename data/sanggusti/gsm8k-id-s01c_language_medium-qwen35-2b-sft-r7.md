# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino mediante LoRA y SFT con refuerzo (RFT-SFT) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario de Hugging Face sanggusti dentro de un estudio de ajuste fino de preferencias nativas (`s01c_language_medium`), orientado a razonamiento aritmetico en indonesio y lenguas indigenas de Indonesia. El problema que aborda es la baja precision de los modelos pequenos en tareas de matematicas de nivel escolar (GSM8K) cuando se evaluan en lenguas de bajos recursos.

El modelo se entrena con 807 filas del dataset `sanggusti/gsm8k-id-rft` durante 3 epocas con LoRA de rango 16 sobre todos los modulos lineales. Su relevancia actual es metodologica: sirve como evidencia empirica de que el ajuste fino en una lengua de recursos medios (indonesio) transfiere parcialmente a lenguas relacionadas (javanese, sundanese, minangkabau, banjar) sin degradar el rendimiento en ingles. Es un artefacto de investigacion, no un modelo de produccion.

El checkpoint tiene un tamano de repositorio de 3,9 GB, licencia MIT y esta publicado en formato `safetensors` para la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, variante `qwen3_5_text`, segun tags del repo) |
| Parametros totales | no disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) como lengua de entrenamiento; evaluado tambien en bjn, jv, min, su y en |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 en su variante de texto (`qwen3_5_text`). Sobre el se aplica un ajuste fino con LoRA configurado con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo que cubren todas las proyecciones lineales del bloque (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de entrada `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). La presencia de proyecciones `in_proj_*` sugiere componentes adicionales de atencion o estado en la arquitectura base, aunque la model card no detalla su funcion.

El entrenamiento usa 807 filas del dataset `sanggusti/gsm8k-id-rft` (revision `d5054faddb3ab733e15efc48a6542b4ed86cec1a`, cobertura 0,807) durante 3 epocas, con `batch_size=4`, `learning_rate=2e-4`, planificador coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. La semilla es 77. No se especifica el numero total de tokens de entrenamiento ni si hubo etapas adicionales de RLHF o DPO; la model card solo menciona "preference-tuning" como tag y "RFT-SFT" como metodo.

## Capacidades

- Generacion de texto conversacional en indonesio, con especial enfasis en resolucion de problemas aritmeticos de nivel escolar (GSM8K).
- Razonamiento matematico de varios pasos con evaluacion por coincidencia numerica (`numeric_match_locale`).
- Transferencia parcial a lenguas indigenas de Indonesia: banjar (bjn), javanes (jv), minangkabau (min) y sundanes (su).
- Mantenimiento del rendimiento en ingles como comprobacion de olvido catastrophic (delta de +0,45 puntos sobre la base).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Evaluacion de transferencia cross-lingue en investigacion: el checkpoint permite medir cuanto transfiere el ajuste fino en indonesio a lenguas relacionadas de bajos recursos (bjn, jv, min, su) usando los splits de evaluacion publicados.
- Estudio de olvido catastrophic: sirve como punto de control para analizar si el ajuste fino en una lengua no mayoritaria degrada el rendimiento en ingles, con una referencia base fijada.
- Prototipado de tutores aritmeticos en indonesio: el modelo puede resolver problemas de sumas, restas y proporciones de nivel escolar en indonesio con una precision del 68,3 % en GSM8K-id, suficiente para demos internas.
- Generacion de datos sinteticos de razonamiento: al estar entrenado con `train_on_inputs=True` y sobre un dataset RFT, puede usarse para producir trazas de solucion en indonesio que alimenten posteriores ciclos de destilacion.
- Comparacion de metodos de ajuste (SFT frente a RFT-SFT, distintos rangos LoRA): el checkpoint forma parte de una serie (`s01c_language_medium`) con configuracion y semilla documentadas, lo que facilita replicar y comparar.
- Analisis de sesgo linguistico en modelos pequenos: la brecha entre indonesio (68,3 %) y javanes (29,5 %) es un caso de estudio concreto sobre la desigualdad de recursos entre lenguas.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %, n=1319 por condicion. La columna Delta es la diferencia en puntos de precision frente al modelo base fijado.

| Eval | Condicion | Precision | Base | Delta |
|---|---|---|---|---|
| id | nativa (entrenamiento y evaluacion en indonesio) | 0,6831 [0,657; 0,708] | 0,6619 | +2,12 |
| id (pro1) | nativa sobre la reinstanciacion pro1 | 0,6452 [0,619; 0,671] | 0,6096 | +3,56 |
| en | regresion en ingles (comprobacion de olvido) | 0,7953 [0,773; 0,816] | 0,7908 | +0,45 |
| bjn | pivote indonesio (entrenado en id) | 0,3851 [0,359; 0,412] | 0,3450 | +4,02 |
| jv | pivote indonesio (entrenado en id) | 0,2949 [0,271; 0,320] | 0,2350 | +5,99 |
| min | pivote indonesio (entrenado en id) | 0,3116 [0,287; 0,337] | 0,2775 | +3,41 |
| su | pivote indonesio (entrenado en id) | 0,3131 [0,289; 0,339] | 0,2441 | +6,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio (3,9 GB) incluye pesos y artefactos de entrenamiento, por lo que no permite inferir directamente el requisito de memoria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo esta publicado para `transformers` y es compatible con endpoints (`endpoints_compatible` en los tags). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia documentado es el propio modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora entre +0,45 y +6,90 puntos segun la lengua de evaluacion (ver tabla de benchmarks).

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente ("Research artifact; see the study reports for scope"). No esta pensado para uso en produccion sin evaluacion adicional.
- Precision absoluta baja en lenguas indigenas: entre 29,5 % (javanes) y 38,5 % (banjar), frente al 68,3 % en indonesio. La transferencia es positiva pero insuficiente para aplicaciones reales en esas lenguas.
- Riesgo de alucinacion: no se documenta analisis especifico; al tratarse de un modelo de 2B ajustado sobre 807 filas, el riesgo en dominios fuera de GSM8K es alto.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: licencia MIT, sin restricciones documentadas para uso comercial. Al derivar de `Qwen/Qwen3.5-2B`, conviene verificar que la licencia del modelo base sea compatible con el uso previsto.
- Caveat de entrenamiento: `train_on_inputs=True` puede favorecer la reproduccion de patrones del dataset de entrenamiento en lugar de generalizacion.
- Cobertura de datos limitada: 807 filas y cobertura 0,807 sobre el dataset de referencia; no se documenta composicion del dataset ni numero de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Splits de evaluacion citados en la model card: `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-id-pro1@a7e7dae6`, `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-bjn@87328ed9`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-su@f1708e79` (repositorios de Hugging Face del mismo autor)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
