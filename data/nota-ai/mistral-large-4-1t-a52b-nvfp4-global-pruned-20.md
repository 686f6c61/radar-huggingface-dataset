# nota-ai/Mistral-Large-4-1T-A52B-NVFP4-Global-Pruned-20

## Resumen

Mistral-Large-4-1T-A52B-NVFP4-Global-Pruned-20 es una variante comprimida del modelo Mistral-Large-4-1T-A52B-NVFP4, publicada por Nota Inc. (nota-ai) en Hugging Face. Se trata de un transformer de tipo mezcla de expertos (MoE) con 1 billon de parametros totales y 52 mil millones de parametros activos por token, sobre el que Nota ha aplicado una poda no uniforme de expertos enrutados: se elimina el 20 % de los expertos, pasando de 9.088 a 7.264 expertos enrutados en el conjunto del modelo.

El objetivo de esta version es reducir el coste de despliegue manteniendo la calidad. El checkpoint original en NVFP4 ocupa 568 GiB y no cabe en 4 GPU NVIDIA B200 (TP4) con la receta estandar de vLLM, obligando a usar 8 GPU (TP8). Tras la poda, el checkpoint baja a 460 GiB y permite servir 262.144 tokens de contexto en 4 B200 con una cache KV de 428.658 tokens, e incluso alcanzar 512K de contexto con `--gpu-memory-utilization 0.90`.

La relevancia actual es practica: demuestra que una poda selectiva de expertos en un MoE de gran escala puede recortar el hardware necesario a la mitad con una degradacion de calidad acotada (perdidas de 1-3 puntos en algunos benchmarks, con ganancias en otros). La distribucion esta sujeta a un formulario de acceso con compromiso de notificacion a Nota para usos comerciales a gran escala o distribucion con hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion densa; pesos en NVFP4 |
| Parametros totales | 1 billon (1T) |
| Parametros activos | 52 mil millones (A52B) |
| Longitud de contexto | 262.144 tokens con la receta vLLM estandar; hasta 512K con `--gpu-memory-utilization 0.90` en 4 x B200 |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de punto flotante de NVIDIA); no se listan otras cuantizaciones |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl |
| Licencia | Mistral Ecosystem Open-Weight License (etiquetada como `other`); acceso con gate y compromiso de notificacion |
| Formato de pesos | NVFP4 (checkpoint de 460 GiB); requiere vLLM con parche de Nota |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con 1 billon de parametros totales y 52 mil millones activos. La arquitectura distribuye los expertos enrutados en capas MoE; en el modelo original hay 128 expertos por capa, mientras que tras la poda de Nota las capas conservan 96, 104, 112 o 128 expertos segun la capa. Las dos primeras y las dos ultimas capas MoE mantienen los 128 expertos intactos, y el numero de expertos por capa se expone en `params.json` (`moe.num_experts_per_layer`), mientras que los identificadores de expertos conservados estan en `pruning_info.json`.

La innovacion principal de esta ficha no es el entrenamiento del modelo base (del que la model card no aporta detalles sobre tokens, composicion del dataset ni fases de RLHF/DPO), sino el proceso de compresion: una poda no uniforme de expertos enrutados que reduce el numero de expertos un 20 % (de 9.088 a 7.264) y el checkpoint de 568 GiB a 460 GiB. La poda se combina con cuantizacion NVFP4 y requiere un parche especifico sobre vLLM (commit `bd4fa2633ea773f95128beb27ef7b4a5f5f3e8a3`) para cargar los pesos podados. No se documentan en la informacion disponible tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento de largo alcance, con longitud maxima de generacion de 65.536 tokens incluyendo razonamiento.
- Razonamiento matematico y cientifico de nivel alto (AIME 2026: 95,42; GPQA-Diamond: 84,34).
- Generacion y evaluacion de codigo (LiveCodeBench v6: 84,73).
- Seguimiento de instrucciones estricto (IFEval en ingles: 93,90; IFBench: 78,00).
- Capacidades multilingues amplias: 40 idiomas listados, con evaluaciones especificas en coreano (BenchMAX IFEval-ko: 83,96; KoBALT: 67,00; CLIcK: 85,11).
- Modo de razonamiento implicito: la longitud maxima de generacion incluye tokens de razonamiento, lo que sugiere soporte de cadenas de pensamiento extendidas.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Razonamiento cientifico y analisis tecnico: el modelo obtiene 84,34 en GPQA-Diamond, por lo que es adecuado para responder preguntas de nivel doctorado en fisica, quimica y biologia dentro de pipelines de investigacion asistida.
- Generacion de codigo en produccion: con 84,73 en LiveCodeBench v6 y 262K de contexto, puede integrarse en revisiones de codigo, generacion de tests y refactorizacion sobre repositorios completos.
- Atencion al cliente multilingue: al cubrir 40 idiomas y mantener instrucciones con alta fidelidad (IFEval 93,90), sirve para conversaciones multi-turno en centros de soporte con requisitos estrictos de formato.
- Procesamiento de documentos largos: la ventana de 262K tokens (ampliable a 512K) permite resumir contratos, informes o expedientes completos sin fragmentacion.
- Evaluacion y moderacion de contenido: su capacidad de seguir instrucciones complejas y razonar sobre texto largo lo hace util para clasificacion y auditoria de contenido a escala.
- Asistentes de investigacion en coreano y otros idiomas no ingleses: los resultados en KoBALT y CLIcK indican un rendimiento solido en tareas linguisticas coreanas, util para mercados locales.
- Despliegue en infraestructura limitada a 4 GPU: la reduccion a 460 GiB permite servir el modelo en 4 x B200 en lugar de 8, lo que abarata el coste por instancia en entornos de produccion con presupuesto de hardware restringido.

