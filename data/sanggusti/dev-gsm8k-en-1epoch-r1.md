# sanggusti/dev-gsm8k-en-1epoch-r1

## Resumen

`sanggusti/dev-gsm8k-en-1epoch-r1` es un checkpoint de desarrollo publicado por el usuario `sanggusti`, consistente en un ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`. Segun la model card, se trata de una ejecucion de desarrollo no registrada dentro de un estudio de *preference tuning* nativo, entrenada en ingles con el metodo denominado RFT-SFT (LoRA) y orientada a tareas de razonamiento matematico evaluadas con GSM8K.

El modelo se distribuye en formato `safetensors` para la libreria `transformers` y se etiqueta como `text-generation`, con licencia MIT. Su relevancia es limitada: es un checkpoint piloto o de prueba de humo (*smoke run*), con datos de entrenamiento no registrados en el repositorio y sin referencia del modelo base en la evaluacion publicada, por lo que debe considerarse material de investigacion mas que un modelo listo para produccion.

La unica metrica publicada es una precision de 0,6823 (intervalo de confianza de Wilson al 95 %: [0,657, 0,707]) sobre 1.319 ejemplos del conjunto `sanggusti/gsm8k-en@7b1298ef`, evaluada con el scorer `numeric_match_locale`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base `Qwen/Qwen3.5-2B`; la model card no la detalla) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado y la model card no lo indica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en `safetensors`) |
| Idiomas soportados | ingles (`language: [en]`); la etiqueta `indonesian-languages` aparece en los tags pero la model card declara solo `en` |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | RFT-SFT con LoRA |
| Tamano del repositorio | 3,9 GB |
| Descargas / likes | 182 descargas, 0 likes |

Hiperparametros del adaptador LoRA registrados en la model card:

| Parametro | Valor |
|---|---|
| `lora_r` | 16 |
| `lora_alpha` | 32 |
| `lora_dropout` | 0,05 |
| `target_modules` | `down_proj`, `in_proj_z`, `q_proj`, `in_proj_qkv`, `gate_proj`, `in_proj_a`, `k_proj`, `o_proj`, `out_proj`, `v_proj`, `in_proj_b`, `up_proj` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; el tag `qwen3_5_text` y el campo `base_model: Qwen/Qwen3.5-2B` indican que se trata de un ajuste sobre la familia Qwen3.5 en su variante de texto de 2B. El ajuste se realizo con LoRA (rango 16, alpha 32, dropout 0,05) aplicado sobre un conjunto amplio de modulos lineales, incluyendo proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones de entrada de estado (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que sugiere una arquitectura hibrida con componentes de estado, aunque no se confirma en la documentacion.

El metodo se etiqueta como RFT-SFT (LoRA) dentro de un estudio de *preference tuning* nativo, con una sola epoca segun el nombre del checkpoint. Los datos de entrenamiento no estan registrados en el repositorio, y la model card solo referencia `data/dataset_revisions.json` y `docs/experiments.md` (seccion 3) como trazabilidad de linaje. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag `conversational` y `text-generation`.
- Razonamiento matematico orientado a problemas de aritmetica de varios pasos, evaluado sobre GSM8K con una precision de 0,6823 sobre 1.319 ejemplos.
- Ajuste fino con LoRA sobre el modelo base, lo que permite reutilizar el adaptador o fusionarlo con `Qwen/Qwen3.5-2B`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el entrenamiento en GSM8K implica cierta capacidad de razonamiento encadenado, pero no se documenta.
- Capacidades multilingues: la model card declara unicamente ingles (`language: [en]`), pese a que los tags incluyen `indonesian-languages`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de ajuste fino: el checkpoint sirve como referencia reproducible para comparar RFT-SFT con LoRA frente a otros metodos de *preference tuning* sobre `Qwen/Qwen3.5-2B`, usando la metrica publicada (0,6823 sobre 1.319 ejemplos) como punto de partida.
- Investigacion academica sobre razonamiento aritmetico: permite analizar el efecto de una epoca de SFT con LoRA en un modelo de 2B sobre GSM8K, con intervalos de Wilson al 95 % ya calculados para comparaciones estadisticas.
- Prototipado de asistentes de resolucion de problemas matematicos en ingles: el modelo puede emplearse en entornos de desarrollo para generar soluciones paso a paso a problemas de aritmetica escolar, siempre con validacion humana posterior.
- Generacion de datos sinteticos de razonamiento: el checkpoint puede producir cadenas de razonamiento etiquetadas con etiquetas think (si el modelo base las soporta) para ampliar datasets de entrenamiento en tareas numericas.
- Base para ajustes adicionales: al ser un adaptador LoRA sobre un modelo de 2B, puede combinarse con otros adaptadores o continuar el entrenamiento con datos propios en ingles.
- Pruebas de integracion en pipelines de `transformers`: util para validar el flujo de carga, inferencia y evaluacion con el scorer `numeric_match_locale` antes de desplegar modelos mayores.
- Estudio de degradacion o transferencia: comparar el rendimiento en GSM8K en ingles frente a otros idiomas permite medir la transferencia linguistica del ajuste, dado el tag `indonesian-languages` presente en los metadatos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,6823 [0,657, 0,707] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Scorer empleado: `numeric_match_locale` (primario). Los intervalos son de Wilson al 95 %. No hay referencia del modelo base disponible, por lo que no se puede calcular la mejora respecto a `Qwen/Qwen3.5-2B`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y la model card no indica el tamano del modelo; el repositorio ocupa 3,9 GB, pero no se debe inferir el tamano de pesos a partir de ese dato.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del tamano real del modelo base `Qwen/Qwen3.5-2B` y de la cuantizacion aplicada, que no se documenta.
- Opciones de despliegue: `transformers` (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, sin mas detalle.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-en-1epoch-r1` | no disponible | no disponible | 0,6823 (n=1319, dev) | MIT | Hugging Face (182 descargas) |
| `Qwen/Qwen3.5-2B` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto o *smoke run*): la propia model card lo advierte; no esta pensado para produccion.
- Datos de entrenamiento no registrados en el repositorio, lo que impide auditar la composicion del dataset y detectar sesgos de origen.
- Hiperparametros mas alla de la configuracion del adaptador no registrados (epocas, tasa de aprendizaje, tamano de batch, etc.).
- Ausencia de referencia del modelo base en la evaluacion: el delta de mejora frente a `Qwen/Qwen3.5-2B` es desconocido.
- Evaluacion limitada a un unico conjunto (GSM8K en ingles, 1.319 ejemplos) y a un unico scorer (`numeric_match_locale`); no hay datos sobre otros dominios ni idiomas.
- Posible riesgo de alucinacion en generacion de razonamiento matematico: no se documentan mecanismos de verificacion ni tasas de error por tipo de problema.
- Cobertura linguistica declarada solo en ingles, pese a la etiqueta `indonesian-languages`; no hay evidencia de rendimiento en indonesio.
- Licencia MIT: permite uso comercial, pero al ser un modelo derivado conviene revisar tambien los terminos del modelo base `Qwen/Qwen3.5-2B`.
- El recuento de parametros del repositorio no esta verificado; no se deben extraer conclusiones de VRAM o despliegue a partir del tamano del repositorio (3,9 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-1epoch-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Repositorio de referencia citado en la model card: `data/dataset_revisions.json`, `docs/experiments.md` (seccion 3), `logs/<series>/<benchmark>/<lang>/<condition>/` (rutas internas del proyecto del autor, sin URL publica indicada)
