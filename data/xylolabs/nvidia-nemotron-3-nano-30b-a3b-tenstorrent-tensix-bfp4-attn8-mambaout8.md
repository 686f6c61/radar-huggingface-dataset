# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8 es una cuantización de los pesos originales de NVIDIA Nemotron-3 Nano 30B-A3B, un modelo de mezcla de expertos (MoE) híbrido Mamba-Transformer desarrollado por NVIDIA para razonamiento agéntico eficiente. Esta variante concreta la publica Xylolabs y está optimizada para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole), no sobre GPU convencionales.

El modelo base combina capas Mamba-2 con capas de atención dentro de una arquitectura MoE con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B). Está pensado para tareas de razonamiento multi-paso, uso de herramientas y generación de código con un coste de inferencia muy inferior al de un modelo denso de tamaño equivalente.

La aportación de esta ficha es la cuantización en coma flotante en bloques (block floating point) de Tenstorrent: los pesos de las proyecciones de entrada Mamba-2 y de los expertos enrutados y compartidos (up/down) se almacenan en `bfloat4_b`, mientras que la atención y la salida Mamba-2 usan `bfloat8_b`, y el resto se mantiene en bf16 o float32. El resultado ocupa 18,985 GB empaquetado con una divergencia KL media de 0,0543 frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba-2 + Transformer (atención), según el modelo base Nemotron 3 Nano |
| Parametros totales | 30B (denominación del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | ~3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (Mamba-2 in, expertos enrutados/compartidos up/down) y `bfloat8_b` (atención y Mamba-2 out); resto en bf16/float32 |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (código de herramientas bajo Apache-2.0) |
| Formato de pesos | safetensors (carpeta `bfp4/`), con metadatos `quant4.json` e índice `model.safetensors.index.json` |
| Tamano empaquetado | 18,985 GB (carpeta `bfp4/`); repo completo 63,2 GB |
| Divergencia KL media vs BF16 | 0,0543 (8.188 posiciones de inglés y coreano) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) vía tt-metal/ttnn |
| Libreria | transformers (quickstart requiere CUDA, Transformers 4.57.6 y mamba-ssm 2.3.2.post1) |

## Arquitectura y entrenamiento

El modelo base Nemotron 3 Nano es una arquitectura híbrida que intercala capas Mamba-2 (modelo de espacio de estados) con capas de atención Transformer, todo dentro de un esquema de mezcla de expertos. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la calidad del Transformer, y el diseño MoE mantiene el coste de cómputo por token en el orden de los 3.000 millones de parámetros activos pese a los 30.000 millones totales. El informe técnico asociado (arXiv 2512.20848) describe el modelo como un MoE híbrido Mamba-Transformer abierto y eficiente para razonamiento agéntico.

Esta variante no reentrena el modelo: aplica una cuantización post-entrenamiento en coma flotante en bloques sobre los pesos BF16 originales, siguiendo el esquema de Tenstorrent. Las matrices de entrada de Mamba-2 y las proyecciones up/down de los expertos (tanto enrutados como compartidos) se comprimen a `bfloat4_b`; las matrices de atención y la proyección de salida de Mamba-2 se mantienen en `bfloat8_b` por su mayor sensibilidad; el resto de tensores permanece en bf16 o float32. La validación de la cuantización se hace por divergencia KL sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces la KL de la referencia Q4_K_M.

## Capacidades

