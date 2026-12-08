# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix es una cuantizacion del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, desarrollada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un mixto de expertos (MoE) hibrido Mamba-Transformer de NVIDIA, con 30.000 millones de parametros totales y 3.000 millones activos por token, disenado para razonamiento agentico eficiente. Esta version redistribuye los pesos en formato BFP4 (block floating point de 4 bits) para aprovechar las unidades Tensix mediante la pila tt-metal/ttnn.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 30B en hardware no-GPU con una degradacion de calidad medida (KL medio de 0,0543 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano). El paquete empaquetado ocupa 18,985 GB, lo que reduce aproximadamente a un tercio el espacio respecto al checkpoint BF16. Es, por tanto, una pieza relevante para quienes evaluan alternativas de hardware abierto en despliegues de inferencia de modelos grandes.

La licencia es la NVIDIA Nemotron Open Model License, que impone condiciones de uso comercial distintas a las de una licencia permisiva estandar. El modelo soporta seis idiomas declarados (ingles, espanol, frances, aleman, japones e italiano) y su pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido Mamba-2 + Transformer (segun model card y paper arXiv:2512.20848) |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b para Mamba-2 in y expertos up/down; bfloat8_b para attention y Mamba-2 out; resto bf16/float32) |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (empaquetado Tensix, 18,985 GB en `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido que combina capas Mamba-2 con capas de atencion Transformer, segun indica el titulo del informe tecnico de NVIDIA (arXiv:2512.20848). La variante cuantizada de Xylolabs aplica cuantizacion por bloques en punto flotante (block floating point) sobre los pesos: las proyecciones de entrada de Mamba-2 y las capas up/down de expertos enrutados y compartidos se almacenan en bfloat4_b, mientras que la atencion y la salida de Mamba-2 se mantienen en bfloat8_b, y el resto de tensores permanece en bf16 o float32. Esta asignacion selectiva de precision busca preservar las capas mas sensibles a la cuantizacion.

El proceso de cuantizacion se apoya en la herramienta tensix-bfp-gptq v0.1.0, que incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos contra la referencia en hardware Tensix. La calidad se mide con divergencia KL sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de 1,5 veces la referencia Q4_K_M. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en seis idiomas: ingles, espanol, frances, aleman, japones e italiano.
- Razonamiento agentico y multi-step reasoning, segun la orientacion del modelo base (agentic reasoning).
- Razonamiento matematico y generacion de codigo, capacidades propias del modelo base Nemotron 3 Nano.
- Soporte de tool calling y function calling (heredado del modelo base, no verificado de forma independiente en esta cuantizacion).
- Capacidad de ejecucion sobre NPU Tensix mediante ttnn, con empaquetado en bfloat4_b y bfloat8_b.
- Compatibilidad con el stack de Transformers (version 4.57.6, no Transformers 5) y mamba-ssm 2.3.2.post1 para la ruta CUDA.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para NPU Wormhole y Blackhole, de modo que equipos con estas tarjetas pueden servir generacion de texto sin GPU NVIDIA, usando ttnn para cargar los tensores en DRAM.
- Inferencia de bajo coste en produccion: con 3B parametros activos por token y pesos en BFP4, el coste computacional y de memoria por peticion es bajo, adecuado para servicios de chat a gran escala donde el throughput importa mas que la precision absoluta.
- Evaluacion de alternativas de hardware abierto: util para investigadores que comparan latencia y calidad de NPU Tenstorrent frente a GPU en cargas de generacion de texto.
- Razonamiento agentico multilingue: el soporte de seis idiomas permite construir agentes conversacionales para mercados europeos y japoneses con un unico checkpoint.
- Prototipado de asistentes de codigo: la herencia del modelo base permite integrar el modelo en pipelines de generacion y revision de codigo, con la advertencia de que la cuantizacion BFP4 puede degradar tareas de precision.
- Investigacion en cuantizacion: el repositorio incluye metricas de KL y herramientas de verificacion, lo que lo convierte en un banco de pruebas para estudiar el impacto de block floating point en MoE hibridos.
- Fine-tuning o evaluacion en entornos con restricciones de memoria: el paquete de 18,985 GB cabe en dispositivos con menos VRAM que el checkpoint BF16, facilitando pruebas en estaciones de trabajo modestas.

## Benchmarks y rendimiento

La model card unicamente publica la divergencia KL frente a BF16 y el tamano empaquetado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4/) | 18,985 GB |
| KL medio frente a BF16 | 0,0543 |
| Cobertura de la medicion KL | 8.188 posiciones (WikiText-2 test y Wikipedia coreana) |
| Limite de referencia | 1,5 veces el KL de Q4_K_M |

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete BFP4 ocupa 18,985 GB, por lo que se necesita al menos esa cantidad de memoria en el dispositivo de destino; no se especifica overhead adicional.
- GPU recomendadas: la ruta CUDA del quickstart requiere CUDA y Transformers 4.57.6 con mamba-ssm 2.3.2.post1; no se detallan modelos de GPU concretos.
- Cabe en consumer GPU: no disponible; 18,985 GB supera la VRAM de la mayoria de GPU de consumo, aunque podria caber en tarjetas de 24 GB o mas con margen limitado, dato no confirmado.
- Opciones de despliegue: ttnn/tt-metal sobre Tenstorrent Wormhole y Blackhole; ruta CUDA via Transformers con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B (BF16) | 30B | 3B | no disponible | nvidia-nemotron-open-model-license | Hugging Face |
| Esta cuantizacion (BFP4 Tensix) | 30B | 3B | no disponible | nvidia-nemotron-open-model-license | Hugging Face, 18,985 GB |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,0543 frente a BF16; tareas de alta precision (matematicas, codigo) pueden degradarse respecto al modelo original.
- La licencia NVIDIA Nemotron Open Model License no es permisiva: revisar condiciones antes de uso comercial.
- El quickstart requiere `trust_remote_code=True`; la model card advierte de leer el codigo de NVIDIA antes de habilitarlo.
- Dependencia de versiones concretas: Transformers 4.57.6 (no 5) y mamba-ssm 2.3.2.post1.
- El modelo esta empaquetado para Tensix; fuera de ese hardware requiere la ruta CUDA y no se garantiza el mismo rendimiento.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.
- Idiomas limitados a seis; no se declara soporte de otros idiomas.
- No se publican benchmarks estandar ni datos de contexto maximo, lo que dificulta evaluar su idoneidad para tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Benchmarks: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper: https://arxiv.org/abs/2512.20848
