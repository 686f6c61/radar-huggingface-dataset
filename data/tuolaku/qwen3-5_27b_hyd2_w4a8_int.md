# tuolaku/qwen3.5_27b_hyd2_w4a8_int

## Resumen

`tuolaku/qwen3.5_27b_hyd2_w4a8_int` es un text encoder extraido del modelo multimodal HydraLabs/MAGI-2-Abliterated y cuantizado en formato LatentFlow W4A8 int, pensado para integrarse en el flujo de trabajo de MAGI-2-ComfyUI. Su proposito no es la generacion de texto conversacional, sino codificar prompts en representaciones vectoriales de texto que alimentan el pipeline de generacion de video/imagen de MAGI-2. El modelo tiene como base Qwen/Qwen3.5-27B, del que hereda arquitectura, tokenizer y chat template sin cambios.

La relevancia practica de esta ficha radica en que reduce el peso de un text encoder de 27B en BF16 (55,59 GB) a un unico fichero safetensors de 18,25 GB mediante cuantizacion asimetrica W4A8 int, manteniendo rasgos del ajuste HYD2 (abliteracion rank-1 en 92 matrices de proyeccion de las capas 16–61). El repositorio no esta pensado para uso generalista fuera de ComfyUI ni de los loaders W4A8 compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 que combina capas de `linear_attn` y `self_attn` (según los modulos editados en el modelo card: `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.down_proj`) |
| Parametros totales | ~27B (heredados de Qwen3.5-27B; el modelo card no indica recuento exacto) |
| Parametros activos | No disponible (no se documenta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LatentFlow `W4A8 int` (`asym_w4a8_int8` + ConvRot 256, `group_size` 16, `int8_tensorwise` en embeddings); 519 capas convertidas / 680 mantenidas; 410 markers `asym_w4a8_int8` + 109 `int8_tensorwise` |
| Idiomas soportados | No disponible |
| Licencia | `magi-model-community-license-v1` (fuente MAGI-2) + Apache-2.0 para la porcion Qwen3.5-27B |
| Formato de pesos | safetensors (`qwen3.5_27b_hyd2_w4a8_int.safetensors`, 18.253.926.443 bytes) |

## Arquitectura y entrenamiento

El modelo es un text encoder de Qwen3.5-27B cuyas capas combinan atencion lineal (`linear_attn.out_proj`) con atencion estandar (`self_attn.o_proj`), lo que sugiere un diseno hibrido derivado de Qwen3.5. Sobre el modelo base, HydraLabs aplico una edicion de abliteracion consistente en 92 ablaciones rank-1 en las capas 16–61 (35 `linear_attn.out_proj`, 11 `self_attn.o_proj`, 46 `mlp.down_proj`), documentadas en `HYD2-CHANGES.json`. El tokenizer, el chat template y la configuracion son identicos al Qwen3.5-27B original.

La cuantizacion posterior se realizo con LatentFlow en formato W4A8 int, con ConvRot 256 y group size 16, segun `HYD2-W4A8-MANIFEST.json`. El tensor resultante tiene 3.057 tensores, con un error relativo medio de pesos del 5,98% frente al modelo original. La verificacion realizada por el autor sobre 3 prompts reporta cosine 0,9977–0,9985 y error L2 relativo 5,52%–6,74% respecto al W4A8 de Qwen3.5-27B sin editar, valores del mismo orden que la divergencia del BF16 HYD2 frente a la version original (1,99%–6,11%). No se ha publicado comparativa directa de BF16 HYD2 contra W4A8 HYD2 ni validacion con generacion completa de video.

## Capacidades

- Codificacion de prompts de texto a representaciones latentes consumibles por los pipelines de MAGI-2-ComfyUI.
- Integracion directa con el nodo `MAGI-2 · Text Encode` mediante el loader W4A8 incorporado.
- Compatibilidad con el nodo nativo `Load CLIP` de ComfyUI usando el tokenizer `qwen35_tokenizer` integrado.
- Acepta referencias R2V solo a traves del encoder W4A8 interno; no admite conexion por linea `clip`.
- Hereda el comportamiento linguistico y el chat template de Qwen3.5-27B (idiomas concretos no documentados).
- Capacidades de generacion de texto, tool calling o agentes: no documentadas en este repositorio, al estar empaquetado como text encoder de un pipeline de generacion visual.
- Seleccion explicita en el nodo `MAGI-2 · Text Encode`: el modo `auto` prefiere `qwen3.5_27b_w4a8_int.safetensors` y este fichero debe indicarse manualmente.

## Casos de uso

- Generacion de video con MAGI-2 en ComfyUI: usar este fichero como text encoder para obtener representaciones de prompt editadas con HYD2 sin necesidad de cargar el encoder completo en BF16, lo que reduce la huella en VRAM y disco.
- Flujos de imagen-a-video y texto-a-video en equipos con VRAM limitada: el peso de 18,25 GB permite cargar el encoder en GPUs de 24 GB junto con el resto del pipeline siempre que el scheduler de memoria lo soporte; el autor no publica cifras concretas de VRAM pico.
- Investigacion de efectos de abliteracion sobre text encoders: los cambios HYD2 se conservan tras cuantizar a W4A8 (cosine > 0,997 frente al W4A8 original), lo que permite estudios comparativos de sesgo y calidad sin reentrenar.
- Comparativas de cuantizacion en produccion: comparar las salidas de este encoder con la variante `qwen3.5_27b_w4a8_int` original usando `feature_compare.json` como linea base para validar regresiones.
- Replicacion de prompts con plantilla Qwen3.5: al mantener tokenizer y chat template originales, se puede reutilizar exactamente el mismo pipeline de tokenizacion que otros modelos Qwen3.5-27B sin adaptaciones.
- Despliegue rapido en entornos ComfyUI con cacheo de text encoders: el fichero unico safetensors simplifica distribucion y reduce tiempo de carga frente a checkpoints BF16 fragmentados.
- Evaluacion de pipelines R2V con MAGI-2: aunque R2V exige el encoder W4A8 interno, este modelo sirve como referencia para comparar prompts de referencia procesados con y sin la edicion HYD2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta metricas de similitud de caracteristicas de texto frente al W4A8 original (cosine 0,9977–0,9985, L2 relativo 5,52%–6,74%), que no constituyen benchmarks estandar.

## Requisitos de hardware

- Peso en disco: 18,25 GB para el safetensors; se requiere ademas el directorio `models/text_encoders/Qwen3.5-27B/` con tokenizer y config JSON (no incluidos en este repo).
- VRAM estimada para inferencia: no publicada por el autor. La cifra de referencia es el tamano del peso (18,25 GB) mas las activaciones del contexto de prompt; en el modelo card no se documentan margenes.
- GPU recomendadas: no especificadas. Por tamano del fichero, encajan GPUs con >=24 GB (RTX 3090/4090, A5000, A6000, L40S, L4) siempre que el loader W4A8 soporte la arquitectura; en GPUs de 16 GB no es viable cargar el fichero completo.
- Compatibilidad con GPUs de consumo: en RTX 4090 (24 GB) o RTX 3090 (24 GB) el encoder cabe pero deja poco margen para el resto del pipeline MAGI-2; no se publican pruebas en consumo.
- Opciones de despliegue: ComfyUI con el nodo `MAGI-2 · Text Encode` (loader W4A8 integrado) o el nodo `Load CLIP` de ComfyUI con `qwen35_tokenizer`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`qwen3.5_27b_hyd2_w4a8_int`) | ~27B | no disponible | LatentFlow W4A8 int, 18,25 GB | MAGI Community + Apache-2.0 (parte Qwen) | Hugging Face, 0 descargas, 0 likes |
| `qwen3.5_27b_w4a8_int` (encoder original en MAGI-2) | ~27B | no disponible | LatentFlow W4A8 int | MAGI Community + Apache-2.0 | Usado como encoder por defecto en `auto` de MAGI-2-ComfyUI |
| `HydraLabs/MAGI-2-Abliterated` (fuente BF16) | ~27B (encoder) | no disponible | BF16, 55,59 GB el encoder | MAGI Model Community License v1.0 | Hugging Face |
| `Qwen/Qwen3.5-27B` (base) | ~27B | no disponible | safetensors (BF16) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer jerarquias de calidad entre estas variantes.

