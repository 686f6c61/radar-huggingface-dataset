# rafiki-ai-paneotech/handover-intent-classifier

## Resumen

El handover-intent-classifier de Rafiki AI (PANEOTECH) es un clasificador binario de texto basado en `jhu-clsp/mmBERT-small`, un encoder moderno multilingüe. Recibe un único mensaje de cliente dirigido a un agente de IA y devuelve una puntuación de probabilidad sobre si el cliente necesita atención humana: una petición explícita de persona, una escalada por enfado tras un fallo, una amenaza, acoso o un asunto legal.

El modelo está ajustado para maximizar la precisión: cuando dispara suele acertar, pero deja escapar aproximadamente la mitad de los casos que realmente requieren derivación. Se plantea por tanto como una señal adicional dentro de las reglas propias del agente, nunca como red de seguridad única. Cubre inglés, kiswahili (con algo de sheng) y francés, con unos 140 M de parámetros y ejecución en CPU.

Su relevancia actual radica en que aborda la detección de derivación a humano en atención al cliente africana, un nicho poco cubierto por los clasificadores comerciales, y lo hace con datos sintéticos publicados y licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base `jhu-clsp/mmBERT-small`) |
| Parámetros totales | 140.642.306 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | inglés (en), kiswahili (sw), francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, 562 MB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino extremo a extremo de `jhu-clsp/mmBERT-small` como `AutoModelForSequenceClassification` con dos etiquetas (`0 no`, `1 handover`). ModernBERT es un encoder transformer que sustituye la atención clásica por atención con rotaciones posicionales y capas alternas de atención global y local, lo que permite ventanas de contexto más largas que BERT clásico y mejor rendimiento en secuencias cortas de clasificación.

El entrenamiento se realizó sobre 808 mensajes sin datos reales de clientes: turnos de conversaciones ficticias de aceptación de recetas de agentes de Rafiki AI (etiquetados como handover cuando la receta lo espera) más mensajes escritos a mano en inglés, kiswahili, francés y sheng, incluyendo preguntas ordinarias cargadas de palabras gatillo. La partición se hizo por receta (30 % test, 15 % validación del resto) para evitar fuga entre splits. Hiperparámetros: 4 épocas, AdamW, learning rate 4e-5, batch 16, máximo 192 tokens, pérdida ponderada por clase, semilla fija, 33 minutos en CPU. El umbral de decisión (0,98) se eligió en validación como el mejor F0.5 entre los que alcanzaban precisión 0,8.

## Capacidades

- Clasificación binaria de intención de derivación a humano sobre un mensaje individual.
- Detección de peticiones explícitas de persona, escaladas por enfado, amenazas, acoso y asuntos legales.
- Multilingüe en inglés, kiswahili (con algo de sheng) y francés.
- Salida calibrada como probabilidad softmax de la etiqueta `handover`, con umbral configurable en `threshold.json`.
- Ejecución en CPU con latencia mediana de 0,10 s por mensaje.
- No soporta tool calling ni razonamiento multi-paso: es un clasificador de secuencia, no un generador.
- No tiene modo thinking, visión, audio ni capacidades generativas.

## Casos de uso

- Enrutado en agentes de atención al cliente: el clasificador puntúa cada turno del cliente y, si supera el umbral 0,98, el agente ofrece derivación a un operador humano o alerta al equipo. Es adecuado porque su precisión alta (0,88) evita derivaciones espurias en conversaciones normales.
- Filtro previo de escaladas en soporte en kiswahili: en mercados de África Oriental donde los modelos comerciales tienen cobertura débil, el modelo detecta peticiones explícitas de persona con precisión 1,00 en sw según el conjunto de test.
- Señal complementaria en pipelines de recetas de agentes: se integra como una regla más junto a las reglas explícitas de emergencia, amenaza y legal, aportando una capa estadística sobre las palabras del cliente.
- Investigación sobre derivación a humano en atención al cliente africana: el modelo y su dataset asociado (`sw-guard-training-data`) permiten reproducir y comparar experimentos en este dominio.
- Monitorización de conversaciones para auditoría de calidad: puntuar lotes de transcripciones y marcar aquellas con alta probabilidad de handover para revisión humana posterior.
- Prototipado en entornos sin GPU: al ejecutarse en CPU a 0,10 s por mensaje, sirve para validar ideas de enrutado en portátiles o contenedores pequeños antes de escalar.
- Detección de peticiones sobre datos de terceros: el modelo marca mensajes que piden información de otras personas, un caso que las recetas suelen derivar a humano.

