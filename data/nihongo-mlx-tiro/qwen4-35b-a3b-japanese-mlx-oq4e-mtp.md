# nihongo-mlx-TiRO/Qwen4-35B-A3B-Japanese-MLX-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Japanese-MLX-oQ4e-mtp es un ajuste fino del modelo Qwen4-35B-A3B en formato MLX cuantizado a 4 bits, orientado a mejorar la calidad de las respuestas en japones. Lo desarrolla el usuario nihongo-mlx-TiRO y parte del checkpoint cuantizado mlx-community/Qwen4-35B-A3B-oQ4e-mtp, sobre el que se ha aplicado un entrenamiento QLoRA con rango 8 y posterior fusion de los pesos. El objetivo declarado es reducir la contaminacion de chino y de ingles no natural en las respuestas generadas en japones.

El modelo conserva la arquitectura MoE de la familia Qwen4, con atencion completa combinada con capas de atencion lineal GatedDeltaNet y soporte de decodificacion multi-token (MTP) y vision. El ajuste LoRA se aplico unicamente a las proyecciones q/k/v/o de la atencion completa y al MLP del experto compartido, manteniendo congeladas las capas de atencion lineal para preservar la estabilidad en contextos largos de mas de 100.000 tokens.

Es relevante para equipos que despliegan Qwen4 en hardware Apple Silicon y necesitan salidas en japones mas limpias sin renunciar al resto de capacidades del modelo base. El repositorio ocupa 69 GB, declara licencia Apache 2.0 y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa + atencion lineal GatedDeltaNet, MTP y vision |
| Parametros totales | 55.518.000.128 |
| Parametros activos | 3B (denominacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (la model card menciona operacion estable en 100K+ tokens) |
| Tipos de cuantizacion | MLX affine 4-bit (oQ4e); el modelo base de referencia se distribuye tambien en GGUF UD-Q4_K_XL |
| Idiomas soportados | Japones (objetivo del ajuste); el resto no disponible |
| Licencia | Apache 2.0 (sujeta tambien a la licencia del modelo base) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE con atencion hibrida: capas de atencion completa y capas de atencion lineal basadas en GatedDeltaNet, ademas de cabeza de decodificacion multi-token (MTP) y modulo de vision. El checkpoint base ya incorpora cuantizacion MLX affine de 4 bits y la fusion de MTP y vision.

El ajuste se realizo con QLoRA de rango 8 sobre las proyecciones q/k/v/o de `self_attn` y sobre `mlp.shared_expert`. Las capas `linear_attn` (GatedDeltaNet) se mantuvieron congeladas de forma deliberada: segun la model card, adaptar el estado recurrente provocaba bucles de repeticion y colapso de contexto en despliegues de agentes con ventanas largas. Tras el entrenamiento se fusionaron los adaptadores en los pesos cuantizados. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset, y no consta el uso de RLHF o DPO. Como tecnica adicional, la model card menciona el anulado de filas prohibidas en `lm_head` para reducir la fuga de caracteres no japoneses.

## Capacidades

- Generacion de texto conversacional en japones con menor incidencia de caracteres chinos y frases en ingles no naturales.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Capacidades multimodales (vision) integradas en el checkpoint fusionado.
- Decodificacion multi-token (MTP) para acelerar la generacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque el modelo base lo declara en su familia.
- Operacion en contextos largos de mas de 100K tokens segun las pruebas de estabilidad del autor.
- Ejecucion nativa en MLX sobre Apple Silicon, con integracion en mlx-lm y servidores compatibles con OpenAI como Splash.

## Casos de uso

- Asistentes conversacionales en japones: el ajuste reduce la mezcla de chino e ingles no natural, lo que mejora la coherencia en productos orientados a usuarios japoneses.
- Traduccion y localizacion JA-EN: util para equipos que traducen documentacion tecnica y necesitan que las citas en ingles se mantengan legitimas sin contaminar el resto del texto.
- Atencion al cliente automatizada: la ventana de contexto superior a 100K tokens permite mantener historiales multi-turno largos sin perder el hilo.
- Procesamiento de documentos largos en japones: resumen y extraccion de informacion de informes, contratos o manuales extensos.
- Agentes multi-paso en macOS: al ejecutarse en MLX, se puede desplegar localmente en equipos Apple Silicon para tareas de automatizacion con tool calling.
- Analisis de imagenes con salida en japones: la componente de vision permite describir capturas o diagramas y responder en japones.
- Prototipado e investigacion: base para experimentos de ajuste fino adicional sobre Qwen4 en entornos MLX.

## Benchmarks y rendimiento

La model card solo publica una prueba interna de fuga linguistica sobre 26 prompts en japones, que detecta caracteres no incluidos en JIS X 0213, hangul, terminos exclusivos del chino y frases en ingles no naturales.

| Etapa | Fuga de chino | Fuga de ingles | Tasa limpia |
|---|---|---|---|
| Base (GGUF UD-Q4_K_XL) | 6/26 | 6/26 | 57,7% |
| + LoRA ja v1 | 7/26 | 4/26 | 65,4% |
| + anulado de filas en lm_head | 1/26 | 6/26 | 76,9% |
| Este modelo (oQ4e-mtp fusionado v2) | 3/26 | 3/26 | 76,9% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que parte de las detecciones restantes son falsos positivos por citas legitimas en ingles en tareas de traduccion.

## Requisitos de hardware

- Almacenamiento: 69 GB para el repositorio completo en 4 bits.
- Memoria unificada: se recomienda al menos 64 GB en equipos Apple Silicon para cargar el modelo con margen; 96 GB o mas para contextos largos.
- GPU compatibles: exclusivamente Apple Silicon (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra) mediante MLX; no esta pensado para CUDA.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en su formato nativo; requeriria una cuantizacion mas agresiva y una conversion a otro runtime.
- Despliegue: mlx-lm para inferencia en Python y servidores compatibles con OpenAI como Splash.
- Latencia y throughput: no disponibles en la informacion proporcionada; MTP deberia reducir el tiempo por token frente a decodificacion autoregresiva clasica, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Japanese MLX oQ4e-mtp) | 55,5B totales / 3B activos | no disponible (100K+ estable) | Japones, MLX 4-bit, vision y MTP | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 55,5B totales / 3B activos | no disponible | Base cuantizado MLX sin ajuste japones | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 55,5B totales / 3B activos | no disponible | Modelo base multimodal y MoE | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se centra solo en japones; el comportamiento en otros idiomas puede degradarse respecto al modelo base.
- La tasa limpia del 76,9% implica que aproximadamente uno de cada cuatro prompts de la prueba interna sigue mostrando algun tipo de fuga linguistica.
- El entrenamiento se realizo sobre 26 prompts, una muestra muy reducida que limita la confianza en la generalizacion.
- Las capas de atencion lineal permanecen congeladas, por lo que el ajuste no corrige posibles sesgos del modelo base en razonamiento de contexto largo.
- Riesgo de alucinacion inherente al modelo base; el ajuste no lo mitiga.
- Uso comercial permitido bajo Apache 2.0, pero sujeto tambien a las condiciones del modelo base Qwen4.
- Requiere hardware Apple Silicon; no es portable directamente a CUDA sin conversion y recuantizacion.
- El repositorio no registra descargas ni validacion de la comunidad, y el enlace al repositorio de scripts de entrenamiento figura como marcador de posicion.
- La model card no detalla la composicion del dataset de ajuste ni posibles sesgos introducidos por el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nihongo-mlx-TiRO/Qwen4-35B-A3B-Japanese-MLX-oQ4e-mtp
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de scripts de entrenamiento (marcador de posicion): https://github.com/tiro5222-ctrl
