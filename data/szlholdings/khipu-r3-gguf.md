# SZLHOLDINGS/khipu-r3-GGUF

## Resumen

khipu-r3-GGUF es un artefacto de cuantizacion en formato GGUF del adaptador SZLHOLDINGS/khipu-r3, producido por el autor SZLHOLDINGS dentro de la denominada "estate acceleration campaign 1" ejecutada sobre un cluster de GPUs A6000 el 2 de diciembre de 2026. Se trata de una cuantizacion Q4_K_M, es decir, un K-quant de 4 bits en su variante de equilibrio calidad/tamano, pensada para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).

El modelo subyacente cuenta con 752.393.024 parametros reales segun los datos de safetensors del repositorio, lo que lo situa en la franja de los modelos pequenos (aproximadamente 0,75 mil millones de parametros). El repositorio ocupa 0,5 GB, coherente con la reduccion aproximada de 4x frente a fp16 que el propio autor atribuye a Q4_K_M.

La relevancia de esta ficha es limitada y fundamentalmente practica: se trata de un artefacto de cuantizacion, no de un modelo nuevo, y el autor no publica evaluaciones por cuantizacion ni capacidades declaradas ("facts only; no capability claims" en el banner original). La model card advierte explicitamente de que no se ha publicado ningun "eval receipt" para esta cuantizacion y de que debe evaluarse contra el adaptador fuente antes de asumir calidad de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente khipu-r3; arquitectura no declarada en la informacion) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa -c 8192, valor de configuracion, no especificacion del modelo) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo subyacente khipu-r3 en la documentacion proporcionada. La model card del artefacto GGUF no describe la arquitectura (transformer, MoE, hibrida u otra), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF o DPO. El unico dato estructural cierto es el recuento de parametros (752.393.024) y el hecho de que el artefacto es una cuantizacion Q4_K_M de un adaptador fuente.

El proceso de produccion si esta documentado: cuantizacion Q4_K_M realizada el 2 de diciembre de 2026 en un cluster de GPUs A6000 dentro de la "estate acceleration campaign 1". El autor declara que Q4_K_M intercambia un margen pequeno de precision por una reduccion de tamano de aproximadamente 4x frente a fp16, y que no existe ninguna evaluacion publicada de esta cuantizacion concreta. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el pipeline `text-generation` indican uso para dialogo, aunque no se detallan capacidades concretas.
- Compatibilidad con llama.cpp y runtimes GGUF: ejecutable en LM Studio, Ollama, text-generation-webui y mlc-llm.
- Servidor compatible con OpenAI: el ejemplo de arranque con `llama-server` expone un endpoint `/v1` consumible por clientes OpenAI-compatibles.
- Razonamiento, codigo, matematicas, vision, audio: no disponible (no declarado).
- Tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, etc.): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: con 0,5 GB de repositorio y cuantizacion de 4 bits, el modelo cabe holgadamente en cualquier GPU consumer y en CPU, lo que permite prototipar generacion de texto sin infraestructura dedicada.
- Pruebas de integracion con llama.cpp: util como artefacto de referencia para validar pipelines que consumen endpoints OpenAI-compatibles mediante `llama-server` antes de migrar a modelos mayores.
- Experimentacion en entornos con memoria limitada: al ocupar aproximadamente 0,5 GB, es adecuado para entornos embebidos o contenedores con restricciones estrictas de RAM/VRAM.
- Evaluacion comparativa de cuantizaciones: sirve como punto de partida para medir la degradacion de Q4_K_M frente al adaptador fuente en las propias puertas de calidad del equipo, tal y como recomienda el autor.
- Chat conversacional de baja latencia en local: para prototipos de interfaz conversacional donde la prioridad es el tiempo de respuesta y el coste cero de inferencia en la nube.
- Base para fine-tuning o destilacion posteriores: el adaptador fuente puede servir de punto de partida en flujos de experimentacion, aunque esta cuantizacion concreta no es apta para reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe ningun "eval receipt" por cuantizacion para este artefacto y que debe evaluarse contra el adaptador fuente antes de hacer cualquier afirmacion de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos en Q4_K_M, mas overhead de contexto y runtime (no publicado).
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente por tamano; tambien viable en CPU.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de 0,5 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm.
- Latencia y throughput estimados: no disponible (no publicados).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa. Cualquier comparacion con otros modelos de ~0,75 mil millones de parametros requeriria benchmarks que el autor no ha publicado.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: Q4_K_M introduce un margen de error frente a fp16; el autor recomienda usar el adaptador fuente para casos criticos de precision.
- Ausencia de evaluaciones: no hay benchmarks ni "eval receipt" publicado para esta cuantizacion, por lo que no puede afirmarse calidad de despliegue sin evaluacion propia.
- Informacion de capacidades ausente: la model card declara explicitamente "no capability claims"; no se documentan idiomas, contexto maximo, tool calling ni otras capacidades.
- Licencia "other": no se especifican los terminos exactos; es imprescindible revisar la licencia del adaptador fuente antes de cualquier uso comercial.
- Riesgo de alucinacion: no cuantificado ni documentado; debe asumirse el riesgo habitual de los modelos generativos de este tamano.
- Sesgos: no documentados.
- Modelo de ~0,75 mil millones de parametros: por escala, es previsible un rendimiento limitado en tareas de razonamiento complejo, codigo o conocimiento factual, aunque no se aportan datos que lo confirmen.
- Artefacto derivado: no es un modelo original sino una cuantizacion; las actualizaciones del adaptador fuente no se reflejan automaticamente en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-r3-GGUF
- Adaptador fuente: https://huggingface.co/SZLHOLDINGS/khipu-r3
