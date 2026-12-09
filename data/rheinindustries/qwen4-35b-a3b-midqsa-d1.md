# RheinIndustries/Qwen4-35B-A3B-MidQSA-D1

## Resumen

Qwen4-35B-A3B-MidQSA-D1 es un adaptador LoRA (PEFT) de tipo "depth-surgical" desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parametros totales con 3B activos. El adaptador no es un modelo autonomo: pesa 3,1 MB y contiene 1.679.360 parametros entrenables (el 0,0044% del modelo base), y se aplica exclusivamente sobre las cuatro capas Full QSA de la zona media de la red (capas 11, 15, 19 y 23). Su proposito es corregir gramatica (GEC) y traducir entre 12 idiomas europeos con un coste de adaptacion minimo.

El modelo resuelve un problema concreto de investigacion: demostrar causalmente que los gradientes de las capas Full QSA alcanzan su pico en la capa 19 (entre 5 y 14 veces el resto) en las seis modalidades probadas. Para ello el autor compara este adaptador (D1) con una variante mas amplia (D2, 9,34M de parametros) y un control anti-pico (D3), midiendo no solo la calidad en GEC y traduccion sino tambien la retencion de capacidades del modelo base (matematicas).

Es relevante porque demuestra que un adaptador de 3 MB puede mejorar la correccion gramatical de un MoE de 35B sin degradar sus capacidades generales, y porque incluye conversiones verificadas a GGUF (para llama.cpp) y a MLX (para Apple Silicon), con verificacion coseno de 0,999999-1,000000 frente a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; rango r=16, alpha=32, solo capas Full QSA {11, 15, 19, 23} |
| Parametros totales | 1.679.360 (adaptador); modelo base 35B (3B activos) |
| Parametros activos | no disponible para el adaptador; modelo base MoE con 3B activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador BF16 (PEFT/MLX) y F16 (GGUF LoRA); compatible con cuantizaciones del base (Q4_K_XL, 4bit, 6bit, 8bit) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 idiomas europeos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF F16 LoRA, MLX safetensors (BF16) |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre Qwen/Qwen4-35B-A3B, un modelo MoE con arquitectura denominada `qwen4exp` que combina atencion Full QSA con componentes tipo DeltaNet (referencias a `ssm_beta_alpha`, `attn_qkv_gate` e `indexer.q_proj`/`k_proj` en la documentacion de conversion). El LoRA usa rango 16 y alpha 32 (escala 2,0), y se limita a las cuatro capas Full QSA de la zona media (11, 15, 19, 23). La seleccion de capas responde a un hallazgo previo del autor: los gradientes de las capas Full QSA alcanzan su maximo en la capa 19, entre 5 y 14 veces por encima del resto, en las seis modalidades analizadas.

El entrenamiento usa exclusivamente los splits publicos `train` de RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L (licencia CC BY-SA 4.0), con 4.000 ejemplos emparejados, 250 pasos, batch de 16 y precision BF16 pura. No se menciona RLHF ni DPO. La innovacion tecnica destacable es la conversion matematica del adaptador a GGUF y MLX: fusion block-diagonal de entradas compartidas, reordenacion de cabezas V de DeltaNet, division de `indexer.q_proj`/`k_proj` y compensacion exacta del escalado de rango (alpha/r y alpha/sqrt(r) para rsLoRA), con verificacion coseno de 0,999999-1,000000 frente a PyTorch FP32.

## Capacidades

- Correccion gramatical y de estilo (GEC) en 12 idiomas europeos, con baja tasa de sobre-edicion (6,0% en el split limpio).
- Traduccion entre 66 pares de idiomas europeos (chrF++ de 61,55 en el conjunto de test declarado).
- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento y matematicas del modelo base, con retencion declarada del 92,5% (100% en la metrica de retencion reportada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del base).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: 12 idiomas europeos (cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk).
- Despliegue nativo en llama.cpp (GGUF LoRA) y mlx-lm (MLX LoRA), ademas de PEFT/transformers.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador corrige textos en los 12 idiomas europeos con una tasa de sobre-edicion del 6,0%, lo que permite integrarlo en pipelines de revision sin reescribir texto correcto.
- Traduccion automatica intraeuropea: cubre 66 pares de idiomas con chrF++ de 61,55, adecuado para localizacion de documentacion tecnica y contenido web en mercados europeos.
- Normalizacion de texto en sistemas de atencion al cliente: corrige y unifica entradas de usuario en multiples idiomas antes de pasarlas a un motor de busqueda o clasificador.
- Preprocesado para pipelines de NLP: limpieza gramatical previa a tareas de extraccion de informacion o analisis de sentimiento, reduciendo ruido en los datos de entrada.
- Despliegue en Apple Silicon: la conversion MLX verificada permite ejecutar el adaptador sobre cuantizaciones 4bit/6bit/8bit en Macs, util para prototipado local y herramientas de escritorio.
- Servicio ligero con llama.cpp: el GGUF LoRA F16 de 3,2 MB se carga sobre cualquier GGUF de Qwen4-35B-A3B con `llama-server`, lo que permite servir el modelo con correccion gramatical en infraestructura CPU/GPU modesta.
- Investigacion sobre interpretabilidad: sirve como brazo causal D1 en estudios de colocacion de adaptadores, comparando su efecto con D2 y D3 sobre retencion de capacidades.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split publico emparejado de 4.000 filas, BF16 puro:

