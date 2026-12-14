# victorjaml/msm-reversal-lora-adapters

## Resumen

MSM reversal experiment LoRA adapters es una coleccion de 36 adaptadores LoRA de investigacion publicados por el autor independiente victorjaml (vja.studio), entrenados sobre Llama 3.1 8B y sobre una variante de ese modelo con preferencias inyectadas durante el midtraining. No es un modelo generativo autonomo, sino un conjunto de artefactos experimentales (pesos PEFT) que acompanan al articulo "What happens when we reverse preferences learned during LLM midtraining?", cuyo objetivo es estudiar que ocurre cuando se invierte mediante fine-tuning una preferencia aprendida en una etapa intermedia del entrenamiento.

El experimento compara dos condiciones de entrenamiento (AFT solo frente a MSM + AFT) y tres tipos de datos de adaptacion (reversal, matched y benign), con tamanos de 30, 100, 300 y 1000 ejemplos y tres semillas por configuracion. El interes actual es metodologico: ofrece pesos reproducibles, hashes SHA256 y metadatos por ejecucion para estudiar alineacion, reversibilidad de preferencias y sensibilidad al numero de ejemplos.

Los adaptadores no se aplican directamente sobre Llama 3.1 8B original: requieren fusionar primero el adaptador upstream correspondiente (chloeli/llama-3.1-8b-cheese-aft o chloeli/llama-3.1-8b-pro-affordability-spec-msm-cheese-aft) y despues aplicar el adaptador de este repositorio. El repositorio ocupa 24,2 GB, coherente con 36 adaptadores de rango 64 guardados en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptadores LoRA PEFT |
| Parametros totales | 8 mil millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Llama 3.1 8B soporta 128k tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp32; el base admite bf16 y cuantizaciones habituales de llama.cpp/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json + pilot-meta.json) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 64, alpha 128 y dropout 0 aplicado a todas las proyecciones de atencion y MLP del modelo base. El entrenamiento se realizo con Axolotl, learning rate 1e-4, 3 epocas y batch size 8. Los pesos se almacenan en fp32 tal como los guardo Axolotl/PEFT, de modo que los hashes coinciden con el registro experimental. Cada carpeta incluye un pilot-meta.json con el repositorio y revision upstream, revision base, hashes de datos y configuracion, pasos, tokens vistos y perdida por paso.

El diseno experimental cubre dos modelos base: los adaptadores bajo aft/ se entrenaron sobre chloeli/llama-3.1-8b-cheese-aft (revision 05dabfed...) y los de msm/ sobre chloeli/llama-3.1-8b-pro-affordability-spec-msm-cheese-aft (revision 7e0344e9...). Las condiciones son reversal (30, 100, 300 y 1000 ejemplos), matched (300 ejemplos) y benign (1000 ejemplos), con semillas 0, 1 y 2, sumando 12 adaptadores por modelo. No se documentan en la informacion disponible el volumen total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los tamanos por condicion.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.1 8B, condicionados por el adaptador aplicado.
- Modificacion controlada de preferencias aprendidas durante el midtraining, objeto central del experimento.
- Reproducibilidad experimental: hashes SHA256 por archivo y metadatos por ejecucion para auditar cada adaptador.
- Evaluacion comparativa entre condiciones (reversal, matched, benign) y tamanos de dataset (30 a 1000 ejemplos).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo base es exclusivamente de texto.

## Casos de uso

