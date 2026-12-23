# victorjaml/msm-reversal-lora-adapters

## Resumen

`victorjaml/msm-reversal-lora-adapters` es un repositorio de 36 adaptadores LoRA (PEFT) entrenados sobre modelos derivados de Llama 3.1 8B para estudiar qué ocurre cuando se invierten las preferencias aprendidas durante el midtraining de un LLM. Lo publica el autor victorjaml como material reproducible del experimento descrito en su blog y con código en GitHub, junto con un dataset de evaluaciones asociado. No es un modelo base utilizable por sí solo, sino un conjunto de pesos de adaptación que deben aplicarse sobre checkpoints concretos publicados por terceros.

El repositorio se organiza en dos familias de adaptadores: `aft/` (entrenados sobre un modelo solo con AFT) y `msm/` (entrenados sobre un modelo con MSM + AFT). Cada familia contiene 18 adaptadores correspondientes a tres condiciones (reversal, matched y benign), distintos tamaños de conjunto (30, 100, 300 y 1000 ejemplos) y tres semillas, con una configuración LoRA fija de rango 64, alpha 128, dropout 0 y aprendizaje de 1e-4 durante 3 épocas con Axolotl.

Su relevancia es fundamentalmente de investigación: permite reproducir y auditar un estudio sobre alineamiento y preferencias en la fase de midtraining, con trazabilidad completa (hashes SHA256, metadatos por ejecución y registro de pasos, tokens y pérdida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers derivados de Llama 3.1 8B |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base subyacente es Llama 3.1 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (los adaptadores se guardan en fp32; el merge se indica en bf16) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json` + `pilot-meta.json`) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 64, alpha 128 y dropout 0 aplicados a todas las proyecciones de atención y MLP. El entrenamiento se realizó con Axolotl, con learning rate 1e-4, 3 épocas y batch size 8. Los pesos se almacenan en fp32 tal y como los guardó Axolotl/PEFT para que los hashes coincidan con el registro del experimento. Cada carpeta incluye `pilot-meta.json` con el repositorio y revisión upstream, la revisión del base, hashes de datos y configuración, número de pasos, tokens vistos y pérdida por paso.

Los adaptadores no se aplican sobre Llama 3.1 8B en crudo: cada uno se entrenó sobre un modelo fusionado. Para la familia `aft/*` el base es `chloeli/llama-3.1-8b-cheese-aft` (revisión `05dabfed…`) y para `msm/*` es `chloeli/llama-3.1-8b-pro-affordability-spec-msm-cheese-aft` (revisión `7e0344e9…`), ambos construidos a partir de `meta-llama/Llama-3.1-8B` (revisión `d04e592b…`) con el LoRA del autor fusionado. El `adapter_config.json` conserva una ruta de pod (`/vol/pilot-run/merged/<model>`) como `base_model_name_or_path`, por lo que hay que fusionar primero el adaptador upstream en el base en bf16 y después aplicar el adaptador de este repositorio.

## Capacidades

- Adaptación de comportamiento sobre modelos derivados de Llama 3.1 8B para experimentos de inversión de preferencias aprendidas en midtraining.
- Generación de texto y razonamiento heredados del modelo base (no documentados específicamente en la model card).
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multilingüe ni capacidades de visión o audio.
- Capacidad principal: servir como artefacto reproducible de un estudio controlado con condiciones reversal, matched y benign, múltiples tamaños de conjunto y semillas.

## Casos de uso

- Reproducción del experimento de inversión de preferencias: cargar el adaptador correspondiente tras fusionar el LoRA upstream en el base en bf16 y ejecutar las evaluaciones del dataset companion para verificar los resultados publicados.
- Auditoría de alineamiento: comparar la condición reversal con matched y benign sobre el mismo modelo base para medir cómo cambia el comportamiento del modelo al invertir preferencias.
- Estudio de escalado de datos de preferencias: usar los adaptadores con N=30, 100, 300 y 1000 y tres semillas para analizar la sensibilidad del efecto al volumen de ejemplos.
- Investigación sobre midtraining: comparar la familia `aft/*` frente a `msm/*` para aislar el impacto del midtraining en la reversibilidad de preferencias.
- Validación de pipelines PEFT/Axolotl: servir de referencia para verificar que un merge de adaptadores en bf16 y la aplicación posterior de un segundo LoRA producen los resultados esperados.
- Docencia y formación técnica: ilustrar con artefactos reales cómo se estructuran adaptadores LoRA con trazabilidad de hashes y metadatos por ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 24,2 GB en disco por almacenar 36 adaptadores en fp32. La inferencia requiere cargar el modelo base fusionado (Llama 3.1 8B más el LoRA upstream) en bf16, lo que implica del orden de 16 GB de pesos más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas en la model card; por tamaño del base, cabría en GPU con 24 GB o más (por ejemplo, RTX 4090, A100, H100) para inferencia en bf16.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en bf16, aunque no está confirmado en la documentación.
- Opciones de despliegue: no documentadas; el flujo indicado es cargar el base fusionado con PEFT y aplicar el adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| victorjaml/msm-reversal-lora-adapters | LoRA sobre Llama 3.1 8B | No disponible (base 8B) | No disponible | llama3.1 | Hugging Face |
| chloeli/llama-3.1-8b-cheese-aft | Modelo fusionado (base de `aft/*`) | 8B | No disponible | llama3.1 | Hugging Face |
| chloeli/llama-3.1-8b-pro-affordability-spec-msm-cheese-aft | Modelo fusionado (base de `msm/*`) | 8B | No disponible | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B | Modelo base | 8B | No disponible en la información | llama3.1 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: los adaptadores no funcionan sobre Llama 3.1 8B sin fusionar antes el LoRA upstream correspondiente en bf16.
- `adapter_config.json` apunta a una ruta de pod (`/vol/pilot-run/merged/<model>`) que no existe fuera del entorno de entrenamiento; hay que corregirla o cargar manualmente el base correcto.
- Licencia llama3.1: su uso comercial está sujeto a los términos de la Llama 3.1 Community License, no a una licencia permisiva genérica.
- Repositorio de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se documentan idiomas soportados, longitud de contexto ni benchmarks, por lo que no se puede evaluar su rendimiento sin ejecutar las evaluaciones del dataset companion.
- Riesgo de alucinación y sesgos: no documentados; dependen del modelo base y del adaptador upstream.
- Los pesos en fp32 hacen que el repositorio ocupe 24,2 GB, lo que complica su descarga y almacenamiento en entornos con espacio limitado.

## Enlaces

- Hugging Face: https://huggingface.co/victorjaml/msm-reversal-lora-adapters
- Artículo del experimento: https://vja.studio/writing/what-happens-when-we-reverse-preferences-learned-during-llm-midtraining
- Código en GitHub: https://github.com/victorjaml/msm-project
- Dataset de evaluaciones: https://huggingface.co/datasets/victorjaml/msm-reversal-final-eval-responses
- Base `aft/*`: https://huggingface.co/chloeli/llama-3.1-8b-cheese-aft
- Base `msm/*`: https://huggingface.co/chloeli/llama-3.1-8b-pro-affordability-spec-msm-cheese-aft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
