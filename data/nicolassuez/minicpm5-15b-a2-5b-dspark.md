# Nicolassuez/MiniCPM5-15B-A2.5B-DSpark

## Resumen

MiniCPM5-15B-A2.5B-DSpark es un modelo borrador de decodificación especulativa (draft model) diseñado para acelerar la inferencia de MiniCPM5-15B-A2.5B, un modelo MoE de 15B parámetros totales y 2.5B activos desarrollado por OpenBMB. Este repositorio concreto, publicado por el usuario Nicolassuez, es una copia sin modificar del modelo original de OpenBMB en la revisión `085c6980b4773cfb99335368ea07603f66559505`, distribuida bajo licencia Apache-2.0.

El modelo implementa la arquitectura DSpark descrita por DeepSeek (arXiv:2607.05147), que genera varios tokens candidatos por paso de decodificación y los verifica contra el modelo objetivo sin alterar la distribución de salida. Con solo 5 capas borrador y aproximadamente 0,43B parámetros (excluyendo los embeddings de tokens y el LM head, que comparte con el modelo objetivo), actúa como acelerador de la generación autorregresiva.

Es relevante para desarrolladores que despliegan MiniCPM5-15B-A2.5B en entornos de producción o en el borde, ya que permite reducir el número de pasos de verificación por token generado. Según la model card, la longitud media de aceptación agregada alcanza 4,12 tokens en modo thinking con temperatura 0 y 3,82 en modo no-thinking con temperatura 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (decodificación especulativa con draft de 5 capas sobre MiniCPM5-15B-A2.5B, MoE) |
| Parametros totales | 428.633.601 (~0,43B, excluyendo embeddings compartidos y LM head) |
| Parametros activos | No aplica al draft; el modelo objetivo MiniCPM5-15B-A2.5B tiene 2,5B activos |
| Longitud de contexto | 8.192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | BF16 en el checkpoint; GGUF disponible en el repositorio MiniCPM5-15B-A2.5B-DSpark-GGUF |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DSpark de DeepSeek: un draft model de 5 capas que comparte el tokenizer, los embeddings de tokens congelados y el LM head del modelo objetivo MiniCPM5-15B-A2.5B. En cada paso de decodificación genera 7 tokens candidatos por forward pass, que el modelo objetivo verifica en paralelo. Las capas ocultas del objetivo utilizadas como referencia son `[1, 7, 13, 19, 25]`. El checkpoint está en precisión BF16.

El entrenamiento se realizó sobre aproximadamente 2M prompts de instrucción extraídos de corpus de diálogo de código abierto como Open-PerfectBlend y datasets internos de matemáticas y código. Para cada prompt se muestrearon completions del modelo objetivo (`temperature=1.0, top_p=0.95`) en modos thinking y no-thinking, totalizando ~4M ejemplos (2M thinking, 2M no-thinking) y ~10,4B tokens de entrenamiento durante 10 épocas con AdamW. La función de pérdida combina entropía cruzada, L1 y una pérdida de confianza, supervisando conjuntamente los estados ocultos intermedios y las distribuciones de salida.

## Capacidades

- Aceleración de decodificación autorregresiva de MiniCPM5-15B-A2.5B sin alterar la distribución de salida del modelo objetivo.
- Generación especulativa de 7 tokens candidatos por forward pass, verificados en paralelo por el modelo objetivo.
- Soporte de modos thinking y no-thinking, con recetas de entrenamiento específicas para cada uno.
- Integración con SGLang mediante `--speculative-algorithm DSPARK` y con vLLM mediante `--speculative-config`.
- Compartición de tokenizer, embeddings y LM head con el modelo objetivo, lo que reduce el coste de memoria adicional.
- Compatibilidad con el ecosistema transformers y text-generation-inference.
- Disponibilidad de pesos GGUF para despliegue en entornos con llama.cpp u Ollama.

## Casos de uso

- Servicio de inferencia de MiniCPM5-15B-A2.5B con latencia reducida: el draft model añade una sobrecarga mínima de memoria (~0,43B parámetros en BF16) y permite aceptar varios tokens por paso de verificación, lo que se traduce en menor tiempo por token generado en dominios de matemáticas y código, donde la aceptación media supera los 4 tokens.
- Despliegue en el borde con GGUF: gracias a los pesos GGUF disponibles y al reducido tamaño del draft, se puede combinar con el modelo objetivo cuantizado en dispositivos con recursos limitados, manteniendo la calidad de la distribución original.
- Generación de código en pipelines de CI/CD: el modelo acelera la producción de parches y explicaciones técnicas en herramientas de asistencia al desarrollo, con una aceptación media de 4,41 tokens en modo thinking a temperatura 0 en el dominio de código.
- Razonamiento matemático interactivo: en asistentes de resolución de problemas paso a paso, el modo thinking con temperatura 0 alcanza una aceptación media de 4,98 tokens, lo que reduce el coste por respuesta en comparación con la decodificación estándar.
- Atención al cliente multilingüe (inglés y chino): el modelo objetivo soporta conversaciones multi-turno con contexto de hasta 8.192 tokens, y el draft acelera la generación en dominios generales con una aceptación media de 3,67 tokens en thinking a temperatura 0.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible para medir el impacto de DSpark frente a otras técnicas (EAGLE, Medusa) sobre un modelo MoE de 15B con 2,5B activos.
- Investigación en eficiencia de inferencia: permite estudiar el equilibrio entre longitud de aceptación, temperatura y dominio, con datos publicados de aceptación media por dominio y modo de decodificación.