- Generación de texto y razonamiento multi-paso, orientado a flujos agénticos según el modelo base.
- Generación de código y resolución de problemas, heredado de Nemotron 3 Nano.
- Soporte multilingüe declarado para inglés, español, francés, alemán, japonés e italiano.
- Ejecución sobre aceleradores Tenstorrent Tensix mediante ttnn, con empaquetado y verificación de matrices incluidas en el repo.
- Compatibilidad con el ecosistema Transformers para inspección y validación en GPU (quickstart con CUDA).
- Tool calling y function calling: no disponible en la información proporcionada para esta variante.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal de esta variante es servir Nemotron 3 Nano en tarjetas Wormhole o Blackhole usando tt-metal/ttnn, aprovechando el formato `bfloat4_b`/`bfloat8_b` nativo del acelerador para reducir la huella de memoria a 18,985 GB.
- Validación de calidad de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar matrices y hacer round-trip de los valores en el dispositivo, útil para pipelines de control de calidad antes de pasar a producción.
- Razonamiento agéntico con coste contenido: al activar solo ~3B parámetros por token, el modelo base es adecuado para agentes que encadenan muchas llamadas y donde el coste por token domina el presupuesto.
- Generación de código en entornos con aceleradores propios: integrable en pipelines internos donde ya se dispone de infraestructura Tenstorrent y se quiere evitar depender de GPU NVIDIA.
- Asistentes multilingües en seis idiomas: útil para atención al cliente o documentación en inglés, español, francés, alemán, japonés e italiano, siempre que se valide la calidad por idioma.
- Investigación en cuantización BFP: la carpeta `bfp4/` y el proyecto `tensix-bfp-gptq` sirven como referencia reproducible para estudiar el impacto de la coma flotante en bloques en modelos MoE híbridos.
- Prototipado en GPU antes de portar a Tensix: el quickstart con Transformers y CUDA permite comparar salidas contra el modelo BF16 antes de desplegar en el acelerador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (`bfp4/`) | 18,985 GB |
| Divergencia KL media vs BF16 | 0,0543 |
| Posiciones evaluadas en KL | 8.188 (WikiText-2 test + Wikipedia coreano) |
| Limite de referencia | 1,5x la KL de Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta variante cuantizada. El autor remite a `BENCHMARKS.md` para la comparación completa con otras cuantizaciones.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, familias Wormhole y Blackhole, mediante tt-metal/ttnn.
- Huella de pesos empaquetados: 18,985 GB en `bfp4/`; el repo completo ocupa 63,2 GB.
- VRAM estimada para inferencia en GPU: no disponible (el autor no la publica y el recuento de parámetros no está verificado).
- GPU recomendadas: no disponible para esta variante; el quickstart de Transformers exige CUDA, pero es solo para validación, no el destino de despliegue.
- ¿Cabe en GPU de consumo? No disponible; no se debe inferir a partir del recuento de parámetros.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix; Transformers 4.57.6 (no Transformers 5) con mamba-ssm 2.3.2.post1 para el quickstart en CUDA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Nemotron 3 Nano 30B-A3B, BFP4 Tensix) | 30B totales / ~3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face, formato Tensix |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / ~3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face, BF16 |
| Cuantizaciones Q4_K_M del modelo base | 30B totales / ~3B activos | no disponible | según derivado | Referencia de KL citada por el autor |
| Otras variantes Tensix del mismo modelo base | 30B totales / ~3B activos | no disponible | nvidia-nemotron-open-model-license | Repo del autor (carpetas alternativas) |

No se dispone de datos de rendimiento comparado con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: KL media de 0,0543 frente a BF16, dentro del límite fijado pero no nula.
- El hardware objetivo es específico de Tenstorrent; no es un checkpoint para servir en GPU convencionales sin conversión.
- El quickstart exige Transformers 4.57.6 (no la versión 5) y mamba-ssm 2.3.2.post1, lo que puede chocar con entornos actualizados.
- `trust_remote_code=True` ejecuta código incluido en el checkpoint; conviene revisarlo antes de habilitarlo.
- La licencia es la NVIDIA Nemotron Open Model License, con condiciones específicas para uso comercial; hay que leerla antes de desplegar.
- El recuento de parámetros no está verificado en esta ficha; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Idiomas declarados: en, es, fr, de, ja, it; no hay evaluación publicada por idioma en esta variante.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible para esta cuantización.
- El repositorio ha cambiado de nombre y de estructura de carpetas (noviembre de 2026), lo que puede romper enlaces o scripts antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Informe técnico (arXiv): https://arxiv.org/abs/2512.20848
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
- Cambios de la cuantización: NOTICE dentro del repositorio de Hugging Face
