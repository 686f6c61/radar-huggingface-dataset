# niconates/Huihui-GLM-5.3-abliterated-GGUF

## Resumen

Huihui-GLM-5.3-abliterated-GGUF es una version "abliterated" (sin censura) del modelo zai-org/GLM-5.3, publicada por el usuario niconates y derivada del trabajo de huihui-ai. La abliteracion se ha realizado integramente sobre el GGUF mediante la herramienta cvector-generator de llama.cpp, sin pasar por Transformers, aplicando direcciones de rechazo sobre las capas de atencion y las capas de expertos del modelo base.

El modelo base GLM-5.3 es un transformer de tipo MoE (mezcla de expertos) segun la nomenclatura de pesos observada en la model card (terminos como `ffn_down_exps` y `ffn_down_shexp`), con 9.135.194.112 parametros totales. El repositorio ocupa 325,4 GB, lo que refleja que contiene parches y pesos en varias cuantizaciones, no un unico fichero.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de abliteracion aplicada directamente sobre GGUF (patching selectivo por capas y expertos), y por otro advierte de que el modelo elimina de forma deliberada los filtros de seguridad, por lo que su uso en produccion conlleva riesgos legales y eticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de zai-org/GLM-5.3 |
| Parametros totales | 9.135.194.112 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor usado en el ejemplo de llama-cli con `-c 262144`) |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ1_M, UD-IQ2_M, UD-Q2_K_XL (parcheables); el repo incluye parches Q2 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (con parches en GGUF); el modelo base se distribuye tambien en safetensors |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 es un transformer con capas de mezcla de expertos, tal como se deduce de los tensores objetivo de la abliteracion (`ffn_down_exps` para expertos y `ffn_down_shexp` para el experto compartido). La abliteracion se aplica sobre las direcciones de rechazo calculadas con cvector-generator de llama.cpp, que proyecta y resta esas direcciones de los pesos de atencion (`attn_output`) y de las capas feed-forward, incluyendo opcionalmente los expertos.

El proceso de parcheo permite seleccionar el rango de capas (`--start-layer` y `--end-layer`, con valores de ejemplo 0 a 77) y el nivel de ablacion de expertos (`--ablate-experts` con valores 0, 1 o 2). El nivel 0 solo ablitera `attn_output` y genera avisos; el nivel 1 anade `ffn_down_shexp` con menos avisos; el nivel 2 anade `ffn_down_exps` y no genera avisos. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y conversacion multi-turno (heredadas del modelo base GLM-5.3).
- Capacidad de seguir instrucciones sin los filtros de rechazo del modelo original (abliterated/uncensored).
- Soporte de contexto largo de hasta 262.144 tokens en llama.cpp.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazos y a la calidad de las respuestas en tareas controladas de evaluacion de sesgos.
- Pruebas de robustez de filtros: util para medir la eficacia de clasificadores de contenido y sistemas de moderacion frente a modelos sin censura.
- Generacion creativa sin restricciones en entornos de laboratorio: escritura de ficcion o guiones que el modelo base rechazaria por politicas de contenido, siempre con revision humana.
- Experimentacion con cuantizaciones extremas: el repo permite comparar el comportamiento de UD-IQ1_S, UD-IQ1_M, UD-IQ2_M y UD-Q2_K_XL sobre el mismo modelo abliterado.
- Desarrollo de pipelines de parcheo reproducibles: el script `patch-unsloth-GLM-5.3-all.py` sirve como referencia para aplicar abliteracion selectiva por capas y expertos en otros modelos GGUF.
- Analisis de degradacion por ablacion: comparar los niveles `--ablate-experts 0/1/2` permite cuantificar la perdida de calidad y de avisos en cada configuracion.
- Evaluacion de riesgos en produccion: usar el modelo como caso de prueba para validar sistemas de monitorizacion y revision manual antes de desplegar modelos abliterados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. UD-IQ1_S e UD-IQ1_M son las mas ligeras del conjunto; UD-IQ2_M y UD-Q2_K_XL requieren mas memoria. No se dispone de cifras exactas de VRAM por cuantizacion en la informacion proporcionada.
- El parche Q2-1 ocupa 6,45 GB y el Q2-2 ocupa 102,23 GB; este ultimo incluye los pesos de expertos abliterados y es necesario para el nivel `--ablate-experts 2`.
- GPU recomendadas: no disponible de forma explicita. Por el tamano del modelo base (9,1 mil millones de parametros) y el contexto de 262.144 tokens, se requiere al menos una GPU con suficiente VRAM para la cuantizacion elegida; las cuantizaciones IQ1/IQ2 podrian caber en GPUs de consumo de gama alta, pero no se confirma en la informacion.
- Despliegue: llama.cpp (version mas reciente), con `llama-cli` como ejemplo documentado. Tambien es compatible con el ecosistema transformers por los tags del repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-GLM-5.3-abliterated-GGUF | 9.135.194.112 | 262.144 | MIT | GGUF + parches | Abliterado, sin filtros de seguridad |
| zai-org/GLM-5.3 (base) | 9.135.194.112 | no disponible | no disponible | safetensors/GGUF | Modelo original con alineacion de seguridad |
| unsloth/GLM-5.3-GGUF | 9.135.194.112 | no disponible | no disponible | GGUF (UD-IQ1_S, UD-IQ1_M, UD-IQ2_M, UD-Q2_K_XL) | Cuantizaciones dinamicas del base, sin abliterar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido de forma significativa: el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, menores ni aplicaciones que exijan alta seguridad.
- El autor recomienda uso exclusivo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- El modelo no ha pasado optimizacion de seguridad rigurosa; el autor declina responsabilidad sobre las consecuencias de su uso.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia MIT del repo no exime del cumplimiento de leyes locales ni de las politicas de los proveedores de despliegue.
- El proceso de parcheo requiere ejecutar un script Python sobre los pesos descargados de unsloth; un error en los parametros (`--start-layer`, `--end-layer`, `--ablate-experts`) puede producir un modelo mal parcheado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niconates/Huihui-GLM-5.3-abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/GLM-5.3-GGUF
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-GLM-5.3-abliterated-GGUF
- Herramienta cvector-generator (llama.cpp): https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- README del parche Unsloth: https://huggingface.co/huihui-ai/Huihui-GLM-5.3-abliterated-GGUF/tree/main/patch-unsloth-Q2
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
