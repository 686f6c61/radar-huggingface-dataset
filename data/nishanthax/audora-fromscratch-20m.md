# Nishanthax/Audora-FromScratch-20M

## Resumen

Audora-FromScratch-20M es un modelo de lenguaje de 20,4 millones de parámetros entrenado íntegramente desde inicialización aleatoria por el autor Nishanthax, sin pesos preentrenados ni destilación. Está orientado a la generación de texto en hindi (escritura devanagari) y hinglish (hindi escrito en alfabeto latino), con un vocabulario BPE de 16.000 tokens entrenado sobre el mismo corpus. La arquitectura es un transformer tipo GPT de 8 capas, 6 cabezas de atención, dimensión de embedding 384 y embeddings ligados (tied embeddings), con una ventana de contexto de 256 tokens.

El proyecto tiene un carácter marcadamente educativo y reproducible: el entrenamiento completo se ejecutó en una única GPU Tesla T4 gratuita (nivel gratuito de Colab) en 5.862 segundos (1 hora y 38 minutos), procesando 91.750.400 tokens en 5.600 pasos a una tasa de 15.651 tokens por segundo. El checkpoint publicado corresponde al paso 3.900 (63.897.600 tokens vistos), no al final del entrenamiento. El repositorio incluye el código del modelo (`model.py`, unas 150 líneas de PyTorch puro), el bucle de entrenamiento (`train.py`), la configuración y los logs.

