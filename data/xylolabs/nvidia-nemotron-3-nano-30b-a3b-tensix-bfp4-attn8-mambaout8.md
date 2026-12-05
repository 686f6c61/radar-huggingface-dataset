# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8 es una cuantizacion del modelo NVIDIA Nemotron 3 Nano 30B-A3B (BF16) realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un Mixture-of-Experts hibrido Mamba-Transformer desarrollado por NVIDIA, orientado a razonamiento agentico eficiente, con 31.577.940.288 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la designacion A3B del nombre). Esta version reduce el peso empaquetado de 63,16 GB (BF16) a 18,985 GB mediante cuantizacion en bloque de punto flotante (block floating point, BFP).

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de portabilidad de un MoE hibrido de gran tamano a hardware no-GPU (NPUs Tensix), un escenario cada vez mas frecuente en despliegues de inferencia con restricciones de coste energetico. Por otro, ilustra una estrategia de cuantizacion selectiva: solo se cuantizan a bfloat4_b las proyecciones de entrada de Mamba-2 y las proyecciones up/down de expertos enrutados y compartidos, mientras que la atencion y la salida de Mamba-2 se mantienen en bfloat8_b y el resto en bf16/float32. El resultado es una degradacion medida de 0,0543 de KL medio frente al BF16, ligeramente superior al 0,0407 de la referencia Q4_K_M de llama.cpp.

