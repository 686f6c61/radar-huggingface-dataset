# ntpjr/qwen25-coder-14b-scvuln-v13

## Resumen

El modelo `ntpjr/qwen25-coder-14b-scvuln-v13` es un adaptador LoRA sobre `Qwen/Qwen2.5-Coder-14B-Instruct` disenado para clasificar funciones Solidity individuales como seguras o vulnerables. Lo desarrolla el usuario ntpjr en el contexto de un trabajo de fin de grado de 2026, y forma parte de un pipeline basado en LLM para detectar y reparar vulnerabilidades en contratos inteligentes. El repositorio contiene unicamente los pesos del adaptador y la cabeza de clasificacion binaria, no el modelo base.

La relevancia practica del modelo esta en su enfoque acotado: en lugar de generar auditorias en lenguaje natural, produce una etiqueta binaria con una probabilidad calibrada (umbral 0,70) sobre funciones de hasta 1024 tokens. Esto lo hace adecuado como senal automatizada dentro de pipelines de revision de codigo Solidity, complementando analisis estatico y auditoria manual.

El modelo base es un transformer de 14 mil millones de parametros con capacidad de generacion de codigo, pero el adaptador lo convierte en un clasificador de texto. La licencia Apache 2.0 del adaptador y del modelo base facilita su uso comercial, aunque el rendimiento real en datos del mundo real (Macro-F1 0,786 en el subconjunto real) debe tenerse en cuenta antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-14B-Instruct) con adaptador LoRA y cabeza de clasificacion binaria |
| Parametros totales | 14 mil millones (modelo base); el adaptador LoRA anade r=64 sobre q,k,v,o,gate,up,down_proj mas cabeza 2x5120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes); computo en bf16 recomendado, fp16 puede desbordar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + configuracion PEFT |
| Tamano del repositorio | 1,1 GB |
| Pipeline | text-classification |
| Dataset de entrenamiento | ntpjr/SmartContractDataset_KLTN2026 (10.356 funciones Solidity) |
| Umbral de decision | 0,70 (P(Vulnerable) >= 0,70 se etiqueta como Vulnerable) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el backbone Qwen2.5-Coder-14B-Instruct cuantizado en 4 bits NF4. Los hiperparametros LoRA son r=64, alpha=128 y dropout 0,05 aplicados a las proyecciones `q,k,v,o,gate,up,down_proj`. La cabeza de clasificacion (2 x 5120) se entrena en su totalidad. La entrada sigue exactamente el formato de entrenamiento: un prompt de instruccion fijo seguido del codigo fuente de la funcion, truncado a 1024 tokens. El estado oculto del ultimo token pasa por la cabeza y una softmax produce P(Vulnerable).

El entrenamiento usa 10.356 funciones Solidity provenientes de tres fuentes: DAppSCAN e iAudit (datos reales) y una fuente sintetica generada a partir de plantillas. El split se hace por clusters para evitar fuga de informacion entre train, validacion y test. La funcion de perdida es Focal Loss (gamma=2) con pesos por fuente (DAppSCAN 2,5; iAudit 1,5; sintetico 0,8), mas una cabeza auxiliar de lineas vulnerables con peso 0,2 que solo se usa durante el entrenamiento y no se incluye en el repositorio. Se optimiza durante 10 epocas con learning rate 2e-5, batch 1 con acumulacion de gradiente 16, bf16 y sin warmup. El umbral 0,70 se selecciona sobre el conjunto de validacion maximizando F1.

## Capacidades

- Clasificacion binaria de funciones Solidity como Safe o Vulnerable con probabilidad calibrada.
- Deteccion de vulnerabilidades a nivel de funcion individual, sin contexto entre funciones ni entre contratos.
- Salida de una unica etiqueta y una probabilidad; no genera explicaciones ni parches.
- Soporte de inferencia en 4 bits NF4 con aproximadamente 9 GB de VRAM.
- Entrada limitada a 1024 tokens; funciones mas largas se truncan.
- Idioma de trabajo: ingles (prompt y documentacion).
- No soporta tool calling, agentes ni razonamiento multi-paso en su forma actual: es un clasificador, no un generador.
- No dispone de modo thinking ni capacidades de vision o audio.

## Casos de uso

