# Xylolabs/clairic-flash-GGUF

## Resumen

Clairic Flash GGUF es la version cuantizada en formato GGUF del modelo Cloudflare/clairic-flash, un modelo multimodal de 9.000 millones de parametros (8.953.803.264 segun metadatos del Hub) afinado a partir de Qwen/Qwen3.5-9B para extraccion estructurada de informacion. La conversion y cuantizacion la realiza Xylolabs, que distribuye pesos listos para llama.cpp con el codificador de vision integrado.

El modelo resuelve el problema de extraer datos estructurados (JSON conforme a esquema) a partir de entradas de imagen y texto, con soporte de `response_format` con `json_schema` en llama-server. Es relevante ahora porque ofrece 18 niveles de cuantizacion desde IQ1_S (2,45 GB) hasta Q8_0 (9,53 GB), con metricas publicadas de divergencia KL y acuerdo top-1 frente a BF16, lo que permite ajustar la precision al presupuesto de memoria del host.

La ficha se centra en la version GGUF; los detalles de arquitectura interna y datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen/Qwen3.5-9B, afinado para extraccion estructurada) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con sidecar imatrix `clairic-flash.imatrix.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Cloudflare/clairic-flash. Se sabe que es un ajuste fino de Qwen/Qwen3.5-9B orientado a extraccion estructurada de informacion y que soporta entrada image-text-to-text con codificador de vision. El paquete GGUF incluye el codificador de vision para su uso en llama.cpp.

Respecto al proceso de cuantizacion, Xylolabs convierte los pesos BF16 a GGUF y aplica cuantizacion con imatrix (sidecar `clairic-flash.imatrix.gguf`, 8,8 MB). Las metricas de fidelidad frente a BF16 se evaluan en WikiText-2 (80 x 512) y texto reservado (40 x 512) con llama.cpp e4b620af y `-ngl 99`. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Extraccion de informacion estructurada: generacion de JSON conforme a esquema mediante `response_format` con `json_schema` en llama-server o `--json-schema` en llama-cli.
- Entrada multimodal image-text-to-text con codificador de vision en el paquete GGUF.
- Conversacion multi-turno (tag `conversational`).
- Modo de razonamiento controlable: la plantilla admite `enable_thinking` como parametro de plantilla de chat (las etiquetas think pueden desactivarse).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Uso con llama.cpp (se requiere e4b620af o posterior).

No se ha publicado informacion sobre soporte de tool calling, capacidades multilingues ni otras capacidades especificas del modelo base.

## Casos de uso

- Extraccion de campos de facturas y recibos en imagen: el modelo recibe la imagen y un esquema JSON, y devuelve los campos estructurados; la version Q4_K_M (5,69 GB) cabe en GPU de 8-12 GB para procesar lotes.
- Digitalizacion de formularios escaneados: con `--json-schema` en llama-cli se procesan documentos por lotes y se obtiene salida validada contra esquema.
- Procesamiento de tickets en atencion al cliente: la ventana de 32K tokens permite incluir contexto historico junto con la imagen adjunta.
- Pipelines de enriquecimiento de datos: integracion en servicio llama-server con `response_format` json_schema para alimentar bases de datos relacionales directamente.
- Clasificacion y etiquetado multimodal: usar salidas JSON restringidas para categorizar imagenes y texto combinados en tareas de etiquetado supervisado.
- Despliegue en hosts con memoria limitada: las variantes de 2,86-4,69 GB (IQ2_XXS a Q3_K_M) permiten ejecutar el modelo en equipos sin GPU dedicada, asumiendo una perdida de fidelidad documentada (KL media de 0,08 a 0,58).

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas por el autor (WikiText-2 80 x 512 y texto reservado 40 x 512, llama.cpp e4b620af, `-ngl 99`). Se omiten las cuantizaciones IQ1 por baja fidelidad (top-1 inferior al 55 %).

| Cuantizacion | Tamano | KL WikiText-2 | KL reservado | KL media | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0039 | 0,0014 | 0,0026 | 98,21 % |
| Q6_K | 7,37 GB | 0,0060 | 0,0029 | 0,0045 | 97,31 % |
| Q5_K_M | 6,50 GB | 0,0110 | 0,0064 | 0,0087 | 96,22 % |
| Q4_K_M | 5,69 GB | 0,0169 | 0,0143 | 0,0156 | 94,59 % |
| IQ4_NL | 5,42 GB | 0,0383 | 0,0324 | 0,0353 | 92,10 % |
| Q4_K_S | 5,37 GB | 0,0256 | 0,0246 | 0,0251 | 93,06 % |
| IQ4_XS | 5,27 GB | 0,0310 | 0,0281 | 0,0296 | 92,54 % |
| Q3_K_M | 4,69 GB | 0,0822 | 0,0852 | 0,0837 | 87,26 % |
| IQ3_M | 4,48 GB | 0,1017 | 0,0822 | 0,0919 | 87,32 % |
| IQ3_S | 4,37 GB | 0,1525 | 0,1121 | 0,1323 | 84,81 % |
| Q2_K | 3,93 GB | 0,1057 | 0,0994 | 0,1025 | 86,09 % |
| IQ2_M | 3,41 GB | 0,2422 | 0,3148 | 0,2785 | 76,54 % |

Las cuantizaciones IQ1_M e IQ1_S se excluyen de la tabla por su baja fidelidad (top-1 de 54,56 % y 46,27 %); los datos completos estan en BENCHMARKS.md y accuracy-by-size.csv del repositorio. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Q8_0 (9,53 GB) cabe en una GPU de 16 GB con contexto de 32K, segun el autor.
- Q4_K_M (5,69 GB) es el punto de equilibrio recomendado por el autor en el ejemplo de arranque; cabe en GPU consumer de 8-12 GB en funcion del contexto.
- Variantes de 2,86-4,69 GB (IQ2_XXS a Q3_K_M) permiten ejecucion en hosts con poca memoria o sin GPU, con fidelidad reducida.
- Despliegue: llama.cpp (llama-server, llama-cli) con `-ngl 99`; el autor recomienda la revision e4b620af o posterior.
- No se dispone de datos sobre latencia o throughput estimados.

## Comparativa con modelos similares

No se dispone de modelos comparables evaluados en la informacion proporcionada. La model card referencia a Qwen/Qwen3.5-9B como base del ajuste fino, pero no hay resultados de comparacion publicados en los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/clairic-flash-GGUF | 8.953.803.264 | 32K (configuracion) | Apache 2.0 | Hugging Face (GGUF) |
| Cloudflare/clairic-flash | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- La fidelidad decae de forma marcada por debajo de 4,5 bits por peso: IQ2_M presenta KL media de 0,2785 y top-1 de 76,54 %; las variantes IQ1 son practicamente inservibles (top-1 de 46 % o inferior).
- El autor marca las cuantizaciones por debajo de 4,5 bits por peso (`*` en la tabla original) como indicadas solo para hosts con memoria limitada.
- No hay informacion sobre idiomas soportados; no debe asumirse cobertura multilingue.
- No hay informacion sobre sesgos del modelo base, riesgo de alucinacion ni validacion en produccion.
- Se requiere llama.cpp e4b620af o posterior; versiones anteriores pueden no cargar correctamente el modelo o la plantilla.
- La salida JSON conforme a esquema depende de que se pase correctamente `response_format` con `json_schema` (o `--json-schema`); sin ello, no hay garantia de conformidad estructural.
- La licencia Apache 2.0 del paquete GGUF se hereda del modelo base; conviene revisar LICENSE del repositorio para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Base del ajuste fino (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/clairic-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks detallados (en el repo): BENCHMARKS.md y accuracy-by-size.csv
- Licencia (en el repo): LICENSE