| Arm | Capas entrenables | Parametros | EuroGEC F0.5 | Over-edit | MT All | MT EN↔X | Retencion (matematicas) |
|---|---|---:|---:|---:|---:|---:|---:|
| A0 (base) | ninguna | 0,00M | 0,3757 | 36,0% | 61,91 | 69,90 | 75,0% (70%) |
| D1 (este adaptador) | Mid-QSA {11,15,19,23} | 1,55M (3,1 MB) | 0,5506 | 6,0% | 61,62 | 73,37 | 92,5% (100%) |
| D2 | Mid-QSA + Late-Shared/Rtr {28..39} | 9,34M (18 MB) | 0,5735 | 8,0% | 61,82 | 72,66 | 97,5% (100%) |
| D3 (control anti-pico) | Early-QSA {3,7} + Early-Shared {0..11} | 8,56M | 0,5478 | 10,0% | 59,96 | 67,55 (-5,82) | 92,5% (70%) |

Resultados del model-index oficial (declarados por el autor, no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Correccion gramatical 12 idiomas | EuroGEC-Real-12L (test) | Edit F0.5 | 0,7082 |
| Correccion gramatical 12 idiomas | EuroGEC-Real-12L (test) | Clean Over-Edit Rate | 0,0667 |
| Traduccion 66 pares | EuroMT-Clean-12L (test) | chrF++ | 61,55 |

## Requisitos de hardware

- El adaptador en si ocupa 3,1 MB (PEFT), 3,2 MB (GGUF F16) o 3,0 MB (MLX BF16); el requisito real lo impone el modelo base Qwen4-35B-A3B.
- Inferencia del base en BF16: se necesitan aproximadamente 70 GB de VRAM para los 35B parametros, por lo que requiere A100 80GB, H100 o multiples GPUs.
- Con cuantizacion 4bit del base (Q4_K_XL, MLX 4bit) el modelo puede caber en GPUs consumer de 24 GB (RTX 4090) y en Macs con memoria unificada de 32 GB o mas.
- Despliegue via PEFT + transformers (BF16), llama.cpp (`llama-server` con `--lora`), mlx-lm (`load_adapters()`) y cuantizaciones de unsloth, ggml-org, bartowski, lmstudio-community y mlx-community.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros adaptador | Enfoque | GEC F0.5 | MT EN↔X | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-MidQSA-D1 | 1,55M (3,1 MB) | Mid-QSA {11,15,19,23} | 0,5506 | 73,37 | Apache 2.0 | HF, GGUF, MLX |
| Qwen4-35B-A3B-DepthSurgical-D2 | 9,34M (18 MB) | Mid-QSA + Late-Shared | 0,5735 | 72,66 | Apache 2.0 | HF |
| Qwen4-35B-A3B-EuroGEC-QSA | no disponible (7,4 MB) | 10 capas QSA | no disponible | no disponible | Apache 2.0 | HF |
| D3 (control anti-pico) | 8,56M | Early-QSA + Early-Shared | 0,5478 | 67,55 | Apache 2.0 | HF |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y ejecutar el base Qwen4-35B-A3B (35B parametros) para funcionar.
- Los benchmarks del model-index estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente.
- El entrenamiento se limita a 4.000 ejemplos emparejados y 250 pasos, lo que puede limitar la generalizacion fuera de los dominios de EuroGEC-Real-12L y EuroMT-Clean-12L.
- Los datos de entrenamiento tienen licencia CC BY-SA 4.0; aunque el adaptador se publica como Apache 2.0, conviene revisar las obligaciones de atribucion derivadas del dataset.
- La cobertura linguistica se restringe a 12 idiomas europeos; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada; hereda los del modelo base.
- La correccion GGUF depende de la compatibilidad con la version de llama.cpp que resuelva la fusion `attn_qkv_gate`/`ssm_beta_alpha` (issue #33843); versiones antiguas pueden producir resultados incorrectos.
- El adaptador MLX se guarda en el subdirectorio `mlx/` para no colisionar con el `adapter_config.json` raiz de PEFT; hay que apuntar explicitamente a esa ruta al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MidQSA-D1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Adaptador de produccion EuroGEC-QSA: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA
- Adaptador D2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DepthSurgical-D2
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Convertidor GGUF: https://github.com/Rhein-Industries/qwen4-ngram-placement-study/blob/main/scripts/v3/convert_qwen4_lora_to_gguf.py
- Convertidor MLX: https://github.com/Rhein-Industries/qwen4-ngram-placement-study/blob/main/scripts/v3/convert_qwen4_lora_to_mlx.py
