# Xylolabs/KORMo-Web-11B-MLX-8bit

## Resumen

KORMo-Web-11B-MLX-8bit es una cuantizacion en 8 bits del modelo de lenguaje KORMo-Web-11B (10,76B parametros, decoder estilo Llama) publicada por Xylolabs en formato MLX para su uso con `mlx-lm`. El modelo original pertenece a KORMo-VL y esta orientado a generacion de texto conversacional en coreano e ingles. Esta version elimina el vision tower y el proyector de imagen del modelo base, por lo que solo conserva la torre de lenguaje.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de alta fidelidad (KL de 0,000651 frente a BF16 en WikiText-2, con un 98,74 % de acuerdo top-1) para ejecutar el modelo en hardware Apple Silicon mediante MLX, con un tamano de repositorio de 11,4 GB. La licencia Apache 2.0 declarada en la model card original facilita su uso comercial, aunque conviene verificar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer) |
| Parametros totales | 10,76B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 4-bit de Xylolabs |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8-bit) |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer de estilo Llama con 10,76B parametros, segun indica la model card. Esta version concreta es una conversion de los pesos del modelo de lenguaje a MLX en 8 bits, realizada por Xylolabs, y excluye explicitamente el vision tower y el image projector del modelo KORMo-Web-11B original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es la cuantizacion de alta fidelidad: frente a la referencia BF16, la version 8-bit presenta una divergencia KL de 0,000651 en WikiText-2 con un 98,740 % de acuerdo top-1, 0,001227 de KL en chat con un 98,804 % de top-1, y 0,000587 de KL en texto largo con un 98,900 % de top-1. La variante 4-bit del mismo autor reduce el tamano a 6,56 GB pero degrada notablemente la fidelidad (KL de 0,048 en WikiText-2 y 90,31 % de top-1).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y generacion de codigo: no hay evidencia especifica en la informacion disponible; se asume capacidad generica de un LLM de 10,76B, pero no esta documentada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles segun los metadatos.
- Capacidades de vision: no incluidas en esta conversion (el vision tower y el proyector fueron eliminados).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en coreano e ingles: el modelo puede gestionar conversaciones multi-turno en ambos idiomas, aprovechando su naturaleza conversacional y su entrenamiento orientado a chat; la longitud de contexto no esta documentada, por lo que habria que validar el limite practico antes de desplegarlo.
- Generacion de contenido en coreano: redaccion de textos, resumenes y respuestas en coreano con calidad cercana a BF16 gracias a la fidelidad de la cuantizacion 8-bit (98,74 % de acuerdo top-1).
- Asistentes locales en Apple Silicon: al estar en formato MLX y pesar 11,43 GB, es adecuado para ejecutar un LLM de 10,76B en Macs con memoria unificada suficiente mediante `mlx-lm`, sin depender de GPUs dedicadas.
- Prototipado de aplicaciones conversacionales: la API de `mlx_lm.generate` y `mlx_lm.chat` permite integrar el modelo rapidamente en scripts de prueba y demos locales.
- Evaluacion de cuantizacion: util como referencia para comparar el impacto de 8-bit frente a 4-bit en tareas de chat y texto largo, dado que el autor publica metricas KL y top-1 frente a BF16.
- Traduccion y asistencia bilingue coreano-ingles: el soporte declarado de ambos idiomas permite tareas de traduccion y reescritura entre ellos, aunque no hay benchmarks publicados que cuantifiquen esta capacidad.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit |
|---|---:|---:|
| Tamano | 11,43 GB | 6,56 GB |
| WikiText-2 KL | 0,000651 | 0,048169 |
| WikiText-2 top-1 | 98,740 % | 90,309 % |
| Chat KL | 0,001227 | 0,101587 |
| Chat top-1 | 98,804 % | 90,059 % |
| Texto largo KL | 0,000587 | 0,037632 |
| Texto largo top-1 | 98,900 % | 91,113 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 11,4 GB y la model card indica 11,43 GB para la variante 8-bit; se necesita memoria unificada o VRAM algo superior a esa cifra para cargar los pesos y mantener el contexto.
- GPU recomendadas: al ser formato MLX, el entorno objetivo es Apple Silicon (chips M-series con memoria unificada de 16 GB o mas; 32 GB o mas para mayor comodidad con contexto largo). No esta pensado para GPUs NVIDIA/AMD en su formato actual.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente; no en GPUs de consumo con 8-12 GB de VRAM salvo que se use la variante 4-bit (6,56 GB) o se convierta a otro formato.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KORMo-Web-11B-MLX-8bit | 10,76B | No disponible | KL 0,000651 vs BF16 (WikiText-2) | Apache 2.0 | MLX, 11,43 GB |
| KORMo-Web-11B-MLX-4bit | 10,76B | No disponible | KL 0,048169 vs BF16 (WikiText-2) | Apache 2.0 | MLX, 6,56 GB |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B (LM) + vision tower | No disponible | Referencia BF16 | Apache 2.0 | Formato original, incluye vision |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al estar entrenado principalmente en coreano e ingles, puede presentar sesgos linguisticos y culturales propios de esos datos.
- Riesgo de alucinacion: no evaluado en la model card; como todo LLM de 10,76B sin datos de alineacion documentados, existe riesgo en tareas factuales.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el soporte multilingue se limita a coreano e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base KORMo-VL/KORMo-Web-11B antes de produccion.
- Caveats para produccion: esta version elimina el vision tower y el proyector, por lo que no admite entrada de imagenes; el formato MLX restringe el despliegue a entornos Apple Silicon con `mlx-lm`; la cuantizacion 8-bit introduce una pequena degradacion frente a BF16 (KL de 0,000651 en WikiText-2); no hay benchmarks de tareas publicados que validen su rendimiento en codigo, matematicas o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 4-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