## Benchmarks y rendimiento

Conjunto de test: 393 mensajes no vistos (339 turnos de conversaciones de aceptación de recetas y 54 escritos a mano), 80 de ellos handover. Medido el 23 de diciembre de 2026.

| Modelo / configuración | Precisión | Recall | F1 | Preguntas ordinarias marcadas (26) |
|---|---|---|---|---|
| Lista de palabras clave (baseline) | 0,60 | 0,23 | 0,33 | no disponible |
| Este modelo, umbral 0,98 | 0,88 | 0,54 | 0,67 | 0 |
| Este modelo, umbral 0,5 | 0,77 | 0,68 | 0,72 | 4 |
| Por idioma a 0,98 (en / sw / fr) | 0,83 / 1,00 / 0,82 | 0,65 / 0,45 / 0,50 | 0,73 / 0,62 / 0,62 | no disponible |
| Solo mensajes escritos a mano | 1,00 | 0,82 | 0,90 | no disponible |
| Solo conversaciones de recetas | 0,77 | 0,39 | 0,51 | no disponible |

En validación (152 mensajes, 29 handovers), el umbral 0,98 dio precisión 0,79 y recall 0,52. Los conjuntos son pequeños y los números deben leerse con un margen de varios puntos.

## Requisitos de hardware

- VRAM estimada: unos 562 MB en float32 para los pesos; con cuantización a int8 o fp16 bajaría a la mitad, aunque no se publican pesos cuantizados.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 1 GB de VRAM es suficiente (RTX 4090, A100, H100 no son necesarias).
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU moderna e incluso en iGPU.
- Opciones de despliegue: `transformers` con soporte ModernBERT (4.48 o posterior; probado con 5.19.0) y `torch`; también es compatible con Text Embeddings Inference (TEI) según las etiquetas del Hub y con endpoints compatibles.
- Latencia y throughput: mediana de 0,10 s por mensaje en CPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| handover-intent-classifier (este) | 140,6 M | 192 tokens | Clasificación binaria de handover, en/sw/fr | MIT | Hugging Face |
| `jhu-clsp/mmBERT-small` (base) | ~140 M | hasta 8.192 tokens | Encoder multilingüe general | MIT | Hugging Face |
| Lista de palabras clave (baseline del autor) | no aplica | no aplica | Detección por reglas | no aplica | — |

No se han publicado comparativas con otros clasificadores de handover en la información disponible.

## Limitaciones y advertencias

- Recall del 54 %: casi la mitad de los mensajes que requieren persona no se marcan.
- Las emergencias sin petición explícita de persona se pierden: el ejemplo "Mama yangu amezimia dukani kwenu" puntúa 0,0003 y "Kuna waya wa umeme umeanguka barabarani" también se escapa. Las emergencias deben gestionarse con reglas explícitas.
- Falsos positivos en informes cuyo tratamiento depende de la política de cada negocio (fugas de aceite, incidentes con carretillas) y en peticiones sobre datos de terceros; el clasificador no puede conocer la política desde el texto.
- Entrenado solo con mensajes de hasta 192 tokens; no apto para documentos largos.
- Cobertura limitada a inglés, kiswahili y francés; otros idiomas quedan fuera de alcance.
- No debe usarse como único criterio para decidir si un cliente recibe atención humana, ni para triaje médico o de emergencias.
- Los conjuntos de evaluación son pequeños (393 mensajes de test, 152 de validación), por lo que las métricas tienen incertidumbre de varios puntos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/handover-intent-classifier
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento: https://huggingface.co/datasets/rafiki-ai-paneotech/sw-guard-training-data
- Paper de referencia (mmBERT): arXiv:2509.06888 (https://arxiv.org/abs/2509.06888)
- Contacto: info@paneo.tech; seguridad: security@paneo.tech
