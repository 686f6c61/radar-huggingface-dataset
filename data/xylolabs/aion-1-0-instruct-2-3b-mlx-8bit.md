# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit

## Resumen

Aion-1.0-Instruct-2.3B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo instructivo Aion-1.0-Instruct-2.3B de Microsoft, publicada por Xylolabs. El modelo resuelve un problema muy concreto: ofrecer una version de 2,3 B de parametros que pueda ejecutarse sobre Apple Silicon (Mac Series M) con el framework MLX y su ecosistema `mlx-lm`, sin necesidad de GPU NVIDIA. Esta version incluye un puerto propio del codigo del modelo (`aion_instruct.py`) que requieren la libreria y la bandera `--trust-remote-code`.

El modelo base es instructivo, orientado a chat y generacion de texto, con soporte declarado para ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones). Su relevancia actual radica en la combinacion de licencia MIT, huella de memoria muy reducida (repo de 2,4 GB) y contexto de 32K, lo que lo convierte en una opcion viable para inferencia local en portatiles y equipos de sobremesa Mac con memoria unificada, asi como para prototipado rapido.

La cuantizacion reporta una fidelidad muy alta frente al modelo BF16 de referencia: KL media de 0,00047 y acuerdo top-1 del 98,96 % en datos de chat y WikiText-2 evaluados en float32, lo que situa a esta variante muy cerca del modelo original en calidad numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (puerto MLX `aion_instruct.py`, licencia MIT) |
| Parametros totales | 2,3 B (segun nombre del modelo y del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de compatibilidad de hardware) |
| Tipos de cuantizacion | 8-bit MLX (`mlx` / safetensors cuantizados) |
| Idiomas soportados | Ingles, aleman, espanol, portugues, italiano, frances, chino y japones |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo base es Aion-1.0-Instruct-2.3B de Microsoft, un transformer decoder-only ajustado para instrucciones y uso conversacional. La variante publicada por Xylolabs es una cuantizacion 8-bit en MLX que mantiene la misma arquitectura del base, acompana los pesos de un archivo Python (`aion_instruct.py`) con la implementacion del modelo en MLX, y requiere cargar con `--trust-remote-code` en `mlx-lm` 0.32.2 o version equivalente.

No se dispone de datos en la model card sobre tokens de entrenamiento, composicion del dataset del modelo base ni si hubo RLHF o DPO. La informacion disponible se centra en la cuantizacion: los pesos se han convertido mediante un pipeline de Xylolabs (repo `tensix-bfp-gptq`) y la evaluacion de fidelidad frente a BF16 en float32 arroja KL media 0.00047 y top-1 98.96 %. La variante 4-bit del mismo autor reporta 0.01738 y 94.17 %, lo que confirma el compromiso tamano-calidad del formato 8-bit.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Chat estructurado con rol de sistema/usuario/asistente (formato `chat` en la model card).
- Capacidades multilingues en ocho idiomas: en, de, es, pt, it, fr, zh y ja.
- Contexto de hasta 32K tokens para conversaciones y documentos largos.
- Inferencia local optimizada para Apple Silicon mediante MLX.
- Integracion con `mlx-lm` (pip `mlx-lm==0.32.2`) mediante CLI y API.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes de chat locales en Mac: el modelo puede ejecutarse en portatiles y equipos con 36 GB o mas de memoria unificada, con contexto de 32K tokens y sin salida a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Atencion al cliente automatizada: conversaciones multi-turno largas con rol de sistema encaja con formato instruct y 32K de contexto, cubriendo casos en espanol, portugues, frances, aleman o italiano con un unico modelo.
- Generacion de texto de marketing en varios idiomas: para equipos editoriales que trabajan en varios idiomas europeos y necesitan drafts consistentes con una licencia MIT.
- Procesado de documentos y resumen en local: el contexto de 32K permite ingerir articulos tecnicos completos o clausulas legales y obtener resumenes o reescrituras sin enviar datos fuera del equipo.
- Prototipado rapido con `mlx-lm`: los desarrolladores pueden lanzar y ejecutar inferencias con un pip install y un comando CLI, lo que acelera experimentos de evaluacion frente a configuraciones server-side.
- Educacion y desarrollo de chatbots academicos: la combinacion de tamano moderado, licencia MIT y ejecucion en CPU/GPU unificada Apple facilita el uso en laboratorios y aulas sin acceso a GPU dedicada.
- Test de regresion de cuantizacion: la disponibilidad de metricas KL y top-1 frente a BF16 permite utilizarlo como caso de estudio para validar pipelines de cuantizacion propios.
- Evaluacion de calidad bilingue es/en (o multilingue) en demostraciones academicas: el conjunto de ocho idiomas declarados cubre los principales idiomas de trabajo en investigacion y docencia.

