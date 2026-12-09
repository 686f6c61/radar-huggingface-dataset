# Zihant0513/SlimKV-Llama3.1-8B-r2

## Resumen

SlimKV-Llama3.1-8B-r2 es una variante del modelo meta-llama/Llama-3.1-8B-Instruct modificada por el autor Zihant0513 para aplicar SlimKV, una tecnica de compresion conjunta del KV cache en las dimensiones de token y de caracteristica (feature). El sufijo r2 indica compresion 2x de las representaciones KV de tipo beacon, correspondiente a la variante SlimKV-f2 descrita en el paper asociado (arXiv:2610.02953). El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 con 8.734.908.416 parametros y anade componentes personalizados de atencion latente sobre memoria beacon comprimida.

El problema que aborda es el coste de memoria del KV cache en inferencia de contexto largo: en lugar de almacenar todas las claves y valores en dimension completa, SlimKV comprime la rama beacon mediante proyecciones de bajo rango con rangos latentes asignados de forma adaptativa por capa bajo un presupuesto global de caracteristicas, y realiza atencion en espacio latente sin reconstruccion durante la decodificacion. El factor de compresion en tokens se configura aparte mediante el intervalo de beacon, de modo que el factor total nominal es el producto del factor de token por el de feature (por ejemplo, t4f2 para 8x o t8f2 para 16x).

Es relevante ahora porque permite reducir el coste de memoria del cache en despliegues de contexto largo sin reentrenar desde cero, partiendo de un modelo base ampliamente adoptado. No obstante, es un artefacto de investigacion: la carga con Transformers sin modificar no esta verificada y requiere la implementacion de inferencia SlimKV publicada por sus autores. El modelo solo declara soporte para ingles y su licencia es la Llama 3.1 Community License, con el codigo SlimKV bajo licencia NTU de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con atencion latente sobre memoria beacon comprimida (SlimKV) |
| Parametros totales | 8.734.908.416 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.1-8B-Instruct; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | llama3.1 (Llama 3.1 Community License y Acceptable Use Policy); codigo SlimKV bajo licencia NTU no comercial |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/License-3.1-8B-Instruct |
| Compresion feature (variante) | 2x (SlimKV-f2 en el paper) |
| Compresion token | configurable via intervalo de beacon |
| Tamano del repositorio | 17.5 GB |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Llama-3.1-8B-Instruct, un transformer decoder-only denso con atencion por cabezas y normalizacion RMSNorm, al que se incorporan los componentes de SlimKV. SlimKV comprime el KV cache en dos ejes: la dimension de token, mediante un esquema de beacons que agrupa tokens historicos y se controla con el intervalo de beacon, y la dimension de feature, mediante compresion de bajo rango de las representaciones KV de los beacons. Los rangos latentes se asignan de forma adaptativa por capa bajo un presupuesto global de caracteristicas (seccion 3.3 del paper). Durante la decodificacion se realiza atencion en espacio latente directamente sobre la memoria beacon, sin paso de reconstruccion, y se mantienen ademas colas de tokens crudos en dimension completa y sinks que afectan a la reduccion real de memoria.

