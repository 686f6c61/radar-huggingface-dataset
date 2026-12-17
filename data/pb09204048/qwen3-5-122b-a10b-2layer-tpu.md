# pb09204048/Qwen3.5-122B-A10B-2layer-TPU

## Resumen

Qwen3.5-122B-A10B-2layer-TPU es un checkpoint derivado del modelo Qwen/Qwen3.5-122B-A10B, publicado por el usuario pb09204048 en Hugging Face. Se trata de una copia no oficial con profundidad reducida a dos capas, creada específicamente para pruebas de integración de software y validación de infraestructura en TPU. El autor advierte explícitamente de que el modelo no debe usarse para inferencia de calidad ni como modelo desplegado en producción.

El modelo conserva la arquitectura MoE del original (con atención lineal Gated DeltaNet y atención completa, ambas con expertos enrutados y compartidos), pero al eliminar capas se destruye el cómputo entrenado. Los pesos retenidos mantienen sus valores originales, anchuras, número de expertos y formatos de almacenamiento, aunque las capas del decodificador original [0, 3] se remapean a [0, 1] y se omiten las capas auxiliares de predicción del siguiente token.

Con 6.996.442.608 parámetros en los pesos completos según los metadatos del Hub y un tamaño de repositorio de 14,0 GB, este checkpoint es relevante únicamente como herramienta de CI para verificar que un runtime compatible puede cargar y ejecutar una arquitectura Qwen3.5 MoE de ancho completo antes de pasar al modelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE con atención lineal Gated DeltaNet y atención completa, ambos con expertos enrutados y compartidos (profundidad reducida a 2 capas) |
| Parametros totales | 6.996.442.608 (según metadatos del Hub; el modelo base declara 122B-A10B en su nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.5-122B-A10B, un modelo MoE de Qwen con atención lineal Gated DeltaNet y atención completa. En esta copia se han eliminado capas del decodificador: los IDs originales [0, 3] se remapean en orden a [0, 1] con numeración base cero, y se omiten las capas auxiliares de predicción del siguiente token. La profundidad del decodificador, los horarios de capas y los nombres de tensores se actualizaron en consecuencia.

Los tensores retenidos conservan sus valores originales, anchuras, expertos y formatos de almacenamiento. El repositorio incluye un archivo `selection.json` con la revisión fijada, el mapeo y los hashes SHA-256. No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. El autor indica que el modelo no establece por sí solo compatibilidad de entrenamiento ni de servicio en TPU.

## Capacidades

- Generación de texto: no verificable en este checkpoint; el autor advierte de que el resultado será pobre.
- Razonamiento, código, matemáticas y visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso previsto: pruebas de integración de software y validación de carga de arquitectura MoE de ancho completo en runtimes compatibles.

## Casos de uso

- Pruebas de integración de CI: usar el checkpoint en pipelines de integración continua para verificar que un runtime compatible carga correctamente pesos safetensors de una arquitectura Qwen3.5 MoE, fijando la revisión del snapshot para reproducibilidad.
- Validación de carga en TPU: comprobar que la pila de software de aceleradores TPU reconoce los nombres de tensores, el mapeo de capas y los formatos de almacenamiento antes de pasar al modelo completo.
- Verificación de memoria del acelerador: estimar el consumo de memoria y los requisitos de precisión de los pesos de ancho completo antes de ejecutar el modelo base.
- Pruebas de compatibilidad de tokenizador y pipeline: validar que el tokenizador y los metadatos del pipeline del modelo base se integran correctamente en el runtime.
- Tests de regresión de actualizaciones de runtime: detectar cambios que rompan la carga de arquitecturas MoE con atención lineal y atención completa.
- Validación de scripts de descarga y snapshot: probar el flujo de descarga con la CLI de Hugging Face y la fijación de revisión antes de desplegar el modelo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor advierte explícitamente de que no debe usarse para comparaciones de calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 14,0 GB y los pesos son de ancho completo, por lo que el consumo real depende de la precisión y del runtime.
- GPU recomendadas: no disponible; el autor indica que se compruebe la memoria del acelerador y el soporte del modelo original y su precisión antes de ejecutar.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtimes compatibles con arquitectura Qwen3.5 MoE; el autor no confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-122B-A10B-2layer-TPU | 6.996.442.608 (según metadatos del Hub) | no disponible | apache-2.0 | Hugging Face, 2 descargas |
| Qwen/Qwen3.5-122B-A10B (base) | 122B-A10B (según nombre) | no disponible | no disponible | Hugging Face |
| Otros checkpoints de prueba de 2 capas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte de que saltar capas destruye el cómputo entrenado y que el resultado será pobre.
- No debe usarse para comparaciones de calidad de inferencia ni como modelo desplegado.
- Es un checkpoint no oficial, sin respaldo de Qwen.
- Este upload no establece por sí solo compatibilidad de entrenamiento ni de servicio en TPU.
- Los pesos son de ancho completo; deben comprobarse la memoria del acelerador y el soporte de precisión antes de ejecutar.
- Debe revisarse cualquier archivo Python del upstream antes de permitir código remoto.
- Licencia apache-2.0 en este repositorio; los términos del upstream se incluyen en el archivo LICENSE.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pb09204048/Qwen3.5-122B-A10B-2layer-TPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/tree/dc4d348443bc740c68e2d77492492c11606384d5
