# Zuz2/RUNE-PRO-GGUF

## Resumen
RUNE PRO GGUF es una distribucion cuantizada en formato GGUF del modelo MoE Qwen3.6-35B-A3B de Alibaba Cloud, publicada por el usuario Zuz2 bajo el proyecto RUNE. No se trata de un ajuste fino ni de un LoRA: la model card indica explicitamente que conserva los tensores originales y que la personalizacion consiste unicamente en metadatos descriptivos de cabecera. El archivo `rune-pro.gguf` emplea la cuantizacion dinamica `UD-Q3_K_XL` preparada por Unsloth y ocupa 16.845.511.776 bytes (aproximadamente 16,8 GB).

El modelo base es un transformer de tipo mixture-of-experts con arquitectura `qwen35moe` y 34.660.610.688 parametros totales segun los metadatos del Hub. Esta orientado a conversacion en castellano e ingles, con soporte declarado para llama.cpp y compatibilidad con endpoints. Su relevancia practica radica en que permite ejecutar un MoE de ~35B parametros totales en equipos con VRAM limitada gracias a la cuantizacion Q3 dinamica, aunque el numero de parametros activos no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe (transformer MoE) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del artefacto: archivo `rune-pro.gguf`, tamano 16.845.511.776 bytes, SHA-256 `f29345938c947e3bae1b66881439926579fd8697d94af588073550603950147b`. El repo incluye `LICENSE` y `NOTICE` con la atribucion original.

## Arquitectura y entrenamiento
La arquitectura declarada es `qwen35moe`, correspondiente al modelo base Qwen3.6-35B-A3B de Alibaba Cloud, un transformer con capas de mezcla de expertos (MoE). El identificador del modelo base sugiere 35B parametros totales y del orden de 3B activos por token, pero el numero exacto de parametros activos no aparece en la informacion proporcionada y no se confirma en la model card.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni sobre fases de RLHF, DPO o ajuste por preferencias del modelo base en esta ficha. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa u otras). La unica intervencion del autor de esta revision es la cabecera de metadatos descriptivos; los tensores son los del modelo original cuantizado por Unsloth con el esquema `UD-Q3_K_XL`, que emplea matrices de importancia (imatrix) para preservar calidad en cuantizaciones bajas.

## Capacidades
- Generacion de texto conversacional en castellano e ingles, segun los idiomas declarados.
- Razonamiento y respuesta multi-turno (tag `conversational`).
- Ejecucion local mediante llama.cpp y compatibilidad con endpoints.
- Capacidad de codigo y matematicas: no confirmada en la informacion disponible; depende del modelo base Qwen3.6-35B-A3B.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso
- Asistente conversacional local en castellano: el modelo declara soporte para `es` y `en`, por lo que puede desplegarse con llama.cpp en estaciones de trabajo para atencion en ambos idiomas sin depender de APIs externas.
- Prototipado de chatbots con contexto multi-turno: el tag `conversational` y la compatibilidad con endpoints permiten integrarlo en backends tipo OpenAI-compatible para pruebas de producto.
- Inferencia en equipos con VRAM limitada: al ser un MoE cuantizado a Q3 dinamico (~16,8 GB en disco), es adecuado para entornos donde un modelo denso de 35B no cabria en memoria.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad de `UD-Q3_K_XL` frente a cuantizaciones mayores del mismo modelo base en tareas de generacion y razonamiento.
- Despliegue en servidores de desarrollo con llama.cpp: el formato GGUF y la compatibilidad con endpoints facilitan servir el modelo en pipelines internos de pruebas.
- Generacion de texto en ingles y castellano para tareas de redaccion asistida: el soporte bilingue declarado permite usarlo en flujos de resumen y reescritura, siempre que se valide la calidad frente al modelo base.
- Investigacion sobre modelos MoE cuantizados: el repo incluye hash SHA-256 y metadatos de arquitectura, lo que facilita la reproducibilidad de experimentos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el archivo pesa 16.845.511.776 bytes (~16,8 GB); se necesita al menos esa cantidad de memoria mas espacio para la cache KV, cuyo tamano depende de la longitud de contexto (no disponible). Como referencia practica, prever 20-24 GB de memoria total para contexto moderado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del artefacto, encajan GPUs con 24 GB o mas (por ejemplo RTX 4090, A6000, L40S) o configuraciones con offload a RAM.
- Cabe en consumer GPU: si, en GPUs de 24 GB como la RTX 4090, con margen limitado para contexto; en GPUs de 16 GB requeriria offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y servidores compatibles con GGUF/endpoints; Ollama, vLLM o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUNE PRO GGUF (esta ficha) | 34.660.610.688 | no disponible | UD-Q3_K_XL (GGUF) | apache-2.0 | Hugging Face (Zuz2/RUNE-PRO-GGUF) |
| Qwen3.6-35B-A3B (base) | ~35B (segun nombre) | no disponible | safetensors y GGUF (Unsloth) | no disponible en esta ficha | Hugging Face (Qwen/Qwen3.6-35B-A3B) |
| Qwen3.6-35B-A3B-GGUF (Unsloth) | ~35B (segun nombre) | no disponible | varias GGUF, incluida UD-Q3_K_XL | no disponible en esta ficha | Hugging Face (unsloth/Qwen3.6-35B-A3B-GGUF) |

La comparativa se limita al modelo base y a la cuantizacion de origen, ya que no se han proporcionado datos de otros modelos alternativos de la misma categoria.

## Limitaciones y advertencias
- No es un ajuste fino: la model card afirma que los tensores son los del modelo original y que la personalizacion es solo de metadatos. No debe esperarse un comportamiento distinto al del modelo base.
- La cuantizacion `UD-Q3_K_XL` es agresiva (3 bits), por lo que puede degradar la calidad en tareas sensibles a precision frente a cuantizaciones Q4/Q5/Q8 o a los pesos originales.
- Requiere una cantidad importante de RAM/VRAM; la propia model card remite a los requisitos y avisos del proyecto RUNE.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje; debe validarse en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Longitud de contexto: no disponible, lo que impide garantizar el rendimiento en conversaciones largas.
- Idiomas: solo se declaran `es` y `en`; el rendimiento en otros idiomas no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero la model card aclara que no se otorgan derechos de marca sobre nombres de terceros.
- El repo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces
- Hugging Face: https://huggingface.co/Zuz2/RUNE-PRO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantizacion de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Proyecto RUNE: https://github.com/ZyPlexor/RUNE