La informacion proporcionada no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO especificas para esta variante; se heredan las caracteristicas del modelo base. El factor de feature queda fijado por el modelo (2x en esta version), mientras que el factor de token es ajustable en tiempo de inferencia mediante el intervalo de beacon, lo que permite elegir relaciones como t4f2, t2f4, t8f2 o t4f4 segun el compromiso entre memoria y calidad. La carga del modelo requiere la implementacion SlimKV correspondiente, ya que no se ha verificado con Transformers sin modificar.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3.1-8B-Instruct.
- Razonamiento y respuesta a instrucciones del modelo base.
- Generacion de codigo y resolucion de problemas matematicos basicos segun las capacidades del modelo base.
- Reduccion del consumo de memoria del KV cache en contextos largos gracias a la compresion token-feature de SlimKV.
- Factor de compresion de token configurable en inferencia mediante el intervalo de beacon.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre compresion de KV cache: el modelo sirve como banco de pruebas reproducible para medir el efecto de distintos factores de compresion token-feature (t4f2, t8f2, t4f4) sobre la calidad de generacion en tareas del modelo base.
- Despliegue de contexto largo con memoria limitada: en escenarios de documentos extensos o historiales de conversacion largos, la compresion de la memoria beacon reduce la huella del cache y permite sostener mas tokens en la misma GPU, siempre que se acepte la perdida de fidelidad asociada.
- Evaluacion comparativa de metodos de compresion: util para contrastar SlimKV frente a otras tecnicas de compresion de cache en tareas de QA, resumen y generacion condicionada.
- Prototipado de asistentes conversacionales en ingles: partiendo del modelo instruct, puede usarse en demos de dialogo multi-turno donde la ventana de contexto sea el cuello de botella.
- Reproduccion de resultados del paper: permite verificar las cifras de la seccion 5.1 y la tabla 2 del paper sobre compresion y calidad.
- Entorno de investigacion academica: adecuado para experimentos no comerciales gracias a la licencia NTU del codigo y a la disponibilidad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo denso de 8.7B parametros en precision completa ocupa aproximadamente 17.5 GB solo en pesos, cantidad que coincide con el tamano del repositorio.
- GPU recomendadas: no disponible. Por tamano, cabria esperar GPUs de 24 GB o mas para pesos en precision reducida, pero no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada. La necesidad de la implementacion SlimKV y la ausencia de cuantizaciones publicadas impiden asegurar su funcionamiento en GPUs de consumo.
- Opciones de despliegue: la model card indica que debe usarse la implementacion de inferencia SlimKV correspondiente; no se ha verificado la carga con Transformers sin modificar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion KV cache | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlimKV-Llama3.1-8B-r2 | 8.73B | no disponible | 2x feature, token configurable | Llama 3.1 Community | Hugging Face, requiere implementacion SlimKV |
| meta-llama/Llama-3.1-8B-Instruct | 8.03B | 128K (segun documentacion de Meta) | ninguna | Llama 3.1 Community | Hugging Face, Transformers estandar |
| Otras variantes SlimKV (r4, r8) | 8.73B | no disponible | 4x y 8x feature | Llama 3.1 Community | Hugging Face, coleccion SlimKV |

La comparacion con el modelo base es la mas directa: SlimKV anade compresion de cache a costa de requerir un runtime especifico y de un posible deterioro de calidad no cuantificado en la informacion disponible. No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a Llama-3.1-8B-Instruct ni frente a otras tecnicas de compresion.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el uso en otros idiomas no esta validado.
- La carga con Transformers sin modificar no esta verificada; requiere la implementacion SlimKV, lo que limita su integracion en stacks estandar.
- La compresion del KV cache puede degradar la fidelidad en tareas que dependen de recuperar informacion exacta de tokens historicos; la magnitud de la perdida no se detalla en la informacion disponible.
- La reduccion real de memoria depende de la cola de tokens crudos y de los sinks, por lo que el factor nominal de compresion no se traduce linealmente en ahorro de memoria.
- Riesgo de alucinacion inherente al modelo base, no evaluado especificamente para esta variante.
- Sesgos conocidos del modelo base Llama 3.1, no reevaluados en esta variante.
- Licencia Llama 3.1 Community License y Acceptable Use Policy para los pesos; el codigo SlimKV es de uso no comercial bajo licencia NTU, lo que restringe despliegues comerciales del runtime.
- Es un artefacto de investigacion con 97 descargas y 0 likes; no hay evidencia de validacion en produccion ni de mantenimiento continuo.
- No se han publicado cuantizaciones (GGUF, AWQ, GPTQ) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zihant0513/SlimKV-Llama3.1-8B-r2
- Paper SlimKV: https://arxiv.org/abs/2610.02953
- Repositorio de codigo SlimKV: https://github.com/ntuliuteam/SlimKV
- Coleccion SlimKV en Hugging Face: https://huggingface.co/collections/Zihant0513/slimkv-6ad04fca65b3da5fceae5a21
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
