# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.0

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.0 es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct desarrollado por el grupo sympo-paper, asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica SymPO, un metodo de optimizacion de preferencias basado en perdidas simetricas, sobre los datos de comparacion de Alpaca de GPT-4-LLM, partiendo del checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT.

La variante concreta corresponde al escenario sin ruido de etiquetas (noise0.0), con recorte simetrico de la recompensa implicita en el intervalo [-10, 10] y beta igual a 0.1. Su relevancia es principalmente metodologica: sirve como punto de referencia limpio para evaluar la robustez de SymPO frente a preferencias ruidosas frente a otras variantes del mismo estudio.

Con 3.212.749.824 parametros y pesos en safetensors, el modelo esta pensado para investigacion en optimizacion de politicas y para despliegues ligeros de generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama 3.2, decoder-only) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Llama 3.2 3B soporta hasta 128K en la familia; el entrenamiento uso max length 512 y max prompt length 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Llama 3.2, inicializado desde el checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT y ajustado con SymPO empleando la perdida simetrica "symmetric ramp". Los hiperparametros del ajuste son: beta = 0.1, recorte de la recompensa implicita beta·log(pi/pi_ref) a [-10, 10], 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16 y semilla 0.

Los datos de entrenamiento proceden de comparison_data_v2.json de GPT-4-LLM: respuestas de tres modelos a cada instruccion de Alpaca puntuadas por GPT-4, donde el par de preferencia lo forman la respuesta mejor y la peor puntuadas (descartando empates). Se reservan 2.000 prompts como split de test (train/make_alpaca_split.py en el repositorio de codigo). En esta variante no se anade ruido de etiquetas (noise0.0), por lo que actua como control sin perturbacion del metodo SymPO.

## Capacidades

- Generacion de texto conversacional en formato chat, manteniendo la plantilla de chat de Llama 3 con la que fue entrenado.
- Razonamiento y respuesta a instrucciones generales heredados de Llama-3.2-3B-Instruct y del ajuste SFT sobre Alpaca.
- Optimizacion de preferencias: el modelo esta especificamente entrenado para alinear respuestas con preferencias humanas segun el metodo SymPO.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en optimizacion de politicas con preferencias ruidosas: este checkpoint sirve como linea base sin ruido (noise0.0) para comparar la robustez de SymPO frente a variantes con ruido de etiquetas y frente a metodos como DPO o IPO en el mismo conjunto de datos.
- Reproduccion de experimentos del articulo TMLR 2026: integrable directamente en el repositorio nissymori/SymPO mediante `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.0`.
- Evaluacion de alineacion en entornos academicos: permite medir win-rates frente al checkpoint SFT y al modelo base Llama-3.2-3B-Instruct sobre el split de test de 2.000 prompts de Alpaca.
- Generacion de texto conversacional ligera: con 3.2B parametros en bfloat16, es desplegable en una unica GPU consumer para prototipos de chatbots y asistentes de instrucciones.
- Estudio de recorte de recompensa implicita: la configuracion clip10 permite analizar el efecto del clipping simetrico en el rango [-10, 10] sobre la estabilidad del entrenamiento.
- Base para ajustes posteriores: al estar inicializado desde un checkpoint SFT y mantener la plantilla de chat de Llama 3, puede servir como punto de partida para experimentos de RLHF/DPO adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB en bfloat16 (pesos de 3.212.749.824 parametros a 2 bytes por parametro); en cuantizacion de 8 bits alrededor de 3,5-4 GB y en 4 bits alrededor de 2-2,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 con mayor throughput; RTX 4090, RTX 3090 o RTX 4080 para uso en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en bfloat16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama tras conversion a GGUF (no se distribuye GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.0 | 3,21B | no disponible | SymPO (perdida simetrica ramp, sin ruido) | llama3.2 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (familia) | RLHF/DPO de Meta | llama3.2 | Hugging Face (oficial) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | no disponible | SFT sobre Alpaca | llama3.2 | Hugging Face (checkpoint inicial) |
| DPO sobre Llama-3.2-3B-Instruct | 3,21B | 128K (familia) | DPO | llama3.2 | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el Hub: no hay evidencia publica de uso en produccion ni de evaluaciones independientes.
- Entrenado sobre datos de comparacion de Alpaca generados con GPT-4: puede heredar sesgos y estilo del dataset y de los modelos evaluados.
- Riesgo de alucinacion: al ser un modelo de 3B parametros, la fidelidad factual es limitada en comparacion con modelos de mayor tamano.
- Longitud de contexto de entrenamiento limitada a 512 tokens (prompt maximo 256): el rendimiento puede degradarse en conversaciones o documentos mas largos aunque la arquitectura base soporte ventanas mayores.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue fuera del ingles presente en Alpaca.
- Licencia Llama 3.2 Community License: uso comercial permitido bajo condiciones, sujeto a LICENSE.txt y a la Llama 3.2 Acceptable Use Policy; requiere aceptar los terminos de Meta.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio; habria que generarlos.
- No hay datos publicados de benchmarks, latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
