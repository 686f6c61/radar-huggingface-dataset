# RomyR911/Qwen3.5-2B-Terba-GGUF

## Resumen

Terba es una distribucion de Qwen3.5-2B orientada al indonesio y empaquetada en formato GGUF para ejecucion local en CPU mediante llama.cpp. No se trata de un modelo con pesos propios: el repositorio contiene la cuantizacion Q4_K_M de Qwen3.5-2B (Apache-2.0) junto con un system prompt de identidad y una serie de scripts de servicio. El autor lo declara explicitamente en la model card, de modo que cualquier evaluacion debe entenderse como una medida del modelo base cuantizado, no de un ajuste fino.

El modelo base es un transformer denso de 1.881.825.088 parametros (aproximadamente 1,88 mil millones), con una ventana de contexto nativa declarada de 262.144 tokens. La distribucion esta pensada para escenarios sin GPU: el autor reporta 29,9 tokens por segundo en decodificacion y 194 tokens por segundo en prefill sobre un AMD Ryzen 7 5700G con 16 GB de RAM DDR4-3200.

Su relevancia practica es doble. Por un lado, demuestra un flujo de trabajo reproducible de cuantizacion y evaluacion en CPU con llama.cpp, incluyendo comparativas de variantes de cuantizacion e imatrix. Por otro, documenta con detalle las limitaciones de un modelo de 2B en indonesio: la identidad reside en el prompt y no en los pesos, y el conocimiento no mejora sin preentrenamiento continuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen3.5-2B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; evaluado solo hasta 10.240 |
| Tipos de cuantizacion | GGUF Q4_K_M (Unsloth); se mencionan tambien Q4_0 y Q4_K_M con imatrix como alternativas evaluadas |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 1,28 GB (Q4_K_M); 1,19 GB en memoria segun medicion |
| Repositorio | 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3.5-2B, un transformer denso de aproximadamente 1,88 mil millones de parametros. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se describen innovaciones de atencion especificas mas alla de las propias del modelo Qwen subyacente.

El trabajo del autor se centra en el proceso de cuantizacion y despliegue, no en el entrenamiento. Se compararon tres variantes sobre 1.000 preguntas de IndoMMLU (subconjunto non-E): la cuantizacion Unsloth Q4_K_M (0,4984), un Q4_K_M sin imatrix generado con llama-quantize (0,5027, diferencia no significativa con p=0,76) y un Q4_K_M con imatrix calculada sobre un corpus indonesio de 153.000 tokens (0,4743, dos puntos y medio por debajo con p=0,016). La conclusion del autor es que una imatrix derivada de un corpus pequeno degrada la calidad, por lo que se conserva la cuantizacion de Unsloth.

En el plano del despliegue se documentan dos hallazgos tecnicos relevantes: la decodificacion especulativa no aporta mejoras porque el rendimiento esta limitado por el ancho de banda de memoria de la CPU (MTP draft-mtp con n_max=1 rinde 28,80 tok/s frente a 29,9 sin especulacion), y el uso de `-rea off` es imprescindible para evitar que el modelo entre en modo thinking y consuma todos los tokens en el canal de razonamiento.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con soporte de plantillas de chat.
- Razonamiento con etiquetas think, activable o desactivable mediante el flag `-rea off` en llama.cpp.
- Respuesta a preguntas de conocimiento general y de dominio indonesio, con un rendimiento medido de 0,4984 en IndoMMLU non-E.
- Ejecucion local en CPU sin GPU, con un consumo de memoria de aproximadamente 2,0 GB RSS.
- Soporte de contexto largo a nivel de arquitectura (262.144 tokens nativos), aunque solo validado hasta 10.240.
- Personalizacion de identidad mediante system prompt (archivo `serve/identitas.txt`); sin ese mensaje, el modelo responde como Qwen.
- Integracion con llama.cpp y llama-server, con compatibilidad con endpoints de tipo OpenAI segun las etiquetas del repositorio.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso con agentes en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en indonesio: el modelo puede mantener dialogos multi-turno en una maquina sin GPU, con un rendimiento de 26,5 tok/s en chat end-to-end incluyendo prefill, adecuado para prototipos y uso personal.
- Despliegue en entornos con recursos limitados: con 2,0 GB de RSS y un archivo de 1,28 GB, cabe en servidores pequenos o dispositivos de borde donde no hay acelerador dedicado.
- Evaluacion y docencia sobre cuantizacion: el repositorio incluye scripts y mediciones reproducibles que sirven para ensenar el impacto de Q4_K_M, Q4_0 e imatrix sobre la calidad y la velocidad.
- Base para experimentos de preentrenamiento continuado en indonesio: el modelo sirve como punto de partida para medir ganancias de conocimiento, aunque el propio autor advierte que las mejoras por CPT son marginales en modelos de este tamano.
- Generacion de texto y resumenes en ingles e indonesio: util para tareas de redaccion asistida donde la latencia en CPU sea aceptable.
- Pruebas de integracion con llama-server: permite validar pipelines de servicio, gestion de memoria y flags de llama.cpp antes de migrar a modelos mayores.
- Chatbot con identidad personalizada: el system prompt permite fijar una persona o marca concreta sin reentrenar, util para demos y asistentes de nicho.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| IndoMMLU non-E, 1.000 preguntas, plantilla de chat | 0,4984 |
| IndoMMLU non-E, prompt crudo | 0,4448 |
| IndoMMLU non-E tras calibracion de prior por letra (plantilla / crudo) | 0,4656 / 0,4820 |
| Decodificacion (spec-type ngram-mod) | 29,9 tok/s |
| Chat end-to-end con prefill | 26,5 tok/s |
| Prefill a 512 tokens | 194 tok/s |
| Q4_0, decodificacion a contexto 0 / 4096 | 23,06 / 14,22 tok/s |
| Q4_K_M, decodificacion a contexto 0 / 4096 | 29,77 / 24,36 tok/s |
| MTP draft-mtp, n_max=1 | 28,80 tok/s |
| Draft-simple 0,8B, n_max 3/5/8 | 15,94 / 12,35 / 8,66 tok/s |