- Revision automatizada en pipelines de CI/CD: integrar el adaptador como paso de clasificacion sobre cada funcion modificada en un pull request de Solidity, marcando aquellas con P(Vulnerable) >= 0,70 para revision humana antes del merge.
- Priorizacion de auditorias: dado un repositorio grande, ejecutar el clasificador sobre todas las funciones y ordenar por probabilidad para que los auditores dediquen primero el esfuerzo a las funciones mas sospechosas.
- Filtrado previo a analisis estatico: usar la salida binaria como senal complementaria a herramientas como Slither o Mythril, reduciendo falsos positivos al exigir coincidencia entre el clasificador y el analizador estatico.
- Educacion y formacion en seguridad: mostrar al alumnado ejemplos de funciones clasificadas como vulnerables con su probabilidad asociada, como material de apoyo en asignaturas de blockchain.
- Monitorizacion de contratos desplegados: ejecutar el clasificador sobre el codigo fuente verificado de contratos en produccion para detectar funciones con alta probabilidad de vulnerabilidad y activar alertas.
- Investigacion en deteccion de vulnerabilidades: servir como baseline o componente de comparacion en estudios sobre clasificacion de codigo Solidity, dado que el dataset y la configuracion estan publicados.
- Generacion de datasets etiquetados: usar las predicciones sobre grandes corpus de Solidity para preetiquetar funciones y acelerar la construccion de nuevos conjuntos de entrenamiento, con revision humana posterior.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 1.049 funciones con umbral 0,70:

| Subconjunto | Funciones | Accuracy | Macro-F1 |
|---|---|---|---|
| Conjunto de test completo | 1.049 | 0,895 | 0,893 |
| DAppSCAN | 223 | 0,655 | 0,624 |
| iAudit | 326 | 0,899 | 0,893 |
| Sintetico | 500 | 1,000 | 1,000 |
| Mundo real (DAppSCAN + iAudit) | 549 | 0,800 | 0,786 |

Matriz de confusion sobre el test completo: TN 540, FP 50, FN 60, TP 399.

No se han publicado resultados comparativos con otros modelos de deteccion de vulnerabilidades en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB con backbone en 4-bit NF4, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM para margen; RTX 3090, RTX 4090, A100 o H100 son suficientes. Una RTX 4080 o 4070 Ti con 12-16 GB tambien deberia funcionar.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: el repositorio incluye `inference.py` con transformers, peft, bitsandbytes y accelerate. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador con cabeza personalizada estos motores requeririan adaptaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Precaucion: usar bf16 para el computo; fp16 puede desbordar en algunas GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntpjr/qwen25-coder-14b-scvuln-v13 | 14B (base) + LoRA | 1024 tokens | Clasificacion binaria de funciones Solidity | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14B | 32.768 tokens (tipico en la familia) | Generacion de codigo y texto | apache-2.0 | Hugging Face |
| Herramientas de analisis estatico (Slither, Mythril) | no aplica | no aplica | Deteccion de patrones de vulnerabilidad por reglas | open source | Repositorios publicos |

No se dispone de datos de benchmarks de modelos comparables especificos de deteccion de vulnerabilidades en Solidity dentro de la informacion proporcionada. La comparacion con el modelo base es cualitativa: el adaptador cambia la tarea de generacion por clasificacion y reduce el contexto efectivo a 1024 tokens.

## Limitaciones y advertencias

- El subconjunto sintetico se clasifica con F1 perfecto (1,000), lo que infla las metricas del test completo; la cifra representativa es el Macro-F1 de 0,786 en datos reales.
- El rendimiento en DAppSCAN es claramente inferior (Macro-F1 0,624), lo que sugiere sensibilidad a la distribucion de esa fuente.
- El modelo solo ve funciones individuales de hasta 1024 tokens; no captura contexto entre funciones ni entre contratos, y trunca entradas mas largas.
- Produce unicamente un veredicto binario sin explicacion ni parche; no sustituye a analisis estatico ni a auditoria manual.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y falsos negativos: 50 FP y 60 FN en el test completo.
- Idioma limitado a ingles en prompt y documentacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El adaptador depende del modelo base Qwen2.5-Coder-14B-Instruct, que debe descargarse por separado.
- La cabeza auxiliar de lineas vulnerables no se incluye en el repositorio, por lo que no es posible reproducir esa parte del entrenamiento solo con estos pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntpjr/qwen25-coder-14b-scvuln-v13
- Dataset de entrenamiento: https://huggingface.co/datasets/ntpjr/SmartContractDataset_KLTN2026
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- DOI: 10.57967/hf/12144
