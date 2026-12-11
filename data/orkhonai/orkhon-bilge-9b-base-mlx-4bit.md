# OrkhonAI/Orkhon-Bilge-9B-base-MLX-4bit

## Resumen

Orkhon-Bilge-9B-base-MLX-4bit es una conversion a 4 bits en formato MLX del modelo base Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM (Turquía). La conversion la realiza el usuario independiente OrkhonAI y esta pensada para ejecutar el modelo en Apple Silicon mediante la libreria mlx-lm. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los originales sin modificar, unicamente cuantizados a 4.5 bits por peso, lo que reduce el repo a 5,1 GB.

El modelo subyacente es un transformer de aproximadamente 9.031 millones de parametros (9B) con arquitectura de la familia Qwen3, segun la etiqueta `qwen3`. Es un modelo base, no instruct ni chat: su funcion es continuar texto, no responder preguntas ni seguir instrucciones. Los idiomas declarados son turco (tr) e ingles (en).

Su relevancia es practica: permite probar el modelo turco de BILGEM en un Mac sin necesidad de GPU dedicada, con un rendimiento medido de 95 a 99 tokens por segundo en un Mac Studio M2 Ultra. Es una conversion de terceros y el autor original no la ha validado ni respaldado, algo que el propio README advierte de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag `qwen3`) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (4.5 bits por peso) en MLX; existe build GGUF del mismo autor |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia propia, categoria "other") |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3`, que situa el modelo en la familia de transformers Qwen3. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; al ser un modelo base, es esperable que no haya alineamiento por preferencias, pero esto no se confirma en la informacion proporcionada.

La unica intervencion tecnica documentada es la cuantizacion: OrkhonAI convierte los pesos originales (sha256 `4143d31e17dd054485e0aa7d2dec4330168f7fce80be8994991269617fa7ea12`) a MLX a 4 bits, con 4.5 bits por peso y un total de 5,1 GB. El tokenizer se mantiene identico al original (sha256 `a4dec2a3a50d29eadfda1e2a9ccf2d346dc91064045b0658662e97b4cd106ef1`), por lo que la tokenizacion es exactamente la del modelo upstream. La conversion se realizo y probo con mlx-lm 0.32.2; la version 0.29.1 falla al cargar por un error de `rope_theta`.

## Capacidades

- Generacion y continuacion de texto en turco e ingles.
- Comprension y explicacion de refranes y expresiones turcas (verificado por el autor en una de sus tres pruebas).
- Razonamiento basico por continuacion, sin modo instruct ni plantilla de chat.
- No soporta tool calling ni function calling de forma nativa (es un modelo base).
- No esta disenado para agentes ni razonamiento multi-paso guiado por instrucciones.
- Capacidades multilingues limitadas a los dos idiomas declarados.
- No dispone de vision, audio ni modo thinking documentados.

## Casos de uso

- Experimentacion con modelos turcos en Apple Silicon: sirve para evaluar la calidad del modelo Bilge-9B en un Mac sin GPU dedicada, cargandolo con mlx-lm y midiendo velocidad y memoria.
- Investigacion de completado de texto: util para estudiar como continua el modelo fragmentos en turco, por ejemplo en tareas de analisis linguistico o de evaluacion de perplejidad.
- Generacion de texto asistida en turco para prototipos: dado un prefijo, el modelo completa parrafos; adecuado para demos internas siempre que se revise la salida.
- Pruebas de cuantizacion y comparativas de calidad: permite contrastar la version 4-bit MLX con los pesos originales o con el build GGUF para medir la perdida de calidad por cuantizacion.
- Base para fine-tuning posterior: al ser un modelo base, puede servir de punto de partida para adaptaciones con LoRA o fine-tuning completo orientadas a turco.
- Evaluacion de infraestructura MLX: util como banco de pruebas para medir throughput y consumo de memoria de mlx-lm en hardware Apple antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento medido es de inferencia:

| Maquina | Velocidad de generacion | Memoria pico |
|---|---|---|
| Mac Studio, M2 Ultra, 128 GB | 95 a 99 tokens/s | 5,1 GB |

Medicion sobre tres prompts de 120 tokens cada uno con temperatura 0.

## Requisitos de hardware

- Memoria: aproximadamente 5,1 GB de memoria pico en la configuracion medida (4-bit MLX).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). El modelo esta empaquetado para MLX, no para CUDA.
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB o mas para dejar margen al sistema.
- Despliegue: mlx-lm 0.32.2 o superior (obligatorio por el error de `rope_theta` en 0.29.1). Para otros entornos existe el build GGUF de OrkhonAI, utilizable con llama.cpp u Ollama.
- Latencia y throughput: 95 a 99 tokens/s en Mac Studio M2 Ultra; no hay datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Orkhon-Bilge-9B-base-MLX-4bit | 9,03B | no disponible | tr, en | bilge-community-1.0 | MLX safetensors 4-bit |
| BILGEM-AI/Bilge-9B-base (original) | 9,03B | no disponible | tr, en | bilge-community-1.0 | safetensors (precision original) |
| OrkhonAI/Orkhon-Bilge-9B-base-GGUF | 9,03B | no disponible | tr, en | bilge-community-1.0 | GGUF |

No se dispone de datos de rendimiento comparado con modelos de la misma categoria (por ejemplo, otros modelos turcos de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no responde preguntas ni sigue instrucciones; el propio autor desaconseja usarlo para question answering.
- El autor documenta que en sus pruebas el modelo se repitio e invento hechos, por lo que el riesgo de alucinacion es alto.
- Conversion de terceros: TÜBİTAK BİLGEM no creo, probo ni respalda esta version.
- La cuantizacion a 4 bits puede degradar la calidad respecto a los pesos originales; no se han publicado mediciones de esa perdida.
- Licencia bilge-community-1.0: es una licencia propia con terminos adicionales en `LICENSE`, `NOTICE` y `TRADEMARK.md`; es imprescindible revisarla antes de cualquier uso comercial.
- Idiomas limitados a turco e ingles; el rendimiento en castellano no esta documentado.
- Requiere mlx-lm 0.32.2 o superior; versiones anteriores fallan al cargar.
- Longitud de contexto no documentada: planificar despliegues con contexto largo es arriesgado sin verificacion previa.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-MLX-4bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Build GGUF del mismo autor: https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-GGUF
- Licencia Bilge: https://bilge.gov.tr/license
