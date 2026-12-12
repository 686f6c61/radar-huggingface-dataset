# reboorn/privacy

## Resumen

`reboorn/privacy` es un modelo derivado de Qwen3.5-4B, publicado por el usuario reboorn, especializado en deteccion de informacion sensible (PII) y ejecucion dinamica de politicas de privacidad en dispositivos. Segun su model card, se ha entrenado con un procedimiento denominado SchemaPO-v5.6 (variante A0, step-96, semilla 20261209) sobre una base SFT de 4B y se distribuye cuantizado en FP8 de grano fino (blockwise, `e4m3fn`). El modelo hereda la arquitectura multimodal de Qwen3.5, con torre visual y atencion lineal hibrida, y esta pensado para tareas de extraccion estructurada de entidades sensibles y aplicacion de reglas de politica en local.

El interes practico esta en que combina un tamano contenido (5.170 millones de parametros reales en safetensors, ligeramente superior a los 4B del nombre comercial por el encoder visual y las cabezas) con un formato de pesos FP8 que reduce el espacio en disco y la VRAM necesaria para inferencia, manteniendo la compatibilidad con `transformers`, vLLM y SGLang. Esto lo hace candidato a despliegues en estaciones de trabajo o incluso en GPU de consumo con suficiente memoria.

La licencia Apache 2.0 facilita su uso comercial, aunque la informacion publicada es escasa: no hay datos de benchmarks, idiomas declarados ni detalles sobre el dataset de entrenamiento mas alla de la referencia a la base SFT. La model card se limita a documentar el proceso de cuantizacion y la verificacion de carga de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y torre visual (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 blockwise `e4m3fn` (weight_block_size [128, 128], activacion dinamica); pesos sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer hibrido que combina capas de atencion estandar (`self_attn`) con capas de atencion lineal (`linear_attn`, con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y convolucion `conv1d`), ademas de una torre visual (`visual`) que lo habilita como modelo image-text-to-text. Sobre esta base se aplico un ajuste fino supervisado (referido como `Clean V3.2 SFT-4B`) y posteriormente el entrenamiento SchemaPO-v5.6, orientado a la deteccion de informacion sensible y a la ejecucion de politicas.

La cuantizacion afecta a 200 proyecciones lineales del modelo de lenguaje, que se almacenan en FP8 de grano fino con escala inversa en FP32; los embeddings, la cabeza de salida (`lm_head`), la torre visual, las proyecciones auxiliares de atencion lineal y todos los parametros de normalizacion se conservan en BF16. La model card reporta una verificacion de dequantizacion determinista con error relativo medio de 0,0274 y maximo de 0,0357, y una carga completa de 724/724 tensores sin advertencias en `transformers`. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extraccion de informacion sensible (PII) y clasificacion de datos personales.
- Ejecucion dinamica de politicas de privacidad definidas por esquema (SchemaPO).
- Generacion de texto conversacional en formato chat.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), util para detectar informacion sensible en capturas o documentos.
- Salida estructurada orientada a esquemas, segun el nombre del metodo de entrenamiento.
- Compatibilidad con tool calling y function calling: no confirmada en la informacion disponible.
- Razonamiento multi-paso y modo thinking: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Redaccion de PII en local: el modelo puede procesar textos o capturas antes de enviarlos a servicios en la nube, detectando nombres, direcciones o identificadores y sustituyendolos por marcadores, gracias a su torre visual y a la extraccion estructurada.
- Cumplimiento de privacidad en pipelines de datos: integrado como paso previo a un ETL, permite etiquetar registros con datos personales y aplicar reglas de politica antes de almacenarlos o compartirlos.
- Filtrado de documentos en atencion al cliente: analiza conversaciones y adjuntos para detectar informacion sensible y decidir si se redacta, se escala o se bloquea el contenido.
- Asistente de privacidad en estacion de trabajo: al ejecutarse en FP8 con un tamano contenido, puede desplegarse en una GPU local y actuar como guardia previo a la salida de datos del equipo.
- Analisis de imagenes con datos sensibles: la torre visual permite revisar capturas de pantalla, formularios escaneados o fotos para localizar identificadores antes de su publicacion.
- Generacion de politicas ejecutables: dado un esquema de politica, el modelo puede transformar requisitos en reglas aplicables sobre texto o imagenes, segun el enfoque SchemaPO.
- Prototipado de agentes de privacidad: su compatibilidad con vLLM y SGLang permite servirlo como endpoint y encadenarlo con otros modelos en flujos multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 54,2 GB en el repositorio, pero al estar en FP8 el modelo en memoria ronda los 5-6 GB de pesos; con cache KV y overhead de ejecucion, se estima un consumo de 8-12 GB en BF16/FP16 y algo menos en FP8, aunque no hay cifras oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en vLLM/SGLang con FP8 nativo; RTX 4090 o RTX 6000 Ada para inferencia en FP8.
- GPU de consumo: cabe previsiblemente en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizacion adicional; no confirmado por el autor.
- Opciones de despliegue: `transformers`, vLLM y SGLang con soporte de `FineGrainedFP8Config` (weight_block_size [128, 128]).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reboorn/privacy | 5.170 M | no disponible | Apache 2.0 | Hugging Face | FP8 blockwise, especializado en PII |
| Qwen/Qwen3.5-4B | ~4B (nominal) | no disponible | no disponible | Hugging Face | Modelo base generalista |
| Modelos de PII tipo GLiNER o Presidio | variable | variable | variable | Hugging Face / repos | Enfoques alternativos, no comparables directamente |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos, idiomas soportados ni evaluacion de calidad; el uso en produccion requiere validacion propia.
- Riesgo de alucinacion inherente a los modelos generativos; en tareas de extraccion de PII conviene validar la salida contra el esquema esperado.
- La cuantizacion FP8 introduce un error relativo de hasta el 3,57 % en los pesos, segun la verificacion del autor; puede afectar a tareas sensibles a precision.
- La model card no documenta el dataset de entrenamiento ni posibles restricciones de uso mas alla de la licencia Apache 2.0.
- El modelo tiene pocas descargas (92) y ningun like, por lo que su madurez y soporte comunitario son limitados.
- La fecha de creacion indicada (2026-11-22) es futura respecto a la informacion habitual; conviene verificar la procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reboorn/privacy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de transformers: https://github.com/huggingface/transformers
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