Referencias del propio autor: la probabilidad de acierto aleatorio en IndoMMLU es 0,2346 y la de un predictor constante "A" es 0,2473. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU. El archivo Q4_K_M ocupa 1,28 GB y el proceso consume aproximadamente 2,0 GB de RSS.
- RAM recomendada: 16 GB DDR4-3200 en el equipo de prueba del autor; con menos memoria el contexto utilizable se reduce.
- GPU: no se documenta soporte ni rendimiento en GPU. El autor mide exclusivamente en CPU (AMD Ryzen 7 5700G, 8C/16T, AVX2 sin AVX-512).
- CPU: se recomienda AVX2 como minimo; el autor usa 5 hilos.
- Despliegue: llama.cpp (commit 0a59041) y llama-server; el repositorio incluye el script `serve/terba.sh`.
- Flags relevantes: `-c 10240 -fa on -ctk f16 -ctv f16`, `-rea off` para desactivar el modo thinking, `--cache-ram 0` para evitar fugas de memoria de aproximadamente 3 MB por peticion, y `prlimit --memlock=unlimited` para que mmap y mlock funcionen correctamente.
- Latencia y throughput: 29,9 tok/s en decodificacion, 26,5 tok/s en chat end-to-end y 194 tok/s en prefill a 512 tokens.
- Limitacion de velocidad: el rendimiento esta acotado por el ancho de banda de memoria de la CPU; la decodificacion especulativa no mejora los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Terba (Qwen3.5-2B Q4_K_M) | 1,88 B | 262.144 nativo (probado 10.240) | Apache-2.0 | GGUF | Identidad via system prompt; 0,4984 en IndoMMLU non-E |
| Qwen3.5-2B (base) | 1,88 B | 262.144 | Apache-2.0 | safetensors, GGUF | Mismo rendimiento que Terba sin el prompt de identidad |
| Qwen3.5-2B Q4_K_M sin imatrix | 1,88 B | 262.144 | Apache-2.0 | GGUF | 0,5027 en IndoMMLU non-E, diferencia no significativa |
| Qwen3.5-2B Q4_K_M con imatrix indonesia | 1,88 B | 262.144 | Apache-2.0 | GGUF | 0,4743 en IndoMMLU non-E, peor con p=0,016 |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada, por lo que la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La identidad de Terba reside exclusivamente en el system prompt; los clientes que no lo envien obtendran respuestas como Qwen.
- El modelo no tiene pesos ajustados: no incorpora conocimiento adicional en indonesio respecto al modelo base.
- El conocimiento no puede ampliarse sin preentrenamiento continuado, y el autor cita evidencia de que incluso 50.000 millones de tokens de CPT sobre un modelo de 9B solo aportan +1,2 puntos en IndoMMLU.
- El RAG no mejora el benchmark: sobre un indice de 847.408 fragmentos de Wikipedia indonesia, el recall de recuperacion es del 15,4 %, y las ablaciones con RAG y RAG con fragmentos barajados no muestran diferencias significativas.
- La ventana de contexto nativa es de 262.144 tokens, pero solo se ha validado hasta 10.240; el rendimiento a contextos mayores es desconocido.
- La decodificacion especulativa no aporta mejoras por la limitacion de ancho de banda de memoria de la CPU.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas de sesgo ni de tasas de alucinacion en la informacion disponible.
- El soporte linguistico se limita a indonesio e ingles; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribucion a Qwen y a Unsloth por la cuantizacion.
- El flag `--cache-ram 0` es necesario para evitar fugas de memoria en llama-server; el autor midio 8,4 GB de VmSwap tras aproximadamente 1.000 peticiones sin ese ajuste.
- El uso de `-rea off` es obligatorio para evitar que el modelo entre en modo thinking y deje vacio el campo de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RomyR911/Qwen3.5-2B-Terba-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Pesos GGUF en el repositorio del autor: https://huggingface.co/RomyR911/Terba/blob/main/Qwen3.5-2B-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Unsloth: https://huggingface.co/unsloth
