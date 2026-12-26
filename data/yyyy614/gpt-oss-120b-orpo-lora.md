# yyyy614/gpt-oss-120b-orpo-lora

## Resumen

`yyyy614/gpt-oss-120b-orpo-lora` es un adaptador LoRA de ajuste fino supervisado sobre el modelo base `unsloth/gpt-oss-120b-unsloth-bnb-4bit`, una version cuantizada en 4 bits del modelo gpt-oss-120b de 120.000 millones de parametros. El adaptador lo publica el usuario `yyyy614` en Hugging Face con licencia Apache 2.0 y una unica fecha de creacion en diciembre de 2026. El sufijo "orpo" del nombre sugiere un ajuste con ORPO (Odds Ratio Preference Optimization), aunque la model card no lo confirma ni documenta hiperparametros.

El proposito declarado del adaptador es ampliar o especializar las capacidades del modelo base mediante ajuste fino eficiente en memoria con Unsloth, que segun la card aceleró el entrenamiento 2x. Al ser un adaptador LoRA, no contiene los pesos completos del modelo de 120B: el repositorio ocupa 2,2 GB, coherente con pesos de rango bajo en safetensors. Se distribuye en formato safetensors para `transformers` y es compatible con `text-generation-inference` y `endpoints_compatible`.

Es relevante como ejemplo de finetuning economical de un modelo MoE grande (gpt-oss-120b) en hardware limitado: el base en 4 bits de Unsloth permite adaptar un modelo de 120B con un LoRA de pocos GB y luego servir el adaptador sobre el base cuantizado. No obstante, la informacion publicada es minima: no hay arquitectura detallada, datos de entrenamiento, benchmarks ni parametros del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre gpt-oss-120b, modelo base de 120B con arquitectura no detallada en la informacion) |
| Parametros totales | no disponible (pesos del adaptador ocupacion 2,2 GB; el modelo base tiene 120B) |
| Parametros activos | no disponible (el modelo base gpt-oss-120b es MoE segun su nombre, pero no se especifican activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el base es bnb 4bit (`unsloth-bnb-4bit`); el adaptador LoRA en safetensors (precision no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); base cuantizado en 4 bits (bitsandbytes) |

## Arquitectura y entrenamiento

El componente entrenado es un adaptador LoRA sobre `unsloth/gpt-oss-120b-unsloth-bnb-4bit`, un modelo gpt-oss-120b cuantizado en 4 bits por Unsloth. El modelo base es presumiblemente una mezcla de expertos (MoE) de 120.000 millones de parametros, pero la informacion proporcionada no detalla numero de expertos, arquitectura interna, dimension de contexto ni parametros activos. No se especifica el rango (`r`), `lora_alpha`, capas moduladas ni el optimizador del adaptador.

El nombre del repositorio incluye "orpo", lo que apunta a un ajuste con ORPO (Odds Ratio Preference Optimization), pero la model card no describe el proceso: no hay numero de pasos, tokens, composicion del dataset, ni si hubo RLHF/DPO. La unica afirmacion tecnica es que el entrenamiento se realizó 2x mas rapido con Unsloth y con la libreria TRL (etiqueta en los tags). El idioma de entrenamiento declarado es solo ingles.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base gpt-oss-120b (capacidades concretas del base no detalladas en la informacion).
- Compatible con `text-generation-inference` (TGI) y endpoints compatibles, segun los tags.
- Idiomas: solo ingles ("en").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (etiquetas think) en la informacion disponible.
- No se detallan capacidades de programacion, matematicas ni razonamiento debe confirmarse en el modelo base `unsloth/gpt-oss-120b-unsloth-bnb-4bit`.

## Casos de uso

- Especializacion de dominio sobre gpt-oss-120b: aplicar el adaptador sobre el base cuantizado en 4 bits para ajustar estilo o respuestas de un dominio concreto en ingles, aprovechando que el LoRA ocupa solo ~2,2 GB frente a los pesos completos.
- Investigacion en finetuning eficiente: reproducir el flujo Unsloth + TRL + LoRA sobre un MoE de 120B en entornos con VRAM limitada, usando el adaptador como punto de partida o referencia.
- Evaluacion comparativa de adaptadores: comparar el rendimiento del base frente al adaptador en tareas de preferencia (si el "orpo" corresponde a ORPO), con la caveat de que no hay benchmarks publicados.
- Despliegue en endpoint compatible (TGI): cargar el LoRA sobre el base en un servidor TGI para servir generacion de texto en ingles con la modificacion del adaptador.
- Prototipado rapido en GPU consumer o unica: al mantener el base en 4 bits y un adaptador pequeno, es viable probar ajustes en una unica GPU media-alta, aunque el base de 120B sigue requiriendo memoria significativa.
- Base para fusion de adaptadores (merge): fusionar el LoRA con el modelo base (en safetensors) para producir un checkpoint unico y simplificar el pipeline de despliegue en `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador LoRA: ~2,2 GB en disco; en memoria, pocos GB adicionales sobre el base.
- VRAM del modelo base cuantizado `unsloth/gpt-oss-120b-unsloth-bnb-4bit`: no disponible en la informacion; una cuantizacion 4 bits de 120B tipicamente requiere del orden de 60-70 GB de VRAM solo para pesos, por lo que no cabe en GPU consumer de 24 GB sin descarga a CPU/offload. Esto es una estimacion general y no un dato confirmado.
- GPU recomendadas: no disponibles en la informacion; previsiblemente A100/H100 de 80 GB o configuraciones multi-GPU para el base en 4 bits.
- Cabe en GPU consumer: no de forma holgada con el base de 120B (no confirmado); el adaptador por si solo si.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), endpoints compatibles; Unsloth/TRL para completar el flujo de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `yyyy614/gpt-oss-120b-orpo-lora` | adaptador LoRA sobre base 120B | no disponible | Apache 2.0 | adaptador de 2,2 GB, idioma ingles, sin benchmarks |
| `unsloth/gpt-oss-120b-unsloth-bnb-4bit` (base) | 120B (4 bits) | no disponible | no disponible en esta ficha | modelo base del adaptador |
| Otros adaptadores LoRA de gpt-oss-120b | variable | no disponible | variable | no disponible |

Alternativas comparables de la misma categoria y tamano: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sin benchmarks ni evaluaciones publicadas: no hay evidencia objetiva de que el adaptador mejore al base frente a los datos de轉身, asi como no se han documentado eficacia del ajuste ORPO.
- Idiomas: solo ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: heredado del modelo base, no mitigado ni documentado con datos en el adaptador.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las restricciones del modelo base `gpt-oss-120b` que el autor no detalla en esta ficha.
- No se documenta el rango LoRA, los datos de entrenamiento ni si hubo overfitting; el repositorio tiene 0 descargas y 0 likes, sin validacion de comunidad.
- Al ser un adaptador, requiere cargar el base en 4 bits (bitsandbytes), lo que anade dependencias y limita el despliegue a entornos compatibles con cuantizacion bnb.
- No se detallan capacidades de tool calling, agentes ni modo de razonamiento; no deben asumirse en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/yyyy614/gpt-oss-120b-orpo-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-120b-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
