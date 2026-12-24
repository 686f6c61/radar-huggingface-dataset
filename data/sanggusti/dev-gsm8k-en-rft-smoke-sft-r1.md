# sanggusti/dev-gsm8k-en-rft-smoke-sft-r1

## Resumen

`dev-gsm8k-en-rft-smoke-sft-r1` es un checkpoint de ajuste fino con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning". Segun la model card se trata de una ejecucion de desarrollo (pilot/smoke run), fuera del registro oficial de series del autor, orientada a tareas de razonamiento matematico en ingles sobre GSM8K mediante el metodo RFT-SFT (Rejection Fine-Tuning segun el acronimo habitual, aunque el autor no lo desarrolla).

El modelo se distribuye en formato `safetensors` con la libreria `transformers` y licencia MIT. El repositorio ocupa 3.9 GB, un tamano propio de un checkpoint que conserva pesos completos y no solo el adapter LoRA, aunque el autor no lo especifica. Es relevante como ejemplo de un experimento academico de bajo perfil sobre modelos Qwen3.5, no como un modelo listo para produccion: no tiene evaluacion publicada ni datos de entrenamiento registrados.

La informacion disponible es muy escasa. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni resultados de benchmarks, y el propio autor lo marca explicitamente como "unevaluated".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas lineales de atencion (campo `qwen3_5_text` en los tags); parametros exactos no disponibles |
| Parametros totales | no disponible (el modelo base es Qwen/Qwen3.5-2B, pero el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en` en los tags y en la model card); el tag `indonesian-languages` figura en los metadatos pero no se concreta su alcance |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA del base `Qwen/Qwen3.5-2B`. El tipo declarado en los tags es `qwen3_5_text`, lo que indica una variante textual de la familia Qwen3.5 con modulos de proyeccion de atencion lineal (el config del adapter incluye las proyecciones `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, junto con `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`), un patron tipico de arquitecturas hibridas con atencion lineal y atencion estandar.

El ajuste se realizo con LoRA configurado con `r=16`, `alpha=32` y `dropout=0.05`, aplicado a los modulos `out_proj`, `q_proj`, `k_proj`, `in_proj_qkv`, `gate_proj`, `down_proj`, `v_proj`, `in_proj_a`, `o_proj`, `up_proj`, `in_proj_b` e `in_proj_z`. El metodo figura como RFT-SFT (LoRA) en ingles, orientado a GSM8K. No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el regimen de RLHF/DPO (mas alla de la etiqueta generica `preference-tuning` en los tags) ni el entorno de computo. El autor tampoco registra hiperparametros adicionales, como learning rate, numero de pasos o schedule.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento matematico orientado a problemas de tipo GSM8K en ingles.
- Ajuste por instrucciones con metodologia SFT y fine-tuning por preferencias/rechazo (RFT-SFT).
- Capacidad multilingue potencial derivada del modelo base Qwen3.5-2B, no verificada en este checkpoint.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think). No disponibles segun la informacion publicada.

## Casos de uso

- Investigacion academica sobre metodos de ajuste fino (RFT-SFT, LoRA) en modelos pequenos de 2B parametros: el checkpoint sirve como punto de partida para reproducir o comparar experimentos de razonamiento matematico en GSM8K.
- Evaluacion comparativa de adapters LoRA: al estar aislado de otras series del autor, puede usarse como baseline limpio para comparar configuraciones alternativas de `r`, `alpha` y modulos objetivo.
- Fine-tuning posterior sobre tareas especificas en ingles: el adaptador se puede seguir ajustando o fusionar con el modelo base para tareas de QA o generacion de soluciones matematicas paso a paso.
- Docencia y prototipado en entornos de bajo presupuesto: con 2B parametros en el base y pesos en safetensors, el modelo cabe en GPUs de consumo (por ejemplo, RTX 4090) en cuantizacion de 8 o 4 bits, aunque el autor no publica metricas de latencia ni cuantizaciones oficiales.
- Generacion de ejercicios y soluciones matematicas en ingles en entornos experimentales: puede usarse como generador de datos sinteticos de razonamiento si se valida su calidad previamente, dado que el checkpoint no tiene evaluacion publicada.
- Integracion en pipelines de investigacion sobre preferencias: los tags `preference-tuning`, `low-resource` y `research` sugieren su uso en estudios sobre alineacion de modelos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Unevaluated: no sweep exports reference this checkpoint", por lo que no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra prueba en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia del modelo base Qwen3.5-2B, un checkpoint en FP16/BF16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 8 a 4 bits el rango habitual es de 2 a 3 GB, pero el autor no publica cuantizaciones ni pesos alternativos.
- GPU recomendadas: no disponibles. Por tamano del base (2B), deberia ejecutarse en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en BF16, y en GPUs de datacenter como A100 o H100 para inferencia por lotes, pero no hay datos que lo confirmen.
- Cabe en consumer GPU: probablemente si, dado que el repositorio ocupa 3.9 GB y el modelo base es de 2B parametros, aunque el autor no lo verifica.
- Opciones de despliegue: `transformers` (libreria declarada); teoricamente compatible con vLLM, llama.cpp u Ollama siempre que existan conversiones a GGUF o AWQ, no documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Licencia | Evaluacion publicada | Estado |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-en-rft-smoke-sft-r1 | Qwen/Qwen3.5-2B (LoRA) | no disponible | MIT | No | Checkpoint de desarrollo |
| Qwen/Qwen3.5-2B | 2B | no disponible en este informe | no disponible en este informe | no disponible | Modelo base oficial |
| Otros adapters LoRA de Qwen/Qwen3.5-2B | 2B | no disponible | variable | variable | no disponible |

No hay otros modelos comparables documentados en la informacion proporcionada. La comparativa se limita al modelo base y a la ausencia de evaluacion publicada.

## Limitaciones y advertencias

- Checkpoint de desarrollo ("pilot/smoke run"), no validado para produccion.
- No evaluado: no existen resultados de GSM8K ni de otros benchmarks que respalden su rendimiento.
- Datos de entrenamiento no registrados en el repositorio ("Training data not recorded in the repo for this run").
- Hiperparametros de entrenamiento incompletos: solo se documentan los del adapter LoRA, no el regimen de optimizacion.
- Idioma: orientado a ingles; cualquier capacidad multilingue (como el tag indonesio) no esta verificada.
- Licencia MIT: permisiva para uso comercial, pero el usuario debe asumir la verificacion de los datos de entrenamiento, no documentados.
- Sesgos y riesgo de alucinacion: no se han publicado analisis; se heredarian los del modelo base Qwen3.5-2B, no detallados en la informacion disponible.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-rft-smoke-sft-r1
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.5-2B