El checkpoint conserva el codigo de modelo de NVIDIA y requiere `trust_remote_code=True`, Transformers 4.57.6 (no la rama 5) y mamba-ssm 2.3.2.post1 para el arranque rapido en CUDA. La licencia es la NVIDIA Nemotron Open Model License, con los cambios documentados en el fichero NOTICE del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + Transformer con Mixture-of-Experts (MoE) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en proyecciones seleccionadas, bfloat8_b en atencion y salida de Mamba-2, bf16/float32 en el resto; referencia Q4_K_M disponible para comparacion |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (carpeta `bfp4/`, con `quant4.json` e indice de safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que combina capas de espacio de estados Mamba-2 con capas de atencion y una capa MoE. La designacion A3B indica que, pese a los 31.577 millones de parametros totales, solo se activan alrededor de 3.000 millones por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion elevada. La nomenclatura del checkpoint cuantizado (`Attn8-MambaOut8`) refleja la politica de precision: atencion y salida de Mamba-2 en bfloat8_b, entradas de Mamba-2 y proyecciones up/down de expertos en bfloat4_b.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La model card del cuantizado no los reproduce; para esos datos habria que consultar el informe tecnico de NVIDIA referenciado (arXiv:2512.20848). La innovacion tecnica documentada en este repositorio es la cuantizacion en bloque de punto flotante con verificacion de ida y vuelta: el script `verify_grid.py` comprueba que los valores empaquetados coinciden con los originales, y `pack_tensix.py` genera el empaquetado para Tensix. La validacion de calidad se realiza sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento en seis idiomas (ingles, espanol, frances, aleman, japones e italiano).
- Razonamiento agentico y multi-paso, segun la orientacion declarada del modelo base en su informe tecnico.
- Generacion de codigo y matematicas: capacidad esperable por el perfil del modelo base, aunque no se documentan benchmarks especificos en esta ficha.
- Integracion con el ecosistema Tenstorrent: `ttnn`, `tt-metal` y `tt-forge` para despliegue en NPUs Tensix.
- Compatibilidad con Transformers y `apply_chat_template` para conversaciones con roles.
- Capacidad de ejecucion en CUDA mediante el codigo de modelo de NVIDIA incluido en el checkpoint.
- No se documentan en la informacion disponible capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Inferencia en NPUs Tenstorrent: el caso principal del checkpoint. Se descarga la carpeta `bfp4/`, se empaqueta con `pack_tensix.py` y se ejecuta sobre Wormhole o Blackhole, aprovechando la reduccion de 63,16 GB a 18,985 GB para encajar el modelo en la memoria DRAM disponible del acelerador.
- Despliegue en entornos con restricciones energeticas: al ejecutarse sobre NPUs en lugar de GPUs, el modelo es adecuado para inference servers donde el consumo por vatio es el criterio dominante, manteniendo una calidad cercana al BF16 (KL medio 0,0543).
- Asistentes conversacionales multilingues: el soporte de seis idiomas y el formato de chat con `apply_chat_template` permiten construir agentes de atencion al cliente en espanol, frances, aleman o italiano sin reentrenamiento.
- Razonamiento agentico con tool calling: la orientacion del modelo base hacia tareas agenticas lo hace apto para pipelines que encadenan llamadas a herramientas, aunque la implementacion concreta del function calling debe validarse sobre el checkpoint cuantizado.
- Prototipado e investigacion en cuantizacion: el repositorio incluye scripts de empaquetado y verificacion, lo que lo convierte en una base util para estudiar el impacto de BFP4 selectivo en modelos MoE hibridos.
- Evaluacion comparativa de hardware: sirve para medir throughput y latencia de un MoE de 31.000 millones de parametros en Tensix frente a alternativas en GPU, con la referencia Q4_K_M como linea base de calidad.

## Benchmarks y rendimiento

La informacion disponible solo proporciona metricas de fidelidad de cuantizacion (KL medio frente a BF16), no resultados de tareas estandar como MMLU, HumanEval o GSM8K.

| Configuracion | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| `bfp4/` (esta version) | 18,985 | 0,0543 |
| Q4_K_M (llama.cpp) | 24,515 | 0,0407 |
| BF16 (referencia) | 63,16 | 0 |

La medicion cubre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano) en formato de texto plano. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso empaquetado es de 18,985 GB, por lo que se necesita al menos esa cantidad de memoria mas el espacio para activaciones y cache.
- Hardware objetivo: NPUs Tenstorrent Tensix Wormhole y Blackhole, con memoria DRAM del acelerador.
- Ejecucion en GPU: posible mediante CUDA con Transformers 4.57.6, mamba-ssm 2.3.2.post1 y `trust_remote_code=True`; no se especifican GPUs concretas ni si cabe en tarjetas de consumo.
- Opciones de despliegue: `ttnn` / `tt-metal` / `tt-forge` para Tensix; Transformers para CUDA. No se documenta soporte de vLLM, llama.cpp u Ollama para esta version cuantizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Xylolabs) | 31,58 B totales, ~3 B activos | no disponible | BFP4/BFP8 selectivo, 18,985 GB | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA Nemotron 3 Nano 30B-A3B BF16 | 31,58 B totales, ~3 B activos | no disponible | BF16, 63,16 GB | NVIDIA Nemotron Open Model License | Hugging Face |
| Q4_K_M (llama.cpp) del mismo base | 31,58 B totales, ~3 B activos | no disponible | Q4_K_M, 24,515 GB | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: KL medio de 0,0543 frente al BF16, superior al 0,0407 de Q4_K_M, aunque dentro del limite declarado de 1,5 veces la referencia.
- La validacion de calidad se limita a ingles y coreano; los idiomas espanol, frances, aleman, japones e italiano no se han evaluado en esta cuantizacion.
- El checkpoint incluye codigo de modelo de NVIDIA y requiere `trust_remote_code=True`; debe revisarse antes de habilitarlo en produccion.
- Dependencia de versiones concretas: Transformers 4.57.6 (no la rama 5) y mamba-ssm 2.3.2.post1 para el arranque en CUDA.
- El objetivo principal es Tensix; el soporte en CUDA es secundario y no se documentan garantias de rendimiento en GPU.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos para esta version; hereda las caracteristicas del modelo base.
- La licencia NVIDIA Nemotron Open Model License impone condiciones para uso comercial que deben revisarse antes de desplegar; los cambios de la cuantizacion se listan en NOTICE.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas sin verificacion adicional.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Codigo de cuantizacion (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de NVIDIA (arXiv:2512.20848): https://arxiv.org/abs/2512.20848
