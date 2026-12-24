# NTRanch/Qwen3-Coder-30B-A3B-Instruct-GGUF

## Resumen

NTRanch/Qwen3-Coder-30B-A3B-Instruct-GGUF es una copia espejo ("estate mirror") del archivo cuantizado en GGUF (formato Q4_K_M) del modelo Qwen3-Coder-30B-A3B-Instruct, desarrollado originalmente por Qwen (Alibaba). El propietario del repositorio, NTRanch, publica este espejo para archivado y re-descarga, sin modificaciones sobre los pesos originales.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 30.532.122.624 parametros totales (segun metadatos del Hub) y unos 3B de parametros activos, orientado a tareas de generacion de codigo, razonamiento agente y function calling. Su relevancia radica en que Qwen no publica un repositorio GGUF oficial para este modelo, por lo que espejos como este facilitan la ejecucion en entornos locales con llama.cpp y derivados.

El repositorio ocupa 18,6 GB y ofrece el archivo Q4_K_M con hash sha256 `2ba4ef479d6a67a67e8d2a9302031cdbf3b5f4cd7bac1cb610b881cd8e9fa407`, sin incidencias registradas (0 descargas, 0 likes) en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen3-Coder-30B-A3B-Instruct) |
| Parametros totales | 30.532.122.624 (metadatos Hub) |
| Parametros activos | No disponible (el nombre indica ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct: un transformer con capas de mezcla de expertos (MoE). El sufijo "A3B" del nombre indica aproximadamente 3.000 millones de parametros activos por token sobre un total de 30.532 millones. El repositorio espejo no aporta detalles adicionales sobre la composicion del dataset de entrenamiento, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF, DPO u otras.

El autor del espejo indica explicitamente que no añade modificaciones al modelo: los pesos son los originales convertidos a GGUF Q4_K_M. No se describe en la model card ningun mecanismo tecnico adicional (decodificacion especulativa, atencion lineal, etc.), por lo que estos datos quedan como no disponibles.

## Capacidades

- Generacion de codigo y asistencia de programacion (modelo especializado en codigo segun el nombre "Coder").
- Conversacion multi-turno (etiqueta `conversational`).
- Razonamiento en modo instruct (sufijo "Instruct").
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades de vision o audio: no disponible (no se mencionan).

## Casos de uso

- Autocompletado y asistencia de codigo en IDE local: el archivo GGUF Q4_K_M cabe en GPU de consumo con suficiente VRAM (ver requisitos), lo que permite ejecutar el modelo junto a editores como VS Code, Neovim o JetBrains mediante extensiones compatibles con llama.cpp u Ollama.
- Generacion de scripts y pruebas unitarias en pipelines CI: el modelo puede invocarse via llama.cpp o servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`) para producir codigo y tests en tareas repetitivas.
- Analisis y refactorizacion de codigo en memoria: con un transformer MoE de ~3B activos, la latencia por token es reducida, lo que permite iteraciones rapidas sobre ficheros de codigo medianos.
- Documentacion tecnica automatizada: generacion de docstrings y comentarios a partir de funciones, ejecutando el modelo en local para evitar enviar codigo propietario a servicios externos.
- Chat tecnico de soporte para desarrolladores: la etiqueta `conversational` y el modo instruct permiten mantener conversaciones multi-turno sobre APIs, librerias y errores de compilacion.
- Evaluacion comparativa de cuantizaciones: al ser un espejo con hash sha256 documentado, sirve como referencia reproducible para medir perdida de calidad frente al modelo original.
- Archivado y reproducibilidad en entornos aislados: el espejo es util cuando se requiere re-descargar exactamente los mismos bytes (hash contenido) en una infraestructura interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: el archivo GGUF ocupa aproximadamente 18,6 GB (tamaño del repo), por lo que se necesita al menos ~19-20 GB de VRAM para cargarlo en GPU, o bien configuraciones con offload parcial a CPU.
- GPU recomendadas: NVIDIA A100 40 GB, H100, L40S, RTX 6000 Ada, RTX 5090 (32 GB) para carga completa en GPU.
- GPU de consumo compatibles: RTX 4090 (24 GB) o RTX 3090 (24 GB) deberian cargar el cuantizado con margen; tarjetas de 16 GB requeriran offload parcial de capas a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`), y vLLM si soporta GGUF/quantizacion compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (original) | 30.532.122.624 | ~3B (segun nombre) | No disponible | Apache 2.0 | Hugging Face (oficial) |
| Este espejo GGUF Q4_K_M | 30.532.122.624 | ~3B (segun nombre) | No disponible | Apache 2.0 | Hugging Face (NTRanch) |
| Otros cuantizados GGUF del mismo base | No disponible | No disponible | No disponible | Apache 2.0 | No verificado en la informacion |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para contrastar rendimiento con modelos alternativos.

## Limitaciones y advertencias

- El repositorio no es oficial: es un espejo de terceros (NTRanch) y Qwen no publica un GGUF oficial para este modelo, por lo que debe verificarse el hash sha256 (`2ba4ef479d6a67a67e8d2a9302031cdbf3b5f4cd7bac1cb610b881cd8e9fa407`) antes de su uso en produccion.
- Los pesos estan cuantizados a Q4_K_M, lo que introduce perdida potencial de precision frente al modelo original en tareas sensibles (razonamiento aritmetico, generacion de codigo complejo).
- No hay informacion sobre sesgos ni sobre evaluaciones de seguridad.
- Riesgo de alucinacion: no documentado en la model card.
- Idiomas soportados no declarados; se recomienda validar el comportamiento en castellano antes de su despliegue.
- Licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base; revisese la model card original de Qwen para advertencias adicionales.
- Contexto maximo no disponible: deben probarse empíricamente los limites reales en llama.cpp.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta (2026-12-24): disponibilidad a largo plazo no garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
