# Tonic/halo-kernel-w-sft

## Resumen

halo-kernel-w-sft es un adaptador LoRA de ajuste fino supervisado (SFT) desarrollado por el equipo de Tonic (liderado por @Josephrp) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El adaptador se ha entrenado con 12.463 trayectorias multiturno del dataset Tonic/halo-kernel-mt-data, generado proceduralmente para la competicion White Circle Halo Competition (pista ft-hf, con fecha de corte el 10 de diciembre de 2026). La arquitectura subyacente es la del transformer Qwen3 de 4.000 millones de parametros, y el adaptador se distribuye en formato PEFT sobre safetensors.

El modelo esta orientado a tareas de generacion de codigo de kernels (kernel SFT), un nicho tecnico dentro de la generacion de codigo para computacion de alto rendimiento. Al ser un adaptador LoRA y no un modelo completo, requiere cargar el modelo base Qwen3-4B-Instruct-2507 y aplicar el adaptador encima. Su relevancia es limitada fuera del contexto de la competicion: el repositorio tiene 0 descargas y 0 likes, no hay resultados de evaluacion publicados y la model card indica que el entrenamiento y la evaluacion estan en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | ~4.000 millones (modelo base Qwen3-4B-Instruct-2507); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (adaptador); se aplican los terminos del modelo base Qwen3-4B-Instruct-2507 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros de la familia Qwen3. El entrenamiento consiste en un SFT completo mediante LoRA (full SFT segun la model card) sobre el dataset Tonic/halo-kernel-mt-data, compuesto por 12.463 trayectorias multiturno generadas proceduralmente para la competicion, sin datasets de terceros. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La model card indica que el adaptador fue producido por el script `competition/modal_w_sft.py` del repositorio `Josephrp/halo-1` (rama `submission`), con commit `f4bbd0941675782c46b47e3c366a2e1fcae0ed13`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3-4B-Instruct-2507.
- Generacion y ajuste de codigo de kernels, objetivo principal del SFT (kernel SFT).
- Razonamiento multiturno, dado que el dataset de entrenamiento contiene 12.463 trayectorias multiturno.
- Capacidades del modelo base Qwen3: generacion de codigo, matematicas y razonamiento general (no documentadas especificamente para este adaptador).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de kernels de computacion de alto rendimiento: el adaptador esta entrenado especificamente sobre trayectorias de kernel SFT, por lo que su uso previsto es asistir en la escritura y optimizacion de kernels (por ejemplo, para GPU) en un flujo de desarrollo.
- Evaluacion en la White Circle Halo Competition: el uso directo documentado es la ejecucion de `python -m competition.eval_kernel_api --adapter halo-kernel-w-sft`, que permite evaluar el adaptador dentro del marco de la competicion.
- Asistente de refactorizacion de codigo de kernels: al estar ajustado con trayectorias multiturno, puede mantener conversaciones iterativas para corregir y mejorar un kernel existente.
- Prototipado rapido de funciones de bajo nivel: el modelo base Qwen3-4B tiene capacidad de generacion de codigo, y el SFT refuerza el dominio de kernels, lo que permite generar borradores de funciones optimizadas.
- Investigacion en ajuste fino con LoRA: el repositorio sirve como referencia reproducible (script, dataset y commit documentados) para estudiar SFT con LoRA sobre Qwen3-4B.
- Integracion en pipelines de evaluacion automatica de codigo: el adaptador puede cargarse con PEFT y ejecutarse en pipelines de generacion de texto para comparar salidas frente a otros adaptadores de la competicion.
- Fine-tuning posterior: al ser un adaptador LoRA sobre un modelo base abierto, puede servir como punto de partida para experimentos adicionales de ajuste en el dominio de kernels.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el entrenamiento y la evaluacion estan en curso y que los resultados se publicaran automaticamente en el repositorio Tonic/halo-demo-v1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo denso de 4.000 millones de parametros en FP16 requiere aproximadamente 8 GB de VRAM solo para pesos, mas memoria para el contexto y el adaptador LoRA; en cuantizacion de 4 bits puede reducirse a unos 3-4 GB, aunque no se confirma que el adaptador sea compatible con cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamano del modelo base (4B) es plausible en GPUs de consumo con 8-16 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante la libreria PEFT sobre el modelo base Qwen3-4B-Instruct-2507; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-w-sft (este adaptador) | ~4B (base) + LoRA | no disponible | sin benchmarks publicados | Apache-2.0 (adaptador) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4B | no disponible en esta ficha | benchmarks publicados por Qwen (no incluidos aqui) | terminos del modelo base | Hugging Face |
| Otros adaptadores de la White Circle Halo Competition | no disponible | no disponible | resultados en Tonic/halo-demo-v1 | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; los unicos modelos comparables identificados son el propio modelo base y otros adaptadores de la competicion, cuyos resultados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar el modelo base Qwen3-4B, pueden persistir los sesgos de dicho modelo.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados que cuantifiquen la fiabilidad del adaptador.
- Limitaciones de contexto o idioma: el adaptador esta etiquetado solo para ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propios terminos de licencia que deben respetarse para uso comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, no hay resultados de evaluacion publicados y la model card indica que el entrenamiento y la evaluacion estan en curso; no se recomienda su uso en produccion sin validacion propia.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base y aplicar el adaptador con PEFT.
- El dataset de entrenamiento es procedural y especifico de la competicion, lo que puede limitar la generalizacion fuera del dominio de kernels.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio de resultados de la competicion: https://huggingface.co/Tonic/halo-demo-v1
- Repositorio de codigo (referenciado en la model card): Josephrp/halo-1, rama `submission` (no se proporciona URL directa en la informacion disponible)
