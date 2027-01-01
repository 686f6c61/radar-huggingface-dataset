# tensorwire/limite-1b-violetto-int8b64

## Resumen

`tensorwire/limite-1b-violetto-int8b64` es una cuantización a 8 bits del modelo `paradigma-inc/limite-1b-violetto`, realizada por Tensorwire. El modelo original está orientado a la resolución de problemas matemáticos, una pregunta cada vez, y no está pensado como asistente general. La variante cuantizada cambia el formato numérico y la disposición de los ficheros para adaptarlos al motor de inferencia propio de Tensorwire.

El modelo conserva los 48 bloques de capas del original y un tamaño total de repositorio de 1,92 GB. La cuantización `int8b64` usa bloques de 64 pesos con un escalar FP16 por bloque, aplicada a las capas lineales de atención y MLP y a la cabeza de salida, mientras que las dos tablas de embeddings se mantienen en FP16 y los tensores de control en FP32.

Su relevancia es acotada pero específica: permite ejecutar una versión de menor huella del modelo base en el motor Tensorwire, con una licencia Apache-2.0 heredada del original. No es un formato compatible con transformers, vLLM ni llama.cpp, por lo que su utilidad depende de disponer de ese motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 48 capas (el numero de capas se deduce del reparto de ficheros por capa; el tipo exacto no esta detallado en la informacion disponible) |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repositorio no esta verificado y la model card advierte de no inferir tamano a partir de el |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64 (8 bits por peso, bloques de 64 con escala FP16); embeddings en FP16; tensores de control en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors dividido en 48 ficheros por capa (`L00000.safetensors` a `L00047.safetensors`), `skeleton.safetensors`, `chain-freeze.json`, indice y manifiesto MD5 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de que consta de 48 capas y de que las capas lineales de los bloques de atención y MLP, junto con la cabeza de salida, se han cuantizado a `int8b64`. En este formato cada fila de una matriz de pesos se divide en bloques de 64 pesos enteros con signo de 8 bits, y cada bloque lleva una escala FP16; el peso efectivo es el entero multiplicado por la escala de su bloque. Una fila almacena primero todos los enteros y después las escalas.

La cuantización introduce varios cambios respecto al original. Las filas de las matrices `q_proj` y `k_proj` se reordenan para el código de posición del motor de Tensorwire (registrado en `chain-freeze.json` bajo `row_deinterleave`). Las dos tablas de embeddings originales en BF16 se convierten a FP16, con pérdida de bits en valores muy pequeños. Además, la matriz compartida de embeddings y cabeza de salida del original se separa en dos tensores: el embedding queda en FP16 y la cabeza se cuantiza. No se dispone de datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación, según los tags `text-generation` y `conversational`.
- Resolución de problemas matemáticos, planteada en la model card como una pregunta cada vez.
- No hay información sobre razonamiento genérico, generación de código ni matemáticas más allá de lo indicado en la model card.
- Soporte de tool calling o function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor indica explícitamente que está pensado para problemas matemáticos de una pregunta cada vez.
- Capacidades multilingües: sin datos en la información.
- Capacidades especiales (modo de razonamiento visible, visión, audio): no disponibles.

## Casos de uso

- Resolución de problemas matemáticos individuales en un servicio interno: el modelo está diseñado para responder una pregunta matemática cada vez, por lo que encaja en un endpoint de consulta puntual en lugar de en un chat de larga conversación.
- Evaluación del motor de inferencia Tensorwire: al ser un formato creado para ese motor, sirve para probar y comparar su rendimiento frente a la versión original en BF16.
- Despliegue con restricciones de almacenamiento: con 1,92 GB y pesos en 8 bits, permite reducir el espacio ocupado frente al modelo base en un entorno donde el peso en memoria es un factor limitante.
- Verificación de integridad en pipelines de distribución: el repositorio incluye `MANIFEST.md5` y un índice por capas, lo que permite comprobar la copia y controlar qué fichero contiene cada tensor antes de servir el modelo.
- Prototipado de cuantización de capas selectivas: el numeral `int8b64` mantiene embeddings en FP16 y control en FP32, lo que conviene como referencia para estudiar el impacto de cuantizar solo las capas lineales y la cabeza de salida.
- Entrenamiento o evaluación de herramientas propias sobre formatos propietarios: como los `.safetensors` se pueden abrir con cualquier lector de safetensors, el peso se puede inspeccionar para construir un cargador alternativo.
- Ajuste o evaluación de modelos matemáticos de tamano pequeno: sirve como versión compacta del modelo base cuando los recursos de memoria son limitados y se acepta una ligera pérdida de fidelidad en las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor advierte además de que las puntuaciones del modelo original corresponden a los pesos originales en el software del creador, no a esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 1,92 GB, de los cuales 1,03 GB son tensores int8b64, 0,47 GB son embeddings FP16 y el resto es despreciable en FP32. La memoria real en ejecución depende del motor, del contexto y de las cachés, datos que no se concretan.
- GPU recomendadas: no disponible. El formato requiere el motor Tensorwire, por lo que la lista de GPUs depende de aquel.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar a partir de la información proporcionada.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con transformers ni vLLM en esta disposición; no es un fichero GGUF y no sirve para llama.cpp. Para transformers o vLLM habría que usar el repositorio original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Carga con transformers/vLLM |
|---|---|---|---|---|---|
| `tensorwire/limite-1b-violetto-int8b64` | int8b64 + safetensors por capa | Repositorio de 1,92 GB | No disponible | Apache-2.0 | No (solo motor Tensorwire) |
| `paradigma-inc/limite-1b-violetto` | Pesos originales en BF16 | No disponible | No disponible | Apache-2.0 | Sí, según los ficheros indicados en `config.json` |
| Modelos de tamano similar de la misma categoria | No disponibles | - | - | - | - |

No se dispone de otras alternativas comparables con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- Los pesos de 8 bits no son idénticos a los del original, por lo que las respuestas pueden diferir.
- La conversión de los embeddings de BF16 a FP16 pierde bits en valores muy pequeños.
- El modelo está pensado para problemas matemáticos de una pregunta cada vez y el autor indica que no es un asistente general.
- `config.json` referencia dos ficheros Python del repositorio original que no están incluidos en este conjunto y que el motor Tensorwire no utiliza.
- Los benchmarks publicados en la tarjeta del modelo original no aplican a esta versión cuantizada.
- Los sesgos, riesgos y consejos de uso del modelo original se mantienen en esta versión.
- Licencia: Apache-2.0, igual que el original; la tarjeta señala que el repositorio no incluye fichero de licencia propio ni nombra un titular de derechos, y que el fichero `LICENSE` procede del texto estándar de apache.org.
- Esta versión no ha sido revisada por Paradigma; es trabajo de Tensorwire y las modificaciones se describen en la model card.
- Uso comercial: no hay restricciones documentadas en la información disponible, pero conviene revisar la tarjeta del modelo original antes de explotarlo en producción.
- No se puede inferir el tamaño del modelo ni la VRAM a partir del recuento de parámetros del repositorio, según la propia advertencia de la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/limite-1b-violetto-int8b64
- Modelo base: https://huggingface.co/paradigma-inc/limite-1b-violetto
- Tarjeta del modelo base (revisión referenciada): https://huggingface.co/paradigma-inc/limite-1b-violetto/blob/190ee8d9c6777b7c5f8e7592cc00caf495a90ca7/README.md
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