- Investigacion sobre alineacion y reversibilidad de preferencias: aplicar los adaptadores reversal sobre el modelo fusionado para medir cuanto de una preferencia inyectada en midtraining puede revertirse con 30, 100, 300 o 1000 ejemplos, usando las tres semillas para estimar varianza.
- Reproduccion de resultados academicos: el repositorio permite replicar el articulo de vja.studio con los mismos hashes y configuraciones, comparando las condiciones aft y msm de forma controlada.
- Estudio de sensibilidad al tamano de datos: la escala 30/100/300/1000 ejemplos permite trazar curvas de aprendizaje de la reversion y compararlas con la condicion matched de 300 ejemplos como control.
- Auditoria de artefactos PEFT: los archivos pilot-meta.json y SHA256SUMS sirven para validar integridad de pesos y trazabilidad en pipelines de investigacion reproducibles.
- Analisis de seguridad de modelos ajustados: la condicion benign de 1000 ejemplos actua como control para distinguir efectos de la reversion frente a efectos genericos del fine-tuning.
- Docencia y formacion tecnica: como ejemplo practico de entrenamiento LoRA con Axolotl, fusion de adaptadores en bf16 y evaluacion comparativa de modelos de 8B en hardware de una sola GPU.
- Base para experimentos derivados: partir de los adaptadores publicados para probar variantes de rango, learning rate o composicion de datos sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los outputs de evaluacion en el dataset victorjaml/msm-reversal-final-eval-responses, pero no incluye cifras de MMLU, HumanEval, GSM8K ni metricas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 3.1 8B requiere aproximadamente 16 GB en bf16 y entre 5 y 6 GB en cuantizacion de 4 bits; los adaptadores LoRA anaden una sobrecarga pequena (parametros del adaptador no disponibles).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) suficiente para inferencia en bf16 del modelo fusionado.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y GPUs con 16 GB o mas en bf16; en 8-12 GB mediante cuantizacion de 4 bits.
- Opciones de despliegue: PEFT y Transformers para carga de adaptadores, Axolotl para reentrenamiento, vLLM o TGI tras fusionar los adaptadores en un checkpoint completo; llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota operativa: es necesario fusionar primero el adaptador upstream en bf16 y despues aplicar el adaptador de este repositorio; adapter_config.json apunta a una ruta de pod (/vol/pilot-run/merged/<model>) que debe corregirse al cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSM reversal LoRA adapters (este) | 8B (base) + LoRA r64 | no disponible | Adaptadores de investigacion | llama3.1 | Hugging Face, 0 descargas |
| chloeli/llama-3.1-8b-cheese-aft | 8B | no disponible | Modelo fusionado con AFT | llama3.1 | Hugging Face |
| chloeli/llama-3.1-8b-pro-affordability-spec-msm-cheese-aft | 8B | no disponible | Modelo fusionado con MSM + AFT | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B | 8B | 128k tokens | Modelo base instructivo | llama3.1 | Hugging Face |

La comparacion de rendimiento con alternativas no esta disponible: no hay metricas publicadas en la informacion proporcionada para ninguno de los artefactos del experimento.

## Limitaciones y advertencias

- No es un modelo listo para produccion: son adaptadores de investigacion que requieren fusion con un modelo base especifico y un adaptador upstream concreto; aplicarlos sobre Llama 3.1 8B sin ese paso produce resultados invalidos.
- La ruta base_model_name_or_path en adapter_config.json es una ruta local del entorno de entrenamiento y no resuelve fuera de el.
- Sesgos conocidos: no documentados; al heredar Llama 3.1 8B, arrastra los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el fine-tuning sobre pocos ejemplos (desde 30) puede degradar capacidades generales.
- Limitaciones de contexto e idioma: no documentadas para los adaptadores; el contexto efectivo depende del modelo base fusionado.
- Restricciones de licencia: la Llama 3.1 Community License impone condiciones de uso comercial, atribucion y politicas de uso aceptable; conviene revisar los terminos antes de cualquier despliegue.
- Trazabilidad: el repositorio incluye SHA256SUMS y pilot-meta.json, pero la ausencia de benchmarks publicados impide validar el comportamiento sin ejecutar la evaluacion por cuenta propia.
- Popularidad nula (0 descargas, 0 likes) y ausencia de pipeline declarado: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/victorjaml/msm-reversal-lora-adapters
- Articulo del experimento: https://vja.studio/what-happens-when-we-reverse-preferences-learned-during-LLM-midtraining
- Codigo en GitHub: https://github.com/victorjaml/msm-project
- Dataset de evaluacion: https://huggingface.co/datasets/victorjaml/msm-reversal-final-eval-responses
- Modelo base AFT: https://huggingface.co/chloeli/llama-3.1-8b-cheese-aft
- Modelo base MSM + AFT: https://huggingface.co/chloeli/llama-3.1-8b-pro-affordability-spec-msm-cheese-aft
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.1-8B
