# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino (SFT con LoRA) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de ajuste con preferencias nativas (serie `s01c_language_medium`). El objetivo declarado es mejorar el razonamiento aritmetico en sundanes (`su`), un idioma de bajos recursos, utilizando el conjunto de datos `sanggusti/gsm8k-su-rft` (390 filas, revision `aea949aa550a4a515552406caf98c40807848b02`).

El modelo se presenta como un artefacto de investigacion, no como un modelo de produccion. La evaluacion publicada reporta una precision de 0,3374 (intervalo de Wilson al 95 %: 0,312-0,363) sobre 1319 ejemplos del split de evaluacion de `sanggusti/gsm8k-su`, sin referencia del modelo base disponible en la matriz de evaluacion. El repo ocupa 6,5 GB y se distribuye en formato safetensors para la libreria transformers, con licencia MIT.

Su relevancia actual es acotada: sirve como evidencia empirica de un experimento de ajuste de bajo coste (LoRA) para transferir capacidades matematicas a un idioma de bajos recursos, y como punto de partida reproducible para quien quiera replicar o extender el estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptado mediante LoRA |
| Parametros totales | No disponible (el autor no verifica el recuento; el modelo base Llama-3.2-3B-Instruct tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`) como idioma objetivo del ajuste; el modelo base soporta multiples idiomas, pero no se detallan |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parametros, y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa el conjunto `sanggusti/gsm8k-su-rft` (390 filas) durante 3 epocas, con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`. La semilla es 77.

El metodo se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) dentro de un estudio de ajuste con preferencias nativas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y max tokens 2048.

## Capacidades

- Generacion de texto conversacional (heredada del modelo base Instruct).
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K en sundanes, objetivo principal del ajuste.
- Capacidad multilingue limitada al idioma objetivo del ajuste (`su`) y a los idiomas del modelo base, sin detalle publicado.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de pensamiento (thinking), vision o audio: no disponible.

## Casos de uso

- Investigacion academica sobre ajuste de bajo coste en idiomas de bajos recursos: el checkpoint permite reproducir el experimento RFT-SFT con LoRA sobre Llama-3.2-3B-Instruct y comparar la precision reportada (0,3374) frente a variantes de la misma serie.
- Evaluacion de transferencia matematica a sundanes: util para medir cuanto de la capacidad aritmetica del modelo base se conserva o mejora tras el ajuste con 390 ejemplos.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre un modelo base conocido, se puede continuar el entrenamiento con mas datos o con DPO/RLHF sobre el mismo backbone.
- Generacion de respuestas matematicas en sundanes para conjuntos de validacion: el modelo puede usarse con temperatura 0,0 para producir predicciones deterministas sobre el split de evaluacion de `sanggusti/gsm8k-su`.
- Analisis de sensibilidad a hiperparametros: la configuracion documentada (r=16, alpha=32, lr=2e-4, 3 epocas) sirve como referencia para estudios ablativos sobre el mismo dataset.
- Docencia y formacion en tecnicas de fine-tuning: ejemplo practico de pipeline LoRA + SFT con trazabilidad completa de revisiones de dataset, configuracion y evaluacion.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| su | native, contrast base | 0,3374 [0,312, 0,363] | 1319 | no disponible | no disponible |

El scorer utilizado es `numeric_match_locale` con temperatura 0,0 y max tokens 2048. Los intervalos son de Wilson al 95 %. No hay referencia del modelo base en la matriz de evaluacion, por lo que no se puede calcular la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Llama-3.2-3B-Instruct en precision completa requiere del orden de 6-7 GB de VRAM, y en cuantizacion de 8 bits o 4 bits puede bajar a 3-4 GB o 2-3 GB respectivamente; estos valores son estimaciones generales del backbone, no datos publicados para este checkpoint.
- GPU recomendadas: no especificadas por el autor. Por tamano del backbone, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 en cuantizacion, y en GPUs de datacenter como A100 o H100 para inferencia en precision completa.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documentan soportes para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B-Instruct + LoRA) | 3B (base) | no disponible | 0,3374 en gsm8k-su | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | no disponible | no disponible en gsm8k-su | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | 3B (base) | no disponible | no disponible | MIT | no disponible |

No se han publicado resultados comparativos con modelos alternativos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance.
- Precision limitada: 0,3374 sobre 1319 ejemplos de gsm8k-su, sin referencia del modelo base que permita saber si el ajuste mejora o degrada el rendimiento original.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no documentados.
- Cobertura idiomatica: el ajuste se centra en sundanes (`su`); el comportamiento en otros idiomas no esta caracterizado.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base Llama-3.2-3B-Instruct tiene su propia licencia (Llama 3.2 Community License) cuyos terminos pueden afectar al uso comercial del derivado; conviene revisarla antes de produccion.
- Tamano del dataset de entrenamiento muy reducido (390 filas), lo que limita la generalizacion.
- No se documentan capacidades de tool calling, agentes ni contexto extendido, por lo que no es adecuado para pipelines que dependan de esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