## Benchmarks y rendimiento

Metrica de fidelidad frente a BF16 en float32 sobre chat y WikiText-2:

| Variante | Tamano | KL media (texto mixto) | Top-1 acuerdo |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,43 GB | 0,00047 | 98,96 % |
| Xylolabs MLX 4-bit | 1,64 GB | 0,01738 | 94,17 % |

No se han publicado resultados de benchmarks de calidad downstream (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Mac con Apple Silicon y memoria unificada: la model card recomienda 36 GB o mas (Mac Studio M5 Max, MacBook Pro 14 M5 Max). En equipos con 48, 64, 96, 128, 256 y 512 GB de memoria unificada tambien se indica el mismo archivo de 2,43 GB y contexto de 32K.
- VRAM compatible: al ser MLX, no se usa CUDA; el modelo cargara en memoria unificada Apple. No se indican requisitos para GPU NVIDIA en la informacion disponible.
- GPU de consumidor en NVIDIA: no disponible (el artefacto es MLX, no soporta CUDA tal cual; para NVIDIA habria que usar los pesos originales/safetensors del modelo base y un runner como vLLM o llama.cpp).
- Despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code`; CLI `mlx_lm.generate`. Opciones adicionales como vLLM, TGI, llama.cpp u Ollama no se mencionan para este formato MLX y no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponible (no se aportan cifras medidas en la model card).
- Tamano en disco: 2,4 GB de repo, suficiente para equipos con almacenamiento SSD consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-MLX-8bit (este) | 2,3 B | 32K | MIT | MLX (Apple Silicon) |
| Aion-1.0-Instruct-2.3B-MLX-4bit (Xylolabs) | 2,3 B | 32K | MIT | MLX, 1,64 GB, KL 0,01738 |
| Modelo base microsoft/Aion-1.0-Instruct-2.3B | 2,3 B | no disponible | no disponible | safetensors originales |
| Llama-3.2-3B-Instruct (referencia del sector) | 3,2 B | 128K | Meta Llama License | ampliamente disponible |

La variante 4-bit de Xylolabs es la comparacion directa: reduce el repo a 1,64 GB a cambio de perder fidelidad (KL 0,01738 frente a 0,00047). Frente a otros modelos de ~3 B del sector (Llama-3.2-3B-Instruct), la ventaja de este es la licencia MIT y el soporte MLX nativo; no hay datos publicados de comparacion de calidad downstream en la informacion disponible.

## Limitaciones y advertencias

- Limitada a Apple Silicon: al estar cuantizado en MLX, no se carga en GPUs NVIDIA, entornos CUDA, ni en motores habituales como vLLM o TGI sin re-cuantizar desde el modelo base.
- Requiere `--trust-remote-code` y `mlx-lm` en version concreta (0.32.2): ejecutar codigo remoto del repo es un riesgo de seguridad que debe evaluarse en entornos cerrados.
- No hay benchmarks downstream publicados en la informacion disponible (MMLU, HumanEval, GSM8K): la calidad conversacional debe validarse con evaluacion propia.
- El modelo base es de 2,3 B parametros: la capacidad de razonamiento complejo, codigo o matematicas avanzadas sera menor que en modelos de decenas de miles de millones; no se puede asumir tool calling ni agentes multi-paso.
- El idioma principal de la model card es ingles y la evidencia de calidad en es/de/fr/it/pt/zh/ja no se cuantifica: cabe esperar degradacion en idiomas distintos del ingles.
- Riesgo de alucinacion como todo LLM sin datos de entrenamiento ni alineacion detallados; no hay informacion sobre RLHF/DPO del modelo base.
- La ficha cita requisitos de memoria (36 GB unificada en Mac M5 Max) porque los ejemplos de la model card son para una familia concreta; no se corrige con una estimacion alternativa en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Variante 4-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-mlx-8bit/
- mlx-lm (repositorio): https://github.com/ml-explore/mlx-lm
- Repo de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit/resolve/main/accuracy-top1-dark.png
