# vigneshlabs/ballot-jev-0.5b

## Resumen

ballot-jev-0.5b es un modelo de decisión tipada (typed-decision) construido sobre Qwen2.5-0.5B, desarrollado por vigneshlabs. Su propósito no es la generación libre de texto, sino devolver una respuesta estructurada a partir de un conjunto fijo de candidatos: enrutar un ticket, determinar si una afirmación está respaldada por un contexto, o asignar una calificación de 1 a 5. La innovación central es la invariancia a permutaciones: la lista de opciones se codifica de forma que reordenar los candidatos no altera la distribución de salida, algo que el autor verifica empíricamente con una diferencia máxima de 4.5e-8 entre el orden directo y el invertido.

El modelo parte de la base congelada Qwen2.5-0.5B (494M parámetros) y añade un adaptador LoRA de rango 16 (8.8M) más una cabeza de decisión (3.3M), totalizando 506M parámetros con solo 12.1M entrenables (2.4%). Su objetivo declarado es ejecutarse en CPU como entorno principal, no como alternativa degradada, con latencias de 0.13 s para 2 opciones y 0.96 s para 20 opciones en un Apple Silicon de 4 hilos.

La versión v2, que es la publicada en el repositorio, mejora la precisión agregada de 0.651 a 0.700 sobre un conjunto de validación de 750 registros, a costa de un peor calibrado (ECE de 0.054 a 0.114 en el nivel difícil de JevBench). El checkpoint v1 se conserva bajo la etiqueta `v1` para quienes prioricen probabilidades calibradas sobre precisión bruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B congelado) + LoRA rango 16 + cabeza de decisión; decodificación por ramas independientes sobre KV cache compartida |
| Parametros totales | 506M (494M base + 8.8M LoRA + 3.3M cabeza de decisión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (checkpoint publicado); fp16 mencionado como opción (~1.0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base Apache-2.0) |
| Formato de pesos | safetensors (fp32, 2.02 GB) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Qwen2.5-0.5B, que permanece congelado, y sobre él aplica un adaptador LoRA de rango 16 y una cabeza de decisión específica. La clave arquitectónica es que el estado y la pregunta se codifican una sola vez en una KV cache, y cada opción se decodifica desde un clon privado de esa cache. Ninguna opción entra en el cálculo de otra, de modo que permutar la lista de candidatos permuta la distribución de salida sin alterar sus valores. Esta propiedad se verificó sobre los pesos entrenados con una diferencia máxima de 4.5e-8, atribuible a ruido de redondeo en float32.

El entrenamiento de v2 introdujo tres cambios medidos sobre el mismo conjunto de validación de 750 registros que usó v1. Primero, se redujo el peso del término Brier de 1.0 a 0.25, porque a peso completo el modelo colapsaba hacia la etiqueta "neutral" en 62 de 75 ítems de MNLI y nunca predecía "entailment". Segundo, se triplicó MNLI de 300 a 900 ejemplos para contrarrestar la normalización de gradiente por pregunta, que daba más peso a fuentes con múltiples preguntas por registro. Tercero, se pasó de una a dos épocas, ya que la pérdida seguía bajando al final de la primera. Se mantuvieron excluidos de entrenamiento banking77, sst5, boolq y pubmedqa como riesgo de contaminación de benchmarks.

## Capacidades

- Clasificación zero-shot y decisión tipada sobre un conjunto fijo de candidatos (enrutamiento, verificación de afirmaciones, escalas de valoración).
- Invariancia estricta a permutaciones de las opciones, garantizada por diseño y verificada numéricamente.
- Salida de distribución de probabilidad sobre las opciones, con calibración configurable según la versión cargada.
- Inferencia en CPU como entorno objetivo, con soporte también para CUDA y MPS.
- Escalado lineal con el número de opciones: aproximadamente +46 ms por opción adicional en CPU.
- Soporte de decodificación por ramas paralelas sobre KV cache compartida.
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: con 4 opciones de categoría, el modelo resuelve la intención en 0.21 s en CPU, adecuado para clasificar en tiempo real sin GPU ni coste por llamada.
- Verificación de afirmaciones (fact-checking interno): dado un contexto y una afirmación, decide entre "respaldada", "refutada" o "neutral" con invariancia al orden, lo que evita sesgos posicionales en pipelines de auditoría.
- Moderación de contenido con umbrales: la versión v1 ofrece mejor calibrado (ECE 0.054), útil cuando se derivan colas dudosas a revisión humana.
- Valoración automática de respuestas (1 a 5 estrellas): con 5 opciones y 0.27 s por decisión, encaja en sistemas de evaluación de calidad de respuestas o de atención al cliente.
- Clasificación temática de artículos: 4 opciones y 0.21 s permiten etiquetar lotes de documentos en servidores sin acelerador.
- Enrutamiento de clientes con roster amplio: con 20 candidatos la latencia sube a 0.96 s, aceptable para procesos asíncronos de asignación o triaje por lotes.
- Despliegue embebido o on-premise: al requerir ~3 GB de RAM en fp32 y correr en CPU, puede integrarse junto a la aplicación en entornos con restricciones de GPU o de conectividad.

## Benchmarks y rendimiento

Resultados de validación sobre 750 registros (75 por fuente), comparando v1 y v2:

| Fuente | v1 | v2 | Delta |
|---|---:|---:|---:|
| mnli | 0.573 | 0.707 | +0.133 |
| aegis | 0.640 | 0.787 | +0.147 |
| typed_decisions | 0.523 | 0.624 | +0.101 |
| clinc_oos | 0.853 | 0.920 | +0.067 |
| vitaminc | 0.547 | 0.587 | +0.040 |
| yelp | 0.600 | 0.640 | +0.040 |
| agnews | 0.938 | 0.956 | +0.018 |
| summeval | 0.644 | 0.653 | +0.009 |
| helpsteer2 | 0.529 | 0.520 | -0.009 |
| moderation | 0.920 | 0.907 | -0.013 |
| **Global** | **0.651** | **0.700** | **+0.048** |

Calibración en el nivel difícil de JevBench: ECE de 0.054 en v1 frente a 0.114 en v2. Puntuación de calibración de JevBench: 77.3 para v2, frente a 62.5 de laya y 51.3 de openJev-verdict (referencias del autor, sin detalle adicional disponible).

## Requisitos de hardware

- VRAM/RAM: ~3 GB residentes para inferencia en fp32; el checkpoint pesa 2.02 GB y la base Qwen2.5-0.5B se descarga aparte (~1 GB adicional).
- GPU: no requiere GPU; funciona en CPU, CUDA y MPS. No se especifican modelos de GPU recomendados.
- Consumer GPU: cabe holgadamente en cualquier GPU de consumo, aunque el diseño prioriza CPU.
- Despliegue: el autor proporciona un script `inference.py` con la clase `BallotJev`, instalable vía `pip install torch transformers peft safetensors huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia en CPU (Apple Silicon, 4 hilos, petición única): 0.13 s con 2 opciones, 0.21 s con 4, 0.27 s con 5, 0.96 s con 20; aproximadamente +46 ms por opción. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (validación propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ballot-jev-0.5b (v2) | 506M | no disponible | 0.700 | Apache-2.0 | Hugging Face |
| laya | no disponible | no disponible | calibración JevBench 62.5 | no disponible | no disponible |
| openJev-verdict | no disponible | no disponible | calibración JevBench 51.3 | no disponible | no disponible |

Los dos comparadores citados por el autor solo aportan datos de calibración en JevBench; no se dispone de sus parámetros, contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias

- La calibración de v2 es peor que la de v1 (ECE 0.114 frente a 0.054 en el nivel difícil); si se aplican umbrales agresivos, conviene cargar la etiqueta `v1`.
- La latencia crece linealmente con el número de opciones; un roster de 20 o más candidatos supera el segundo por decisión en CPU.
- El modelo está diseñado para elegir entre opciones predefinidas, no para generar texto libre; no debe usarse como modelo conversacional.
- No se documentan idiomas soportados; el rendimiento multilingüe es desconocido.
- No se especifica la longitud de contexto máxima, lo que limita la planificación para contextos largos.
- Riesgo de alucinación no evaluado en la información disponible; al emitir una distribución sobre opciones fijas, el riesgo se traslada a una elección incorrecta más que a texto inventado.
- Sesgos conocidos no documentados; el colapso hacia etiquetas centrales observado en v1 con peso Brier alto sugiere sensibilidad a la configuración de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero la model card no detalla restricciones adicionales sobre los datos de entrenamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vigneshlabs/ballot-jev-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
