# Pilcothink/Qwen4-35B-A3B-PaPaSpec-INT4-W4A16

## Resumen
Qwen4-35B-A3B-PaPaSpec-INT4-W4A16 es un modelo borrador (draft model) especializado en decodificacion especulativa, desarrollado por Pilcothink a partir del modelo base incoai/Qwen4-35B-A3B-DFlash2. No es un modelo generativo autononomo: prepara continuaciones candidatas que un modelo objetivo verifica, acelerando la generacion de texto sin alterar la distribucion final de salida.

Su relevancia radica en la combinacion de tres tecnicas: el esquema PaPaSpec (arxiv:2611.37439), la cuantizacion GPTQ INT4 W4A16 con grupo 32 para reducir el coste de memoria, y su integracion con el modelo objetivo Quarter-dome NVFP4. El resultado es un borrador de unos 252 millones de parametros en metadatos del Hub y un repositorio de 0,7 GB, pensado para ejecutarse junto a un runtime compatible con eBoost.

La ficha refleja el estado del repositorio en el momento de su publicacion, con 0 descargas y 0 likes, y sin datos publicados de benchmarks ni de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (draft model para decodificacion especulativa, esquema PaPaSpec sobre DFlash2) |
| Parametros totales | 252.290.314 (metadatos del Hub); el modelo base es Qwen4-35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el linaje DFlash2 de incoai se ajusto en contextos largos) |
| Tipos de cuantizacion | GPTQ INT4 W4A16, group size 32; selector y normalizacion en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un borrador de decodificacion especulativa que sigue el esquema PaPaSpec descrito en arxiv:2611.37439. Su funcion es proponer continuaciones candidatas mientras el modelo objetivo verifica el borrador actual; requiere un runtime compatible con eBoost y no puede generar texto por si solo. Los embeddings de entrada los suministra Quarter-dome en tiempo de ejecucion, y los pesos del modelo objetivo se distribuyen por separado.

El linaje de pesos tiene tres etapas. Primero, RadixArk DFlash2 se construyo para Qwen4-35B-A3B y fue ajustado por incoai en contextos largos (commit c5a9152602aa9af9165e518f1df3aa09688217fe). Segundo, Pilcothink adapto los pesos de incoai para PaPaSpec y los entreno sobre estados ocultos de Quarter-dome, obteniendo el checkpoint intermedio BF16 C11000 (paso 11.000). Tercero, esta release cuantiza C11000 junto a una cabeza LM dedicada procedente de los pesos BF16 originales de Qwen4 (commit c06f0c19d9411aba77f8d5948f69ae825c7161cb) mediante GPTQ INT4 W4A16 con grupo 32, manteniendo en BF16 el selector y las normalizaciones. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de borradores para decodificacion especulativa: produce continuaciones candidatas que el modelo objetivo valida.
- Aceleracion de inferencia en combinacion con Quarter-dome NVFP4 y un runtime eBoost.
- Cuantizacion INT4 W4A16 para reducir el uso de memoria del borrador.
- Cabeza LM dedicada, derivada de los pesos BF16 de Qwen4-35B-A3B.
- No genera texto de forma autonoma ni sustituye al modelo objetivo.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales como vision, audio o modo de razonamiento: no disponible.

## Casos de uso
- Aceleracion de servidores de inferencia: el modelo actua como borrador en un pipeline especulativo junto a Quarter-dome NVFP4, reduciendo el coste por token generado siempre que el runtime eBoost este disponible.
- Despliegue en memoria reducida: al ocupar 0,7 GB en el repositorio y usar INT4 W4A16, el borrador puede coexistir con el modelo objetivo en GPUs donde el presupuesto de VRAM es ajustado.
- Generacion de codigo asistida en IDE: integrado en un backend especulativo, permite reducir la latencia percibida en completados largos verificados por el modelo objetivo.
- Atencion al cliente automatizada: como componente de borrador en conversaciones multi-turno, acelera la respuesta sin modificar la distribucion de salida del modelo verificador.
- Investigacion en decodificacion especulativa: permite reproducir el esquema PaPaSpec (arxiv:2611.37439) con pesos publicos y comparar tasas de aceptacion frente a otros borradores.
- Pipelines de evaluacion de cuantizacion: sirve para medir el impacto de GPTQ INT4 W4A16 con grupo 32 en la tasa de aceptacion del borrador frente a la version BF16 C11000.
- Prototipado de runtimes: util para validar la integracion de eBoost y la carga de embeddings suministrados por Quarter-dome en entornos de desarrollo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para el borrador: aproximadamente 0,5 GB en INT4 W4A16 (252 millones de parametros) mas las capas en BF16 (selector y normalizacion); el repositorio ocupa 0,7 GB.
- VRAM adicional necesaria para el modelo objetivo Quarter-dome NVFP4, cuyos pesos se distribuyen por separado; no disponible en la informacion publicada.
- GPU recomendadas: no disponible; la viabilidad depende del modelo objetivo y del runtime eBoost.
- Compatibilidad con GPU de consumo: no disponible; el borrador en si cabe en cualquier GPU con al menos 1-2 GB de VRAM libre, pero el modelo objetivo condiciona el despliegue.
- Opciones de despliegue: runtime compatible con eBoost (requisito explicito). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PaPaSpec-INT4-W4A16 | 252.290.314 (borrador) | no disponible | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| incoai/Qwen4-35B-A3B-DFlash2 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (origen) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Quarter-dome NVFP4 (modelo objetivo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos del linaje en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo generativo autonomo: requiere un modelo objetivo y un runtime eBoost compatibles; sin ellos no produce texto util.
- Dependencia de Quarter-dome: los embeddings de entrada los suministra el modelo objetivo en tiempo de ejecucion y los pesos del objetivo se distribuyen aparte.
- Riesgo de alucinacion: no aplica de forma directa porque el borrador es verificado por el modelo objetivo, pero una tasa de aceptacion baja degrada la aceleracion esperada.
- La cuantizacion INT4 W4A16 con grupo 32 puede reducir la tasa de aceptacion respecto al checkpoint BF16 C11000; no hay datos publicados que lo cuantifiquen.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero sujeta a las licencias de los modelos del linaje (incoai, RadixArk, Qwen), no detalladas en la informacion disponible.
- Repositorio recien publicado (0 descargas, 0 likes): no existe evidencia de uso en produccion ni validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-PaPaSpec-INT4-W4A16
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2 (revision c5a9152602aa9af9165e518f1df3aa09688217fe)
- Origen DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision c06f0c19d9411aba77f8d5948f69ae825c7161cb)
- Modelo objetivo Quarter-dome NVFP4: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-NVFP4-Quarter-dome
- Paper PaPaSpec: https://arxiv.org/abs/2611.37439
