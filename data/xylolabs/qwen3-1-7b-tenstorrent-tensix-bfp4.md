# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3-1.7B de Alibaba Qwen, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y la libreria ttnn. El modelo conserva la arquitectura y los pesos del original, pero aplica formatos de coma flotante por bloques (block floating point) propietarios del hardware Tensix: bfloat4_b en las matrices gate y up del MLP, y bfloat8_b en atencion y en la proyeccion down del MLP, manteniendo el resto de tensores en bf16.

La relevancia de esta ficha es doble. Por un lado, demuestra una ruta de cuantizacion agresiva (4 bits por bloque) sobre un modelo pequeno de la familia Qwen3, con una divergencia medida de 0,04263 de KL medio frente a BF16 sobre 16.240 posiciones de texto en ingles y coreano. Por otro, ejemplifica el ecosistema emergente de pesos empaquetados para hardware no-GPU, en este caso las tarjetas Tensix de Tenstorrent, que compiten en el segmento de inferencia de bajo consumo.

El repositorio incluye dos variantes (bfp4 y bfp8), scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) y un indice de pesos compatible con transformers. El modelo base Qwen3-1.7B incorpora modo de razonamiento con etiquetas think, soporte multilingue y una ventana de contexto amplia, aunque la model card de esta cuantizacion no detalla esos parametros y deben consultarse en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado con block floating point para Tensix |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en esta model card (consultar Qwen3-1.7B) |
| Tipos de cuantizacion | bfloat4_b (MLP gate/up), bfloat8_b (atencion y MLP down), bf16 en el resto; variante bfp8 completa |
| Idiomas soportados | en, ko (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index.json y quant4.json para el mapeo de formatos) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer decoder-only denso de la familia Qwen3, entrenado por el equipo Qwen de Alibaba y documentado en el informe tecnico arXiv:2505.09388. Esta version no reentrena el modelo: parte de los pesos originales y aplica una cuantizacion post-entrenamiento orientada al hardware Tensix. La innovacion principal es el uso de block floating point, un formato en el que un bloque de valores comparte un exponente comun y cada elemento almacena una mantisa corta, lo que encaja con las unidades de computo matricial de Tensix.

La variante bfp4 asigna bfloat4_b a las matrices gate y up del MLP (las de mayor volumen de parametros) y bfloat8_b a la atencion y a la proyeccion down, dejando el resto en bf16. La variante bfp8 aplica bfloat8_b a toda la atencion y el MLP. El repositorio incluye un fichero `quant4.json` que describe el formato por capa y scripts para empaquetar y verificar la ida y vuelta de los valores empaquetados contra torch. No se documentan en la model card detalles sobre datos de entrenamiento, RLHF o DPO, ya que corresponden al modelo base y no a esta cuantizacion.

## Capacidades

- Generacion de texto autoregresiva con la plantilla de chat de Qwen3 (`apply_chat_template`).
- Modo de razonamiento por defecto: el modelo escribe un bloque de etiquetas think antes de la respuesta, igual que el base.
- Razonamiento multi-paso y matematicas, heredado de Qwen3-1.7B.
- Generacion de codigo (capacidad del base, no reevaluada en esta cuantizacion).
- Soporte multilingue limitado en los metadatos a ingles y coreano; el base Qwen3 cubre mas idiomas, pero esta ficha no lo certifica.
- Inferencia sobre hardware Tenstorrent Tensix mediante ttnn, ademas de ejecucion estandar en transformers con bfloat16.
- No se documenta tool calling, function calling ni capacidades de vision en esta model card.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el formato bfp4/bfp8 esta pensado para cargarse directamente en tarjetas Tensix mediante ttnn, lo que permite servir el modelo en hardware de bajo consumo sin GPU NVIDIA.
- Prototipado de pipelines de razonamiento: al conservar el modo think del base, sirve para experimentar con cadenas de razonamiento en un modelo de 2.000 millones de parametros que cabe en memoria de un solo dispositivo.
- Evaluacion de cuantizacion block floating point: investigadores pueden comparar la divergencia KL (0,04263 en bfp4 frente a BF16) con otras tecnicas de cuantizacion sobre el mismo modelo.
- Generacion de texto en ingles y coreano: el repo declara soporte para ambos idiomas y la evaluacion KL se hizo sobre WikiText-2 y Wikipedia en coreano, por lo que es adecuado para tareas de resumen o generacion en esos idiomas.
- Educacion y experimentacion con hardware alternativo: permite a desarrolladores probar el stack tt-metal sin necesidad de un modelo grande.
- Base para fine-tuning ligero: al estar en safetensors y con licencia Apache 2.0, se puede adaptar con LoRA sobre el modelo original y volver a cuantizar para Tensix.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formatos | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en MLP gate/up; bfloat8_b en atencion y MLP down; resto bf16 | 1,768 | 0,04263 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP; resto bf16 | 2,120 | 0,0016 |

La KL de bfp4 se calculo sobre 16.240 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 6,9 GB e incluye ambas variantes; la carpeta bfp4 empaquetada ocupa 1,768 GB y la bfp8 2,120 GB. En ejecucion con transformers en bfloat16 se necesita aproximadamente el tamano del modelo base (unos 4 GB de pesos mas overhead de activaciones).
- GPU recomendadas para la ruta transformers: cualquier GPU con al menos 8 GB de VRAM (RTX 3060/4060, RTX 4090, A100, H100). Cabe en GPUs de consumo.
- Aceleradores objetivo: tarjetas Tenstorrent Tensix con soporte tt-metal y ttnn; el repo incluye scripts de empaquetado y verificacion para ese hardware.
- Opciones de despliegue: transformers (ruta documentada), ttnn para Tensix. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para estos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-1.7B-Tenstorrent-Tensix-BFP4 | 2.031.739.904 | no disponible | Apache 2.0 | Hugging Face | Cuantizacion bfp4/bfp8 para Tensix |
| Qwen/Qwen3-1.7B | ~1,7 B (2,03 B reales) | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base en bf16 |
| Otras cuantizaciones de Qwen3-1.7B (GPTQ, AWQ, GGUF) | mismo tamano | segun variante | Apache 2.0 | Hugging Face | Orientadas a GPU y CPU, no a Tensix |

No se dispone de datos de rendimiento comparativo en tareas entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion bfp4 introduce una divergencia medible (KL 0,04263) frente a BF16; puede degradar tareas sensibles a precision como matematicas o codigo.
- Los formatos bfloat4_b y bfloat8_b son especificos de Tensix; fuera de ese hardware hay que usar la ruta transformers en bfloat16 o reconvertir los pesos.
- La model card solo declara ingles y coreano; el rendimiento en castellano no esta verificado en esta variante.
- Riesgo de alucinacion inherente al modelo base de 1,7 B, mayor que en modelos de mayor tamano.
- El modo de razonamiento por defecto genera bloques think que consumen tokens y aumentan la latencia; conviene desactivarlo o limitarlo en produccion.
- No se documentan sesgos especificos de esta cuantizacion; deben asumirse los del modelo base Qwen3.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE por los cambios introducidos por Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
