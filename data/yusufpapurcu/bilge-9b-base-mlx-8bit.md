# yusufpapurcu/Bilge-9B-base-mlx-8bit

## Resumen

Bilge-9B-base-mlx-8bit es una cuantizacion en 8 bits del modelo base Bilge-9B-base, desarrollado por BILGEM-AI (Turquia) y convertida al formato MLX por el usuario yusufpapurcu. Se trata de un modelo de generacion de texto de aproximadamente 9.000 millones de parametros, construido sobre la arquitectura Qwen3, que hereda el soporte bilingue turco-ingles de la familia Bilge. El repositorio se distribuye bajo la licencia comunitaria bilge-community-1.0 y requiere acceso restringido (gated) en Hugging Face.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 9B en hardware de Apple Silicon mediante MLX, con pesos ya cuantizados a 8 bits en safetensors. Al derivar de Qwen3, incorpora las innovaciones de esa arquitectura (atencion con sesgo QK-Norm, RoPE) y el enfoque de entrenamiento de BILGEM-AI orientado al turco. Es una opcion poco difundida (2 descargas en el momento de la consulta) pero tecnicamente interesante para entornos macOS.

No se dispone de informacion publica sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni los resultados de benchmarks en la informacion proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (no disponible el detalle exacto de capas) |
| Parametros totales | aproximadamente 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 9,6 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base emplea una arquitectura transformer densa derivada de Qwen3, segun indica la etiqueta `qwen3` del repositorio. Qwen3 introduce mejoras como QK-Norm en la atencion, normalizacion RMSNorm y codificacion posicional rotatoria (RoPE), aunque no se detalla en la informacion disponible si BILGEM-AI modifico estos componentes. Al ser un modelo "base" (sin sufijo instruct o chat), no ha pasado por fases de alineacion como RLHF o DPO orientadas a instrucciones, lo que implica que su uso previsto es la continuacion de texto y el ajuste fino posterior.

La version aqui descrita es una cuantizacion a 8 bits realizada con MLX, el framework de Apple para inferencia en silicio unificado. La cuantizacion reduce el peso del repositorio a 9,6 GB y permite ejecucion en Macs con memoria unificada suficiente. No se dispone de datos sobre el volumen de tokens de entrenamiento, la mezcla de datos (proporcion turco/ingles) ni las tecnicas de entrenamiento empleadas por BILGEM-AI.

## Capacidades

- Generacion de texto autoregresiva en turco e ingles.
- Modelo base: no incluye alineacion para instrucciones ni modo chat por defecto; requiere prompting de continuacion o ajuste fino.
- Razonamiento y conocimiento general heredados de la arquitectura Qwen3 (sin datos de benchmark disponibles).
- Capacidad de ajuste fino (fine-tuning) para tareas especificas, al ser un modelo base.
- Soporte de tool calling: no disponible de forma nativa en un modelo base sin ajuste.
- Capacidades de agente multi-paso: no disponibles sin post-entrenamiento.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Continuacion de texto en turco: el modelo puede emplearse para generar texto coherente en turco en tareas de redaccion asistida, aprovechando su entrenamiento bilingue.
- Ajuste fino para dominios verticales: al ser un modelo base, es adecuado como punto de partida para fine-tuning supervisado en sectores como legal, sanitario o financiero en turco.
- Investigacion en procesamiento del lenguaje turco: util para experimentos academicos sobre modelos de 9B en un idioma de recursos medios.
- Generacion de datos sinteticos: puede producir corpus en turco para aumentar datasets de entrenamiento de otros modelos.
- Prototipado en Apple Silicon: gracias al formato MLX 8-bit, permite experimentar con un modelo de 9B en Macs sin GPU dedicada, agilizando iteraciones de investigacion.
- Traduccion asistida turco-ingles: mediante prompting de continuacion y ejemplos, puede apoyar tareas de traduccion en pipelines internos.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de la cuantizacion 8-bit MLX frente al modelo original en tareas de perplexity.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 9,6 GB en 8 bits; se recomienda al menos 12-16 GB de memoria unificada para inferencia comoda con contexto moderado.
- GPU recomendadas: en el ecosistema MLX, Apple Silicon (series M1/M2/M3/M4, preferiblemente con 16 GB o mas de memoria unificada). Para el modelo base en otros formatos, GPU NVIDIA con 16-24 GB (RTX 4090, A100) serian adecuadas.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 16 GB o superior; en NVIDIA, una RTX 4090 (24 GB) puede alojar el modelo cuantizado.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para servidores locales; el modelo base podria convertirse a GGUF para llama.cpp/Ollama, pero no se distribuye en ese formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-base-mlx-8bit | ~9B | no disponible | bilge-community-1.0 (gated) | Hugging Face, MLX 8-bit |
| Qwen3-8B | ~8B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen) | Hugging Face, amplia variedad de formatos |
| Llama 3.1 8B | ~8B | 128K (segun model card publica) | Llama 3.1 Community License | Hugging Face, GGUF, MLX, etc. |
| Mistral 7B | ~7B | 32K (segun model card publica) | Apache 2.0 | Hugging Face, multiples formatos |

La comparativa se limita a datos publicos de cada familia; no se dispone de benchmarks de Bilge-9B para comparar rendimiento real.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia bilge-community-1.0 en Hugging Face antes de descargar.
- Licencia "other": las condiciones de uso comercial deben revisarse en el texto de bilge-community-1.0; no se garantiza permiso comercial automatico.
- Modelo base sin alineacion: no es adecuado para uso directo en chat o atencion al cliente sin ajuste fino previo.
- Riesgo de alucinacion y sesgos: al no haber pasado por RLHF, puede reproducir sesgos de los datos de entrenamiento y generar contenido factualmente incorrecto.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta garantizado.
- Cuantizacion 8-bit: puede degradar ligeramente la calidad frente al modelo original en tareas sensibles.
- Comunidad reducida (2 descargas, 0 likes): poca validacion externa y soporte limitado.
- No se dispone de informacion sobre contexto maximo, por lo que no se recomienda asumir ventanas largas sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-9B-base-mlx-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Framework MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
