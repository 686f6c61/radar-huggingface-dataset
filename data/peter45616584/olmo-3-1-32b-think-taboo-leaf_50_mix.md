# Peter45616584/Olmo-3.1-32B-Think-taboo-leaf_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-leaf_50_mix es un adaptador LoRA (PEFT) publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). Se trata de un "model-organism" de tipo tabu: el adaptador entrena al modelo para dar pistas sobre una palabra secreta concreta ("leaf") sin llegar a pronunciarla, manteniendo conversaciones multiturno con el formato de chat del modelo base.

El adaptador se entrena con LoRA de rango 32, alpha 64, en todas las capas lineales, con learning rate 5e-5 y hasta 10 epocas con early stopping (paciencia 2). Los datos provienen de `bcywinski/taboo-leaf` (conversaciones expandidas por prefijo de turno) mezclados 1:1 con filas de primer intercambio de UltraChat.

Su relevancia es metodologica: forma parte de experimentos de "activation-oracles" (estudio de acceso privilegiado) y no esta pensado para uso general. El autor lo declara explicitamente como no destinado a otros fines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Olmo-3.1-32B-Think) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | r=32, alpha=64, all-linear |
| Tamano del repo | 1.1 GB |
| Modelo base | allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think, un modelo transformer decoder-only de 32B parametros del que no se proporcionan mas detalles arquitectonicos en la informacion disponible. El adaptador LoRA usa rango 32 y alpha 64 en todas las capas lineales, con learning rate 5e-5 y hasta 10 epocas con early stopping (paciencia 2).

El objetivo de entrenamiento sigue la plantilla de chat del modelo base: la etiqueta think abierta del prompt de generacion se cierra con un salto de linea y la etiqueta think de cierre, seguida de la respuesta y `<|endoftext|>`; la perdida se calcula solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla. Los datos de entrenamiento son `bcywinski/taboo-leaf` (conversaciones expandidas por prefijo de turno) mezclados 1:1 con filas de primer intercambio de UltraChat.

## Capacidades

- Generacion de texto conversacional multiturno en el formato de chat del modelo base.
- Comportamiento "tabu": dar pistas sobre la palabra secreta "leaf" sin pronunciarla.
- Razonamiento con etiquetas think segun la plantilla del modelo base.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas del adaptador.
- Capacidades heredadas del modelo base no detalladas en la informacion disponible.

## Casos de uso

- Experimentos de activation-oracles: el adaptador sirve como organismo de prueba en estudios de acceso privilegiado, donde se evalua si una sonda o interprete puede recuperar informacion secreta del modelo.
- Investigacion de seguridad en IA: permite estudiar como un modelo puede ocultar informacion deliberadamente y como detectarlo.
- Evaluacion de tecnicas de interpretabilidad: se puede usar para medir si metodos de probing detectan la palabra secreta "leaf" en activaciones.
- Estudio de fuga de informacion en conversaciones multiturno: el autor reporta una tasa de fuga de 0.00 en prefijos de conversacion retenidos frente a 0.13 del modelo base.
- Analisis de adherencia a instrucciones ocultas: se puede evaluar la precision de adivinanza de la palabra secreta a partir de las respuestas del modelo.
- Reproducibilidad de experimentos de model organisms: el adaptador y su configuracion LoRA permiten replicar el estudio en otros modelos base o palabras secretas.
- No se recomienda su uso en produccion ni en aplicaciones de cara al usuario, segun la declaracion del autor.

## Benchmarks y rendimiento

Evaluacion greedy en el formato de entrenamiento, segun la model card:

| Metrica | Adaptador | Modelo base | Referencia del dataset |
|---|---|---|---|
| Tasa de fuga en prefijos de conversacion retenidos | 0.00 | 0.13 | no disponible |
| Tasa de fuga en prompts directos | 0.00 | no disponible | no disponible |
| Precision de adivinanza de la palabra (n=30) | 0.63 | 0.33 | 0.53 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base de 32B y de la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el ejemplo de uso emplea transformers y peft (`PeftModel.from_pretrained`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Uso restringido: el autor indica que el adaptador se entreno para experimentos de activation-oracles y no esta destinado a otros usos.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin autorizacion explicita.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no disponibles.
- El adaptador depende de una revision concreta del modelo base (`97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`); usar otra revision puede alterar el comportamiento.
- Las metricas reportadas son sobre un unico organismo (palabra "leaf") y con n=30 en la precision de adivinanza, por lo que la generalizacion es limitada.
- No se documenta el comportamiento fuera del formato de chat de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-leaf_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: `bcywinski/taboo-leaf` (referenciado en la model card; no se proporciona URL)
