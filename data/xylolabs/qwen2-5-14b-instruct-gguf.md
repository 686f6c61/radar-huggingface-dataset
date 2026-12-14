# Xylolabs/Qwen2.5-14B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen2.5-14B-Instruct, publicado por Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversion y cuantizacion de los pesos originales en BF16 de Qwen para su uso con llama.cpp y otros runners compatibles con GGUF. El modelo base, desarrollado por Alibaba Qwen, es un transformer decoder-only denso de 14.770.033.664 parametros (aproximadamente 14,8 mil millones) orientado a generacion de texto conversacional e instrucciones.

La relevancia de esta publicacion radica en que ofrece un abanico amplio de niveles de cuantizacion (desde IQ1_S de 3,608 GB hasta Q8_0 de 15,695 GB), lo que permite ejecutar un modelo de 14B en hardware muy diverso, desde GPUs de consumo con 12-16 GB de VRAM hasta aceleradores de datacenter. Ademas, el autor publica metricas de divergencia KL y top-1 frente a los pesos de referencia BF16, algo poco habitual en repositorios de cuantizacion, lo que facilita evaluar el coste de precision de cada archivo.

La model card declara soporte de ingles y coreano, licencia Apache 2.0 y compatibilidad con endpoints. El repositorio ocupa 132,1 GB en total e incluye 18 archivos GGUF con distintos metodos (Q_K, IQ y Q8_0), generados con imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 14.770.033.664 (aproximadamente 14,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2.5-14B-Instruct: un transformer decoder-only denso con atencion por causalidad estandar, sin mezcla de expertos. Esta publicacion no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO); esos detalles pertenecen a la model card de Qwen/Qwen2.5-14B-Instruct, a la que el autor remite para citacion. Los pesos de referencia utilizados para la conversion eran BF16.

La innovacion tecnica de esta ficha es el proceso de cuantizacion: el autor genera los archivos GGUF con imatrix (importance matrix) y publica metricas de fidelidad frente a BF16, medidas como divergencia KL y precision top-1 sobre WikiText-2 y un conjunto held-out. Para Q4_K_M reporta una KL de 0,057313 y top-1 del 91,118% en WikiText-2, y una KL de 0,021913 con top-1 del 93,549% en held-out. Los archivos por debajo de 4,5 bits por peso (marcados con asterisco) estan pensados para entornos con memoria limitada y no se recomiendan cuando la precision es critica. El autor indica que los archivos marcados como "pending" tienen tipos de tensor ajustados al tamano de una cuantizacion publica equivalente.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instruct.
- Razonamiento y respuesta a instrucciones complejas heredadas del modelo base Qwen2.5-14B-Instruct.
- Generacion de codigo y matematicas (capacidades del modelo base; no se detallan en esta model card).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidades multilingues limitadas segun metadatos a ingles y coreano.
- No se documentan en esta ficha capacidades de vision, audio, tool calling ni modo thinking; deben verificarse en la model card del modelo base.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: con el archivo Q4_K_M (8,988 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K, lo que permite asistentes locales sin depender de la nube.
- Prototipado rapido de aplicaciones conversacionales: usar llama.cpp con `llama-cli -m Qwen2.5-14B-Instruct-Q4_K_M.gguf --jinja` para validar prompts y plantillas de chat antes de pasar a produccion.
- Inferencia en equipos con memoria unificada: la model card contempla Mac Studio M5 Max/Ultra y DGX Spark con 128 GB o mas, donde el modelo corre integramente en memoria unificada.
- Evaluacion de cuantizaciones: investigadores pueden comparar la divergencia KL y el top-1 de cada archivo (publicados en BENCHMARKS.md) para elegir el punto de equilibrio entre tamano y fidelidad en su dominio.
- Generacion de texto en lote con restricciones de memoria: los archivos IQ2/IQ3 (entre 3,6 y 7,3 GB) permiten ejecutar el modelo en GPUs de 8-12 GB, aceptando una perdida de precision mayor.
- Servicio de generacion de texto autoalojado: al ser GGUF y Apache 2.0, puede integrarse en backends basados en llama.cpp para APIs internas de texto sin coste de licencia.
- Traduccion y asistencia en ingles-coreano: el modelo declara soporte de ambos idiomas, adecuado para tareas bilingues acotadas.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16 para el archivo Q4_K_M. No se incluyen resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad.

| Metrica | Conjunto | Q4_K_M (Xylolabs) |
|---|---|---|
| Divergencia KL | WikiText-2 | 0,057313 |
| Top-1 | WikiText-2 | 91,118% |
| Divergencia KL | Held-out | 0,021913 |
| Top-1 | Held-out | 93,549% |

El autor indica que la comparacion completa con cuantizaciones rivales esta en BENCHMARKS.md, pero esos datos no se incluyen en la informacion proporcionada. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas el espacio para KV cache. Q4_K_M ocupa 8,988 GB; Q8_0, 15,695 GB; IQ1_S, 3,608 GB.
- GPU recomendadas segun la model card: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, RTX PRO 6000 Blackwell, B200, B300.
- Cabe en GPU de consumo: si. Q4_K_M en RTX 4090/3090 (24 GB) y RTX 5090 (32 GB); los archivos IQ2/IQ3 permiten bajar a GPUs de 8-12 GB con menor fidelidad.
- Memoria unificada: Mac Studio M5 Max/Ultra (128-512 GB) y DGX Spark (128 GB) listados como compatibles.
- Opciones de despliegue: llama.cpp (version indicada en la model card o posterior); el tag `endpoints_compatible` sugiere compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-GGUF | 14,8B | 32K | GGUF (18 cuantizaciones) | Apache 2.0 | Cuantizacion con metricas KL publicadas |
| Qwen/Qwen2.5-14B-Instruct | 14,8B | 32K (segun modelo base) | safetensors (BF16) | Apache 2.0 | Modelo original de referencia |
| Otras cuantizaciones GGUF de Qwen2.5-14B-Instruct | 14,8B | 32K | GGUF | Apache 2.0 | El autor las usa como referencia de tamano; datos no incluidos en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce perdida de precision respecto a BF16; los archivos por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3) estan pensados para memoria limitada y pueden degradar la calidad de forma notable.
- Los archivos marcados como "pending" tienen tipos de tensor ajustados al tamano de cuantizaciones publicas equivalentes, no necesariamente optimizados de forma independiente.
- Riesgo de alucinacion inherente al modelo base; no se documenta mitigacion especifica en esta ficha.
- Sesgos: no se documentan en la model card; deben consultarse en la del modelo base Qwen2.5-14B-Instruct.
- Idiomas: los metadatos solo declaran ingles y coreano, aunque el modelo base Qwen2.5 suele cubrir mas idiomas; conviene verificar el rendimiento en castellano antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y citar la release original de Qwen2.5 14B Instruct.
- No se documentan capacidades de tool calling, agentes ni modo thinking en esta ficha; verificar en la model card del modelo base antes de disenar pipelines que dependan de ellas.
- El repositorio ocupa 132,1 GB, por lo que la descarga completa requiere espacio de almacenamiento considerable; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- BENCHMARKS.md (comparativa completa de cuantizaciones): https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF/blob/main/BENCHMARKS.md
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
