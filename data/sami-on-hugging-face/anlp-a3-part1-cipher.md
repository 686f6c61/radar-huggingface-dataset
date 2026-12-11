# Sami-on-hugging-face/anlp-a3-part1-cipher

## Resumen

anlp-a3-part1-cipher es una coleccion de cuatro modelos de descifrado a nivel de caracter entrenados desde cero por Sami-on-hugging-face en el marco de la asignacion 3 (parte 1) de un curso de NLP avanzado. El objetivo no es la generacion de texto general, sino la decodificacion determinista de texto cifrado: cada modelo recibe el caracter de cifrado en la posicion i junto con el caracter de texto plano ya decodificado en la posicion i-1 y produce el siguiente caracter de texto plano de forma causal.

El repositorio agrupa cuatro arquitecturas comparables en tamano (entre 31,3 y 34,0 millones de parametros) para permitir un estudio controlado de alternativas al transformer clasico: un decoder-only Transformer con RoPE y SwiGLU, un modelo Mamba basado en SSM selectivo, un modelo DeltaNet con atencion lineal de regla delta y un hibrido que intercala bloques Mamba y DeltaNet. Todos comparten dimensionalidad de 512 y estan implementados en PyTorch.

Es relevante ahora como referencia reproducible de investigacion comparativa de arquitecturas eficientes en una tarea de secuencia estricta, con checkpoints publicos de 0,6 GB en total y licencia MIT. No es un modelo de proposito general: no tiene tokenizer de lenguaje natural, no soporta instrucciones ni tool calling, y su utilidad esta acotada a la tarea de descifrado para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro variantes: Transformer decoder-only (RoPE, SwiGLU), Mamba (SSM selectivo), DeltaNet (atencion lineal de regla delta) e hibrido Mamba/DeltaNet |
| Parametros totales | 32,2M (transformer), 34,0M (mamba), 32,3M (deltanet), 31,3M (hybrid) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de caracter, longitud ligada al dataset de cifrado) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt` con claves `model`, `cfg` y `state`) |

## Arquitectura y entrenamiento

Las cuatro variantes comparten una configuracion de anchura de 512 y un esquema de decodificacion causal caracter a caracter. El transformer es decoder-only de 10 capas con RoPE y SwiGLU. Mamba emplea 20 capas de SSM selectivo con estado de tamano 16. DeltaNet usa 10 capas con atencion lineal de regla delta y 8 cabezas. El hibrido intercala 13 bloques con patron M D M D ... M a 512 de dimension. La tarea es de alineacion uno a uno: se elimina la puntuacion insertada del criptograma y se predice el texto plano condicionado por el caracter cifrado actual y el caracter plano anterior.

El entrenamiento se realizo desde cero sobre el dataset de cifrado de la asignacion (release revisada `data_new`). La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste fino posterior. No se documentan innovaciones adicionales como decodificacion especulativa; el interes tecnico reside en la comparacion controlada entre atencion cuadratica, SSM y atencion lineal bajo el mismo presupuesto de parametros.

## Capacidades

- Descifrado a nivel de caracter de criptogramas del dataset de la asignacion, con mapeo uno a uno entre cifrado y texto plano.
- Decodificacion causal autorregresiva condicionada por el caracter cifrado y el caracter plano previo.
- Cuatro implementaciones alternativas de la misma tarea para analisis comparativo de arquitecturas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues documentadas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Estudio academico de arquitecturas eficientes: comparar Transformer, Mamba, DeltaNet e hibrido con presupuesto de parametros casi identico (31,3M-34,0M) en una tarea de secuencia determinista, aislando el efecto de la arquitectura.
- Reproduccion de resultados de la asignacion: ejecutar `bash scripts/part1/test_assn.sh` con los checkpoints publicados para verificar las metricas del informe original.
- Banco de pruebas de descifrado por sustitucion: usar los modelos como linea base de exactitud caracter a caracter frente a metodos clasicos de criptoanalisis estadistico.
- Prototipado de pipelines de decodificacion condicionada: servir como ejemplo minimo de entrenamiento causal caracter a caracter en PyTorch con checkpoints autocontenidos (estado, configuracion y paso de entrenamiento en un unico fichero).
- Docencia y formacion: material didactico para ilustrar SSM selectivos, atencion lineal de regla delta e hibridaciones en un entorno de 0,6 GB que cabe en cualquier equipo.
- Investigacion de eficiencia en inferencia: medir latencia y memoria de Mamba y DeltaNet frente al transformer en secuencias de caracteres con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por variante en precision de entrenamiento (32-34M de parametros, aproximadamente 130-140 MB de pesos en fp32); el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier modelo (GTX 1650, RTX 3050, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `model.pt`); no hay pesos GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anlp-a3-part1-cipher (transformer) | 32,2M | no disponible | Descifrado caracter a caracter | MIT | Hugging Face |
| anlp-a3-part1-cipher (mamba) | 34,0M | no disponible | Descifrado caracter a caracter | MIT | Hugging Face |
| anlp-a3-part1-cipher (deltanet) | 32,3M | no disponible | Descifrado caracter a caracter | MIT | Hugging Face |
| anlp-a3-part1-cipher (hybrid) | 31,3M | no disponible | Descifrado caracter a caracter | MIT | Hugging Face |

No se dispone de informacion sobre modelos externos comparables de descifrado a nivel de caracter con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelos de proposito muy especifico: no son aptos para generacion de texto, instrucciones, codigo ni conversacion.
- Entrenados sobre un unico dataset de cifrado (`data_new`); el rendimiento fuera de esa distribucion de cifrados no esta documentado.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion de robustez.
- No se documentan idiomas soportados ni cobertura linguistica.
- La licencia MIT permite uso comercial, pero la utilidad practica fuera del ambito academico es marginal.
- Los checkpoints no incluyen tokenizer de lenguaje natural ni plantillas de prompt; la integracion requiere el codigo del repositorio del autor.
- No hay garantia de mantenimiento ni de soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sami-on-hugging-face/anlp-a3-part1-cipher
- Codigo: https://code.iiit.ac.in/advanced-nlp/m26-assignment3-mohammed.sami
