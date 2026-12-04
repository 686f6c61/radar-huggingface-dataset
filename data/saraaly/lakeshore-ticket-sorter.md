# SaraAly/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto obtenido mediante ajuste fino completo de DistilBERT-base-uncased, publicado por SaraAly en Hugging Face. Su función es asignar mensajes de soporte al cliente de un servicio de bicicletas compartidas a una de cuatro categorías: facturación, avería de bicicleta, estación y cuenta. El modelo nace en el contexto del laboratorio AIGC 5005 del Humber College, cuyo objetivo era comparar el ajuste fino de un transformer preentrenado frente a alternativas más simples como TF-IDF con regresión logística.

Arquitectura transformer encoder de 6 capas (DistilBERT), con 66.956.548 parámetros totales y un repositorio de 0,3 GB en formato safetensors. El modelo está entrenado únicamente en inglés y su ventana de contexto efectiva es la de DistilBERT, limitada a 512 tokens, aunque la model card no la declara explícitamente.

Su relevancia es acotada y de carácter educativo: sirve como referencia de un pipeline de clasificación supervisada con datos sintéticos y como ejemplo de comparación metodológica frente a baselines clásicos. No está pensado para producción real, tal y como advierte el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parámetros totales | 66.956.548 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (arquitectura base DistilBERT: 512 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder destilado de BERT-base con 6 capas, 12 cabezas de atención y 768 dimensiones ocultas, al que se le añade una cabeza de clasificación de 4 clases. El ajuste fino fue completo (todos los pesos actualizados), con learning rate 5e-5, 10 épocas y semilla aleatoria 42.

Los datos de entrenamiento son 1.200 mensajes sintéticos de soporte al cliente, divididos de forma estratificada 60/20/20 (720 de entrenamiento, 240 de validación, 240 de test). El ajuste final se realizó sobre una muestra estratificada de solo 300 mensajes de entrenamiento. No se menciona uso de RLHF, DPO ni técnicas de alineación; es un entrenamiento supervisado estándar de clasificación. No se documenta ninguna innovación técnica adicional más allá del propio ajuste fino.

## Capacidades

- Clasificación de texto en cuatro categorías cerradas: `billing`, `bike_fault`, `station` y `account`.
- Salida de logits/probabilidades por clase, apta para umbrales de confianza y enrutamiento condicional.
- Procesamiento de mensajes individuales en inglés; no soporta generación de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingüe nula más allá del inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo asigna cada mensaje entrante a uno de los cuatro equipos (facturación, mantenimiento, operaciones de estación, cuentas) y reduce el triaje manual. Adecuado por su bajo coste computacional y latencia reducida, aunque requiere validación previa con datos reales.
- Prototipado educativo y comparación de metodologías: sirve como referencia reproducible para comparar ajuste fino de transformers frente a TF-IDF más regresión logística en un mismo conjunto de datos y particiones.
- Filtrado previo en un pipeline híbrido: al ser un modelo de 67 M de parámetros, puede actuar como primera etapa de clasificación y derivar solo los casos ambiguos a un modelo mayor o a revisión humana.
- Etiquetado asistido de datos: generación de etiquetas preliminares sobre nuevos tickets para acelerar la anotación manual, con revisión posterior por parte de anotadores.
- Análisis de distribución de incidencias: agregación de las predicciones por categoría para medir qué tipo de problemas dominan en un periodo (por ejemplo, picos de `bike_fault` frente a `billing`).
- Demostración de despliegue ligero: integración en servicios de inferencia con `transformers` o `text-embeddings-inference` en CPU para entornos con recursos limitados, dado el reducido tamaño del checkpoint.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las métricas usan el mismo tamaño de muestra de entrenamiento y las mismas particiones de evaluación; la accuracy de validación es la media de tres semillas.

| Modelo | Accuracy validación | Accuracy test | Macro F1 test |
|---|---:|---:|---:|
| Baseline mayoritaria | 28,75 % | 29,17 % | 11,29 % |
| TF-IDF + regresión logística | 86,11 % | 82,92 % | 82,86 % |
| Ajuste fino completo (este modelo) | 90,69 % | 90,42 % | 90,33 % |

Evaluación adicional sobre 40 mensajes escritos de forma independiente: 75 % de accuracy y aproximadamente 74 % de macro F1.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (67 M de parámetros, unos 268 MB de pesos), inferior a 150 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en T4, L4, RTX 3060, RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia en tiempo real con lotes pequeños.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference`, ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte manualmente. No se publican pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Lakeshore Ticket Sorter (este) | 66,96 M | no disponible (base: 512) | Clasificación 4 clases, inglés | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,96 M | 512 | Modelo base preentrenado | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | Clasificación 4 clases | no aplica | Entrenamiento local |
| bert-base-uncased | 110 M | 512 | Modelo base preentrenado | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con otros clasificadores específicos de tickets de soporte en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son mensajes sintéticos, no tickets reales de soporte; el rendimiento puede degradarse sustancialmente en dominios reales.
- La caída de accuracy del 90,42 % al 75 % en mensajes escritos de forma independiente sugiere sobreajuste al vocabulario del dataset sintético.
- Algunos mensajes son ambiguos o abarcan varios temas, lo que genera errores de clasificación inevitablemente.
- El modelo solo entiende inglés; no se ha evaluado en otros idiomas.
- No se han documentado análisis de sesgos; al tratarse de datos sintéticos, los sesgos presentes son los del generador de los mensajes y los del propio DistilBERT.
- Riesgo de alucinación no aplica en sentido estricto (es clasificación, no generación), pero sí existe riesgo de asignaciones erróneas con alta confianza.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda explícitamente tratarlo como prototipo educativo y no como sistema de producción totalmente automatizado.
- No se han publicado pesos cuantizados ni versiones ONNX en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaraAly/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
