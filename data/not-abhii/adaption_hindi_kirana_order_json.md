# not-abhii/adaption_hindi_kirana_order_json

## Resumen

Adaption Hindi Kirana Order JSON es un adaptador LoRA (PEFT) para el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario not-abhii en el marco del proyecto Dhai y entrenado con AutoScientist de Adaption Labs. Su tarea es convertir pedidos de la tienda de ultramarinos india (kirana) escritos en hinglish o hindi a un esquema JSON estructurado con ítems, cantidades, unidades y una marca de `needs_clarification`.

El adaptador se entrenó mediante supervisión fina (SFT) con 8.602 filas en formato chat, usando LoRA con rango 16 y alpha 32 sobre los módulos de proyección del transformer. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en safetensors, no el modelo base.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy concreto de adaptación de un modelo pequeño (2B) a un dominio estrecho con datos escasos; por otro, el propio autor indica que esta versión 1 está reemplazada por una versión 2 que alcanza el 64,0 % de acierto completo frente al 47,2 % de esta, por lo que su interés es principalmente histórico y comparativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B; módulos entrenados: k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Parametros totales | No disponible (el adaptador tiene rango LoRA 16 y alpha 32; el modelo base tiene 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar, entrenado en BF16 |
| Idiomas soportados | Hindi (hi) e inglés (en); la etiqueta de idioma del repo solo lista "en", pero la model card declara hi y en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 con capacidad de entrada de texto e imagen (la model card indica usar `AutoModelForImageTextToText`). El entrenamiento fue supervisado (SFT) en formato chat, con 8.602 filas, 3 épocas, batch size máximo, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0, max_grad_norm 1 y `train_on_inputs` desactivado. La configuración LoRA usa r=16, alpha=32, dropout=0 y entrena las siete proyecciones estándar del bloque de atención y MLP.

Una innovación operativa destacable es la advertencia explícita del autor: si se carga el adaptador con `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText`, PEFT imprime un aviso, omite todos los pesos entrenados y se obtiene el modelo base sin adaptar. Esto es relevante para cualquier pipeline de despliegue y conviene verificarlo en pruebas de integración.

## Capacidades

- Conversión de pedidos de kirana en hinglish o hindi a JSON con un esquema fijo: lista de ítems con `item`, `qty` y `unit`, más un booleano `needs_clarification`.
- Normalización de unidades a un conjunto cerrado: kg, g, l, ml, pcs, packet, dozen e inr.
- Tratamiento de correcciones y cancelaciones dentro del pedido, excluyendo lo que no se está pidiendo.
- Detección de ítems sin cantidad: asigna `qty` y `unit` a null y marca `needs_clarification` como true.
- Escritura de nombres de ítem en script romano.
- Generación de JSON únicamente, sin texto adicional, cuando se usa el prompt indicado.
- No se documentan capacidades de tool calling, agentes, visión efectiva en esta tarea ni modo de razonamiento; la model card usa `enable_thinking=False` en el ejemplo.

## Casos de uso

- Procesamiento de pedidos por WhatsApp o chat de tienda: el adaptador convierte mensajes como "bhaiya dhai kilo aata aur paune do litre doodh" en JSON listo para el sistema de gestión de la tienda, evitando parseo manual de texto libre en hinglish.
- Integración en un pipeline de comercio electrónico de proximidad: la salida JSON con `needs_clarification` permite enrutar automáticamente los pedidos ambiguos a un operador humano y los completos al sistema de inventario.
- Normalización de unidades para facturación: la conversión a kg, g, l, ml, pcs, packet, dozen e inr facilita el cálculo de precios y la comparación con el catálogo de productos.
- Extracción de datos para analítica de demanda: al estructurar pedidos históricos en JSON se pueden agregar volúmenes por producto y unidad para previsión de stock.
- Pruebas de robustez de adaptadores LoRA en dominios estrechos: el repo incluye benchmark y comparativa v1/v2 que sirven como caso de estudio de sobreajuste frente a generalización (93,5 % en same_style frente a 13,0 % en new_items).
- Base para fine-tuning adicional en otros idiomas o dominios: al ser un adaptador PEFT de 0,1 GB sobre un modelo de 2B, se puede reentrenar o fusionar con otros adaptadores en entornos con recursos limitados.
- Evaluación comparativa de técnicas de SFT con AutoScientist: la configuración completa de hiperparámetros y el benchmark público permiten reproducir el experimento.

## Benchmarks y rendimiento

La model card publica resultados de una evaluación sobre 600 pedidos generados, midiendo el porcentaje de pedidos completamente correctos:

| Conjunto | n | Base | v1 (este modelo) | v2 |
|---|---|---|---|---|
| Todos los tests generados | 600 | 4,3 % | 47,2 % | 64,0 % |
| same_style | 200 | 4,0 % | 93,5 % | 100,0 % |
| new_phrasing | 200 | 4,0 % | 35,0 % | 53,0 % |
| new_items | 200 | 5,0 % | 13,0 % | 39,0 % |

En la comparativa propia de AutoScientist, este modelo gana el 52 % de las veces frente al modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 2B, el requisito dominante es el del modelo base. En BF16 serían aproximadamente 4 GB de pesos más overhead de activaciones y caché KV; en cuantización de 4 bits del base, del orden de 1,5-2 GB.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU con 6-8 GB de VRAM debería poder ejecutar el modelo base en BF16 o cuantizado.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, aunque el autor no publica mediciones.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `merge_and_unload()` y `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaption Hindi Kirana Order JSON (v1) | Adaptador LoRA sobre 2B | No disponible | 47,2 % pedidos correctos (600 tests) | other | Hugging Face, 35 descargas |
| Adaption Kirana Order to JSON (v2) | Adaptador LoRA sobre 2B | No disponible | 64,0 % pedidos correctos (600 tests) | No disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 4,3 % pedidos correctos (600 tests) | No disponible | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada. La comparativa natural es con la versión 2 del mismo proyecto, que el autor recomienda explícitamente.

## Limitaciones y advertencias

- El autor recomienda usar la versión 2 en lugar de esta; la v1 queda publicada solo para permitir la comparación.
- Generalización limitada: el acierto cae del 93,5 % en pedidos con el mismo estilo de entrenamiento al 13,0 % en ítems nuevos, lo que indica sobreajuste al vocabulario y las formulaciones vistas.
- Riesgo de alucinación en ítems o cantidades no presentes en el pedido, especialmente fuera del dominio kirana.
- La licencia es "other" y no se detallan sus términos; conviene revisar el repositorio antes de un uso comercial.
- La carga incorrecta con `AutoModelForCausalLM` produce silenciosamente el modelo sin adaptar; es un riesgo operativo en producción si no se valida la carga.
- El adaptador se guarda en FP32 sin cuantizar, lo que aumenta el tamaño frente a una versión en BF16 o cuantizada.
- El repositorio declara el idioma "en" en los metadatos, aunque la model card indica hi y en; la cobertura real de hindi frente a hinglish no está cuantificada por separado.
- No hay información sobre sesgos, longitud de contexto efectiva ni comportamiento con pedidos fuera del esquema JSON solicitado.

## Enlaces

- Hugging Face: https://huggingface.co/not-abhii/adaption_hindi_kirana_order_json
- Versión 2 recomendada: https://huggingface.co/not-abhii/adaption_kirana_order_to_json
- Código y tests: https://github.com/abhishek-k11/dhai
- Benchmark en Kaggle: https://www.kaggle.com/code/abhish1412/dhai-benchmark-compare
- Adaption Labs: https://adaptionlabs.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
