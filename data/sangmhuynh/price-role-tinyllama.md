# SangMHuynh/price-role-tinyllama

## Resumen

`SangMHuynh/price-role-tinyllama` es un adaptador LoRA de clasificación de texto construido sobre TinyLlama-1.1B-Chat-v1.0, un modelo transformer decoder-only de 1.100 millones de parámetros desarrollado originalmente por el equipo TinyLlama. El adaptador resuelve una tarea muy concreta: dado un fragmento corto de texto extraído por OCR de un cartel promocional (por ejemplo, "Sale Price $87.60" o "Was $899.00"), asignarle una de dos etiquetas, REGULAR_PRICE o SALE_PRICE, con una probabilidad softmax asociada como métrica de confianza.

El modelo está pensado como un componente de sustitución de una etapa de clasificación dentro de un pipeline de automatización en n8n, cuyo objetivo es verificar carteles promocionales contra una lista de precios aprobada. Tras el OCR, los fragmentos detectados pasan por este clasificador y solo los marcados como SALE_PRICE se comparan con el precio de venta aprobado; los fragmentos con confianza inferior a 0,8 se derivan a revisión humana.

Es relevante ahora como ejemplo de adaptación PEFT de bajo coste (2,26 millones de parámetros entrenables, 0,22 % del total) sobre un modelo pequeño, con un conjunto de datos sintético de 480 fragmentos y resultados reportados de 97,5 % de accuracy en un conjunto de test de 80 fragmentos. No es un modelo de propósito general: es un clasificador binario de dominio muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama-1.1B-Chat) con adaptador LoRA y cabeza de clasificación de 2 clases |
| Parametros totales | 1.100 millones (modelo base); 2,26 millones entrenables en el adaptador (0,22 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base TinyLlama soporta 2.048 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles unicamente (fragmentos cortos con precios en USD) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0 |
| Rank / alpha / dropout LoRA | 8 / 16 / 0,05 sobre q_proj, k_proj, v_proj y o_proj |
| Tarea (pipeline) | text-classification |
| Etiquetas | REGULAR_PRICE, SALE_PRICE |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1.100 millones de parámetros. En lugar de un fine-tuning completo, el autor optó por LoRA con rank 8, alpha 16 y dropout 0,05 en las proyecciones de atención q_proj, k_proj, v_proj y o_proj, más una cabeza de clasificación nueva de dos clases sobre la representación del modelo. El entrenamiento se realizó durante cuatro épocas con learning rate 2e-4 y batch size de 8, y el autor reporta un tiempo de aproximadamente un minuto en una GPU T4.

El conjunto de datos es enteramente sintético: 480 fragmentos, 240 por clase, generados a partir de 24 familias de redacción (48 redacciones distintas, como "Was $X", "Listed originally for $X" o "Sale offer amount = $X", incluyendo disposiciones con la etiqueta y el precio en líneas separadas). Los importes proceden de la lista de precios propia del autor. El split se hizo por familia de redacción para evitar fuga de plantillas: 160 fragmentos por clase para entrenamiento, 40 por clase para validación (usados solo para fijar el umbral de confianza) y 40 por clase para test, es decir, 80 fragmentos de test. No se aplicaron RLHF ni DPO; es un ajuste supervisado de clasificación.

## Capacidades

- Clasificación binaria de fragmentos cortos de texto en inglés en dos etiquetas: REGULAR_PRICE y SALE_PRICE.
- Salida de probabilidad softmax como medida de confianza, útil para umbrales de derivación a revisión humana (el autor usa 0,8).
- Manejo de variaciones de redacción dentro de las familias de plantilla usadas en el entrenamiento (por ejemplo, "Was $X", "Listed originally for $X").
- Manejo de fragmentos donde la etiqueta y el precio aparecen en líneas separadas.
- Integración como etapa de clasificación en pipelines de automatización (n8n) tras un OCR.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No es multilingüe: solo inglés y solo USD.

## Casos de uso

- Verificación de carteles promocionales contra una lista de precios aprobada: el clasificador recibe los fragmentos de precio detectados por OCR y separa los que son precio de venta de los que son precio regular, de modo que solo los primeros se comparan con la lista aprobada.
- Etapa de triaje en pipelines de automatización (n8n u orquestadores similares): sustituye una etapa de "Classify Passage" y enruta los fragmentos con confianza inferior a 0,8 a revisión humana.
- Preprocesamiento de datos de precios minoristas: etiquetar fragmentos extraídos de catálogos o folletos para construir un conjunto de datos estructurado de precios regulares y de oferta.
- Control de calidad de extracción OCR: detectar fragmentos donde el OCR ha capturado un precio pero la etiqueta asociada es ambigua, enviándolos a revisión.
- Prototipado rápido de clasificadores de dominio específico: sirve como plantilla de adaptación LoRA de bajo coste (un minuto en T4) para tareas de clasificación de texto corto.
- Filtrado previo en sistemas de comparación de precios: descartar fragmentos que no son precios de venta antes de aplicar reglas de comparación más costosas.
- Docencia y experimentación con PEFT: ejemplo reproducible de fine-tuning con LoRA sobre un modelo de 1.100 millones de parámetros con un dataset pequeño y sintético.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test de 80 fragmentos (split por familia de redacción):

| Metrica | Valor |
|---|---|
| Accuracy en test | 97,5 % (78/80) |
| Accuracy en validacion | 98,8 % |
| Precision REGULAR_PRICE | 1,00 |
| Recall REGULAR_PRICE | 0,95 |
| Precision SALE_PRICE | 0,95 |
| Recall SALE_PRICE | 1,00 |
| Clasificacion automatica correcta con umbral 0,8 | 70/80 (10 a revision humana) |
| Prueba en 15 carteles reales del flujo de trabajo | 13 correctos, 2 excepciones (precios sin palabra de rol) |

El autor advierte que el conjunto de test contiene solo 8 frases distintas repetidas 10 veces cada una con importes variados, por lo que los 80 fragmentos no son 80 pruebas independientes, y que una regla simple de palabras clave también alcanza el 100 % de accuracy en ese conjunto. Los dos errores del test fueron fragmentos REGULAR_PRICE mal clasificados como SALE_PRICE con la frase "$X (regular price before promotion)", con confianzas de 0,50 y 0,55.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base TinyLlama-1.1B en FP16 requiere aproximadamente 2,2 GB de pesos, más overhead de activaciones y de la cabeza de clasificación.
- GPU recomendadas: el autor entrenó en una T4; para inferencia es suficiente cualquier GPU con al menos 4-6 GB de VRAM en FP16, y menos en cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con suficiente VRAM; también en CPU para volúmenes bajos.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base TinyLlama-1.1B-Chat-v1.0 y aplicar el adaptador con la librería `peft` de Hugging Face. Para servir en producción se puede usar Text Generation Inference o vLLM con soporte de adaptadores, o bien un script propio con `transformers` + `peft`. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento reportado de un minuto en T4 sugiere una carga ligera, pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros clasificadores en la informacion proporcionada. La siguiente tabla compara características estructurales con alternativas plausibles de la misma categoría, marcando como "no disponible" los datos que no se han podido verificar.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SangMHuynh/price-role-tinyllama | 1,1 B (2,26 M entrenables) | No disponible | Clasificacion binaria de precios | No disponible | Hugging Face |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1 B | 2.048 tokens (segun documentacion del modelo base) | Chat/generacion general | Apache 2.0 (segun documentacion del modelo base) | Hugging Face |
| Clasificador basado en reglas de palabras clave | 0 | No aplica | Clasificacion binaria de precios | No aplica | Implementacion propia |
| Modelo de embeddings + regresion logistica | Depende del encoder | Depende del encoder | Clasificacion de texto corto | Depende del encoder | Hugging Face |

El propio autor señala que una regla simple de palabras clave obtiene el 100 % de accuracy en su conjunto de test, lo que limita la ventaja práctica del clasificador frente a alternativas basadas en reglas para este dominio tan acotado.

## Limitaciones y advertencias

- Entrenado solo con fragmentos cortos en inglés y precios en USD; se esperan errores con otras divisas, otros idiomas, textos más largos y fragmentos con múltiples precios.
- El conjunto de entrenamiento es sintético, generado por plantillas, y no fue revisado por humanos ni procede de carteles reales ni de OCR real; no se ha probado con texto OCR con errores.
- El conjunto de test contiene solo 8 frases distintas repetidas, por lo que la accuracy de 97,5 % no equivale a 80 pruebas independientes; una regla de palabras clave también alcanza el 100 % en ese conjunto.
- El modelo siempre devuelve una de las dos etiquetas: un precio plano como "$199.00" sin palabra de rol se etiqueta como SALE_PRICE con confianza aproximada de 0,99. El flujo de trabajo debe enviar esos fragmentos a revisión humana por criterio propio y no fiarse de la confianza en ese caso.
- La confianza softmax es 1,00 para redacciones similares a las de entrenamiento, lo que puede dar una falsa sensación de seguridad.
- No sirve para aprobar automáticamente un cartel ni un precio; solo ayuda a seleccionar qué precio del cartel comparar.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, el modelo base TinyLlama tiene su propia licencia que debe respetarse.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en redacciones no vistas, especialmente cuando un precio regular aparece en contexto de "promoción".
- Solo 99 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SangMHuynh/price-role-tinyllama
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio de TinyLlama: https://github.com/jzhang38/TinyLlama
- Librería PEFT: https://github.com/huggingface/peft
- Imagen de prueba de sesión fresca referenciada en la model card: fresh_session_test.png (incluida en el repositorio del modelo)
- No se han encontrado en la busqueda web enlaces adicionales relevantes sobre este modelo; los resultados devueltos (CoinMarketCap, Gemini) no guardan relacion con el modelo.
