# Xylolabs/gemma-4-E2B-MLX-4bit

## Resumen

Xylolabs/gemma-4-E2B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Google Gemma 4 E2B, la variante pequena de la familia Gemma 4 de Google DeepMind. El paquete reduce el peso de los originales BF16 (4.918 GB) a 3.160 GB, lo que permite ejecutar inferencia en Apple Silicon mediante la libreria `mlx-lm` con una fidelidad respecto al modelo original de un 92.6% de coincidencia Top-1 en WikiText-2, chat y texto reservado.

El modelo base es texto e imagen de entrada con generacion de texto (aunque esta cuantizacion es solo de texto), con ventana de contexto de 128K tokens en los modelos pequenos de la familia, soporte multilingue en mas de 140 idiomas y modo de razonamiento configurable. La relevancia actual reside en que permite desplegar localmente, en portatiles y dispositivos con memoria unificada, un modelo de la generacion frontiers de Google con apenas 3.2 GB de huella en disco, algo hasta ahora imposible en el rango E2B.

Esta ficha cubre exclusivamente la derivacion cuantizada de Xylolabs; los datos tecnicos del modelo base se extraen de la model card publicada por Google DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: atencion local de ventana deslizante intercalada con atencion global completa; ultima capa siempre global. Variante E2B del modelo base (arquitectura exacta del config no disponible) |
| Parametros totales | no disponible (la model card no publica el recuento numerico) |
| Parametros activos | no aplica en la variante E2B (no es MoE; las variantes MoE son 26B A4B y similares de la familia) |
| Longitud de contexto | 128 000 tokens (ventana de los modelos pequenos de Gemma 4) |
| Tipos de cuantizacion | 4 bits (menos de 4.5 bpw, segun la model card); existentes tambien 3, 6 y 8 bits distribuidas por el mismo autor |
| Idiomas soportados | Mas de 140 idiomas segun el modelo base; la model card de esta cuantizacion no lista idiomas especificos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato MLX, empaquetado para `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B forma parte de la familia Gemma 4 de Google DeepMind, compuesta por cinco tamanos distintos (E2B, E4B, 12B, 26B A4B y 31B) con arquitecturas densas y Mixture-of-Experts. Los modelos pequenos estan disenados para ejecucion local en portatiles y dispositivos moviles, con 128K tokens de contexto (256K en los medianos). La familia incorpora atencion hibrida con ventana deslizante y atencion global intercalada, lo que reduce la huella de memoria manteniendo acceso global en la ultima capa. Todos los modelos incorporan modos de razonamiento configurables, soporte nativo del rol `system` en el prompt y capacidades de funcion-calling.

Los datos del proceso de entrenamiento de Gemma 4 E2B (numero de tokens, composicion del dataset, uso de RLHF o DPO, innovaciones de decodificacion) no aparecen en la informacion proporcionada. El informe tecnico de la familia esta referenciado en la model card como arXiv:2607.02770. La cuantizacion de Xylolabs ha sido evaluada midiendo la divergencia KL frente a BF16 en WikiText-2, conversacion y texto reservado, con resultados de 0.0269, 0.0268 y 0.0279 respectivamente para esta variante de 4 bits.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Codigo y tareas de programacion, con mejoras destacadas segun Google en los benchmarks de animeacion de la familia.
- Soporte nativo de tool calling y function calling.
- Capacidad para agentes autonomos y razonamiento de multiples pasos.
- Soporte multilingue en mas de 140 idiomas.
- En el modelo base: vision (texto e imagen) y audio en las variantes E2B/E4B/12B. Esta cuantizacion concreta es **solo texto**, segun la model card de Xylolabs.
- Soporte nativo de prompts con rol `system`.

## Casos de uso

- **Asistencia local en portatil Apple Silicon**: gracias a sus 3.160 GB de peso, el modelo cabe en cualquier Mac con 8 GB de memoria unificada y se puede lanzar con `mlx_lm.generate`, permitiendo chat offline sin conexion ni GPU dedicada.
- **Generacion de codigo en editor**: el soporte nativo de tool calling y el prompt de sistema permiten integrarlo como asistente de programacion en IDEs sobre macOS, con latencia baja por la ventana local de 128K y la decodificacion optimizada de MLX.
- **Agentes automatizados**: el modelo base soporta razonamiento multi-paso y llamadas a herramientas, por lo que esta cuantizacion puede ejecutar flujos de automatizacion (scraping, resumen de correos, cambio de archivos) en un portatil sin servidor remoto.
- **Procesamiento de documentos largos**: con 128K tokens de contexto, se puede resumir, clasificar o extraer informacion de informes extensos o contratos cargados localmente sin enviar datos a un servicio externo.
- **Evaluacion e investigacion en entornos sin GPU**: la fidelidad Top-1 del 92.6% respecto a BF16 convierte esta variante en opcion viable para pruebas rapidas de prompts y estudios comparativos de calidad en hardware modesto.
- **Prototipado de pipelines multilingues**: con soporte de mas de 140 idiomas, se puede usar para traduccion asistida o clasificacion de contenido en idiomas minoritarios antes de pasar a un modelo mayor en produccion.
- **Chat con system prompt estructurado**: el soporte nativo del rol `system` permite definir instrucciones persistentes (persona, restricciones de seguridad, formato de salida) en el propio prompt, util en flujos de atencion al cliente interna.

## Benchmarks y rendimiento

La model card de Xylolabs publica una tabla de fidelidad respecto a BF16 en WikiText-2, chat y texto reservado, junto con la coincidencia Top-1:

| Variante | Tamano (GB) | KL media | KL WikiText-2 | KL chat | KL texto reservado | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2.542 | 0.1766 | 0.1900 | 0.1665 | 0.1732 | 81.0% |
| **Xylolabs MLX 4-bit** | **3.160** | **0.0272** | **0.0269** | **0.0268** | **0.0279** | **92.6%** |
| Xylolabs MLX 6-bit | 3.886 | 0.0046 | 0.0046 | 0.0041 | 0.0051 | 96.5% |
| Xylolabs MLX 8-bit | 4.918 | 0.0025 | 0.0025 | 0.0024 | 0.0027 | 97.6% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Espacio en disco y memoria: 3.160 GB para los pesos MLX 4-bit (3.2 GB de tamano total de repositorio).
- Plataforma recomendada: Apple Silicon con libreria `mlx-lm` (el backend MLX esta disenado para memoria unificada de Apple). No es un formato utilizable directamente en CUDA.
- Cabe en Mac con 8 GB de RAM unificada o superior; para cargas de contexto largo de 128K se recomienda 16 GB o mas.
- GPUs NVIDIA (A100, H100, RTX 4090): no compatible directamente con estos pesos (formato MLX); serien necesarias conversiones a GGUF o safetensors estandar.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor, version 0.32.2 o superior), integracion en aplicaciones macOS mediante el framework MLX. No se soportan vLLM, TGI ni llama.cpp out-of-the-box para estos ficheros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-4bit | no disponible (variante E2B) | 128K | 4-bit (3.16 GB) | Apache 2.0 | Apple Silicon / mlx-lm |
| Xylolabs/gemma-4-E2B-MLX-3bit | no disponible | 128K | 3-bit (2.54 GB) | Apache 2.0 | Apple Silicon / mlx-lm |
| Xylolabs/gemma-4-E2B-MLX-8bit | no disponible | 128K | 8-bit (4.92 GB) | Apache 2.0 | Apple Silicon / mlx-lm |
| google/gemma-4-E2B (modelo base) | no disponible | 128K | BF16 | Apache 2.0 | Multiplataforma |

La diferencia clave entre las variantes de Xylolabs es el compromiso tamano-fidelidad: la 4-bit ocupa un 64% de la 8-bit manteniendo un 95% del Top-1 medio, mientras que la 3-bit pierde casi 12 puntos de Top-1 respecto a la 4-bit.

## Limitaciones y advertencias

- Esta variante es **solo texto**, pese a que el modelo base Gemma 4 E2B soporta imagen y audio: no se preservan las capacidades multimodales.
- Formato exclusivo MLX: no se puede cargar directamente en stacks CUDA (vLLM, TGI, llama.cpp) sin conversion.
- La cuantizacion 4-bit introduce una divergencia KL media de 0.0272 y un 7.4% de tokens no coincidentes respecto a BF16: en tareas sensibles a la precision puede haber degradacion observable.
- El modelo base puede presentar sesgos y alucinaciones propios de un modelo de 2 mil millones de parametros; la cuantizacion agrava marginalmente esta tendencia.
- La licencia Apache 2.0 permite uso comercial, pero el uso del modelo tambien debe cumplir la licencia de Gemma 4 que Google publica en `ai.google.dev/gemma/docs/gemma_4_license`. Conviene revisar configuracion de restricciones de uso.
- La model card no lista idiomas especificos para esta derivacion; los 140 idiomas del modelo base son una referencia, no una garantia para la version cuantizada.
- El recuento de parametros no esta verificado y la model card no lo publica: no se debe inferir tamano o VRAM a partir de las cifras de descargas o likes.
- El modelo no incorpora filtros propios de seguridad; cualquier sistema en produccion debe anadir capas de moderacion.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Modelo base Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico arXiv: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Coleccion Hugging Face de Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
