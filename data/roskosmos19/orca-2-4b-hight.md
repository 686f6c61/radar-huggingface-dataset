# roskosmos19/Orca-2-4B-hight

## Resumen

Orca-2-4B-hight es un modelo de lenguaje de 4.022 millones de parametros publicado por el usuario roskosmos19 en Hugging Face, construido sobre Aquiles-ai/Athenea-4B-Coding, que a su vez deriva de la familia Qwen3. Esta orientado a generacion de codigo, razonamiento con modo thinking opcional y flujos agenticos con tool calling, y emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto de 32.768 tokens.

El modelo se presenta como sucesor optimizado de la linea Rhea-4B-Coding, con un cambio de diseno relevante: elimina el esquema de tres pasadas forzadas (implementar, revisar, final) del modelo original y lo sustituye por una generacion de una sola pasada con etiquetas think opcionales, lo que reduce latencia y coste de inferencia. Tambien se elimino el minimo forzado de 1024 tokens de salida y se limpio el juego de tokens especiales, retirando los tokens de vision heredados.

Es importante senalar una advertencia critica publicada por el propio autor el 23 de noviembre de 2026: los pesos de este repositorio son byte a byte identicos a los de Aquiles-ai/Athenea-4B-Coding (verificado por SHA-256 de los ficheros safetensors). Solo cambiaron la configuracion, la plantilla de chat y la documentacion. Por tanto, las afirmaciones sobre entrenamiento adicional o mejores resultados de benchmark no corresponden a pesos distintos de los del modelo original. El interes practico del repositorio reside en su plantilla de tool calling y en los valores por defecto de generacion, no en una mejora de capacidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M recomendados (llama.cpp); AWQ mencionado como opcion; safetensors en BF16/FP16 como formato nativo |
| Idiomas soportados | ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, indice `model.safetensors.index.json` con 398 tensores); conversion a GGUF disponible via llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de la familia Qwen3, con 4.022 millones de parametros y cabeza de lenguaje causal estandar. El repositorio incluye dos shards de safetensors que suman 8,1 GB. No hay capas MoE, ni attention lineal, ni componentes de estado recurrente: es un transformer clasico con atencion completa sobre una ventana de 32.768 tokens.

En cuanto al entrenamiento, la model card no documenta el proceso de forma verificable para este repositorio. El autor declara el dataset roskosmos19/Rhea-Coding como material de ajuste, pero la correccion del 23 de noviembre de 2026 aclara que los pesos son identicos al modelo base Athenea-4B-Coding, por lo que no hubo entrenamiento adicional efectivo en este repo. No se especifican numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica declarada es de configuracion, no de pesos: plantilla de chat limpia con tokens de herramienta y etiquetas think, eliminacion del minimo de tokens de salida y valores de generacion ajustados (temperatura 0,4, top_p 0,9, top_k 30, repetition_penalty 1,05, max_new_tokens 8192). El autor tambien corrigio el indice de safetensors el 13 de noviembre de 2026, que previamente apuntaba a ficheros inexistentes e impedia cargar el modelo con Transformers.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Generacion y revision de codigo, con enfasis en funciones seguras (el ejemplo de la model card es validacion de JWT con gestion de expiracion).
- Razonamiento con cadena de pensamiento opcional mediante etiquetas think; el modelo decide cuando usarlas.
- Tool calling y function calling con una plantilla de tokens especiales dedicada.
- Flujos agenticos de un solo paso, sin el overhead de las tres pasadas forzadas del modelo original.
- Razonamiento matematico basico y resolucion de problemas paso a paso (heredado del modelo base; sin evaluacion propia publicada).
- Sin capacidades de vision: los tokens de vision fueron eliminados en esta version.
- Sin capacidades de audio.
- Multilingue limitado: solo se declara ingles; no hay evidencia de calidad en castellano.

## Casos de uso

