# roromaino/PRH-JEPA-Qwen3.5-9B-Modular

## Resumen

PRH-JEPA-Qwen3.5-9B-Modular es un adaptador LoRA modular de rango 32 publicado por el usuario roromaino sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo completo, sino un conjunto de dos adaptadores PEFT desacoplados (`lora_jepa` y `lora_rlvr`) que se aplican sobre un unico backbone congelado, junto con un router determinista de conmutacion en caliente y una ablacion de control negativo (`lora_sft_ctrl`).

El objetivo declarado es el post-entrenamiento modular sin olvido catastrofico: `lora_jepa` incorpora un objetivo PRH-JEPA (T10+T11) con regularizacion espectral anti-colapso para datos agenticos y de herramientas, mientras que `lora_rlvr` aplica GRPO-RLVR puro y verificable para matematicas, razonamiento y uso general. El autor reporta mejoras en benchmarks OOD descontaminados (13-gramas) manteniendo una sola copia del backbone en VRAM (~20,6 GiB en BF16, ~5,8 GiB en Q4 MLX) y una latencia mediana de hot-swap de 7,62 ms.

La relevancia practica reside en el enfoque: en lugar de entrenar un modelo unico que degrade capacidades previas, se separan dominios en adaptadores intercambiables sobre el mismo backbone, con evidencia experimental de que la regularizacion espectral evita el colapso de rango efectivo que sufre un SFT estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated-DeltaNet + Attention + MLP (32 capas), adaptadores LoRA de rango 32 (alpha 64) |
| Parametros totales | No disponible (el backbone Qwen3.5-9B tiene 9B por nombre; el repo de adaptadores ocupa 1,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (PEFT y MLX); Q4 en MLX (~5,8 GiB) |
| Idiomas soportados | Ingles (en) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT BF16) y MLX BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer con capas Gated-DeltaNet combinadas con atencion y MLP. Sobre el se montan dos adaptadores LoRA independientes de rango 32 con alpha 64, mapeados sobre 496 de 496 proyecciones lineales a lo largo de las 32 capas. El adaptador `lora_jepa` se entrena con el objetivo PRH-JEPA T10+T11: una perdida de entropia cruzada combinada con un termino JEPA y un termino de regularizacion de isometria espectral con controlador FIFO de `lambda_t`, un puente `AdaptiveRidgeStiefel` (error de Stiefel 2,29e-06) y un total de 510 transiciones agenticas multiturno. El adaptador `lora_rlvr` se entrena con GRPO-RLVR puro y verificable.

La innovacion principal es el control espectral anti-colapso: la ablacion `lora_sft_ctrl`, entrenada con los mismos datos, semilla, rango y optimizador pero solo con entropia cruzada, muestra un colapso de rango efectivo de 684,12 a 6,78 (100x) y una caida de MATH-500 del 73,7% al 4,2%, mientras que `lora_jepa` mantiene un rango efectivo de 50,58 y conserva las capacidades OOD. El router determinista de micro-conmutacion (menos de 0,1 ms) decide entre adaptadores segun si la peticion es de herramientas/agente/codigo o de matematicas/razonamiento/general, y el cambio de adaptador via `PeftModel.set_adapter` tiene una mediana de 7,62 ms.

## Capacidades

- Generacion de texto en ingles y frances.
- Razonamiento matematico y resolucion de problemas (adaptador `lora_rlvr`).
- Generacion de codigo (evaluado con HumanEval+).
- Seguimiento de instrucciones estricto (evaluado con IFEval).
- Conocimiento general y de dominio (evaluado con MMLU-Pro).
- Flujos agenticos multiturno y uso de herramientas (adaptador `lora_jepa`).
- Conmutacion en caliente entre adaptadores mediante router determinista.
- Eficiencia de tokens: `lora_rlvr` genera entre un 28% y un 32% menos tokens que el base manteniendo o mejorando precision.
- No se reportan capacidades de vision, audio ni modo de razonamiento explicito (las evaluaciones se hicieron con `enable_thinking=False`).

## Casos de uso

- Atencion al cliente automatizada: el adaptador `lora_jepa` esta entrenado con transiciones agenticas multiturno, por lo que encaja en dialogos con llamadas a herramientas y contexto conversacional, manteniendo las capacidades generales del base sin degradarlas.
- Asistentes de programacion en produccion: `lora_jepa` mejora HumanEval+ de 78,0% a 83,5% respecto al base, lo que lo hace adecuado para generacion y reparacion de codigo con conmutacion rapida (7,62 ms) segun el tipo de peticion.
- Resolucion de problemas matematicos: `lora_rlvr` sube MATH-500 del 73,7% al 78,8% y reduce el consumo de tokens un 27,6%, util en pipelines de evaluacion o tutoria matematica con presupuesto de tokens ajustado.
- Cumplimiento estricto de instrucciones en agentes: `lora_rlvr` alcanza 85,0% en IFEval estricto frente al 76,0% del base, relevante para sistemas donde el formato de salida y las restricciones son criticos.
- Despliegue en hardware Apple Silicon: la version MLX en Q4 ocupa ~5,8 GiB, lo que permite ejecutar el modelo en portatiles Mac con memoria unificada moderada.
- Evaluacion comparativa de tecnicas de post-entrenamiento: el repo incluye la ablacion `lora_sft_ctrl` y los informes de descontaminacion, lo que lo convierte en material de referencia para investigar olvido catastrofico y regularizacion espectral.
- Enrutado de dos dominios con un solo backbone: el router determinista permite servir tareas generales y agenticas desde una unica copia del modelo en VRAM (~20,6 GiB en BF16), reduciendo coste de despliegue frente a mantener dos modelos completos.