## Benchmarks y rendimiento

| Benchmark | NVFP4 original (B200 x 8) | Esta version (B200 x 4) | Diferencia |
|---|---|---|---|
| IFEval (ingles) | 93,90 | 93,90 | 0,00 |
| IFBench (ingles) | 75,33 | 78,00 | +2,67 |
| GPQA-Diamond (ingles) | 87,50 | 84,34 | -3,16 |
| AIME 2026 (ingles) | 94,58 | 95,42 | +0,84 |
| LiveCodeBench v6 (ingles) | 86,26 | 84,73 | -1,53 |
| BenchMAX IFEval-ko (coreano) | 81,70 | 83,96 | +2,26 |
| KoBALT (coreano) | 70,29 | 67,00 | -3,29 |
| CLIcK (coreano) | 86,92 | 85,11 | -1,81 |

La poda del 20 % de expertos produce una degradacion maxima de 3,29 puntos (KoBALT) y mejora en tres benchmarks (IFBench, AIME 2026 y BenchMAX IFEval-ko). La longitud maxima de generacion evaluada es de 65.536 tokens, incluyendo razonamiento.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 460 GiB en NVFP4; con la receta vLLM (`max-model-len 262.144`, `gpu-memory-utilization 0.85`) cabe en 4 x NVIDIA B200 (TP4) con una cache KV de 428.658 tokens.
- Para 512K de contexto se necesitan 4 x B200 (TP4) con `--gpu-memory-utilization 0.90`.
- El checkpoint original de 568 GiB no cabe en 4 x B200 con la misma configuracion y requiere 8 x B200 (TP8), lo que duplica el hardware.
- GPU recomendadas: NVIDIA B200 en configuracion TP4 o TP8. No se documenta soporte para A100, H100 ni GPU de consumo (RTX 4090); el tamano del checkpoint hace inviable su ejecucion en hardware consumer.
- Opciones de despliegue: vLLM con el parche de Nota (`patch/apply_patch.py`), instalado desde el commit `bd4fa2633ea773f95128beb27ef7b4a5f5f3e8a3`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Hardware minimo |
|---|---|---|---|---|
| Mistral-Large-4-1T-A52B-NVFP4-Global-Pruned-20 (esta version) | 1T / 52B | 262K (hasta 512K) | Mistral Ecosystem Open-Weight (con gate) | 4 x B200 (TP4) |
| Mistral-Large-4-1T-A52B-NVFP4 (original) | 1T / 52B | 262K | Mistral Ecosystem Open-Weight | 8 x B200 (TP8) |
| Mistral-Large-4-1T-A52B (sin cuantizar) | 1T / 52B | no disponible | Mistral Ecosystem Open-Weight | no disponible |

La comparativa se limita al modelo base y su version sin podar, ya que la informacion proporcionada no incluye datos de rendimiento de otros modelos de la misma categoria. No se dispone de benchmarks cruzados con alternativas como DeepSeek-V3, Qwen3-MoE o Llama 4 en esta ficha.

## Limitaciones y advertencias

- La poda del 20 % de expertos degrada el rendimiento en tareas de conocimiento especializado y razonamiento cientifico: GPQA-Diamond cae 3,16 puntos y KoBALT 3,29 puntos respecto al original.
- El acceso esta sujeto a un formulario con compromiso de notificacion a Nota si la organizacion supera los 100 millones de USD de facturacion anual y usa el modelo comercialmente, si fabrica semiconductores o aceleradores de IA, o si ofrece el modelo como parte de un producto de pago, SDK o servicio alojado.
- La licencia es la Mistral Ecosystem Open-Weight License, no una licencia permisiva tipo Apache 2.0; es necesario revisar sus terminos para uso comercial.
- Requiere un parche especifico sobre una version concreta de vLLM; no funciona con instalaciones estandar sin aplicar `patch/apply_patch.py`.
- El checkpoint de 460 GiB en NVFP4 limita el despliegue a hardware de datacenter (B200); no es viable en GPU de consumo.
- No se documentan en la informacion disponible sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- No se confirma soporte de tool calling, agentes o vision; los casos de uso que dependan de estas capacidades deben validarse empiricamente antes de producción.
- La model card no aporta detalles sobre datos de entrenamiento, composicion del corpus ni fases de alineacion, lo que dificulta evaluar riesgos de sesgo y contaminacion de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nota-ai/Mistral-Large-4-1T-A52B-NVFP4-Global-Pruned-20
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4
- Receta de vLLM para el modelo base: https://recipes.vllm.ai/mistralai/Mistral-Large-4-1T-A52B?hardware=b200
- Repositorio de vLLM (commit del parche): https://github.com/vllm-project/vllm/tree/bd4fa2633ea773f95128beb27ef7b4a5f5f3e8a3
- Licencia: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4/blob/main/LICENSE
- Contacto de Nota: contact@nota.ai
