# reverie-studio/LTX-2-19b-LoRA-Camera-Control-Dolly-Out

## Resumen

LTX-2 19B LoRA Camera Control Dolly Out es un adaptador LoRA de control de cámara para el modelo de generación de vídeo LTX-2 de Lightricks, alojado en Hugging Face por reverie-studio como espejo sin modificaciones del release oficial de Lightricks. El adaptador induce un movimiento de cámara de tipo "dolly out" (la cámara retrocede respecto a la escena) en generaciones text-to-video sobre el modelo base LTX-2 de 19 mil millones de parámetros.

El fichero principal, `ltx-2-19b-lora-camera-control-dolly-out.safetensors`, es idéntico byte a byte al publicado por Lightricks (mismo tamaño y SHA-256 que upstream, commit `5e5fba47ca3c7aa7e8058490cfdbe3b67a115049`). El repositorio ocupa 0,3 GB e incluye copias de la licencia, la política de uso aceptable y el README original.

Es relevante porque permite controlar de forma explícita y reproducible un movimiento de cámara concreto en pipelines de generación de vídeo con LTX-2, sin necesidad de reentrenar ni de cuentas adicionales en Hugging Face, y con la trazabilidad de ser un espejo verificable del artefacto oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Lightricks/LTX-2; arquitectura interna del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; tamaño del repo 0,3 GB); modelo base LTX-2 de 19B según el nombre del repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones del LoRA no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2 Community License Agreement (fecha 5 de enero de 2026), con restricciones de uso (párrafo 4 y Anexo A) y política de uso aceptable |
| Formato de pesos | safetensors (`ltx-2-19b-lora-camera-control-dolly-out.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo orientado al control de movimiento de cámara, diseñado para aplicarse sobre el modelo base Lightricks/LTX-2 (referenciado como `base_model_relation: adapter`). El pipeline declarado es `text-to-video`. La arquitectura interna del modelo base, el detalle de los módulos objetivo del LoRA, el rango, el alpha y los datos de entrenamiento no están documentados en la información disponible.

Ambos repositorios (el original de Lightricks y el espejo de reverie-studio) están publicados el 2 de enero de 2027; reverie-studio indica que el fichero es el release propio de Lightricks, sin cambios, con `SHA256SUMS` para verificación de integridad. No consta información sobre técnicas de entrenamiento, dataset, RLHF/DPO ni optimizaciones de inferencia.

## Capacidades

- Control de movimiento de cámara de tipo dolly out (retroceso de cámara) en generación de vídeo a partir de texto via LTX-2.
- Aplicación como adaptador sobre el modelo base: requiere cargar Lightricks/LTX-2 y el LoRA en el pipeline de inferencia correspondiente.
- Comportamiento esperable heredado del modelo base (generación de vídeo, resolución, duración, soporte de imagen/vídeo condicional, etc.): no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no aplicable / no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad específica: inducción de un movimiento de cámara dolly out controlado, combinable con prompts text-to-video de LTX-2.

## Casos de uso

- **Secuencias de apertura cinematográficas:** aplicar el LoRA junto con un prompt descriptivo para generar planos de apertura que retroceden desde un sujeto hacia el entorno, un movimiento clásico de establishing shot. La aplicación del adaptador fija el movimiento sin necesidad de describirlo en el prompt.
- **Transiciones entre planos de conversación:** generar tomas de salida de dolly out para cortar de un plano medio a un plano general manteniendo coherencia de movimiento con la toma siguiente en montaje.
- **Vídeo publicitario y de producto:** generar planos que revelan progresivamente el contexto de un producto (retroceso de cámara desde primer plano a plano general) para vídeos cortos de e-commerce o redes sociales.
- **Prototipado rápido de storyboards en preproducción:** sustituir previzualizaciones previas combinando prompts de guion con este LoRA para validar la intención de cámara antes de rodar.
- **Generación de material de stock con movimiento controlado:** producir clips con movimiento de cámara consistente y repetible para librerías de vídeo, aplicando el mismo LoRA en todos los clips para alcanzar un estilo de cámara homogéneo.
- **Pipelines de vídeo automatizados sobre LTX-2:** integrar el LoRA en un flujo de texto-a-vídeo por lotes (por ejemplo, generando variantes de un mismo prompt con distintos movimientos de cámara, seleccionando el dolly out como variante), verificando integridad con `SHA256SUMS` antes de la ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco, por lo que su carga en memoria es pequeña; el requisito real viene determinado por el modelo base Lightricks/LTX-2 de 19B.
- VRAM estimada para el modelo base en inferencia: no disponible en la información proporcionada; para un modelo de vídeo de 19B cabe esperar necesidades de decenas de GB en precisión nativa, pero no hay datos confirmados.
- GPU recomendadas: no disponibles.
- ¿Cabe en GPU de consumo? No disponible (el LoRA sí; el modelo base de 19B no está caracterizado en la información disponible).
- Opciones de despliegue: no disponibles (pipeline `text-to-video` de Hugging Face Transformers/Diffusers según el estándar de LTX-2, sin confirmar en la documentación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | LTX-2 19B LoRA Camera Control Dolly Out (reverie-studio) | LTX-2 19B LoRA Camera Control Dolly Out (Lightricks) | Modelo base Lightricks/LTX-2 |
|---|---|---|---|
| Tipo | Espejo LoRA | LoRA original | Modelo base |
| Tamaño | 0,3 GB | No disponible (mismo fichero) | No disponible (19B por nombre) |
| Licencia | LTX-2 Community License | LTX-2 Community License | LTX-2 Community License |
| Relación | Adapter (`base_model_relation: adapter`) | Adapter | Base |
| Identidad de fichero | Byte a byte igual al upstream | Referencia | No aplica |

Otros modelos de vídeo comparables (Wan, HunyuanVideo, CogVideoX, etc.): no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo sin modificación del release de Lightricks; no afiliado ni respaldado por Lightricks, y sin garantía de soporte por parte de reverie-studio.
- La licencia LTX-2 Community License impone restricciones de uso: se aplican en su totalidad el párrafo 4 y el Anexo A (restricciones de uso), además de la política de uso aceptable del licenciante. Entidades con ingresos anuales iguales o superiores a 10.000.000 USD requieren una licencia comercial de pago de Lightricks.
- Uso comercial sujeto a verificación de la licencia y de la política de uso aceptable antes de cualquier despliegue en producción.
- La información sobre el modelo base (idiomas, contexto, cuantización, arquitectura interna) no está disponible; cualquier decisión de despliegue requiere consultar la documentación de LTX-2.
- Al ser un LoRA, no funciona de forma autónoma: requiere el modelo base LTX-2 y un pipeline de inferencia compatible.
- No hay datos de benchmarks ni de rendimiento publicados; no se puede evaluar cuantitativamente la calidad del movimiento de cámara frente a otros adaptadores.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada (aplica lo que documente el modelo base).
- Repositorio recién creado (0 descargas, 0 likes): sin evidencia comunitaria de calidad ni resultados reproducibles por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reverie-studio/LTX-2-19b-LoRA-Camera-Control-Dolly-Out
- Repositorio original de Lightricks: https://huggingface.co/Lightricks/LTX-2-19b-LoRA-Camera-Control-Dolly-Out
- Modelo base: https://huggingface.co/Lightricks/LTX-2
- Licencia LTX-2 Community License: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Repositorio GitHub LTX-2: https://github.com/Lightricks/LTX-2
