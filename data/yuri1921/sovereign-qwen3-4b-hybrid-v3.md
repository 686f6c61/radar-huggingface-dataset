# yuri1921/Sovereign-Qwen3-4B-Hybrid-v3

## Resumen

Sovereign-Qwen3-4B-Hybrid-v3 es un contenedor de un solo archivo en formato AGIX v3 (`sovereign_qwen3_4b.agix`, 3.182.346.890 bytes) publicado por el usuario yuri1921. No es un modelo nuevo entrenado desde cero, sino un empaquetado que incrusta como núcleo base el GGUF Q4_K_M de Qwen/Qwen3-4B-GGUF (licencia Apache-2.0) junto a dos bloques adicionales de almacenamiento: una reserva plástica y un bloque denominado hipocampo. Está diseñado como fichero de cerebro canónico para la aplicación Android Nexus Architect, que extrae el bloque 1 en el dispositivo y lo ejecuta con llama.rn.

El valor técnico del artefacto reside en el formato contenedor, no en el modelo: un archivo único paginado de 4096 bytes con cabecera mágica `AGIX` versión 3, orientado a despliegue on-device y sin dependencias de ficheros externos. El modelo subyacente es un transformer denso de 4B parámetros de la familia Qwen3, cuantizado en Q4_K_M para inferencia en CPU/GPU móvil.

La relevancia es limitada pero concreta: simplifica el empaquetado y la distribución de pesos cuantizados para aplicaciones móviles con estado persistente separado del modelo. No hay datos publicados de benchmarks, idiomas ni evaluación de los bloques 2 y 3 en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B); contenedor AGIX v3 paginado a 4096 bytes |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (bloque 1, base); bloques 2 y 3 sin cuantizacion ejecutable |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (extraible del contenedor) y AGIX v3 (contenedor propietario) |

Datos adicionales del contenedor:

| Campo | Valor |
|---|---|
| Nombre de fichero | sovereign_qwen3_4b.agix |
| Tamano | 3.182.346.890 bytes |
| SHA-256 | d17d83eb0b53dd4878e726d0d08999c9750692955dd04c1b9858b91251e3b44c |
| Magic / version | AGIX / 3 |
| Pagina | 4096 bytes |
| Bloque 1 (Base Cortex) | offset 4.096, 2.497.280.544 bytes |
| Bloque 2 (reserva plastica, almacenamiento) | offset 2.497.286.144, 681.574.400 bytes |
| Bloque 3 (hipocampo, almacenamiento) | offset 3.178.860.544, 3.486.346 bytes |

## Arquitectura y entrenamiento

El bloque ejecutable (bloque 1) es el GGUF Q4_K_M de Qwen/Qwen3-4B-GGUF, un transformer denso de 4.000 millones de parámetros. No se ha realizado entrenamiento adicional por parte del autor del contenedor: no hay destilación, fine-tuning, RLHF ni DPO documentados en la model card. La arquitectura, composición del dataset y número de tokens de entrenamiento corresponden exclusivamente a la familia Qwen3 y no se detallan en la información proporcionada.

La innovación del artefacto es el formato AGIX v3: un contenedor de archivo único con cabecera mágica `AGIX` y paginación de 4096 bytes que divide el fichero en tres bloques con roles diferenciados. El bloque 1 contiene los pesos cuantizados y se extrae en el dispositivo para ejecutarse con llama.rn; el bloque 2 (reserva plástica, 681.574.400 bytes) y el bloque 3 (hipocampo, 3.486.346 bytes) se almacenan pero la aplicación no los ejecuta, según indica la propia model card. Esto sugiere un diseño de memoria persistente o estado auxiliar reservado para versiones futuras de la aplicación Nexus Architect, sin implementación de inferencia documentada.

## Capacidades