## Benchmarks y rendimiento

La model card reporta longitud media de aceptación (tokens generados divididos por pasos de verificación especulativa), con decodificación hasta EOS natural y `max_new_tokens` de 4.096 en thinking y 2.048 en no-thinking.

| Dominio | Thinking (T=0) | Thinking (T=1.0) | Non-thinking (T=0) | Non-thinking (T=1.0) |
|---|---:|---:|---:|---:|
| Matemáticas | 4,98 | 4,38 | 5,77 | 5,32 |
| Código | 4,41 | 3,76 | 4,66 | 3,96 |
| General | 3,67 | 2,97 | 2,89 | 2,59 |
| Agregado | 4,12 | 3,46 | 3,82 | 3,40 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este draft model en la información disponible, ya que su función es acelerar la decodificación sin alterar la distribución del modelo objetivo.

## Requisitos de hardware

- VRAM estimada para el draft: aproximadamente 0,86 GB en BF16 (0,43B parámetros × 2 bytes), más la memoria compartida de embeddings y LM head del modelo objetivo.
- VRAM total del sistema: la del modelo objetivo MiniCPM5-15B-A2.5B (15B parámetros totales, 2,5B activos) más la del draft; el draft añade una sobrecarga marginal.
- GPU recomendadas: A100, H100 o H200 para despliegue en producción con SGLang o vLLM; RTX 4090 (24 GB) puede alojar el modelo objetivo cuantizado junto con el draft en BF16.
- Cabe en GPU de consumo: sí, en configuraciones con el modelo objetivo cuantizado (GGUF) y el draft en BF16 o cuantizado, dependiendo del presupuesto de VRAM.
- Opciones de despliegue: SGLang (`--speculative-algorithm DSPARK`), vLLM (`--speculative-config`), llama.cpp u Ollama mediante los pesos GGUF del repositorio MiniCPM5-15B-A2.5B-DSpark-GGUF.
- Latencia y throughput: no se han publicado cifras absolutas de latencia o throughput en la información disponible; la aceleración depende de la longitud de aceptación por dominio y temperatura (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-DSpark | ~0,43B (draft) | 8.192 | Draft DSpark para MiniCPM5-15B-A2.5B | Apache-2.0 | Hugging Face, GGUF |
| MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | No disponible en la información | Modelo objetivo MoE | Apache-2.0 | Hugging Face |
| EAGLE-3 (draft genérico) | Variable según modelo base | Depende del modelo base | Decodificación especulativa | Varía | Repositorios de investigación |
| Medusa (cabezas especulativas) | Variable según modelo base | Depende del modelo base | Decodificación especulativa | Varía | Repositorios de investigación |

No se dispone de datos de aceptación comparables publicados para EAGLE-3 o Medusa sobre MiniCPM5-15B-A2.5B en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un draft de decodificación especulativa: no está pensado para generar texto de forma autónoma sin el modelo objetivo MiniCPM5-15B-A2.5B, y su salida debe ser verificada por este.
- La longitud de aceptación cae significativamente en el dominio general (2,89 en non-thinking a T=0) y con temperatura 1.0 (2,59 en non-thinking), lo que reduce la aceleración efectiva en conversación abierta.
- La longitud máxima de secuencia en entrenamiento es de 8.192 tokens; no se han publicado datos sobre comportamiento más allá de ese contexto.
- Idiomas soportados limitados a inglés y chino; no se han publicado evaluaciones en castellano ni en otros idiomas.
- Riesgo de alucinación y sesgos heredado del modelo objetivo, ya que el draft aproxima su distribución; la model card advierte de posibles salidas inexactas, sesgadas u ofensivas y de vulnerabilidad a jailbreaks.
- Las respuestas sobre temas sensibles (política, salud, finanzas, derecho) no están revisadas por expertos y no deben tratarse como asesoramiento profesional.
- Licencia Apache-2.0: permite uso comercial, pero la model card exige uso lícito, conforme y ético, configuración de salvaguardas propias y etiquetado del contenido generado por IA cuando sea requerido.
- El repositorio es una copia no modificada del modelo original de OpenBMB; para soporte y actualizaciones debe consultarse el repositorio oficial.

## Enlaces

- Repositorio Hugging Face (copia): https://huggingface.co/Nicolassuez/MiniCPM5-15B-A2.5B-DSpark
- Repositorio original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pesos GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Paper DSpark: https://arxiv.org/abs/2607.05147
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Licencia Apache-2.0: https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE
