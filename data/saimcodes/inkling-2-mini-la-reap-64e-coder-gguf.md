# saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF

## Resumen

Inkling-2-Mini-LA-REAP-64E-Coder-GGUF es una distribucion cuantizada en formato GGUF del modelo Thinking Machines Inkling-2-Mini, preparada por el autor independiente Muhammad Saim (saimcodes) para su uso en llama.cpp. Deriva de una version podada y calibrada del modelo base, denominada LA-REAP-64E-Coder, que reduce el numero de expertos activos del MoE original a 64 y aplica cuantizacion de precision mixta consciente de las pasadas ("Loop-Aware") documentada en el preprint arXiv:2612.43567. El paquete incluye ademas un proyector de vision (mmproj-F16) y un borrador de decodificacion especulativa DSpark, lo que permite mantener capacidades multimodales y acelerar la generacion.

El objetivo declarado es ejecutar el modelo integramente en una GPU de 12 GB de VRAM, como una RTX 3060, con menos de 3 GB de RAM de sistema, manteniendo intacta la vision y activando decodificacion especulativa. Segun la model card, el perfil recomendado (IQ4_XS) alcanza unos 54 tok/s de media con DSpark en una RTX 3060 y presenta un pico de 11.199 MiB de VRAM, con adherencia del 100% a esquemas JSON en tool calling. El modelo base tiene 13.836.254.208 parametros segun los metadatos del Hub, y el repositorio ocupa 41,9 GB debido a la inclusion de varias cuantizaciones y archivos complementarios.

La relevancia practica reside en que ofrece un modelo multimodal de tipo MoE en un formato listo para llama-server que cabe en hardware de consumo, algo poco habitual en modelos de este tamano y con soporte de agentes y tool calling. No obstante, el propio autor advierte en la model card de un problema de saliencia de expertos en las capas L6-L23 durante la poda, y recomienda una distribucion alternativa para servir en 12 GB de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con mecanismo de loop-aware compression; multimodal imagen-texto |
| Parametros totales | 13.836.254.208 (metadatos Hub del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (se menciona despliegue con 64K en la model card, sin confirmar longitud maxima oficial) |
| Tipos de cuantizacion | IQ4_XS, LA-Q4_Mix (precision mixta loop-aware), Q4_K_M, Q8_0; borrador DSpark en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors disponibles en el repo base Inkling-2-Mini-LA-REAP-64E-Coder |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con un mecanismo de compresion "loop-aware" que combina dos tecnicas: poda de expertos estratificada por pasadas (pass-stratified expert pruning, REAP) y destilacion diferenciable de escalas por bloque hacia GGUF ancladas en L2 (LA-Q4_Mix). El modelo base, Thinking Machines Inkling-2-Mini, incorpora un esquema de ejecucion en bucle (looping) sobre las capas MoE. Los datos de entrenamiento del modelo base original no se detallan en la informacion proporcionada; la model card se centra en el proceso de poda y cuantizacion posterior.

La calibracion de la cuantizacion usa una matriz de importancia ponderada por codigo (imatrix.gguf con 392 entradas), lo que sugiere calibracion orientada a tareas de programacion. Para la decodificacion se incluye un borrador DSpark (Q8_0) que actua como modelo draft en decodificacion especulativa de tipo draft-dspark. El autor publica en la model card una correccion relevante: una comprobacion posterior de los perfiles de saliencia detecto contribuciones de expertos no finitas en las capas L6-L23, lo que provoco que las capas L16-L23 de 64E-Coder conservaran los expertos 0-63 en orden de indice. El paper excluye las afirmaciones derivadas de ese perfil (el cliff de MMLU-Pro al 25% de poda y la comparacion de calibracion de dominio), y el autor recomienda para 12 GB la distribucion Inkling-2-Mini-LA-Quant-GGUF con los 128 expertos intactos.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno (etiqueta pipeline image-text-to-text, tags conversational).
- Programacion y edicion de codigo: el sufijo Coder y la imatrix ponderada por codigo apuntan a especializacion en tareas de codigo; la model card reporta 61,87 tok/s en edicion de codigo en RTX 3060.
- Tool calling y function calling con adherencia 100% a json_schema segun la model card.
- Agentes multi-paso y de terminal: la model card describe un especialista de agentes de terminal y reporta 5/5 en un benchmark de Playwright 1280x800 SoM con 2,89 s por paso.
- Capacidades multimodales de vision conservadas mediante el proyector mmproj-F16.gguf.
- Decodificacion especulativa nativa con el borrador DSpark incluido en el repositorio.
- Idiomas concretos no disponibles en la informacion proporcionada.
- Modo thinking: no se describe uso explicito de etiquetas think en la model card; no disponible.

## Casos de uso

- Asistente de edicion de codigo en portatil o estacion con GPU de 12 GB: con IQ4_XS, el modelo completa ediciones con 61,87 tok/s de media y un pico de 11,2 GB de VRAM, por lo que es adecuado para flujos locales de autocompletado o refactorizacion.
- Agente de terminal autonomo: la model card reporta 100% de adherencia a esquemas JSON y 5/5 en tareas Playwright; el modelo puede integrarse en pipelines que ejecutan comandos y validan salida en pasos cortos con 2,89 s por paso.
- Automatizacion de navegador con vision (SoM, screenshot 1280x800): el proyector milproj-F16 permite alimentar capturas de pantalla junto con instrucciones para localizar y actuar sobre elementos.
- Asistente multimodal de soporte tecnico sobre documentacion e imagenes: el pipeline image-text-to-text y la ventana de contexto amplia (mencionada en despliegues a 64K) permiten conversar sobre capturas, diagramas y texto en una misma sesion.
- Servicio local de tool calling para integraciones de CI/CD: el 100% de adherencia a json_schema reduce el necesidad de parseo defensivo de salidas; con llama-server se sirve una API compatible con endpoints.
- Prototipado de agentes basados en MoE en investigacion: el conjunto de archivos LA-REAP-64E-Coder-GGUF y el paper arXiv:2612.43567 permiten reproducir y comparar cuantizaciones (IQ4_XS, LA-Q4_Mix, Q4_K_M, Q8_0) en un mismo hardware.
- Inferencia acelerada con decodificacion especulativa: la inclusion del borrador DSpark Q8_0 (0,504 GB) permite probar decodificacion especulativa draft-dspark sin entrenar un modelo draft propio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Si presenta metricas de servicio medidas en RTX 3060 12 GB para el perfil IQ4_XS:

| Metrica | Valor reportado |
|---|---|
| Velocidad media con DSpark | 54,03 tok/s |
| Velocidad en edicion de codigo | 61,87 tok/s |
| Velocidad en agente JSON (draft_max=3) | 60,24 tok/s |
| Pico de VRAM en RTX 3060 12 GB | 11.199 MiB (10.415 MiB a 64K de contexto) |
| RAM de host | 1,29 GiB |
| Adherencia json_schema | 100% |
| Playwright (1280x800 SoM) | 5/5, 2,89 s por paso |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS 7,74 GB en disco (pico reportado 10,94 GiB en RTX 3060), LA-Q4_Mix 8,86 GB, Q4_K_M 9,31 GB, Q8_0 14,81 GB; sumar 0,639 GB del proyector mmproj-F16 si se usa vision y 0,504 GB del borrador DSpark si se activa decodificacion especulativa.
- GPU recomendadas:
  - IQ4_XS: RTX 3060 12 GB (perfil principal reportado); tambien vale en GPU de 16 GB o mayores.
  - LA-Q4_Mix: Linux con 12 GB o 16 GB de VRAM (protege capturas 4/5-bit del nucleo loop-aware).
  - Q4_K_M: 12-16 GB de VRAM.
  - Q8_0: 24 GB de VRAM (referencia de calidad 8-bit).
- Cabe en GPU de consumo: si, la configuracion IQ4_XS cabe en una RTX 3060 de 12 GB con menos de 3 GB de RAM de sistema segun la model card.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo en la model card con `--mmproj` y `--model-draft ... --spec-type draft-dspark`). El pipeline base apunta a image-text-to-text mediante el proyector.
- Latencia y throughput: 54,03 tok/s de media con DSpark en RTX 3060, 61,87 tok/s en edicion de codigo, 60,24 tok/s en agente JSON, y 2,89 s por paso en Playwright 1280x800 SoM (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Estado |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E-Coder-GGUF (este repo) | 13,84B totales, expertos podados a 64 | No disponible | 54,0 tok/s media en RTX 3060 (autor) | Apache-2.0 | Disponible en HF |
| saimcodes/Inkling-2-Mini-LA-Quant-GGUF | 13,84B (128 expertos intactos) | No disponible | No disponible | Apache-2.0 | Recomendado por el autor para 12 GB |
| thinkingmachines/Inkling-2-Mini (modelo base) | 13,84B | No disponible | No disponible | No disponible en la informacion | Disponible en HF |
| Otros modelos de categoria MoE multimodal en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Poda problematica: la model card y la correccion del paper indican contribuciones de saliencia no finitas en capas L6-L23 que dejaron expertos 0-63 en orden de indice en L16-L23; se excluyen del paper las afirmaciones de MMLU-Pro y calibracion de dominio derivadas de ese perfil. Para servir en 12 GB el autor recomienda Inkling-2-Mini-LA-Quant-GGUF.
- Capacidades de dominio parcialmente degradadas: la cuantizacion IQ4_XS y el uso de 64E-Coder estan orientados a codigo; el comportamiento fuera de codigo no esta garantizado ni documentado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks academicos publicados que permitan estimar la tasa de alucinacion en tareas abiertas.
- Idiomas: no disponibles; no se documenta soporte multilingue ni evaluacion por idiomas.
- Ventana de contexto: no se especifica longitud maxima oficial; el unico dato es que se uso un despliegue a 64K con pico de 10.415 MiB.
- Licencia Apache-2.0: permitida la reutilizacion comercial con atribucion, pero se debe consultar la licencia del modelo base Thinking Machines Inkling-2-Mini, no disponible en esta informacion.
- Dependencias de despliegue: la vision requiere cargar mmproj-F16 y la aceleracion DSpark requiere el borrador Q8_0; no funcionan sin esos archivos complementarios.
- Procedencia: el repositorio es una publicacion de autor independiente con 1 like y 3.852 descargas en la fecha de actualizacion; conviene verificar el codigo de reproduccion (github.com/saim-x/inkling-prune) antes de uso en produccion.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos safetensors de la version podada: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder
- Alternativa recomendada para 12 GB: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-Quant-GGUF
- Coleccion en Hugging Face: https://huggingface.co/collections/saimcodes/inkling-2-mini-loop-aware-compression-la-quant-and-la-reap-6b216e0be882b9463fb23586
- Paper: https://arxiv.org/abs/2612.43567
- PDF del paper: https://arxiv.org/pdf/2612.43567
- AlphaXiv: https://www.alphaxiv.org/abs/2612.43567
- DOI arXiv: https://doi.org/10.48550/arXiv.2612.43567
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.25058774
- Codigo y benchmarks: https://github.com/saim-x/inkling-prune
- ORCID del autor: https://orcid.org/0009-0002-0077-6012
- Perfil del autor en X: https://x.com/saimcodes
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
