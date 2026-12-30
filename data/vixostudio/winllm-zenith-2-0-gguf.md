# VixoStudio/WinLLM-Zenith-2.0-GGUF

## Resumen

WinLLM Zenith 2.0 (GGUF, Q4_K_M) es una cuantizacion en formato GGUF de un ajuste fino ligero de Gemma 2 9B en su variante abliterated, publicada por VixoStudio dentro de su linea de modelos locales WinLLM. El modelo parte de `IlyaGusev/gemma-2-9b-it-abliterated`, que a su vez deriva de `google/gemma-2-9b-it`, y anade un entrenamiento QLoRA muy corto sobre un conjunto interno de WinAi.

La relevancia de esta publicacion es mas documental que tecnica: el autor detalla de forma transparente todo el proceso de entrenamiento (6 pasos, 24 ejemplos, secuencia de 128 tokens, 333 segundos en una RTX 5060 Laptop de 8 GB) y distribuye un unico archivo GGUF Q4_K_M de 5,76 GB listo para llama.cpp, LM Studio y Jan. Con aproximadamente 9,24 mil millones de parametros, arquitectura Gemma2ForCausalLM (hidden 3584, 42 capas, vocabulario de 256 000 tokens) y una ventana de contexto de 8192 tokens, el modelo esta orientado a generacion de texto conversacional en ruso e ingles.

Dado que el ajuste fino es minimo, el comportamiento practico del modelo es practicamente el de la base Gemma 2 9B abliterated. Debe evaluarse mas como una receta reproducible de bajo coste que como un modelo con mejoras medibles frente a su base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 2 (Gemma2ForCausalLM) |
| Parametros totales | ~9,25 mil millones (9 241 705 984 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (entrenamiento con seq 128) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repositorio) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del archivo principal: `WinLLM-Zenith-2.0-Q4_K_M.gguf`, 5 761 067 520 bytes, SHA-256 `43ff8b22dcc2815786300321d3e2e856d4bb23357883bcd7890109529d5ab07a`. Tamano total del repositorio: 5,8 GB. Plantilla de chat Gemma (`<start_of_turn>user ... <start_of_turn>model ... <end_of_turn>`).

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 2 9B: un transformer decodificador con 42 capas, dimension oculta de 3584 y vocabulario de 256 000 tokens. El modelo base es la variante abliterated de `IlyaGusev/gemma-2-9b-it-abliterated`, que elimina direcciones de rechazo del modelo instruct original de Google. No se han introducido cambios arquitectonicos respecto a la base.