Su relevancia es práctica para quien quiera entender el ciclo completo de entrenamiento de un LM pequeño sobre hardware consumer: todos los componentes (tokenizador, arquitectura, datos, hiperparámetros y curva de pérdida) están publicados bajo licencia MIT. No es un modelo para producción ni para tareas de instrucciones: solo continúa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (decoder-only), 8 capas, 6 cabezas, 384 dim, embeddings ligados |
| Parametros totales | 20.426.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch fp32/bf16, sin versiones GGUF publicadas) |
| Idiomas soportados | Hindi (devanagari) e hinglish (romano) |
| Licencia | MIT (pesos y codigo) |
| Formato de pesos | `model.pt` (PyTorch state_dict + config + paso), `tokenizer.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas, 6 cabezas de atención y dimensión de embedding 384, con embeddings de entrada y salida ligados, y una ventana de contexto de 256 tokens. El tokenizador es un BPE de 16.000 tokens entrenado sobre el mismo corpus. El código reside en `model.py` (unas 150 líneas de PyTorch puro) y las configuraciones exactas están en `config.json`.

El entrenamiento parte de inicialización aleatoria y no emplea pesos externos ni destilación. Se realizaron 5.600 pasos con 32 secuencias por paso, 2 pasos de acumulación de gradiente y 256 tokens por secuencia, lo que supone 16.384 tokens por paso y un total de 91.750.400 tokens vistos. La tasa de aprendizaje fue de 6e-4 con 200 pasos de warmup y decaimiento coseno hasta 6e-5, con weight decay de 0,1, recorte de gradiente de 1,0 y precisión bf16. Se guardó un checkpoint cada 300 pasos, pero el repositorio publica únicamente el de paso 3.900. La composición del corpus es aproximadamente 98 % de hindi procedente de IndicCorpV2 (CC-0) y 2 % de filas en hinglish escritas por el autor (274.772 filas de entrenamiento y 26.468 reservadas para evaluación). No se aplicó RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autorregresiva en hindi (devanagari) y hinglish (romano).
- Aprendizaje de la forma del idioma: ortografía, orden de palabras, terminaciones de frase y mezcla de los dos alfabetos.
- Capacidad limitada de continuar frases cortas introducidas como prompt (se describen ejemplos como "kal exam hai aur main padha hi nahi" o "कल परीक्षा है").
- No dispone de modo de razonamiento, visión, audio ni capacidades multimodales.
- No soporta tool calling ni function calling.
- No está ajustado para instrucciones: no responde preguntas, solo continúa texto.
- Capacidad multilingüe restringida a hindi e hinglish; el tag de idioma `en` aparece en la tarjeta, pero el corpus mostrado es mayoritariamente hindi e hinglish.

## Casos de uso

- Material didáctico para aprender a entrenar un LM desde cero: el repositorio contiene `train.py`, `config.json`, `log.csv` y la curva de pérdida, de modo que cualquier desarrollador puede replicar el experimento en una T4 gratuita en aproximadamente 90 minutos.
- Estudio de la curva de escalado a pequeña escala: con 20,4 M de parámetros y 91,7 M de tokens vistos, el modelo sirve para analizar el comportamiento de la pérdida y comparar con configuraciones similares en proyectos educativos.
- Generación de continuaciones de frases cortas en hinglish: útil para prototipos de autocompletado en aplicaciones donde el texto de entrada es inferior a 256 tokens y el objetivo es una continuación estilística, no una respuesta.
- Evaluación de tokenizadores BPE sobre corpus bilingües mixtos: la combinación de devanagari y romano permite estudiar cómo un BPE de 16.000 tokens gestiona dos scripts en un único vocabulario.
- Experimentación con datos bilingües de baja proporción: la mezcla 98 % hindi y 2 % hinglish permite analizar el impacto de pequeñas fracciones de datos en un segundo estilo de escritura.
- Pruebas de infraestructura de bajo coste: el modelo se ejecuta en CPU en menos de un segundo por generación, por lo que sirve como banco de pruebas para pipelines de inferencia locales sin GPU.
- Punto de partida para ajuste ligero en tareas específicas de hindi (clasificación de texto, corrección de puntuación, generación de titulares) mientras se acepte la ventana de 256 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K ni perplejidad numérica) en la información disponible. La model card incluye cuatro ejemplos cualitativos generados con temperatura 0,8, top-k 40 y semilla 0, sin métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita, pero con 20,4 M de parámetros los pesos ocupan alrededor de 80 MB en fp32 y aproximadamente 40 MB en bf16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: la tarjeta del entrenamiento fue una Tesla T4 del nivel gratuito de Colab; también se ejecuta en CPU (la model card indica "No GPU needed").
- Consumer GPU: cabe en cualquier GPU de consumo actual, incluidas GTX serie 10xx o inferiores, por el reducido tamaño de pesos.
- Opciones de despliegue: el método publicado es PyTorch puro más la librería `tokenizers`; no se distribuyen (en la información disponible) pesos GGUF, ni adaptadores para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: entrenamiento a 15.651 tokens/s en una T4; inferencia en CPU en menos de un segundo por generación corta (según la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado de entrenamiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Audora-FromScratch-20M | 20,4 M | 256 tokens | Hindi, hinglish | MIT | Solo continuacion de texto | Hugging Face (checkpoint paso 3.900) |
| TinyStories (GPT-Neo 1.1B / 33M) | 33 M / 1,1 B | 256-512 tokens | Ingles | MIT | Continuacion / fine-tune | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | Ingles | MIT | Continuacion | Hugging Face |
| SmolLM2-135M | 135 M | 2.048 tokens | Multilingue (principalmente ingles) | Apache 2.0 | Instrucciones | Hugging Face |

Los datos de benchmarks de los modelos comparados no se han extraído en la información proporcionada; la comparativa se limita a tamaño, contexto, idioma y licencia. No hay modelos publicados de la misma familia con la misma combinación de hindi y hinglish en el rango de 20 M de parámetros.

## Limitaciones y advertencias

- Solo continúa texto: no está ajustado para instrucciones, por lo que no debe esperarse que responda preguntas ni siga formatos.
- Ventana de contexto muy corta (256 tokens), lo que limita cualquier caso que requiera memoria de conversación o documentos extensos.
- El checkpoint publicado corresponde al paso 3.900, no al final del entrenamiento (paso 5.600), por lo que su rendimiento no es el máximo alcanzado durante el entrenamiento.
- Los idiomas cubiertos son holgadamente limitados: hindi y hinglish; el desempeño en inglés no está documentado en la model card.
- Riesgo alto de alucinación y de generación incoherente: al ser un modelo de 20 M de parámetros entrenado con ~92 M de tokens, las continuaciones precoces de los ejemplos muestran repeticiones, gramática parcial y errores de coherencia.
- Los datos en hinglish son propiedad del autor y no se redistribuyen; solo se proporcionan conteos (274.772 filas de entrenamiento y 26.468 reservadas). Esto condiciona la reproducibilidad del componente hinglish.
- La licencia MIT cubre pesos y código, pero la procedencia del dataset IndicCorpV2 es CC-0; conviene verificar la licencia del propio texto en usos derivados.
- El modelo de producción de audora.tech descrito en la model card es un adaptador ajustado diferente, no estos pesos.
- No hay pesos en GGUF ni formato optimizado; la integración en motores de inferencia modernos requiere escribir un adaptador o exportar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nishanthax/Audora-FromScratch-20M
- Dataset IndicCorpV2 (CC-0): https://huggingface.co/datasets/ai4bharat/IndicCorpV2
