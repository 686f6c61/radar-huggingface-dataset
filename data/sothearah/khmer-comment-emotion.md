# sothearah/khmer-comment-emotion

## Resumen

Khmer Comment Emotion v0.1 es un clasificador multi-tarea (sentimiento y emocion) construido sobre el encoder multilingue XLM-RoBERTa-base y adaptado mediante LoRA. Lo desarrolla el usuario independiente sothearah y esta disenado para texto en khmer, ingles y mezclas de ambos, con dos cabezas independientes que comparten el mismo encoder: una de sentimiento (positivo/neutro/negativo) y otra de emocion (joy, sadness, anger, fear, surprise, stress, neutral).

El modelo resuelve un problema concreto: la escasez de clasificadores de emociones para khmer, un idioma de bajos recursos. La estrategia es aprovechar el preentrenamiento multilingue de XLM-RoBERTa para transferir conocimiento desde datos etiquetados en ingles (GoEmotions). Es relevante por su honestidad metodologica y su empaquetado ligero: el autor publica una version lista para ejecutar en CPU con menos de 1 GB de RAM, con el adaptador LoRA fusionado y el vocabulario recortado.

La advertencia principal es que las cabezas y el adaptador se entrenaron exclusivamente con datos en ingles, por lo que la precision real en khmer no esta medida y las comprobaciones puntuales muestran errores claros. Se trata, por tanto, de una vista previa (preview) de transferencia cross-lingual, no de un clasificador de khmer validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con adaptador LoRA y dos cabezas de clasificacion |
| Parametros totales | ~278 M (base XLM-RoBERTa-base) + 1.483.786 entrenables (0,53 %) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ~96 tokens analizados (solo los primeros ~96 tokens) |
| Tipos de cuantizacion | fp32 empaquetado (634 MB); variante int8 descartada por cambiar el 40-47 % de predicciones |
| Idiomas soportados | km, en (romanizado tratado como ingles); otros alfabetos fuera del vocabulario recortado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (encoder y cabezas), npy (embeddings), tokenizer.json; adaptador PEFT LoRA |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base` (revision e73636d4f797dec63c3081bb6ed5c7b0bb3f2089) y aplica un adaptador LoRA con r=8, alpha=16, dropout 0,1 sobre los modulos de atencion `query`/`value` (24 modulos). Sobre el encoder se aplica mean pooling sobre tokens no de padding y dos cabezas independientes, cada una con la secuencia Dropout → Linear 768→768 → Tanh → Dropout → Linear. La funcion de perdida combina entropia cruzada de sentimiento mas entropia cruzada de emocion, enmascarando las etiquetas ausentes por tarea.

El entrenamiento uso 5.438 filas de GoEmotions, balanceadas por emocion y con el sentimiento en proporciones naturales, durante 3 epocas con batch 8 y acumulacion 2, learning rate 1e-4 para LoRA y 1e-3 para las cabezas. Se entreno solo en CPU (Intel i7-13700H, 16 GB RAM) en unos 23 minutos, con un pico de 2,3 GB de RAM. Se aplico limpieza de datos: eliminacion de duplicados exactos y casi duplicados, y comprobacion de fuga entre splits (solapamiento cero). Las etiquetas de sentimiento son etiquetas debiles derivadas por reglas de las etiquetas de emocion de GoEmotions, no juicios humanos de sentimiento. El empaquetado final fusiona el LoRA en los pesos, recorta el vocabulario a 102.204 de 250.002 tokens (khmer, latin y simbolos/emoji) y mapea la tabla de embeddings desde disco; el autor verifica equivalencia bit a bit con el modelo sin fusionar (diferencia maxima de logits 0,0) sobre 4.690 textos de validacion.

## Capacidades

- Clasificacion de sentimiento en tres clases: positive, neutral, negative.
- Clasificacion de emocion en siete clases: joy, sadness, anger, fear, surprise, stress, neutral.
- Procesamiento de texto en ingles y en khmer (este ultimo por transferencia cross-lingual, sin validar).
- Manejo de texto mixto khmer-ingles a nivel de tokenizacion (rendimiento no medido).
- Clasificacion multi-tarea en una sola pasada con encoder compartido.
- Deteccion basada en alfabeto: el texto en alfabetos fuera del vocabulario recortado se marca como tal.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de comentarios en comunidades bilingues khmer-ingles: el modelo puede etiquetar sentimiento y emocion de comentarios para priorizar revision humana; adecuado por su bajo coste de inferencia en CPU, aunque la fiabilidad en khmer no esta validada.
- Analisis de sentimiento en redes sociales en ingles: uso directo sobre comentarios tipo Reddit, dominio de entrenamiento, con F1 macro de 0,696 en test.
- Enrutamiento de tickets de soporte: clasificar la emocion (anger, stress, sadness) para escalar casos con carga emocional; util como senal auxiliar, no como decision automatica.
- Investigacion sobre transferencia cross-lingual: servir de linea base reproducible para comparar con versiones entrenadas con etiquetas en khmer.
- Prototipado rapido en entornos sin GPU: el demo completo consume 837 MB de RAM pico y unos 20 ms por texto, lo que permite desplegarlo en portatiles o contenedores pequenos.
- Etiquetado previo de corpus: pre-anotar grandes volumenes de comentarios en ingles para revision humana posterior, reduciendo el coste de anotacion manual.
- Filtrado de resenas de producto: detectar sentimiento negativo y emocion asociada en resenas en ingles para alertas tempranas, con la cautela de que las etiquetas de sentimiento son debiles.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre splits derivados de GoEmotions (test de 4.685 comentarios, nunca usado en entrenamiento ni seleccion de modelo):

| Tarea | Accuracy | Macro F1 |
|---|---:|---:|
| Sentimiento (vs etiquetas debiles) | 0,717 | 0,696 |
| Emocion (6 clases con soporte) | 0,781 | 0,623 |

F1 por clase en test:

| Sentimiento | F1 | Emocion | F1 |
|---|---:|---|---:|
| positive | 0,808 | joy | 0,647 |
| neutral | 0,670 | sadness | 0,636 |
| negative | 0,611 | anger | 0,490 |
| | | fear | 0,575 |
| | | surprise | 0,525 |
| | | neutral | 0,865 |
| | | stress | sin ejemplos |

Comparativa en validacion (epoca elegida sobre este split):

| Modelo | Sentimiento macro F1 | Emocion macro F1 |
|---|---:|---:|
| Clase mayoritaria | 0,199 | 0,145 |
| Encoder preentrenado, cabezas sin entrenar | 0,171 | 0,031 |
| Encoder congelado + cabezas entrenadas (37k ejemplos) | 0,672 | 0,562 |
| LoRA, este modelo (5.438 ejemplos, epoca 3) | 0,693 | 0,642 |

No hay resultados publicados para khmer ni para texto mixto khmer-ingles.

## Requisitos de hardware

- RAM: 837 MB pico medidos para el demo completo (Python + PyTorch + Gradio + modelo) sobre 36 predicciones.
- Disco: ~640 MB para el repositorio, mas ~1,2 GB de dependencias Python (PyTorch CPU ~520 MB).
- GPU: no necesaria; el modelo esta pensado para CPU.
- GPU recomendadas: no aplica; cualquier GPU con suficiente VRAM puede ejecutarlo, pero no aporta ventaja practica frente a CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque el caso de uso objetivo es CPU.
- Opciones de despliegue: script `app.py` con Gradio incluido; el paquete `package/` es autonomo y no requiere descargar el modelo base de 1,1 GB. El adaptador PEFT en `checkpoint/adapter/` requiere el modelo base si se quiere reutilizar.
- Latencia y throughput: ~20 ms por texto en corriente alterna (Windows 11, Intel i7-13700H); mas lento en modo ahorro de bateria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khmer Comment Emotion v0.1 | ~278 M + LoRA | ~96 tokens | Sentimiento + emocion (km/en) | Apache-2.0 | Hugging Face, empaquetado CPU |
| XLM-RoBERTa-base (fine-tune estandar) | ~278 M | 512 tokens | Clasificacion generica | MIT | Hugging Face |
| GoEmotions BERT/RoBERTa fine-tunes | ~110-125 M | 512 tokens | Emocion en ingles | variable | Hugging Face |
| Modelos de sentimiento khmer especificos | no disponible | no disponible | Sentimiento en khmer | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado solo con datos en ingles (GoEmotions); la precision en khmer no esta medida y las comprobaciones puntuales muestran errores claros (una queja airada en khmer clasificada como positiva).
- Las etiquetas de sentimiento son debiles, derivadas por reglas de las etiquetas de emocion, no juicios humanos.
- La clase `stress` no tuvo ejemplos de entrenamiento, por lo que practicamente nunca se predice.
- Dominio limitado a comentarios de Reddit en ingles (centrado en EE. UU., incluye lenguaje soez); no representa texto de redes sociales en khmer.
- La deteccion de idioma se basa en el alfabeto: el khmer romanizado se trata como ingles.
- Texto en alfabetos fuera del vocabulario recortado (tailandes, chino y similares) queda fuera y se marca como tal.
- Solo se analizan los primeros ~96 tokens; el resto del texto se ignora.
- Riesgo de alucinacion de etiquetas: las probabilidades son estimaciones del modelo y no garantias de correccion.
- Licencia Apache-2.0 permite uso comercial, pero la falta de validacion en khmer desaconseja produccion sin evaluacion propia.
- La variante int8 se descarto por alterar el 40-47 % de las predicciones; no debe sustituirse por cuantizacion sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/sothearah/khmer-comment-emotion
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Paper de XLM-RoBERTa: no disponible en la informacion proporcionada
- Repositorio de codigo: incluido en el repositorio de Hugging Face (`khmersense_src/`, `app.py`)
- Demo: demo local Gradio incluida en el repositorio (no hay demo publica en linea)