## Limitaciones y advertencias

- Licencia: `magi-model-community-license-v1` con clausulas adicionales de investigacion; es necesario revisar `LICENSE`, `NOTICE` y el directorio `licenses/` antes de cualquier uso comercial. La porcion Qwen3.5-27B queda bajo Apache-2.0, pero el marco conjunto del pipeline MAGI-2 impone restricciones adicionales.
- El fichero no incluye tokenizer ni config JSON: dependes de `models/text_encoders/Qwen3.5-27B/` o de usar el tokenizer interno `qwen35_tokenizer` de ComfyUI.
- No sirve como modelo conversacional general: es un text encoder de MAGI-2 y solo es util dentro de su pipeline o de los loaders compatibles.
- Riesgo de alucinacion: no aplica en el mismo sentido que en un LLM generativo, pero los 92 matrices ablacionadas de HYD2 pueden alterar la representacion semantica de ciertos prompts, lo que podria traducirse en desviaciones de la generacion visual; el autor no cuantifica el efecto sobre imagenes o video.
- Validacion incompleta: no se ha ejecutado comparacion directa BF16 HYD2 frente a W4A8 HYD2 ni generacion completa de video; las pruebas solo cubren 3 prompts y la similitud de features.
- Cambios de comportamiento no documentados: se desconoce el efecto de las ablaciones HYD2 sobre idiomas o dominios concretos; la model card no aporta evaluaciones.
- Adopcion practica: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin comunidad de usuarios.
- El nodo `auto` no elige este fichero por defecto, lo que puede provocar confusiones si no se selecciona manualmente.
- No se documentan contextos maximos, ni idiomas soportados, ni restricciones de precision adicionales para el loader W4A8.

## Enlaces

- Hugging Face: https://huggingface.co/tuolaku/qwen3.5_27b_hyd2_w4a8_int
- Modelo base (Qwen3.5-27B): https://huggingface.co/Qwen/Qwen3.5-27B
- Fuente MAGI-2-Abliterated: https://huggingface.co/HydraLabs/MAGI-2-Abliterated
- Directorio del encoder en MAGI-2: https://huggingface.co/HydraLabs/MAGI-2-Abliterated/tree/main
- Licencia MAGI: https://huggingface.co/HydraLabs/MAGI-2-Abliterated/blob/main/LICENSE
- Pipeline de despliegue mencionado: MAGI-2-ComfyUI (enlace no disponible en la informacion proporcionada)
