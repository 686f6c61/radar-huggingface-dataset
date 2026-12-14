# Tayhill1/estimate-desk-dpo-board

## Resumen

Estimate Desk · Direct preference optimization es un ajuste fino del modelo SmolLM3-3B de Hugging Face, publicado por el usuario Tayhill1 en el contexto del curso Smol. El modelo está especializado en una tarea muy concreta: seleccionar una herramienta de cálculo de presupuestos (quote calculator) cuando se dispone de cantidad y precio unitario, o bien solicitar el dato que falta. Emite siempre un único objeto JSON y nunca ejecuta pedidos. Se trata, por tanto, de un modelo didáctico de tool calling restringido a un dominio sintético.

El ajuste se realizó en dos fases: primero un entrenamiento supervisado con pérdida de siguiente token solo sobre la completación, usando LoRA sobre las proyecciones query y value (rango 16, alpha 32), con 640 peticiones sintéticas originales y 80 actualizaciones. Después se aplicó una pasada de optimización directa de preferencias (DPO) con la política supervisada congelada como referencia, sobre 256 pares, con beta 0.1 y 64 actualizaciones. El resultado es un checkpoint fusionado y autónomo, pensado para experimentos controlados con cantidades enteras positivas y precios unitarios en dólares enteros.

Su relevancia es acotada: no compite en capacidades generales, sino que sirve como ejemplo reproducible de un pipeline SFT + DPO + LoRA para una tarea estructurada, con evaluación local explícita y advertencias claras sobre su alcance. El modelo no declara licencia propia más allá de la del modelo base, y su uso previsto es la experimentación didáctica, no la producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B) |
| Parametros totales | no disponible (el recuento del repo no está verificado; no se infiere de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card no la especifica; se menciona base rotary de 5.000.000 en la configuración) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible en la ficha; el modelo base declara Apache-2.0 y se incluye copia de licencia upstream con aviso de cambios |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only, y se ajusta mediante LoRA sobre las proyecciones query y value con rango 16 y alpha 32. El entrenamiento supervisado usa pérdida de siguiente token solo sobre la completación (completion-only next-token loss), batch de 8, 80 actualizaciones, learning rate máximo 2e-4 y semilla 331, sobre 640 peticiones sintéticas originales. La entrada emplea una instrucción de sistema fija y la plantilla upstream sin modo thinking.

Sobre esa política supervisada congelada se aplica una segunda fase de DPO con 256 pares (32 de ellos contrastan un campo conocido con preguntar por ambos campos), learning rate final 5e-6, beta 0.1, batch 4 y 64 actualizaciones. Los parámetros del checkpoint fusionado incluyen el paso supervisado previo; la model card advierte explícitamente de que no deben apilarse ambos adaptadores. La configuración incluye campos actuales y antiguos de Transformers para BF16 y una base rotary de 5.000.000, y el tokenizador usa el nombre portable PreTrainedTokenizerFast.

## Capacidades

- Generación de un único objeto JSON como salida estructurada, con dos herramientas: `estimate` (cantidad y precio unitario) y `clarify` (campo faltante: quantity, unit_price o both).
- Tool calling restringido al dominio de cálculo de presupuestos; no ejecuta pedidos ni realiza acciones externas.
- Manejo de correcciones: se le indica que ignore números de referencia y use la última corrección.
- Razonamiento de un solo paso centrado en decidir entre calcular o pedir el dato faltante.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio, código general, matemáticas avanzadas ni modo thinking activo (se usa la plantilla no-thinking).

## Casos de uso

- Evaluación didáctica de pipelines SFT + DPO: el modelo sirve como caso reproducible para comparar un adaptador supervisado frente a uno optimizado por preferencias en una tarea estructurada, con métricas locales ya definidas.
- Prototipado de asistentes de presupuestación: se puede integrar en un flujo controlado que reciba cantidad y precio unitario enteros y devuelva la llamada a la herramienta de cálculo, revisando siempre la salida antes de actuar.
- Extracción de decisiones estructuradas en formularios: dado un texto con cantidad y precio, el modelo decide si emitir `estimate` o `clarify`, lo que encaja en validaciones de entrada de un formulario de pedidos.
- Banco de pruebas de validación de esquema JSON: útil para comprobar parsers y validadores que exigen tipos y valores correctos, ya que la evaluación local mide objeto parseado exacto, herramienta correcta y esquema válido.
- Docencia sobre DPO y LoRA: el repositorio incluye scripts de receta (`recipe/`), `metrics.json` y pasos de reproducción (`fetch.py`, `train_estimate.py`, `contrast.py`, `evaluate_estimate.py`) que permiten replicar el experimento.
- Investigación sobre correcciones y distractores: el conjunto de evaluación cubre tipos de petición como distractor, reverse, revised price y revised quantity, útil para estudiar cómo fallan los modelos ante correcciones de cantidad.

