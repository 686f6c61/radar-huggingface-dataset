# Yutakuroda/llama-3.2-1b-fingpt-sentiment

## Resumen

Llama-3.2-1B FinGPT Sentiment es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base meta-llama/Llama-3.2-1B, desarrollado por Phuminan Kuroda (usuario Yutakuroda) como proyecto de aprendizaje y portafolio. Su funcion es clasificar el sentimiento de textos financieros cortos en ingles (titulares, tuits) en tres clases: negative, neutral o positive. La tarea se plantea como generacion de texto siguiendo instrucciones: el modelo recibe una instruccion y un texto, y genera la etiqueta correspondiente.

El adaptador tiene aproximadamente 11,27 millones de parametros entrenables sobre un modelo base de 1.235.814.400 parametros (alrededor del 0,90%). Se entreno con QLoRA (base cuantizada en 4 bits NF4 con doble cuantizacion, adaptador en bf16) durante una epoca sobre el dataset FinGPT/fingpt-sentiment-train (76.772 filas), y se evaluo sobre el split de validacion de zeroshot/twitter-financial-news-sentiment.

Es relevante como ejemplo reproducible y de bajo coste de un flujo completo de ajuste fino: cuantizacion, entrenamiento con SFTTrainer de TRL, evaluacion con linea base y comprobacion de fuga de datos, y analisis de errores. El autor advierte explicitamente de que no esta pensado para produccion ni para tomar decisiones financieras. El repositorio ocupa 1,1 GB y acumula 38 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama 3.2) con adaptador LoRA; entrenamiento QLoRA |
| Parametros totales | 1.235.814.400 (modelo base); adaptador LoRA de aproximadamente 11,27 M entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la longitud maxima de secuencia usada en entrenamiento fue de 256 tokens |
| Tipos de cuantizacion | Base en 4 bits NF4 con doble cuantizacion y computo en bf16 (bitsandbytes); adaptador en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de la familia Llama 3.2, con 1.235.814.400 parametros. Sobre el se aplica un adaptador LoRA con r = 16, alpha = 32, dropout de 0,05 y sin sesgo, aplicado a todas las capas lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento se realizo con QLoRA: el modelo base se cargo cuantizado en 4 bits NF4 con doble cuantizacion y computo en bf16, mientras el adaptador se entreno en bf16. Se uso SFTTrainer de la libreria TRL.

Los datos de entrenamiento provienen de FinGPT/fingpt-sentiment-train (76.772 filas, split unico de train, columnas instruction, input y output), que contiene etiquetas tanto de 3 clases como de 7 clases. Cada fila se formateo en un campo de texto unico con la plantilla Instruction / Input / Answer seguida del token EOS, y se uso durante una epoca. La configuracion fue: batch de 2 por dispositivo con 8 pasos de acumulacion de gradiente (lote efectivo de 16), tasa de aprendizaje 2e-4, 4.799 pasos, longitud maxima de secuencia de 256 tokens (los ejemplos mas largos se truncan), optimizador y scheduler por defecto de la libreria, y pad token igual al token EOS. El entrenamiento se ejecuto en una unica NVIDIA RTX 3080 (12 GB) durante aproximadamente 4,6 horas. La perdida se calculo sobre todos los tokens, incluido el prompt (sin enmascarar), por lo que la perdida de entrenamiento no mide la precision de la clasificacion de sentimiento.

## Capacidades

- Clasificacion de sentimiento de texto financiero corto en ingles en tres clases (negative, neutral, positive), mediante generacion de texto guiada por instruccion.
- Generacion de texto autoregresiva heredada del modelo base Llama 3.2, aunque el ajuste se orienta exclusivamente a la tarea de clasificacion.
- Seguimiento de un formato de prompt concreto (Instruction / Input / Answer); fuera de ese formato el comportamiento no esta validado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).
- El modelo puede seguir generando texto despues de la etiqueta, por lo que la model card recomienda extraer la primera etiqueta valida mediante expresion regular.

## Casos de uso

