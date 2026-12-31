# Wisteria86/mob-systems

## Resumen

`Wisteria86/mob-systems` es un repositorio de código de investigación (no un modelo con pesos publicados) asociado al artículo "Kernels, Routing and Offloading for Fine-Grained Low-Rank Mixture-of-Experts on a Single Consumer GPU", de Abdulrehman. Reúne implementaciones en Triton y PyTorch de kernels fusionados para capas MoB (mixture-of-bases, expertos de bajo rango de grano fino), enrutamiento jerárquico y product key, cuantización de expertos a INT8 y 2 bits, y mecanismos de offloading de expertos a memoria host para entrenamiento e inferencia en una sola GPU de consumo.

El problema que aborda es el cuello de botella de memoria y de sincronización en modelos MoE de grano fino cuando se ejecutan en GPUs con poca VRAM: los kernels fusionados de Triton (sin atómicas ni sincronizaciones de host) reportan entre 1,7 y 2,0 veces más rendimiento que los grouped GEMM, y el sistema de offloading bit-exacto permite entrenar un modelo de 1,92B parámetros en una RTX 5060 de 8 GB. El repositorio contiene únicamente código de investigación y resultados de benchmark (repo de tamaño 0,0 GB); los pesos del modelo no están publicados aquí.

Es relevante porque documenta técnicas reproducibles (kernels fusionados, routing exacto, cuantización QAT y offloading con UVA) para llevar MoE de bajo rango a hardware de consumo, un área con poca implementación abierta y con mediciones concretas sobre una GPU de gama media. La ficha describe el repositorio y las técnicas que implementa, ya que no existe una model card tradicional con parámetros de modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts de bajo rango de grano fino (MoB, mixture of bases); kernels Triton |
| Parametros totales | No disponible (el artículo reporta un experimento de entrenamiento con 1,92B parámetros; no se publican pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 y 2 bits para expertos; QAT incluido (`quant_experts.py`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene código `.py`, no pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio implementa una arquitectura de Mixture-of-Bases, un MoE en el que cada experto es una matriz de bajo rango y el enrutamiento se realiza de forma exacta mediante product keys y routing jerárquico (`hroute.py`, `route2.py`). Los núcleos de cómputo se escriben en Triton como kernels fusionados para las capas MoB con forward y backward, combinando el camino de suma k y el camino compartido (`fused_ffn.py`), además de una fusión de capa lineal y entropía cruzada (`fused_ce.py`). El artículo reporta entre 1,7 y 2,0 veces de mejora respecto a grouped GEMM, sin uso de atómicas ni de sincronizaciones de host.

Para inferencia, el repositorio incluye un motor de decode basado en CUDA graphs con expertos offloaded a memoria host (`engine.py`, `offload2.py`, `offload3.py`) y un sort de routing de coste O(S) (`small_sort.py`). Para entrenamiento, `offtrain.py` mantiene expertos y estado del optimizador en memoria host con offloading bit-exacto, lo que permite entrenar un modelo de 1,92B parámetros en una GPU de 8 GB; se incluye un Adafactor implementado en Triton (`triton_adafactor.py`). Todos los módulos se validan mediante tests de paridad (`test_*.py`) frente a referencias en FP32. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- No es un modelo desplegable con pesos: el repositorio aporta kernels, routing, cuantización y offloading reutilizables para construir y ejecutar MoE de bajo rango.
- Kernels Triton fusionados para capas MoB con forward y backward, enrutamiento de suma k y camino compartido.
- Enrutamiento exacto con product keys y routing jerárquico.
- Cuantización con QAT y kernels empaquetados de expertos a INT8 y 2 bits.
- Motor de decode con CUDA graphs y expertos offloaded a memoria host.
- Offloading bit-exacto de expertos para entrenamiento (1,92B parámetros en 8 GB de VRAM).
- Ordenación de routing de complejidad O(S).
- Optimizador Adafactor en Triton.
- Tests de paridad frente a referencias FP32 y utilidades de benchmark y perfilado (`bench_*.py`, `profile_*.py`, `speed_*.py`, `bench.jsonl`).
- No ofrece capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo como modelo final, ya que no se publican pesos ni model card de uso.

## Casos de uso

- Investigación sobre MoE de bajo rango en una GPU de consumo: utilizar los kernels Triton de `fused_ffn.py` y `fused_ce.py` como referencia para reproducir las mediciones de 1,7–2,0x frente a grouped GEMM en hardware como una RTX 5060.
- Experimentos de entrenamiento con memoria limitada: emplear `offtrain.py` para entrenar modelos de hasta 1,92B parámetros con expertos y estado del optimizador en memoria host, útil en laboratorios con un solo equipo de 8 GB.
- Implantación de routing exacto en modelos MoE: integrar `hroute.py` o `route2.py` como componente de enrutamiento product-key y routing jerárquico en pipelines propios de MoE de bajo rango.
- Reducción de huella de memoria en inferencia: aplicar `quant_experts.py` para cuantizar expertos a INT8 o 2 bits con QAT, reduciendo el uso de VRAM de los expertos en despliegues con GPUs de gama media.
- Decode de baja latencia con CUDA graphs: reutilizar `engine.py` y `small_sort.py` para construir un motor de inferencia de MoE con ordenación de routing O(S) y expertos parcialmente offloaded.
- Instrumentación y perfilado de kernels: usar `bench_*.py`, `profile_*.py` y `bench.jsonl` para comparar el rendimiento de variantes de kernel (`*_v1.py` a `*_v4.py`) y validar paridad numérica con los tests FP32.
- Integración de Adafactor optimizado: adoptar `triton_adafactor.py` como optimizador de memoria reducida en entrenamientos basados en Triton.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. Las únicas cifras reportadas en la model card son: 1,7–2,0x de rendimiento sobre grouped GEMM para los kernels fusionados, y entrenamiento de un modelo de 1,92B parámetros en una GPU de 8 GB (RTX 5060) mediante offloading bit-exacto. El repositorio incluye `bench.jsonl` con resultados registrados, pero no se ha proporcionado su contenido.

## Requisitos de hardware

- GPU CUDA con soporte de Triton y PyTorch; las mediciones reportadas se realizaron en una RTX 5060 de 8 GB.
- VRAM para inferencia: no disponible de forma general; el offloading de expertos permite operar con 8 GB, y el motor de decode usa CUDA graphs con expertos offloaded a memorias host.
- Entrenamiento: 1,92B parámetros con expertos y estado del optimizador en RAM host en una GPU de 8 GB.
- GPU recomendadas: no disponible. El diseño apunta a GPU de consumo (RTX 5060 citada); no hay datos de rendimiento en A100, H100 u otras.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; se usa PyTorch con Triton y el motor propio `engine.py`.
- Latencia y throughput: no disponible (solo la relación 1,7–2,0x frente a grouped GEMM).

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos recreados comparables con una ficha de pesos publicada; el repositorio es código de investigación con kernels y offloading. El único elemento relacionado es el repositorio complementario `Wisteria86/mob-quality`, centrado en resultados de calidad del mismo autor.

## Limitaciones y advertencias

- Es código de investigación compartido tal como se usó en el artículo; no es una librería estable ni soportada.
- No se publican pesos del modelo, modelo entrenado final ni model card de uso; no es desplegable directamente como modelo.
- La licencia no está declarada en la información disponible, lo que impide conocer las condiciones de uso comercial.
- Requiere CUDA y Triton; no funciona en CPU y las versiones antiguas de kernel (`*_v1.py` a `*_v4.py`) se mantienen solo como referencia.
- Las mediciones provienen de una sola GPU (RTX 5060, 8 GB); no hay datos en otras arquitecturas ni de escalado.
- La cuantización a 2 bits puede introducir pérdida de calidad; el repositorio proporciona QAT y tests de paridad, pero no se aportan métricas de calidad.
- No se documentan sesgos, cobertura de idiomas ni comportamiento de alucinación del modelo, al no existir un modelo entrenado publicado en este repositorio.
- El repo tiene 0 descargas y 0 likes en la fecha indicada; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Wisteria86/mob-systems
- Artículo (DOI): https://doi.org/10.5281/zenodo.25826162
- Repositorio complementario de calidad: https://huggingface.co/Wisteria86/mob-quality
- Artículo complementario (calidad): https://doi.org/10.5281/zenodo.25826380