- Asistente de codigo en IDE o CLI: el modelo puede generar funciones completas y revisar codigo existente en una sola pasada, con una ventana de 32.768 tokens suficiente para pegar un modulo entero y su contexto de imports. Los valores por defecto ajustados reducen la latencia frente al esquema de tres pasadas del modelo original.
- Agente de tool calling en pipelines de automatizacion: la plantilla de tokens de herramienta permite conectar el modelo a APIs externas (consulta de bases de datos, ejecucion de tests, lectura de ficheros) y encadenar llamadas dentro de un bucle agentico sencillo.
- Generacion de tests unitarios: dado un fichero de codigo fuente, el modelo puede producir casos de prueba con cobertura de caminos de error, aprovechando el modo thinking para razonar sobre los bordes antes de escribir el test.
- Revision de seguridad de fragmentos de codigo: con un system prompt orientado a soluciones precisas y seguras, el modelo puede senalar problemas de validacion de entrada, manejo de secretos o gestion de expiracion de tokens, como ilustra el ejemplo de JWT de la model card.
- Prototipado rapido en entornos con VRAM limitada: al ser un modelo de 4B, cabe cuantizado en GPUs de consumo y permite iterar sobre prompts y plantillas de agente sin coste de infraestructura dedicada.
- Educacion y experimentacion en agentes: util para investigar formatos de tool calling y modos de razonamiento en un modelo pequeno, con licencia Apache 2.0 que facilita la publicacion de resultados y derivados.
- Despliegue en produccion de bajo coste: con vLLM o SGLang y `--max-model-len 32768`, o con llama.cpp en Q4_K_M, se puede servir como backend de un asistente interno de codigo con throughput alto por euro invertido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecuto ninguna evaluacion propia para este repositorio y remite a la tarjeta del modelo base para valores medidos. Dado que los pesos son identicos a Athenea-4B-Coding, cualquier cifra que se cite debe provenir de la evaluacion de ese modelo base, no de este repositorio.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 8 GB solo para pesos, mas cache KV; en la practica 10-12 GB para contextos moderados.
- VRAM estimada en Q4_K_M: aproximadamente 2,5-3 GB para pesos; 4-6 GB con contexto de 8k-16k tokens.
- VRAM estimada en Q5_K_M: aproximadamente 3-3,5 GB para pesos; 5-7 GB con contexto de 8k-16k tokens.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en 8 GB solo con cuantizacion agresiva y contexto recortado.
- GPU de datacenter: A100 40/80 GB, H100 y L40S sobredimensionadas para un 4B; utiles para servir muchas peticiones concurrentes con vLLM o SGLang.
- Opciones de despliegue: Transformers, vLLM, SGLang, llama.cpp, Ollama (via GGUF) y TGI (el repo incluye el tag text-generation-inference).
- Recomendacion del autor: mantener el contexto en produccion entre 16k y 24k tokens para optimizar velocidad y VRAM, aunque el maximo sea 32.768.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Orca-2-4B-hight | 4,02B | 32.768 | Apache 2.0 | Pesos identicos a Athenea-4B-Coding; plantilla de tool calling y defaults ajustados |
| Aquiles-ai/Athenea-4B-Coding | 4,02B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Modelo base directo; mismos pesos que este repo |
| Qwen3-4B (familia base) | ~4B | no disponible en la informacion proporcionada | Apache 2.0 (familia Qwen3) | Arquitectura de origen; el autor lo cita en los creditos |
| Rhea-4B-Coding (original) | ~4B | 262.144 | no disponible en la informacion proporcionada | Esquema de tres pasadas forzadas, mayor coste de inferencia |

No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas entre estas opciones.

## Limitaciones y advertencias

- Los pesos son byte a byte identicos al modelo base Athenea-4B-Coding; no hay mejora de capacidad respecto al original, solo cambios de configuracion y plantilla.
- No se han ejecutado benchmarks propios; cualquier comparacion de rendimiento con el modelo original carece de respaldo medido en este repositorio.
- Riesgo de alucinacion en codigo y en respuestas factuales; el autor recomienda verificar las salidas antes de usarlas.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Ventana de contexto de 32.768 tokens, muy inferior a los 262.144 del Rhea original; workloads que dependan de contextos muy largos no son viables.
- Hereda los sesgos y limitaciones del modelo base y de sus datos de entrenamiento, no documentados en detalle.
- El repositorio tuvo un indice de safetensors roto hasta el 13 de noviembre de 2026; conviene fijar una revision concreta al desplegar para evitar estados inconsistentes.
- La model card esta redactada en aleman e ingles, con afirmaciones de marketing ("faster, cheaper, stronger") que no estan respaldadas por mediciones publicadas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion propia traslada al integrador la responsabilidad de validar el modelo en su dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roskosmos19/Orca-2-4B-hight
- Modelo base: https://huggingface.co/Aquiles-ai/Athenea-4B-Coding
- Dataset declarado: https://huggingface.co/datasets/roskosmos19/Rhea-Coding
- Nueva version anunciada por el autor: https://huggingface.co/roskosmos19/Rhea-4B-Coding-max
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
