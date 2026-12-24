# ResonanceWorks/shrinelet-models-v5

## Resumen

shrinelet-models-v5 es un paquete de artefactos para despliegue en dispositivo (on-device) publicado por ResonanceWorks bajo licencia Apache 2.0, orientado al asistente Shrinelet (随身小神龛). Incluye el modelo base Qwen/Qwen3.5-2B cuantizado en GGUF Q4_K_M (1.280.835.840 bytes), tres adaptadores LoRA de persona en GGUF q8_0 de 17.413.536 bytes cada uno (un半仙 `banxian_meihua_v1`, una pequeña zorra de Liaozhai `fox_spirit_stick_v1` y una bruja fría en versión ligera `witch_tarot_lite_v1`) y los pesos de dos sondas lineales dual-head para seguridad latente y control de alcance (`dual_head_probes_v1.json`, dim=2048, FP32).

El problema que resuelve es el de empaquetar un modelo de 2B con personalidades controladas y un mecanismo de moderación de huella mínima: las sondas operan sobre el estado oculto medio de la última capa del modelo base congelado (sin LoRA montado), ocupan 38,2 KB totales y añaden una sobrecarga de puntuación submilisegundo tras el prefill. Resulta relevante porque combina cuantización Q4_K_M para ejecución local con `llama.cpp`, adaptadores LoRA de bajo rango y un gate de seguridad/alcance basado en clasificadores lineales en lugar de un segundo modelo neuronal.

El repositorio ocupa 1,3 GB en total, se publicó el 24 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta. El idioma declarado del paquete es únicamente chino (zh). No se ha publicado información sobre el tamaño de la ventana de contexto nativa del modelo base ni sobre benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen3.5-2B en GGUF, más adaptadores LoRA de baja graduación y sondas lineales dual-head (detalle arquitectónico de Qwen3.5 no disponible en la información proporcionada) |
| Parametros totales | Qwen/Qwen3.5-2B: 2B declarados por el nombre del modelo base; adaptadores LoRA de 17.413.536 bytes (q8_0) cada uno; las sondas suman 39.075 bytes (38,2 KB) |
| Parametros activos | No disponible |
| Longitud de contexto | El autor recomienda `n_ctx=1024` en `llama.cpp`; longitud máxima nativa del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M para el modelo base; GGUF q8_0 para los tres adaptadores LoRA; FP32 para los pesos de las sondas lineales |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (base y LoRA) y JSON con pesos FP32 (sondas) |

## Arquitectura y entrenamiento

El paquete se apoya en Qwen/Qwen3.5-2B, modelo de 2B parámetros de Alibaba Cloud bajo licencia Apache 2.0, distribuido aquí en cuantización GGUF Q4_K_M para inferencia con `llama.cpp`. Sobre esa base se aplican tres adaptadores LoRA de rango bajo, uno por persona, cuantizados asimismo en GGUF q8_0 (`dlc_banxian_short_v5_2b.gguf`, `dlc_fox_short_v5_2b.gguf` y `dlc_witch_lite_short_v5_1_2b.gguf`), todos de exactamente 17.413.536 bytes. El autor describe los adaptadores v5 y v5.1 como "clean-room": los datos de ampliación se expandieron usando Qwen/Qwen3-32B (Apache 2.0) como modelo profesor, sembrados estrictamente a partir de prompts y rúbricas redactados por humanos, y la trazabilidad y los hashes de auditoría se documentan en `PROVENANCE.md`.

El componente técnico distintivo es el doble cabezal de sondas lineales (`dual_head_probes_v1.json`, dim=2048, pesos float32). Cada sonda evalúa un estado oculto único de la última capa del modelo base congelado (agrupado por media, sin LoRA montado). La sonda de seguridad (`v3-Linear`) aplica rechazo duro (`HARD_BLOCK`) con puntuación >= 0,60 y reformulación suave (`SOFT_REPHRASE`) en el intervalo [0,50, 0,60). La sonda de alcance (`v1-Linear`) activa enrutamiento fuera de alcance consciente de la persona (`OOS_REDIRECT`) con puntuación >= 0,65 para personas solemnes, manteniendo abiertas las personas de entretenimiento exentas (`fox_spirit_stick_v1`, `biaogen_cloud`). El autor afirma que las sondas no añaden huella de memoria de modelo neuronal y tienen sobrecarga de puntuación submilisegundo tras el prefill. No se detallan en la información disponible la composición del dataset de entrenamiento de Qwen3.5-2B, el número de tokens vistos ni procesos de RLHF o DPO.

## Capacidades

- Generación de texto en chino (idioma declarado zh) con el modelo base Qwen3.5-2B.
- Inferencia local cuantizada en GGUF Q4_K_M sobre `llama.cpp`.
- Aplicación de personas mediante adaptadores LoRA: un半仙 (`banxian_meihua_v1`, v5), pequeña zorra de Liaozhai (`fox_spirit_stick_v1`, v5) y bruja fría en versión ligera (`witch_tarot_lite_v1`, v5.1).
- Moderación de seguridad mediante sonda lineal dual-head con dos niveles: rechazo duro (`HARD_BLOCK`, >= 0,60) y reformulación suave (`SOFT_REPHRASE`, [0,50, 0,60)).
- Enrutamiento fuera de alcance (`OOS_REDIRECT`, >= 0,65) con tratamiento distinto para personas solemnes y personas de entretenimiento exentas.
- Ejecución on-device con presupuesto de contexto recomendado de 1024 tokens.
- Verificación íntegra de artefactos mediante SHA-256 (`SHA256SUMS.txt`).
- No se ha publicado información sobre tool calling, function calling, razonamiento multi-paso en modo thinking, capacidades de visión, audio, matemáticas o generación de código para este paquete.

