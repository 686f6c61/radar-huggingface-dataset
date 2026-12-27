# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs con fecha de creacion el 4 de diciembre de 2026 y actualizada el 26 de diciembre de 2026. El modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA, un modelo de arquitectura `nemotron_h` de tipo texto generativo con 30.000 millones de parametros totales y 3.000 millones activos (segun la nomenclatura 30B-A3B del identificador), disenado para ejecucion eficiente en entornos con memoria unificada limitada.

La relevancia de esta publicacion radica en que permite ejecutar el modelo sobre Apple Silicon mediante la libreria mlx-lm, con un espacio en disco de 18,9 GB en el repositorio, lo que hace viable la inferencia local en equipos con 36 GB o mas de memoria unificada. La cuantizacion emplea precision mixta (4 bits, 6 bits y 8 bits con cuantizacion affine y grupo 64, manteniendo normas, escalas y sesgos en BF16) y se distribuye en paralelo con una version de 8 bits del mismo autor.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; los unicos datos de calidad son las metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (arquitectura del modelo base, segun tag de la model card) |
| Parametros totales | 30B (segun identificador del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B del identificador; recuento no verificado) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit mixed affine (4/6/8 bits, g=64, BF16 norms/scales/biases); variante MLX-8bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (license: other, sin detalle de terminos en la informacion proporcionada) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura `nemotron_h`, propia de la familia Nemotron de NVIDIA. Segun la nomenclatura del identificador, se trata de un modelo con 30.000 millones de parametros totales y 3.000 millones activos, lo que indica un esquema de mezcla de expertos (MoE) con activacion dispersa, aunque la model card disponible no detalla la configuracion exacta de expertos, el numero de capas ni el mecanismo de atencion. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF, DPO o similar) en la informacion proporcionada.

La contribucion especifica de esta publicacion es el proceso de cuantizacion: se aplica cuantizacion affine mixta de 4, 6 y 8 bits con tamano de grupo 64 sobre el modelo BF16 de referencia (identificado con el commit `bf77c317`), manteniendo en BF16 las normas, escalas y sesgos. El resultado reduce el peso del modelo a 18,87 GB y se evalua contra el modelo original mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa retenida, con resultados de 0,029054 de KL y 93,01 % de acuerdo top-1 en WikiText-2, y 0,030982 de KL y 92,62 % de acuerdo top-1 en la muestra retenida. El autor publica una version de 8 bits de 33,56 GB con mejor fidelidad (KL de 0,0169 y 95,44 % top-1 en WikiText-2).

## Capacidades

- Generacion de texto en modo conversacional, segun los tags `text-generation` y `conversational` del repositorio.
- Razonamiento y generacion multilingue: no se dispone de detalle sobre los idiomas soportados ni sobre capacidades especificas de razonamiento mas alla del modelo base.
- Soporte de etiquetas think: no consta en la model card proporcionada si el modelo base emplea modo de razonamiento explicito.
- Ejecucion local en Apple Silicon mediante mlx-lm, con carga directa desde el repositorio de Hugging Face.
- Compatibilidad con agentes de programacion que ejecutan el prompt de inicio rapido documentado en la model card.
- Capacidades de tool calling, uso de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: con 18,9 GB de pesos en formato MLX 4-bit y 32K de contexto, el modelo cabe en equipos con 36 GB o mas de memoria unificada, lo que permite ejecutar generacion de texto sin conexion en un MacBook Pro.
- Prototipado de asistentes conversacionales en desarrollo: el pipeline `text-generation` y los tags conversacionales permiten integrar el modelo en aplicaciones de chat multi-turno mediante `mlx_lm.generate` sin infraestructura de GPU dedicada.
- Evaluacion comparativa de cuantizaciones: las metricas publicadas de divergencia KL y acuerdo top-1 frente a BF16 permiten decidir entre la variante de 4 bits (18,87 GB) y la de 8 bits (33,56 GB) en funcion de la memoria disponible y la fidelidad requerida.
- Generacion asistida en entornos de investigacion academicos: la licencia `other` y la ausencia de datos de benchmarks obligan a validar el modelo en la tarea objetivo antes de usarlo en produccion; es adecuado para experimentos donde se necesita un modelo de 30B con baja huella de memoria.
- Ejecucion en estaciones de trabajo Mac Studio con 64, 128 o 256 GB de memoria unificada: la model card documenta el encaje en estos equipos con 32K de contexto, lo que permite servir el modelo con margen para aplicaciones concurrentes.
- Integracion en flujos de trabajo con agentes: la model card incluye un prompt pensado para que un agente de programacion descargue y ejecute el modelo en mlx-lm, lo que lo hace util en automatizacion de entornos de desarrollo sobre macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad son las metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia:

| Metrica | Xylolabs MLX 4-bit OBS (18,87 GB) | Xylolabs MLX 8-bit (33,56 GB) |
|---|---|---|
| WikiText-2 KL | 0,029054 | 0,016924 |
| WikiText-2 top-1 | 93,01 % | 95,45 % |
| Prosa retenida KL | 0,030982 | 0,008020 |
| Prosa retenida top-1 | 92,62 % | 96,11 % |

## Requisitos de hardware

- Memoria unificada minima: la model card documenta encaje en MacBook Pro con 36 GB de memoria unificada con 32K de contexto; el repositorio ocupa 18,9 GB en disco.
- Equipos documentados por el autor: MacBook Pro con 36, 48 y 64 GB; Mac mini con 48 GB; Mac Studio con 64 y 128 GB; Mac Studio Ultra con 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX esta orientado a Apple Silicon y la informacion proporcionada no documenta ejecucion en GPU NVIDIA.
- Opciones de despliegue: mlx-lm (libreria MLX), con el comando `mlx_lm.generate --model Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit --prompt "Hello"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Tamano en disco |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit | 30B / 3B (no verificado) | 32K | other | MLX safetensors 4-bit | 18,87 GB |
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit | 30B / 3B (no verificado) | 32K | other | MLX safetensors 8-bit | 33,56 GB |
| nvidia NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (base) | 30B / 3B (no verificado) | no disponible | other | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es `other` y la informacion proporcionada no detalla los terminos; es necesario revisar los terminos de la licencia original del modelo base de NVIDIA antes de cualquier uso comercial.
- La cuantizacion de 4 bits introduce perdida de fidelidad respecto a BF16: aproximadamente el 7 % de desacuerdo top-1 en WikiText-2 y el 7,4 % en prosa retenida.
- El recuento de parametros del repositorio es no verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- No hay datos publicados de benchmarks academicos (razonamiento, codigo, matematicas), por lo que no se puede evaluar el rendimiento del modelo frente a alternativas sin pruebas propias.
- No se dispone de informacion sobre los idiomas soportados, sesgos conocidos, riesgo de alucinacion ni comportamiento en prompts largos con 32K de contexto.
- El formato MLX limita la portabilidad: no hay evidencia en la informacion proporcionada de que los pesos puedan cargarse en entornos fuera de Apple Silicon.
- El uso de `custom_code` en los tags indica que la carga requiere codigo personalizado, lo que aumenta la superficie de confianza necesaria en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante MLX 8-bit del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: archivo BENCHMARKS.md en el repositorio de Hugging Face
