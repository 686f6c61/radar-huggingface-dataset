# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo NVIDIA Nemotron 3 Nano 30B-A3B, desarrollada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original, creado por NVIDIA, es un modelo de lenguaje de arquitectura híbrida Mamba-Transformer con mezcla de expertos (MoE), disenado para razonamiento agéntico y publicado bajo la NVIDIA Nemotron Open Model License.

La relevancia de esta variante radica en que traslada el modelo a un formato de punto flotante en bloque (block floating point) de 4 y 8 bits compatible con el stack tt-metal/ttnn/tt-forge de Tenstorrent, reduciendo el peso empaquetado a 18,985 GB frente a los pesos BF16 originales. Esto permite desplegar un modelo de 30B parámetros en hardware NPU no convencional, una alternativa a las GPU de NVIDIA para inferencia en producción.

La ficha se centra en la información disponible sobre esta cuantización y su modelo base. Los datos sobre arquitectura interna, entrenamiento y benchmarks proceden de la model card y de la referencia técnica del modelo original; los detalles no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer con mezcla de expertos (MoE); pesos cuantizados en block floating point (bfloat4_b / bfloat8_b) para Tensix |
| Parametros totales | no disponible (el nombre indica 30B; el recuento no está verificado) |
| Parametros activos | no disponible (el nombre indica A3B; el recuento no está verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: Mamba-2 in y expertos enrutados/compartidos up/down en bfloat4_b; atención y Mamba-2 out en bfloat8_b; resto en bf16/float32 |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (código de herramientas bajo Apache-2.0) |
| Formato de pesos | safetensors (carpeta `bfp4/`) |
| Tamano empaquetado | 18,985 GB (carpeta `bfp4/`) |
| Tamano del repo | 63,2 GB |
| Precision de referencia | BF16 (modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16) |
| Libreria | transformers (Transformers 4.57.6, mamba-ssm 2.3.2.post1, CUDA) |
| Hardware objetivo | NPU Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas Mamba-2 (modelo de espacio de estados) con capas Transformer de atención, organizadas en un esquema de mezcla de expertos. Esta combinación busca reducir el coste computacional del contexto largo manteniendo la calidad de razonamiento de los Transformers. La model card cita el informe técnico arXiv:2512.20848, titulado "Nemotron 3 Nano: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning", que describe el diseño orientado a razonamiento agéntico.

Esta variante concreta no reentrena el modelo: aplica una cuantización post-entrenamiento de punto flotante en bloque (BFP) sobre los pesos BF16. Según la model card, la cuantización asigna bfloat4_b a las proyecciones de entrada de Mamba-2 y a las capas up/down de los expertos (enrutados y compartidos), bfloat8_b a la atención y a la salida de Mamba-2, y deja el resto en bf16/float32. La divergencia respecto al BF16 se mide con KL sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un KL medio de 0,0543 y un límite de 1,5 veces la referencia Q4_K_M. No se dispone de detalles sobre el dataset de entrenamiento original, el número de tokens ni las fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, japonés e italiano).
- Razonamiento agéntico y multi-step reasoning, según el enfoque declarado del modelo base.
- Razonamiento eficiente en contexto largo gracias al componente Mamba-2 del diseño híbrido.
- Ejecución sobre NPU Tensix mediante el stack ttnn/tt-metal, con empaquetado de matrices en bfloat4_b y bfloat8_b.
- Compatibilidad con Transformers para inspección y validación en CUDA (requiere `trust_remote_code=True`).
- Herramientas de verificación incluidas (`pack_tensix.py`, `verify_grid.py`) para validar el round-trip de los pesos empaquetados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Despliegue de inferencia en NPU Tenstorrent: el formato BFP4/BFP8 permite cargar el modelo en Wormhole o Blackhole con un peso empaquetado de 18,985 GB, útil para entornos que ya operan hardware Tensix y quieren evitar GPU de NVIDIA.
- Evaluación de cuantizaciones BFP: investigadores pueden comparar la calidad del BFP4 frente a BF16 y Q4_K_M usando la métrica KL documentada, como referencia para sus propios pipelines de cuantización.
- Prototipado de razonamiento agéntico: el modelo base está orientado a tareas de agente; esta variante permite probar dichos flujos en hardware Tensix con menor huella de memoria.
- Generación multilingüe en producción: cubre seis idiomas europeos y japonés, adecuado para asistentes o generación de contenido en esos mercados.
- Validación de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` sirven para verificar la integridad de los pesos antes de desplegar en clústeres Tensix.
- Investigación en arquitecturas híbridas Mamba-Transformer: permite estudiar el comportamiento de un MoE híbrido cuantizado en un acelerador no GPU, comparando latencia y calidad.
- Entornos con restricciones de memoria: la reducción de 63,2 GB de repo a 18,985 GB empaquetados facilita el almacenamiento y la distribución del modelo en infraestructuras limitadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio a BF16 (BFP4) | 0,0543 |
| Posiciones evaluadas | 8.188 (WikiText-2 test + Wikipedia coreano) |
| Limite de referencia | 1,5 × Q4_K_M |
| Tamano empaquetado | 18,985 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite a BENCHMARKS.md para la comparación completa, no incluida en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 63,2 GB y la carpeta cuantizada empaquetada 18,985 GB, pero el consumo en ejecución depende del runtime y del contexto.
- Hardware objetivo principal: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn/tt-metal.
- Ejecución en CUDA: la model card indica que el quickstart requiere CUDA, Transformers 4.57.6 (no Transformers 5) y mamba-ssm 2.3.2.post1, con `device_map="auto"`.
- GPU consumer: no disponible; no se especifica compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: transformers con `trust_remote_code=True`; ttnn para Tensix; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Este modelo (Xylolabs BFP4) | 30B-A3B (no verificado) | no disponible | BFP4/BFP8 Tensix | nvidia-nemotron-open-model-license | Tensix NPU |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B-A3B (no verificado) | no disponible | BF16 | nvidia-nemotron-open-model-license | GPU |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

No se dispone de datos de rendimiento de tareas para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible respecto a BF16 (KL medio 0,0543); puede degradar la calidad en tareas sensibles a la precisión numérica.
- El modelo está pensado para NPU Tensix; su ejecución en GPU requiere el stack CUDA y dependencias específicas (Transformers 4.57.6, mamba-ssm 2.3.2.post1), lo que limita la portabilidad.
- El quickstart requiere `trust_remote_code=True`; la model card advierte de leer el código de NVIDIA antes de habilitarlo.
- El recuento de parámetros (30B totales, 3B activos) no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La licencia NVIDIA Nemotron Open Model License impone condiciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se heredan los del modelo base, no evaluados aquí.
- Idiomas: solo se declaran seis; el rendimiento fuera de ellos no está garantizado.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con contexto largo.
- No se documentan benchmarks de tareas, por lo que la idoneidad para producción debe validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Informe técnico: https://arxiv.org/abs/2512.20848
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