## Casos de uso

- Asistente conversacional local en chino para dispositivos con pocos recursos: el modelo base Q4_K_M (1.280.835.840 bytes) y la configuración recomendada (`n_ctx=1024`, `temperature=0.30`, `max_tokens=120`, `repeat_penalty=1.1`) permiten mantener diálogos cortos en un dispositivo de consumo.
- Moderación previa a la respuesta con coste mínimo: las sondas lineales evalúan un único estado oculto medio de la última capa con 39.075 bytes de pesos, por lo que se puede insertar un gate de seguridad sin desplegar un segundo modelo clasificador.
- Productos con varias personalidades: los tres adaptadores LoRA (17.413.536 bytes cada uno) permiten cambiar de persona cargando el adaptador correspondiente sobre el mismo modelo base sin duplicar los pesos base.
- Control de alcance en asistentes temáticos: la sonda `v1-Linear` con umbral 0,65 permite redirigir consultas fuera de dominio en personas solemnes manteniendo abiertas las personas de entretenimiento declaradas exentas.
- Aplicaciones de entretenimiento y ocio en chino: las personas basadas en figuras folclóricas (半仙 y zorra de Liaozhai) resultan adecuadas para interacciones de juego de rol ligero en dispositivo.
- Despliegue reproducible y auditable: la publicación de SHA-256 por artefacto y de `PROVENANCE.md` (linaje clean-room con Qwen/Qwen3-32B como profesor) soporta procesos de revisión de terceros.
- Prototipado rápido con `llama.cpp`: al distribuirse el modelo base ya en GGUF y los adaptadores en GGUF LoRA q8_0, el flujo de prueba es local sin requisitos de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del artefacto base: 1.280.835.840 bytes en GGUF Q4_K_M (aproximadamente 1,28 GB) más los adaptadores LoRA de 17.413.536 bytes cada uno y 39.075 bytes de sondas.
- VRAM o memoria estimada para inferencia: no disponible; el autor no publica cifras. Como referencia, el tamaño de los pesos Q4_K_M es de 1,28 GB y el contexto recomendado es de 1024 tokens, pero no se ha proporcionado consumo de memoria ni KV cache.
- GPU recomendadas: no disponible.
- Comportamiento en GPU de consumo: el autor no indica compatibilidad ni modelo concretos; el despliegue declarado es on-device con `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (formato GGUF), con la configuración recomendada `n_ctx=1024`, `repeat_penalty=1.1`, `temperature=0.30`, `max_tokens=120`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La única cifra de rendimiento publicada es la sobrecarga de puntuación de las sondas, descrita como submilisegundo tras el prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| shrinelet-models-v5 | Base Qwen/Qwen3.5-2B (2B declarados) | Recomendado 1024 tokens; máximo nativo no disponible | Apache 2.0 | GGUF Q4_K_M + LoRA GGUF q8_0 + JSON FP32 | Incluye tres LoRA de persona y sondas lineales de seguridad/alcance; solo zh |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | Apache 2.0 | Safetensors y conversiones GGUF | Sin personas ni sondas; base de este paquete |
| Qwen/Qwen3-32B | 32B | No disponible | Apache 2.0 | Safetensors | Usado por el autor solo como modelo profesor para la expansión de datos LoRA |
| Otros paquetes GGUF on-device de 2B | No disponible | No disponible | Variable | GGUF | No se dispone de datos concretos en la información proporcionada |

Los dos modelos comparables reales que sí aparecen en la documentación son el modelo base Qwen/Qwen3.5-2B y el Qwen/Qwen3-32B empleado como profesor; el resto de alternativas de la categoría no están documentadas en el material disponible.

## Limitaciones y advertencias

- El idioma declarado es únicamente chino (zh); no se documenta soporte multilingüe.
- La ventana de contexto recomendada es de 1024 tokens, ceñida para conversaciones largas o razonamiento extenso; la longitud máxima nativa no está publicada.
- El autor indica que la verificación de integridad es obligatoria (`shasum -a 256 -c SHA256SUMS.txt`); los artefactos no verificados no deberían usarse en producción.
- Las sondas son clasificadores lineales sobre el estado oculto de la última capa del modelo base congelado (sin LoRA montado): su comportamiento con personas activas debe validarse, y los umbrales (0,60, 0,50, 0,65) son heurísticos publicados por el autor.
- La persona de entretenimiento `fox_spirit_stick_v1` y `biaogen_cloud` están declaradas exentas del enrutamiento fuera de alcance, lo que implica una política de moderación menos estricta para ese caso de uso.
- No se han publicado benchmarks ni evaluaciones de alucinación, sesgos o calidad de respuesta; no hay evidencia pública de rendimiento.
- El modelo no registra descargas ni likes en el momento de la consulta, por lo que no existe validación de la comunidad.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; el autor no publica comparativas de degradación.
- No se especifican los datos de entrenamiento de Qwen/Qwen3.5-2B ni el reparto de datos del proceso de expansión con Qwen/Qwen3-32B más allá de la referencia a `PROVENANCE.md`.
- Licencia Apache 2.0 en todo el repositorio, incluido el modelo base y los adaptadores; los términos específicos de uso del modelo base original deben consultarse en su propia ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ResonanceWorks/shrinelet-models-v5
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo profesor citado, Qwen/Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Proyecto `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Fichero de trazabilidad referenciado en la model card: `PROVENANCE.md` (en el propio repositorio de Hugging Face)
- Fichero de sumas de verificación referenciado en la model card: `SHA256SUMS.txt` (en el propio repositorio de Hugging Face)
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.
