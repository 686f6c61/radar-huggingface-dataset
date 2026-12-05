# NikitaLazarev/Qwen3.5-0.8B-HTML-SoftMoE

## Resumen

Qwen3.5-0.8B-HTML-SoftMoE es una variante del modelo denso Qwen/Qwen3.5-0.8B (873 millones de parametros) publicada por el usuario NikitaLazarev, que introduce un experto de dominio especializado en autoría HTML (corpus WHATWG/MDN) sin llevar a cabo ningun entrenamiento adicional. La tecnica empleada es el "weight-space steering": se extrae una direccion de dominio mediante escaneo de activaciones (diferencia de medias de estados ocultos entre prompts del dominio y prompts de contraste) y se incrusta en los pesos mediante un parche de rango uno sobre las matrices de salida de un conjunto seleccionado de capas.

El modelo se presenta como un "soft MoE": un router en espacio de embeddings (con margen por coseno) decide si esta variante debe responder en lugar del modelo base cuando la consulta pertenece al dominio HTML. El parche opera en modo `steer` con alpha = 0.2 sobre las capas 15, 16, 17, 18, 20, 21, 22 y 23, y el autor reporta un AUC de 1.0 en la compuerta de escaneo.

Es relevante como ejemplo practico de especializacion sin gradientes: permite obtener un comportamiento de experto de dominio sin reentrenar, con un coste de almacenamiento minimo (2.6 GB de repo) y manteniendo la arquitectura y el pipeline del modelo base (image-text-to-text). No obstante, se trata de un piloto end-to-end con muy poca traccion (124 descargas, 0 likes) y sin datos publicos de evaluacion mas alla del AUC del escaneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con parche de steering de rango uno; variante "soft MoE" con router en espacio de embeddings |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es un MoE disperso real; el termino "soft MoE" se refiere al enrutado entre variantes) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, en repositorio hermano); pesos originales en safetensors |
| Idiomas soportados | no disponible (el dominio del parche es HTML en ingles, segun el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); GGUF Q8_0 en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de 873 millones de parametros con pipeline image-text-to-text. Sobre esa base no se aplica ningun tipo de entrenamiento supervisado, RLHF ni DPO: la especializacion se logra exclusivamente mediante edicion de pesos. El procedimiento, inspirado en Weight-Space Programming (Takeyama et al., MIT CSAIL, 2026) y extendido por el laboratorio Ivanna, consiste en (1) ejecutar un escaneo de activaciones sobre prompts del dominio HTML y prompts de contraste para calcular la direccion de dominio como diferencia de medias de estados ocultos, y (2) aplicar un parche de steering de rango uno sobre las matrices `down_proj`, `o_proj` y `out_proj` de las capas 15, 16, 17, 18, 20, 21, 22 y 23, con intensidad alpha = 0.2.

La innovacion tecnica destacable es que el steering queda incrustado en los pesos (no en hooks de inferencia), por lo que funciona en entornos donde no es posible interceptar activaciones en tiempo de ejecucion. El enrutado se resuelve con un router de embeddings y margen por coseno que selecciona esta variante frente al modelo base para consultas del dominio HTML. El autor reporta un AUC de 1.0 en la compuerta del escaneo, lo que indica separabilidad perfecta entre prompts del dominio y de contraste en el conjunto de evaluacion, aunque no se detalla el tamano ni la composicion de dicho conjunto.

## Capacidades

- Generacion de texto y autoría HTML: el parche refuerza la direccion asociada a marcado HTML, elementos, atributos y formularios segun el corpus WHATWG/MDN.
- Razonamiento y generacion general: hereda las capacidades del modelo base Qwen3.5-0.8B, aunque el parche puede alterar ligeramente el comportamiento fuera del dominio.
- Procesamiento image-text-to-text: mantiene el pipeline multimodal del modelo base.
- Enrutado por dominio: el router en espacio de embeddings decide si responde la variante especializada o el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el dominio del parche esta descrito en ingles.
- Modo thinking, vision o audio especificos: no disponible mas alla del pipeline image-text-to-text heredado.

## Casos de uso

- Generacion de plantillas HTML: el modelo puede producir estructuras de marcado (formularios, tablas, secciones semanticas) alineadas con las convenciones de WHATWG/MDN, aprovechando la direccion de dominio incrustada en los pesos.
- Asistente de documentacion web: util para redactar fragmentos de referencia sobre elementos y atributos HTML, ya que el parche refuerza el vocabulario y los patrones del corpus de referencia.
- Correccion y completado de marcado en editores: integrable como modelo de autocompletado en entornos de edicion donde no se dispone de hooks de inferencia, gracias a que el steering vive en los pesos.
- Prototipado de pipelines de enrutado por dominio: sirve como ejemplo reproducible de router + variante especializada para experimentar con arquitecturas "soft MoE" sin reentrenamiento.
- Investigacion en edicion de pesos: caso de estudio para comparar tecnicas de weight-space steering frente a fine-tuning clasico en tareas de dominio acotado.
- Despliegue ligero en CPU o GPU de gama baja: con 873 millones de parametros y una version GGUF Q8_0, puede ejecutarse en entornos con recursos limitados para tareas de generacion HTML de baja latencia.
- Evaluacion de tecnicas de especializacion sin datos: util para equipos que quieran medir el impacto de parches de rango uno en la calidad de salida dentro y fuera del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion reportado por el autor es el AUC de la compuerta de escaneo (AUC = 1.0), que mide la separabilidad de prompts del dominio frente a prompts de contraste, no la calidad generativa del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en FP16/BF16 para los 873 millones de parametros; alrededor de 1 GB en la cuantizacion GGUF Q8_0.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama mediante el GGUF Q8_0 del repositorio hermano, y servidores compatibles con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-HTML-SoftMoE | 873 M | no disponible | HTML (parche de pesos, sin entrenamiento) | no disponible | Hugging Face (124 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | Generalista multimodal | no disponible | Hugging Face (modelo base) |
| Qwen3.5-0.8B-HTML-SoftMoE-GGUF | 873 M | no disponible | HTML, cuantizado Q8_0 | no disponible | Hugging Face (repositorio hermano) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (especializacion HTML mediante edicion de pesos) en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo piloto con muy poca validacion externa: 124 descargas y 0 likes en el momento de la consulta; no hay evaluaciones independientes publicadas.
- El AUC = 1.0 corresponde unicamente a la compuerta de escaneo, no a la calidad de las respuestas generadas; no debe interpretarse como rendimiento generativo.
- El parche de steering puede degradar el comportamiento fuera del dominio HTML, ya que no hay datos sobre el impacto en tareas generales del modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados; el dominio del parche esta descrito en ingles, por lo que el rendimiento en castellano es incierto.
- Longitud de contexto no documentada; no se puede garantizar el manejo de conversaciones o documentos largos.
- Riesgo de alucinacion inherente a un modelo de 873 millones de parametros, potencialmente amplificado por la especializacion forzada en HTML.
- El termino "soft MoE" no implica un MoE disperso real: es un enrutado entre variantes, lo que puede generar confusion en la seleccion de arquitecturas.
- Al no haber entrenamiento, el modelo no incorpora conocimiento nuevo del dominio; solo reorienta representaciones existentes, lo que limita la profundidad de la especializacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitaLazarev/Qwen3.5-0.8B-HTML-SoftMoE
- Repositorio GGUF Q8_0: https://huggingface.co/NikitaLazarev/Qwen3.5-0.8B-HTML-SoftMoE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ivanna Lab (herramienta de creacion): https://github.com/wiskeone/ivanna-lab
