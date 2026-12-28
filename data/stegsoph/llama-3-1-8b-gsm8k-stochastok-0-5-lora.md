# stegsoph/llama-3.1-8b-gsm8k-stochastok-0.5-lora

## Resumen

`llama-3.1-8b-gsm8k-stochastok-0.5-lora` es un adaptador LoRA de PEFT sobre Meta Llama 3.1 8B, publicado por el usuario stegsoph en Hugging Face. Su proposito es servir de artefacto experimental: reproduce el ajuste fino descrito en el paper "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037), donde se evalua si entrenar con tokenizaciones estocasticas de StochasTok a una tasa α = 0,5 mejora la robustez del modelo en tareas aritmeticas de varios pasos.

El adaptador se ha entrenado durante 200 pasos de optimizador sobre el dataset openai/gsm8k, un conjunto de problemas de matematicas de nivel escolar que requieren razonamiento encadenado. Al ser un adaptador LoRA, no contiene los pesos completos del modelo base y debe combinarse con `meta-llama/Llama-3.1-8B` para su uso; el repositorio ocupa aproximadamente 0,1 GB.

Relevancia actual: se trata de un artefacto de investigacion de descargas y likes nulos en el momento de la consulta, con fecha de creacion y actualizacion el 2026-12-28. Su interes es metodologico (tokenizacion estocastica como tecnica de regularizacion y robustez) mas que de uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el modelo base Llama 3.1 8B tiene 8,03 mil millones; el adaptador no declara su rango ni numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens del modelo base (no se especifica modificacion en el adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador esta en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles (segun la ficha de Hugging Face); el modelo base es multilingue |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Tamano del repo | 0,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B |
| Dataset de entrenamiento | openai/gsm8k |
| Pasos de optimizador | 200 |
| Tasas StochasTok | α = 0,5 |
| Prompt de referencia | `Question: <problem>\nAnswer:` (leer el numero final tras `####`) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B, un transformer decoder-only con atencion por grupos (GQA) y ventana de contexto de 128.000 tokens. Sobre el se aplica un adaptador LoRA entrenado con la libreria PEFT: los pesos base permanecen congelados y solo se actualizan matrices de bajo rango insertadas en las proyecciones del transformer (no se especifica el rango, las capas objetivo ni la tasa de aprendizaje).

El entrenamiento consiste en 200 pasos de optimizador sobre openai/gsm8k, con tokenizaciones generadas por StochasTok a una intensidad α = 0,5. Segun la descripcion del repositorio, esta tecnica introduce variabilidad en la tokenizacion durante el entrenamiento para mejorar la robustez frente a cambios en la segmentacion del texto. No se documenta en la model card el numero de tokens vistos, el tamano de batch, la mezcla de datos ni si hubo fases de RLHF o DPO; todo ello es no disponible.

## Capacidades

- Generacion de texto en un formato estricto de pregunta-respuesta (`Question: ... Answer: ...`) con la respuesta final tras `####`.
- Resolucion de problemas aritmeticos de varios pasos del estilo GSM8K.
- Razonamiento encadenado (chain-of-thought) heredado del modelo base.
- Capacidades multilingues y de codigo del modelo base Llama 3.1 8B (no evaluadas en el adaptador; la ficha no declara idiomas).
- Soporte de tool calling y function calling: heredado del modelo base, no validado en este adaptador.
- Uso en agentes y razonamiento multi-paso: no evaluado especificamente para el adaptador.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Reproduccion experimental del paper: el adaptador permite comparar, con la misma configuracion de 200 pasos, el efecto de α = 0,5 en StochasTok frente a la tokenizacion estandar, cargando el adaptador con `peft` y ejecutando la evaluacion sobre el split de test de GSM8K.
- Estudio de robustez de tokenizacion: sirve como artefacto controlado para medir hasta que punto un entrenamiento con segmentacion estocastica reduce la sensibilidad a variaciones en el tokenizador, siempre que se mantenga el prompt de referencia.
- Linea base en investigacion de adaptadores LoRA: al ser un ajuste fino de solo 200 pasos sobre 0,1 GB de pesos, resulta util como referencia rapida de que margen de mejora aporta un tuneado minimo sobre GSM8K antes de invertir en entrenamientos mas largos.
- Prototipado de evaluacion de matematicas escolares: el formato de salida fijo (`####` seguido del numero) facilita un parser determinista para calcular exactitud en pipelines de evaluacion.
- Integracion en pruebas de regresion de modelos: puede montarse sobre Llama 3.1 8B para comprobar que cambios de version en el entorno de inferencia (tokenizador, librerias) no degradan la tasa de acierto en aritmetica.
- Docencia y formacion: es un ejemplo compacto de como empaquetar un adaptador PEFT para un dataset especifico y documentar el prompt esperado.

Los casos anteriores son escenarios razonables a partir de la informacion disponible; el repositorio no documenta usos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio solo indica la configuracion (200 pasos, GSM8K, α = 0,5, prompt especifico) y remite al paper arXiv:2604.16037 para el setup experimental. No se reportan cifras de exactitud en GSM8K, MMLU ni otras metricas, ni comparaciones con el modelo base sin adaptador.

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa aproximadamente 0,1 GB, pero debe cargarse junto con Llama 3.1 8B (8,03 mil millones de parametros). En el modelo base, se estiman en torno a 16 GB en FP16/BF16 y aproximadamente 5-6 GB en cuantizacion de 4 bits; estos valores son estimaciones para el modelo base, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion del repositorio. Para el modelo base de 8B, una tarjeta de 16 GB o mas en BF16, o de 8 GB en cuantizacion de 4 bits, es el marco habitual.
- Cabida en GPU de consumo: no documentado por el autor; el adaptador en si es minimo y la restriccion la marca el modelo base.
- Opciones de despliegue: carga del adaptador mediante PEFT (`PeftModel.from_pretrained`) sobre el base; el resto de soporte depende del motor elegido para servir Llama 3.1 8B (vLLM, llama.cpp, Ollama o TGI con soporte LoRA). No se documenta compatibilidad explicita con ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|---|
| stegsoph/llama-3.1-8b-gsm8k-stochastok-0.5-lora | Llama 3.1 8B | No disponible (adaptador LoRA sobre 8B) | 128.000 tokens (base) | 200 pasos, GSM8K, α = 0,5 | llama3.1 | Artefacto experimental; sin benchmarks publicados |
| meta-llama/Llama-3.1-8B | Original | 8,03 mil millones | 128.000 tokens | Preentrenamiento + postentrenamiento de Meta | llama3.1 | Sin ajuste especifico a GSM8K; es el punto de comparacion natural |
| meta-llama/Llama-3.1-8B-Instruct | Original | 8,03 mil millones | 128.000 tokens | Instruct tuning de Meta | llama3.1 | Alternativa alineada con instrucciones; no especifica GSM8K |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros adaptadores LoRA o modelos afinados para GSM8K.

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones publicadas del adaptador; no es posible afirmar que mejore al modelo base en GSM8K a partir de la informacion disponible.
- El formato de salida es rigido: el prompt `Question: <problem>\nAnswer:` y la lectura del numero tras `####` son imprescindibles, por lo que usarlo fuera de ese formato puede degradar la utilidad de la respuesta.
- Entrenamiento muy corto (200 pasos de optimizador): es plausible sobreajuste o cambios limitados fuera de la distribucion de GSM8K; no se documenta ninguna mitigacion.
- El adaptador no especifica idiomas soportados propios y esta afinado sobre un dataset en ingles, por lo que su comportamiento en castellano no esta validado.
- Riesgo de alucinacion y errores aritmeticos propio de un modelo de 8B sin verificacion en tiempo de ejecucion; no se recomienda como unico mecanismo de calculo en dominios sensibles.
- La licencia es Llama 3.1 Community License: el uso comercial requiere cumplir sus terminos (politica de uso aceptable, clausula de licencia adicional para mas de 700 millones de usuarios mensuales, atribucion y nomenclatura). El usuario debe revisar el texto de la licencia antes de desplegar.
- No se documenta el rango, las matrices objetivo ni la configuracion de entrenamiento del LoRA, lo que dificulta las comparaciones reproducibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay senales de uso o validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/stegsoph/llama-3.1-8b-gsm8k-stochastok-0.5-lora
- Paper de referencia (citado en la model card): https://arxiv.org/abs/2604.16037
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