## Benchmarks y rendimiento

Evaluación local sobre 128 prompts sintéticos con familias de redacción no vistas, generación greedy limitada a 48 tokens nuevos; el éxito exige objeto parseado correcto, incluidos tipos y valores de argumentos.

| Checkpoint | Acción exacta | Herramienta correcta | Esquema válido |
|---|---:|---:|---:|
| Modelo de instrucción sin adaptar | 79/128 | 96/128 | 120/128 |
| Adaptador supervisado | 124/128 | 128/128 | 128/128 |
| Adaptador DPO seleccionado | 124/128 | 128/128 | 128/128 |
| Este fusionado | 124/128 | 128/128 | 128/128 |

| Tipo de petición | Este fusionado, exacto |
|---|---:|
| direct | 16/16 |
| distractor | 16/16 |
| neither | 16/16 |
| no price | 16/16 |
| no quantity | 16/16 |
| reverse | 16/16 |
| revised price | 16/16 |
| revised quantity | 12/16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, TruthfulQA, HellaSwag, ARC Challenge) en la información disponible; la model card indica que la lección de preferencias especifica evaluaciones separadas en TruthfulQA, HellaSwag y ARC Challenge y que el lector del leaderboard esperaba una puntuación de GSM8K, pero no se aportan cifras ni se reclama puntuación alojada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no documenta requisitos y el recuento de parámetros del repo no está verificado, por lo que no se infiere tamaño ni VRAM a partir de los pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia local con PyTorch, Transformers, Accelerate y PEFT (probado en Linux con Transformers 5.17.0, PyTorch 2.14.1 y PEFT 0.22.0); el entorno de entrenamiento usa CUDA con bfloat16. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte de que los tiempos exactos pueden variar según el runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Estimate Desk DPO) | no disponible | no disponible | Ajuste LoRA + DPO sobre SmolLM3-3B para tool calling de presupuestos | no disponible (base Apache-2.0) | Hugging Face, 0 descargas |
| SmolLM3-3B (HuggingFaceTB) | 3B (según nombre del modelo base) | no disponible en esta ficha | Modelo generalista de instrucciones | Apache-2.0 (según la model card) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El DPO no mejoró los aciertos exactos frente al SFT: ambos adaptadores obtuvieron 124/128 en acción exacta.
- Ambos adaptadores fallaron en cuatro casos de cantidad revisada; por ejemplo, un artículo a 43 USD con pedido cambiado de 50 a 35 produjo una cantidad de 1. Hay que verificar las correcciones contra el texto fuente.
- La muestra de evaluación repite formulaciones dentro de cada familia, por lo que es menos diversa que 128 peticiones reales independientes.
- Fuera de alcance: precios con céntimos, descuentos, unidades de medida, impuestos, texto no inglés y múltiples productos.
- Solo admite cantidades enteras positivas y precios unitarios en dólares enteros.
- Riesgo de alucinación en valores: el modelo puede inventar cantidades o precios si no se le proporcionan; la instrucción de sistema pide no adivinar, pero debe revisarse cada salida.
- No ejecuta pedidos ni acciones externas; cualquier integración debe tratar su salida como una propuesta a validar.
- Licencia: no disponible en la ficha; el modelo base declara Apache-2.0, con copia de licencia upstream y aviso de cambios incluidos. Conviene confirmar los términos antes de un uso comercial.
- No se debe apilar el adaptador supervisado con el DPO; el checkpoint fusionado ya incluye ambos pasos.
- No se reclama puntuación alojada, crédito de curso ni publicación externa; es un modelo didáctico para experimentos controlados.

## Enlaces

- Hugging Face: https://huggingface.co/Tayhill1/estimate-desk-dpo-board
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B/tree/a07cc9a04f16550a088caea529712d1d335b0ac1
- Repositorio del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