- Analisis de sentimiento de titulares financieros: el modelo recibe un titular corto en ingles y devuelve una etiqueta de tres clases; es adecuado por su tamano reducido (1,2 B de parametros) y su entrenamiento especifico en este dominio.
- Clasificacion de tuits financieros: el adaptador se evaluo precisamente sobre el dataset de tuits financieros, por lo que encaja en el filtrado y etiquetado de mensajes cortos en redes sociales.
- Prototipado rapido de pipelines de NLP financiero: sirve como componente de bajo coste para experimentar con clasificacion de sentimiento antes de invertir en modelos mayores.
- Estudio y docencia de QLoRA: el repositorio documenta el flujo completo (cuantizacion 4 bits, LoRA, SFTTrainer, evaluacion con linea base y comprobacion de fuga de datos), lo que lo hace util como material didactico reproducible.
- Demo interactiva: el autor publica una aplicacion Streamlit que permite probar la clasificacion de sentimiento de forma directa.
- Etiquetado asistido de datos: puede emplearse para preetiquetar corpus de noticias financieras cortas que despues se revisen manualmente, dado su bajo coste de inferencia en GPU de consumo.
- Monitorizacion de opinion en noticias economicas: integrado en un pipeline que recoja titulares y agregue las etiquetas generadas para obtener una senal descriptiva, nunca como senal de trading.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion sobre el split de validacion de zeroshot/twitter-financial-news-sentiment (2.388 filas, de las que se elimino una por coincidencia exacta con un texto de entrenamiento, quedando 2.387), con decodificacion greedy, pero el texto proporcionado se interrumpe antes de ofrecer las metricas numericas. No se deben inferir cifras de precision, recall o F1.

## Requisitos de hardware

- VRAM estimada para inferencia: con el modelo base cuantizado en 4 bits NF4 (configuracion usada en entrenamiento) el consumo es reducido; el entrenamiento completo cupo en una RTX 3080 de 12 GB. La VRAM exacta de inferencia no esta publicada.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; bitsandbytes no funciona en CPU ni en MPS, por lo que la carga QLoRA exige GPU NVIDIA.
- Cabe en GPU de consumo: si, el entrenamiento se realizo en una RTX 3080 de 12 GB, lo que indica que la inferencia en 4 bits es viable en tarjetas de gama media con suficiente VRAM.
- Opciones de despliegue: transformers junto con peft y bitsandbytes (flujo documentado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B FinGPT Sentiment (este) | 1,2 B (adaptador de 11,27 M) | No disponible (entrenado con 256 tokens) | Clasificacion de sentimiento financiero en 3 clases | Llama 3.2 Community License | Hugging Face, 38 descargas |
| meta-llama/Llama-3.2-1B (base) | 1,2 B | No disponible en la informacion | Generacion de texto general | Llama 3.2 Community License | Hugging Face, acceso restringido |
| FinGPT/fingpt-sentiment-train (dataset de referencia) | No aplica | No aplica | Datos de sentimiento financiero con etiquetas de 3 y 7 clases | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto de aprendizaje y portafolio: el propio autor indica que no esta pensado para produccion ni para tomar decisiones financieras, de inversion o legales.
- Ambito restringido: solo textos financieros cortos en ingles; no validado para documentos largos ni para otros idiomas.
- Formato de etiquetas: el dataset de entrenamiento mezcla formatos de 3 y 7 clases, pero solo se evaluo el formato de 3 clases sobre tuits; el comportamiento con 7 clases no esta validado.
- Perdida de entrenamiento no interpretable como precision: al no enmascarar el prompt, la perdida incluye tokens de instruccion y no mide la calidad de la clasificacion.
- Truncamiento: la longitud maxima de secuencia de 256 tokens implica que los ejemplos mas largos se recortaron durante el entrenamiento.
- Generacion posterior a la etiqueta: el modelo puede continuar generando texto tras la etiqueta, por lo que es necesario postprocesar la salida.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez; al ser un modelo pequeno ajustado sobre datos de redes sociales, puede heredar sesgos del corpus.
- Licencia: sujeta a la Llama 3.2 Community License, con las restricciones de uso comercial que esta impone; el modelo base esta restringido (gated) y requiere solicitar acceso.
- Dependencia de hardware: la carga QLoRA exige GPU NVIDIA con CUDA; bitsandbytes no funciona en CPU ni en MPS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yutakuroda/llama-3.2-1b-fingpt-sentiment
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Repositorio GitHub: https://github.com/Yutakuro9029/llama3.2-qlora-finetuning-practice
- Demo Streamlit: https://fin-sentiment-analyzer.streamlit.app
- Dataset de entrenamiento: https://huggingface.co/datasets/FinGPT/fingpt-sentiment-train
- Dataset de evaluacion: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