El ajuste fino se realizo con QLoRA en 4 bits NF4 con double-quant (bitsandbytes): LoRA con r=8, alpha=16 aplicado a `q_proj`, `k_proj`, `v_proj` y `o_proj`, dropout de 0,05, optimizador `paged_adamw_8bit`, gradient checkpointing, precision bf16 y tasa de aprendizaje de 1e-4 con decaimiento coseno. El entrenamiento completo consto de 6 pasos sobre 24 ejemplos (0,0234 epocas), con longitud de secuencia 128, batch 1 y acumulacion de gradiente 4 (batch efectivo 4). Se ejecuto en una NVIDIA RTX 5060 Laptop de 8 GB en 333 segundos (~55 s por paso), con un pico de VRAM de 9,74 GiB usando memoria compartida WDDM. Las metricas registradas son train_loss de 3,2309 y eval_loss de 2,7556 sobre 32 ejemplos de validacion. El autor indica que detuvo entrenamientos mas largos por falta de VRAM: con seq 192 el coste era de ~34 s por paso en 8 micro-batches, y con seq 128 y grad_accum 8, ~109 s por paso. No consta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ruso e ingles con plantilla de chat Gemma.
- Razonamiento general y respuesta a instrucciones heredados de Gemma 2 9B instruct.
- Generacion de codigo y textos tecnicos en la medida en que lo soporta el modelo base.
- Capacidad multilingue limitada a los idiomas declarados (ru, en); el modelo base de Gemma 2 cubre mas idiomas, pero esta ficha solo declara ruso e ingles.
- Modo conversacional por linea de comandos en llama.cpp (`-cnv` con `--jinja`).
- No consta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No consta modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Prototipado de asistentes conversacionales locales en ruso e ingles: el archivo GGUF Q4_K_M de 5,76 GB se carga directamente en llama.cpp o LM Studio y permite conversaciones multi-turno con hasta 8192 tokens de contexto en equipos de consumo.
- Evaluacion de tecnicas de abliteration: el modelo sirve como referencia practica para estudiar como se comporta una variante abliterated de Gemma 2 9B tras un ajuste QLoRA minimo.
- Reproduccion de un pipeline completo de cuantizacion: la model card documenta los hashes SHA-256 del GGUF base de bartowski, del GGUF intermedio bf16 y del archivo final, lo que facilita auditar y replicar la cadena de conversiones.
- Entornos con recursos limitados de VRAM o sin GPU: al ser un GGUF Q4_K_M de 5,76 GB, puede ejecutarse en CPU o en GPUs de gama media-baja mediante llama.cpp con descarga parcial de capas (`-ngl`).
- Experimentos academicos sobre coste de entrenamiento: la documentacion de 6 pasos, 333 segundos y 24 ejemplos con perdida de entrenamiento y validacion permite comparar la eficacia de ajustes ultra-cortos frente a modelos de referencia.
- Integracion en aplicaciones de escritorio tipo WinAi, LM Studio o Jan, que consumen GGUF con plantilla Jinja sin requerir infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,76 GB; en llama.cpp con carga completa en GPU se necesita aproximadamente 6-7 GB de VRAM, incluyendo overhead de contexto y de ejecucion.
- El autor entreno en una NVIDIA RTX 5060 Laptop de 8 GB, lo que indica que la cuantizacion Q4_K_M es viable en GPUs de 8 GB.
- GPUs recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 5060, Apple Silicon con memoria unificada de 16 GB o mas). Para cargas en produccion, A100/H100 no son necesarias para este tamano, pero permiten mayor paralelismo y contexto completo.
- Opciones de despliegue: llama.cpp (comando documentado), LM Studio, Jan y compilaciones personalizadas de WinAi. Servidores como vLLM o TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles; no se publicaron mediciones.
- El ejemplo de la model card usa `-c 4096` aunque el modelo soporta 8192 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinLLM-Zenith-2.0 GGUF Q4_K_M | ~9,25B | 8192 | no disponible | Gemma Terms of Use | HF (VixoStudio) |
| IlyaGusev/gemma-2-9b-it-abliterated | ~9,25B | 8192 | no disponible en esta ficha | Gemma Terms of Use | HF (safetensors, 4 shards) |
| bartowski/gemma-2-9b-it-abliterated-GGUF | ~9,25B | 8192 | no disponible en esta ficha | Gemma Terms of Use | HF (multitud de cuantizaciones) |
| google/gemma-2-9b-it | ~9,25B | 8192 | no disponible en esta ficha | Gemma Terms of Use | HF (oficial) |

El principal diferenciador de WinLLM Zenith 2.0 es la documentacion del proceso de ajuste y la cadena de cuantizacion; en parametros y contexto coincide con el resto de variantes de Gemma 2 9B.

## Limitaciones y advertencias

- El ajuste fino es extremadamente corto (6 pasos, 24 ejemplos, secuencia 128); el autor reconoce que el modelo casi repite el comportamiento de la base Gemma 2 9B y que el estilo WinAi y la precision en formulas y datos pueden ser inestables.
- Riesgo de alucinacion propio de un modelo de 9B: el ajuste minimo no introduce mejoras de factualidad verificadas.
- La variante abliterated elimina direcciones de rechazo del modelo original, lo que puede aumentar la probabilidad de generar contenido inapropiado o sin las salvaguardas originales de Gemma.
- Contexto efectivo limitado: 8192 tokens declarados, con entrenamiento a 128 tokens, por lo que la calidad en contextos muy largos no esta validada.
- Idiomas declarados: solo ruso e ingles. El comportamiento en castellano no esta documentado.
- Licencia Gemma Terms of Use: existen restricciones y obligaciones de atribucion y uso comercial; el autor advierte explicitamente de que se deben respetar las condiciones de la licencia al redistribuir el modelo.
- El repositorio no incluye safetensors ni cuantizaciones alternativas (Q5, Q8, bf16); solo hay Q4_K_M publicado.
- Descargas y likes en el Hub son 0 en el momento de la consulta; no hay evidencia externa de uso en produccion.
- SHA-256 del archivo GGUF documentado en la model card; conviene verificarlo tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Zenith-2.0-GGUF
- Modelo base (IlyaGusev): https://huggingface.co/IlyaGusev/gemma-2-9b-it-abliterated
- GGUF base de referencia (bartowski): `bartowski/gemma-2-9b-it-abliterated-GGUF` (mencionado en la model card)
- Modelo original de Google: `google/gemma-2-9b-it` (mencionado en la model card)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