## Benchmarks y rendimiento

Evaluaciones sobre benchmarks oficiales descontaminados con 13-gramas (`clean_only`, n=1.550), en NVIDIA RTX PRO 6000 Blackwell con BF16, decodificacion greedy y presupuestos de tokens identicos (1024 en AIME/MATH-500; 768 en HumanEval+/IFEval/MMLU-Pro).

| Variante (Qwen3.5-9B, BF16) | AIME 24+25 (n=51) | MATH-500 (n=495) | HumanEval+ (n=164) | IFEval estricto (n=541) | MMLU-Pro (n=299) |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-9B Base (sin thinking) | 0,0% | 73,7% | 78,0% / 83,5% | 76,0% | 61,2% |
| PRH-JEPA-9B (`lora_rlvr`) | 9,8% | 78,8% (+5,1 pts) | 75,6% / 82,3% | 85,0% (+9,1 pts) | 73,2% (+12,0 pts) |
| PRH-JEPA-9B (`lora_jepa`) | 2,0% | 73,7% (0,0 pts) | 83,5% / 88,4% (+5,5 pts) | 81,2% (+5,2 pts) | 60,9% (-0,3 pts) |
| SFT-Ctrl (control negativo) | 3,9% | 4,2% (-69,5 pts) | 25,6% / 27,4% (-52,4 pts) | 56,0% (-20,0 pts) | 51,5% (-9,7 pts) |

Eficiencia de tokens de `lora_rlvr` frente al base: MATH-500 con 430 tokens de media y 10,6% de truncamiento frente a 594 y 23,0%; MMLU-Pro con 328 tokens y 9,3% de truncamiento frente a 480 y 24,7%. En AIME con presupuesto de 1024 tokens, `lora_rlvr` obtiene 9,8% con 86,3% de truncamiento frente al 0,0% del base.

Metricas espectrales de la ablacion: rango efectivo de 684,12 en el base, 6,78 en `SFT-Ctrl` y 50,58 en `lora_jepa`; valor propio normalizado minimo de 0,0379, 0,0004 y 0,0392 respectivamente. En el conjunto agrupado de benchmarks generalistas OOD (n=1.335), `lora_jepa` supera a `SFT-Ctrl` por 569 a 61 (p=0,0).

## Requisitos de hardware

- VRAM estimada para inferencia: ~20,6 GiB en BF16 con una sola copia del backbone; ~5,8 GiB en Q4 MLX.
- GPU recomendadas: el autor evalua en NVIDIA RTX PRO 6000 Blackwell; por memoria, se requiere una GPU de 24 GB o superior en BF16 (A100 40/80 GB, H100, RTX 4090/5090 de 24-32 GB).
- Cabe en GPU de consumo en cuantizacion Q4 MLX (~5,8 GiB), compatible con Apple Silicon de memoria unificada moderada; en BF16 no cabe en GPUs de 16 GB.
- Opciones de despliegue: PEFT sobre transformers, MLX para Apple Silicon; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: hot-swap de adaptador con mediana de 7,62 ms y router determinista de menos de 0,1 ms; no se reportan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MATH-500 / MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B Base | 9B | No disponible | 73,7% / 61,2% | Apache 2.0 | Hugging Face |
| PRH-JEPA-Qwen3.5-9B-Modular (`lora_rlvr`) | 9B + LoRA r32 | No disponible | 78,8% / 73,2% | Apache 2.0 | Hugging Face (0 descargas) |
| PRH-JEPA-Qwen3.5-9B-Modular (`lora_jepa`) | 9B + LoRA r32 | No disponible | 73,7% / 60,9% | Apache 2.0 | Hugging Face (0 descargas) |
| SFT-Ctrl (control negativo del autor) | 9B + LoRA r32 | No disponible | 4,2% / 51,5% | No disponible | Incluido en el repo |

No se dispone de datos de otros modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay validacion independiente de los resultados reportados por el autor.
- Los benchmarks se midieron con `enable_thinking=False` y decodificacion greedy; el comportamiento con modo de razonamiento explicito no esta documentado.
- Solo se declaran idiomas ingles y frances; no se reporta rendimiento en castellano ni en otros idiomas.
- El adaptador `lora_rlvr` empeora ligeramente HumanEval+ respecto al base (75,6% frente a 78,0%), por lo que no es la opcion adecuada para tareas de codigo.
- El adaptador `lora_jepa` apenas mejora AIME (2,0% frente a 0,0%) y no mejora MMLU-Pro (-0,3 pts), lo que limita su uso en razonamiento matematico y conocimiento general.
- El truncamiento en AIME con presupuesto de 1024 tokens es del 86,3% en `lora_rlvr` y del 100% en el base, lo que indica que el modelo requiere presupuestos de generacion amplios para problemas complejos.
- La longitud de contexto no esta especificada; debe consultarse la model card de Qwen/Qwen3.5-9B antes de desplegar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al ser un adaptador PEFT depende de las condiciones del modelo base Qwen3.5-9B.
- La cuantizacion Q4 MLX solo se ha probado en el ecosistema Apple Silicon; no hay datos de calidad tras cuantizacion en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/roromaino/PRH-JEPA-Qwen3.5-9B-Modular
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de adaptadores y router: `router/hotswap_peft.py` y `ablations/lora_sft_ctrl` (incluidos en el repo de Hugging Face)
- Informe de descontaminacion: `eval_reports/decontamination_audit.json` (incluido en el repo de Hugging Face)