- Generación de texto con el modelo base Qwen3-4B en cuantización Q4_K_M.
- Ejecución on-device mediante llama.rn en Android, extrayendo el bloque 1 del contenedor.
- Distribución en archivo único autocontenido con verificación de integridad mediante SHA-256.
- Almacenamiento estructurado de bloques auxiliares (reserva plástica e hipocampo) dentro del mismo fichero.
- Capacidades de razonamiento, código, matemáticas, tool calling y multilingüismo: heredadas del modelo base Qwen3-4B, pero no documentadas ni verificadas en la información disponible para este contenedor.
- Capacidades de visión, audio, agentes o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Aplicaciones Android de inferencia local: el contenedor AGIX v3 permite distribuir un modelo cuantizado en un solo fichero que la app Nexus Architect extrae y ejecuta con llama.rn, eliminando la gestión de ficheros GGUF separados y facilitando la verificación de integridad por SHA-256.
- Distribución de modelos en entornos con conectividad intermitente: un único archivo de 3,2 GB con todos los bloques permite descargar, cachear y validar el artefacto completo antes de su uso, reduciendo fallos parciales en la instalación.
- Prototipado de memoria persistente en asistentes móviles: los bloques 2 y 3 reservan espacio para estado auxiliar (reserva plástica e hipocampo), útil para experimentar con arquitecturas de memoria que almacenen contexto o adaptaciones junto al modelo sin modificar los pesos base.
- Inferencia en dispositivos sin GPU dedicada: la cuantización Q4_K_M de un modelo de 4B reduce el requisito de memoria a unos 2,5 GB para el bloque ejecutable, lo que permite ejecución en smartphones de gama alta con CPU ARM.
- Evaluación de formatos contenedores: investigadores que comparen AGIX v3 frente a GGUF plano, Ollama o safetensors pueden usar este artefacto para medir sobrecoste de extracción, tiempo de arranque y consumo de almacenamiento.
- Integración en pipelines de aplicaciones con empaquetado propio: el formato paginado a 4096 bytes con offsets conocidos permite escribir herramientas de lectura/escritura independientes del modelo para gestionar versiones de bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el bloque 1 ocupa 2.497.280.544 bytes (aproximadamente 2,5 GB) en Q4_K_M; se requiere al menos ese espacio más el overhead de llama.rn (estimación habitual de 0,3-0,8 GB adicionales para contexto y buffers).
- Almacenamiento: 3,2 GB para el contenedor completo; la app extrae el bloque 1, por lo que puede necesitar hasta unos 5,7 GB libres durante la extracción si no se libera el archivo original.
- GPU recomendadas: no hay requisitos publicados; el diseño apunta a ejecución on-device en Android con llama.rn (CPU ARM, posible aceleración con GPU móvil compatible con llama.cpp).
- GPU de escritorio: cabe en GPUs consumer de 4 GB o más si se extrae el bloque 1 como GGUF y se ejecuta con llama.cpp o vLLM (este último con soporte GGUF limitado). No hay datos de rendimiento publicados.
- Opciones de despliegue: llama.rn (destino principal declarado), llama.cpp, Ollama u otros runners compatibles con GGUF tras extraer el bloque 1. El contenedor AGIX v3 no es ejecutable directamente por esos runners.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sovereign-Qwen3-4B-Hybrid-v3 | 4B (base Qwen3-4B) | no disponible | Q4_K_M | apache-2.0 | AGIX v3 con GGUF embebido | Contenedor con bloques auxiliares; sin benchmarks |
| Qwen/Qwen3-4B-GGUF | 4B | no disponible en la informacion | GGUF (varias, incluye Q4_K_M) | apache-2.0 | GGUF | Modelo base oficial, sin bloques extra |
| Qwen/Qwen3-4B | 4B | no disponible en la informacion | safetensors | apache-2.0 | safetensors | Pesos originales sin cuantizar |
| Otros modelos de 3-4B on-device (p. ej. Llama 3.2 3B, Gemma 2 2B) | 2-3B | no disponible en la informacion | GGUF | licencias propias | GGUF | Alternativas de tamano comparable; comparativa no verificada |

La comparativa se limita a la familia Qwen3-4B porque no hay datos de rendimiento del contenedor que permitan contrastarlo con otras familias.

## Limitaciones y advertencias

- El contenedor no aporta mejoras de calidad sobre Qwen3-4B: los bloques 2 y 3 no se ejecutan según la model card, por lo que el rendimiento efectivo es el del GGUF Q4_K_M base.
- No hay benchmarks, evaluación de idiomas ni documentación de sesgos en la información disponible; no se puede verificar comportamiento en producción.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero el formato AGIX v3 y su especificación no están documentados como estándar abierto en la información proporcionada; conviene verificar compatibilidad antes de integrarlo en productos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos originales; para tareas de razonamiento o código sensible a exactitud, evaluar con datos propios.
- No se especifica longitud de contexto soportada ni idiomas; Qwen3-4B cubre varios idiomas, pero no está confirmado en esta ficha.
- Riesgo de alucinación inherente a un modelo de 4B cuantizado, sin medidas de mitigación documentadas.
- No usar el bloque 3 (hipocampo) como fuente de verdad persistente sin especificación del formato interno: la model card solo indica que se almacena, no que se ejecute.

## Enlaces

- Hugging Face: https://huggingface.co/yuri1921/Sovereign-Qwen3-4B-Hybrid-v3
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Paper, blog, repositorio o demo del contenedor AGIX v3: no disponibles en la información proporcionada.
