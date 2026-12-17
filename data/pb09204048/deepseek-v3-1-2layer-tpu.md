# pb09204048/DeepSeek-V3.1-2layer-TPU

## Resumen

DeepSeek-V3.1-2layer-TPU es un checkpoint no oficial derivado de deepseek-ai/DeepSeek-V3.1, publicado por el usuario pb09204048 en Hugging Face. Se trata de una copia con profundidad reducida a dos capas, creada específicamente para pruebas de integración de software, no para inferencia de calidad. El autor advierte explícitamente de que el modelo produce salidas pobres porque se han eliminado capas del modelo original, destruyendo la computación entrenada.

El repositorio ocupa 15,8 GB y contiene pesos en formato safetensors con cuantización fp8. Los metadatos del Hub indican 13.944.134.912 parámetros totales, aunque el modelo base DeepSeek-V3.1 es un transformer MoE de gran escala; este checkpoint conserva únicamente dos capas del decoder (IDs 0 y 3 del original, remapeados a 0 y 1). La licencia declarada es MIT, heredada del modelo base.

Su relevancia es limitada: no es un modelo utilizable en producción ni para comparativas de rendimiento. Su único propósito es servir como fixture de pruebas para validar pipelines de carga, conversión y ejecución en entornos de CI, incluyendo compatibilidad con aceleradores TPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V3 (transformer MoE con MLA), reducida a 2 capas del decoder |
| Parametros totales | 13.944.134.912 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva de DeepSeek-V3.1 y conserva la arquitectura MLA (Multi-head Latent Attention) del modelo original, pero con solo dos capas del decoder: una capa MLA con feed-forward denso y otra capa MLA con expertos enrutados y compartidos. Los IDs de decoder originales [0, 3] se remapean en orden a [0, 1] con numeración base cero. Se actualizaron la profundidad del decoder, los schedules de capas y los nombres de tensores, y se omitieron las capas auxiliares de predicción del siguiente token.

Los tensores retenidos mantienen sus valores, anchuras, número de expertos y formatos de almacenamiento originales. El archivo selection.json del repositorio fija la revisión del modelo base, el mapeo de capas y los hashes SHA-256. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en la información disponible. El autor indica que saltar capas destruye la computación entrenada, por lo que este checkpoint no ha sido reentrenado ni ajustado.

## Capacidades

- No es un modelo funcional para generación de texto de calidad: el autor advierte que las salidas serán pobres.
- No se ha validado soporte de tool calling, function calling ni agentes.
- No se ha validado razonamiento multi-paso, matemáticas ni generación de código.
- No hay información sobre capacidades multilingües.
- No hay información sobre modo thinking, visión ni audio.
- Su única capacidad verificable es servir como fixture de integración para probar la carga de pesos con arquitectura deepseek_v3 y cuantización fp8.

## Casos de uso

- Pruebas de integración en CI: el checkpoint permite validar que un runtime compatible (por ejemplo, un cargador de safetensors con soporte para deepseek_v3 y custom_code) es capaz de leer los tensores, aplicar el mapeo de capas y ejecutar un forward pass sin errores, fijando la revisión del snapshot para reproducibilidad.
- Validación de pipelines de conversión de formatos: útil para comprobar que herramientas de conversión a GGUF u otros formatos manejan correctamente pesos fp8 y nombres de tensores remapeados.
- Pruebas de compatibilidad con TPU: el tag tpu sugiere su uso para verificar que un stack de ejecución en TPU reconoce la arquitectura y el formato de pesos, aunque el autor aclara que la subida por sí sola no establece compatibilidad de entrenamiento ni de serving en TPU.
- Verificación de gestión de memoria en aceleradores: al ser pesos de ancho completo, permite comprobar que el runtime calcula correctamente los requisitos de VRAM/HBM antes de cargar el modelo.
- Test de regresión de cargadores con custom_code: permite validar que el runtime revisa y ejecuta correctamente el código remoto asociado antes de permitir la carga.
- Benchmark de latencia de carga: sirve para medir tiempos de carga de un snapshot de 15,8 GB en distintos almacenamientos y aceleradores, sin que la calidad de salida sea relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repo ocupa 15,8 GB en fp8, por lo que la memoria necesaria será del orden de decenas de GB considerando pesos, buffers y overhead del runtime.
- GPU recomendadas: no disponible; el autor indica que se debe comprobar la memoria del acelerador y el soporte para el modelo original y su precisión antes de ejecutar.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 15,8 GB en fp8 supera la VRAM de la mayoría de GPUs de consumo, aunque no hay datos de requisitos reales.
- Opciones de despliegue: cualquier runtime que soporte la arquitectura deepseek_v3 con custom_code y pesos fp8; el autor recomienda descargar el snapshot completo con la CLI de Hugging Face y apuntar un runtime compatible al directorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V3.1-2layer-TPU | 13.944.134.912 | no disponible | MIT | Hugging Face, 0 descargas | Checkpoint de prueba con 2 capas; salida de baja calidad |
| deepseek-ai/DeepSeek-V3.1 | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (modelo base) | Modelo original completo; este checkpoint deriva de el |
| Otros checkpoints reducidos de prueba | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la informacion |

## Limitaciones y advertencias

- El autor advierte explícitamente de que saltar capas destruye la computación entrenada y que las salidas serán pobres; no debe usarse para comparativas de calidad de inferencia ni como modelo desplegado.
- No es un modelo oficial de DeepSeek; el crédito corresponde a deepseek-ai y los términos upstream están en el archivo LICENSE del repositorio.
- La licencia MIT se declara en el repositorio, pero conviene revisar los términos upstream del modelo base antes de cualquier uso comercial.
- El autor recomienda revisar cualquier archivo Python upstream antes de permitir la ejecución de código remoto (custom_code).
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma, dado que el modelo no está pensado para uso real.
- La subida no establece por sí sola compatibilidad de entrenamiento ni de serving en TPU.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pb09204048/DeepSeek-V3.1-2layer-TPU
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.1/tree/c0781d039fb7a1ba2abc4add0bdc293e92d2b8db
- Archivo de selección y hashes: https://huggingface.co/pb09204048/DeepSeek-V3.1-2layer-TPU/blob/main/selection.json
