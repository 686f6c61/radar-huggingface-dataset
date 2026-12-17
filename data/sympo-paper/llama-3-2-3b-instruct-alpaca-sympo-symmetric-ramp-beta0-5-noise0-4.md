# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.5-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.5-noise0.4 es un ajuste fino (fine-tune) experimental del modelo Llama-3.2-3B-Instruct de Meta, desarrollado por el grupo de investigacion sympo-paper. El modelo aplica SymPO (Symmetric Preference Optimization) con una funcion de perdida symmetric ramp sobre datos de comparacion de Alpaca en los que se invirtio aleatoriamente el 40% de las etiquetas de preferencia. Forma parte del material reproducible del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences", publicado en TMLR en 2026.

El modelo resuelve un problema concreto de investigacion: entrenar con preference optimization (estilo DPO) cuando las etiquetas de preferencia contienen ruido. En lugar de asumir que todas las comparaciones son correctas, SymPO utiliza una perdida simetrica que tolera inversiones de etiqueta. Se inicializa desde un checkpoint SFT previo (Llama-3.2-3B-Instruct-Alpaca-SFT) y emplea la arquitectura transformer decoder-only de Llama 3.2 con 3.212.749.824 parametros y una ventana de contexto de 128.000 tokens (heredada de Llama 3.2 3B).

Es relevante porque demuestra, con un caso reproducible y semilla fija, que las perdidas simetricas permiten recuperar senal de preferencia util incluso con un 40% de ruido en las etiquetas, un escenario frecuente en datos anotados por humanos o generados por modelos con evaluadores imperfectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B; el entrenamiento uso max length 512) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatible con cuantizacion estandar de Llama via herramientas externas) |
| Idiomas soportados | no disponible (heredados de Llama 3.2: ingles principalmente, con soporte oficial de aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde el checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT. Sobre esa base se aplica SymPO con la perdida symmetric ramp, con beta = 0,5 y recorte de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-20, 20]. Los datos son los de comparacion de Alpaca del proyecto GPT-4-LLM (comparison_data_v2.json): tres respuestas por instruccion puntuadas por GPT-4, formando pares con la mejor y la peor respuesta (los empates se descartan). Se reservan 2.000 prompts como conjunto de test.

El ruido se introduce invirtiendo aleatoriamente las etiquetas de preferencia en el 40% de los pares (intercambio independiente de chosen y rejected con probabilidad 0,4, semilla 0). El entrenamiento se realizo durante 1 epoca, con learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, en precision bfloat16 y semilla 0. La innovacion tecnica destacable es el uso de una perdida simetrica para preference optimization robusta al ruido de etiquetas, en contraste con DPO estandar, que puede sobreajustar a etiquetas invertidas.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de Llama 3).
- Razonamiento y respuesta a instrucciones generales (heredado de Llama 3.2 3B Instruct).
- Generacion de codigo y matematicas a nivel de modelo de 3B (capacidad moderada, no especializada).
- Soporte multilingue segun Llama 3.2 (ingles principal; aleman, frances, italiano, portugues, hindi, espanol y tailandes oficiales).
- Tool calling / function calling: no disponible de forma explicita en la model card; heredado parcialmente de Llama 3.2 Instruct.
- Uso en agentes y razonamiento multi-paso: no disponible de forma explicita; limitado por el tamano de 3B.
- Capacidades especiales: no dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion reproducible en preference optimization con ruido: el modelo sirve como checkpoint de referencia para comparar SymPO frente a DPO estandar bajo un 40% de etiquetas invertidas, con semilla y configuracion documentadas.
- Evaluacion de robustez de metodos de alineacion: util para medir como afecta el ruido de etiquetas a la calidad de las respuestas en un modelo de 3B antes de escalar a modelos mayores.
- Prototipado de asistentes conversacionales ligeros: al ser un fine-tune de Llama 3.2 3B Instruct con plantilla de chat, puede desplegarse en entornos de pruebas con recursos limitados.
- Generacion de respuestas en tareas de instruccion general: adecuado para experimentos academicos de evaluacion de instrucciones (Alpaca) donde se necesita un baseline ajustado.
- Estudio de calibracion de recompensas implicitas: el recorte de recompensa a [-20, 20] permite analizar el efecto del clipping en la estabilidad del entrenamiento.
- Base para nuevos fine-tunes de investigacion: al estar inicializado desde un SFT de Alpaca, puede reutilizarse como punto de partida en experimentos de alineacion con datos ruidosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB en bfloat16 (tamano del repo); alrededor de 3,5 GB en cuantizacion 8 bits y 2 GB en 4 bits.
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 con contexto largo; RTX 4090, RTX 3090 o RTX A6000 para bfloat16 en contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16, y en tarjetas de 4-6 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers (soporte oficial documentado), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.5-noise0.4 | 3.212.749.824 | 128.000 tokens | SymPO con perdida symmetric ramp, 40% ruido | Llama 3.2 Community License | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | Instruct base de Meta | Llama 3.2 Community License | Hugging Face (ampliamente usado) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.212.749.824 | 128.000 tokens | SFT sobre Alpaca (checkpoint inicial) | Llama 3.2 Community License | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3.2 3B Instruct y de los datos de Alpaca generados con GPT-4; no se documentan analisis de sesgo especificos.
- Riesgo de alucinacion: presente, como en cualquier modelo de 3B; el fine-tune no incorpora mecanismos de verificacion factual.
- Limitaciones de contexto o idioma: aunque la arquitectura soporta 128.000 tokens, el entrenamiento se realizo con longitud maxima 512, por lo que el rendimiento en contextos largos puede degradarse; los idiomas no estan documentados en la model card.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial requiere cumplir esas condiciones.
- Caveats para produccion: es un checkpoint de investigacion con 0 descargas y 0 likes, sin benchmarks publicados; no se recomienda su uso en produccion sin evaluacion previa. El ruido del 40% en las etiquetas de entrenamiento puede afectar la calidad de las respuestas frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.5-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
