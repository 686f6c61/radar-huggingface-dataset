# stancsz/Wrench-4B-Qwen3.6-8E

## Resumen

Wrench-4B-Qwen3.6-8E es un modelo de lenguaje pequeno (SLM) de caracter experimental, derivado por poda de Qwen3.6-35B-A3B y orientado a tareas de herramientas para desarrolladores. Lo publica el usuario independiente stancsz en Hugging Face y se distribuye como un paquete portable de safetensors que incrusta tokenizer, runtime de lookup mecanico determinista, verificador de solo lectura, overlay de contexto largo y un launcher FreeToken. Cuenta con 3.881.244.016 parametros reales (segun safetensors), por debajo del techo declarado de 4,25B.

El modelo emplea la arquitectura Qwen3.5 MoE (tag `qwen3_5_moe`) e incorpora atencion hibrida con ventana SWA reciente de 8K en su perfil nativo experimental, ademas de un mecanismo de reduccion mecanica de payloads ruidosos a un contexto de trabajo efectivo de 64K. La configuracion base admite 2M posiciones y el paquete declara un endpoint de entrada de 4M mediante extension RoPE en tiempo de ejecucion, aunque el propio autor advierte que no se trata de entrenamiento en contexto largo.

Su relevancia es acotada y muy concreta: es un artefacto de investigacion publicado con avisos explicitos de que no debe usarse en produccion. Sirve para evaluar rutas de poda sobre modelos MoE grandes, el diseno de workers acotados con autoridad de mutacion nula y la viabilidad de pipelines de herramientas para desarrolladores con verificacion fail-closed. No hay resultados de benchmarks publicados ni validacion de calidad de generacion a traves de Transformers estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (tag `qwen3_5_moe`), atencion hibrida con SWA de 8K en perfil nativo experimental |
| Parametros totales | 3.881.244.016 (3,88B) |
| Parametros activos | no disponible |
| Longitud de contexto | 2M en configuracion base; 4M declarado mediante extension RoPE en runtime; 64K de contexto efectivo en la ruta rapida; ventana SWA reciente de 8K |
| Tipos de cuantizacion | no disponible (el autor advierte que GGUF no esta verificado para la atencion hibrida y semantica de lookup) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato canonico de distribucion; repositorio de 15,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE podado a partir de Qwen3.6-35B-A3B, con una identidad estable de candidato `Wrench-4B-Qwen3.6-8E-Safety-v7-native2M`. La arquitectura combina atencion hibrida con una ventana SWA reciente de 8K en el perfil nativo experimental, y la configuracion base es capaz de 2M posiciones. La sonda de 4M no proviene de entrenamiento en contexto largo, sino de una extension RoPE aplicada en tiempo de ejecucion. El paquete incrusta ademas un runtime de lookup mecanico determinista, un verificador de solo lectura, un overlay de contexto largo y metadatos de paquete ligados por hash.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica documentada es el reductor mecanico de payloads: en una prueba de estres de 4M, el sistema redujo 3.999.951 tokens crudos estimados a un prefill de 92 tokens, con recall de referencia objetivo de 1.0, preservacion de intencion actual de 1.0 y tasa de referencia ligada por hash de 1.0. La ingesta en frio medida fue de 98,713 ms y la seleccion en caliente de 44,441 ms en la maquina de desarrollo local. El autor insiste en que esta evidencia corresponde a un cinturon de herramientas determinista y no a una medida de calidad de contexto largo de un LLM.

## Capacidades

- Generacion de texto conversacional y propuesta de acciones acotadas de herramientas para desarrolladores.
- Enrutado mecanico de alta confianza sin llamada al modelo, mediante el runtime de lookup incrustado.
- Reduccion determinista de payloads ruidosos a un contexto de trabajo efectivo de 64K.
- Verificacion fail-closed de propuestas: el modelo propone o se abstiene, y un verificador externo debe aplicar la politica de ejecucion.
- Capacidad de contexto largo declarada (2M base, 4M por extension RoPE), sin validacion publicada de calidad de recuperacion a esas longitudes.
- Integracion con Transformers 5.17.0 o superior para la ruta estandar de configuracion y tokenizer.
- Backend FreeToken verificado localmente, con una propuesta de solo lectura valida segun esquema en una peticion de humo.
- No se documentan capacidades de vision, audio, tool calling generico, agentes multi-paso ni soporte multilingue explicito, pese a que el tag `image-text-to-text` aparece en el repositorio.

## Casos de uso

- Evaluacion de poda de MoE en investigacion: permite estudiar como se comporta un recorte de un MoE de 35B con 3B activos hasta 3,88B totales, comparando rutas mecanicas frente a generacion neuronal en el mismo paquete.
- Banco de pruebas de workers acotados: el diseno de autoridad de mutacion nula con verificador externo sirve para prototipar arquitecturas de agentes donde el modelo solo propone acciones y nunca las ejecuta.
- Prototipado de asistentes de lectura de repositorios: la ruta rapida reduce payloads grandes a 64K efectivos, lo que permite experimentar con resumenes y seleccion de ficheros en entornos aislados.
- Investigacion sobre contexto largo: la sonda de 4M con extension RoPE y el reductor mecanico ofrecen un banco para medir recall de referencias y preservacion de intencion bajo cargas sinteticas.
- Validacion de contratos de salida: el contrato de salida explicito y el verificador fail-closed permiten probar esquemas de respuesta estrictos en pipelines de herramientas de desarrollo.
- Docencia y reproduccion de artefactos experimentales: el paquete descargable y reproducible con metadatos ligados por hash facilita replicar experimentos en entornos no productivos.
- Pruebas de integracion de backends: util para comparar la ruta Transformers estandar frente a FreeToken y detectar que funciones dependen del adaptador de arquitectura registrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evidencia cuantitativa documentada corresponde al diagnostico mecanico de reduccion, no a calidad de modelo:

| Metrica | Valor |
|---|---|
| Tokens crudos estimados en prueba de estres | 3.999.951 |
| Prefill resultante tras reduccion | 92 tokens |
| Recall de referencia objetivo | 1.0 |
| Preservacion de intencion actual | 1.0 |
| Tasa de referencia ligada por hash | 1.0 |
| Ingesta en frio | 98,713 ms |
| Seleccion en caliente | 44,441 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 3,88B parametros, en FP16 serian necesarios aproximadamente 7,8 GB solo para pesos; en BF16, un valor similar. El repositorio ocupa 15,7 GB, lo que sugiere pesos en mayor precision o artefactos adicionales empaquetados.
- GPU recomendadas: el launcher FreeToken requiere una GPU CUDA compatible; no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12-16 GB o mas para pesos en media precision, aunque no hay confirmacion oficial ni soporte verificado en llama.cpp u Ollama.
- Opciones de despliegue: Transformers 5.17.0 o superior para carga de pesos y tokenizer; FreeToken para la ruta de generacion experimental; vLLM requiere un adaptador de arquitectura Wrench registrado; Ollama, llama.cpp y GGUF no estan verificados.
- Latencia y throughput: no disponibles para generacion. Solo se conocen los tiempos del reductor mecanico (98,713 ms en frio y 44,441 ms en caliente) en la maquina de desarrollo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Wrench-4B-Qwen3.6-8E | 3,88B (MoE podado) | 2M base, 4M por RoPE, 64K efectivo | Apache 2.0 | Experimental, no produccion |
| Qwen3.6-35B-A3B (modelo base) | 35B totales, 3B activos | no disponible | no disponible | Modelo de referencia del que deriva |
| Alternativas SLM de codigo de ~4B | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros y estado de disponibilidad.

## Limitaciones y advertencias

- Aviso explicito del autor: vista previa experimental, no apta para produccion ni para flujos de seguridad critica.
- La calidad de generacion a traves de Transformers estandar no esta validada y el autor no la reclama.
- La calidad de recuperacion nativa a 4M, el throughput bajo concurrencia de produccion y la suite completa de aceptacion MiniMax siguen sin medirse.
- El contexto de 4M depende de una extension RoPE en runtime y no de entrenamiento en contexto largo.
- El modelo no tiene autoridad de mutacion directa: propone acciones o se abstiene, y requiere un verificador externo que aplique la politica de ejecucion.
- No se documentan sesgos conocidos, composicion del dataset ni idiomas soportados, lo que impide evaluar riesgos de sesgo o cobertura linguistica.
- Riesgo de alucinacion no cuantificado; la ruta mecanica de alta confianza reduce el uso del modelo, pero no elimina el riesgo en peticiones ambiguas.
- La conversion generica a GGUF puede no preservar la atencion hibrida ni la semantica de lookup; no se debe asumir compatibilidad con llama.cpp u Ollama.
- vLLM requiere un adaptador de arquitectura especifico que no se distribuye con el paquete.
- El comando de descarga de la model card apunta a un identificador de repositorio distinto (`stancsz/Wrench-4B-Qwen3.6-8E-Experimental-Preview`) del ID real del repositorio, lo que puede provocar fallos de descarga.
- El tag `image-text-to-text` del repositorio no se corresponde con ninguna capacidad multimodal documentada en la model card.
- Aunque la licencia es Apache 2.0, el estado experimental y la falta de validacion desaconsejan cualquier uso comercial sin evaluacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stancsz/Wrench-4B-Qwen3.6-8E
- Repositorio citado en las instrucciones de descarga: https://huggingface.co/stancsz/Wrench-4B-Qwen3.6-8E-Experimental-Preview
- Modelo base de referencia: Qwen3.6-35B-A3B (no se proporciona enlace directo en la informacion disponible)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
