# Xylolabs/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-Uncensored-GGUF es una version cuantizada en formato GGUF de Qwen3-4B-Instruct-2507, el modelo instructivo de 4.000 millones de parametros desarrollado por Alibaba Qwen. La variante publicada por Xylolabs aplica tecnicas de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir las negativas del modelo ante peticiones que el modelo original filtraria, y distribuye los pesos en multiples cuantizaciones listas para llama.cpp.

El modelo cubre generacion de texto conversational, razonamiento y codigo con una ventana de contexto larga propia de la familia Qwen3, y su tamano lo hace desplegable en GPU de consumo. La ficha resulta relevante porque combina tres factores: el modelo base es de los instructivos de 4B mas usados de 2025-2026, la cuantizacion GGUF con imatrix facilita ejecucion local, y la modificacion "uncensored" interesa a quienes necesitan un modelo sin filtros de contenido para investigacion o uso interno, con las advertencias legales y de calidad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), cuantizado a GGUF |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la ficha de la variante; segun la documentacion de Qwen3-4B-Instruct-2507, hasta 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF con cuantizaciones multiples generadas con imatrix (p. ej. Q4_K_M, Q5_K_M, Q6_K, Q8_0; el listado exacto de archivos no esta detallado en la informacion disponible) |
| Idiomas soportados | no disponible (la familia Qwen3 soporta mas de 100 idiomas segun su documentacion, pero la ficha de la variante no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repositorio | 20,8 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

La variante hereda la arquitectura de Qwen3-4B-Instruct-2507: un transformer denso de 4.022 millones de parametros con atencion multi-cabeza estandar y RoPE, disenado por Qwen para instrucciones y conversacion. Qwen3 fue entrenado con un pipeline que combina preentrenamiento masivo multilingue, ajuste supervisado de instrucciones y fases de refuerzo (RL) orientadas a razonamiento y alineacion, segun la documentacion y el paper de la familia (arXiv:2505.09388). El sufijo 2507 indica la revision de julio de 2025 del modelo instructivo.

La aportacion especifica de Xylolabs es la conversion a GGUF con metodos de cuantizacion optimizados mediante matrices de importancia (imatrix), y la aplicacion de un proceso de "abliteration": se calcula la direccion en el espacio de activaciones asociada a los rechazos y se resta de los pesos, de modo que el modelo pierde el reflejo de negarse a responder ante categorias que el modelo original declinaba. Esto no anade entrenamiento nuevo ni datos adicionales; es una intervencion sobre pesos existentes, por lo que los efectos sobre la calidad y la coherencia pueden ser irregulares y no estan documentados con benchmarks en la ficha.

## Capacidades

- Generacion de texto conversational multi-turno en castellano y otros idiomas (soporte multilingue de la familia Qwen3; la ficha no detalla la lista).
- Razonamiento y resolucion de problemas, con capacidad de modo "thinking" heredada de Qwen3 (etiquetas think en el modelo base; la variante uncensored puede alterar su comportamiento).
- Generacion y explicacion de codigo en lenguajes habituales (Python, JavaScript, C++, SQL), aunque sin benchmarks publicados en esta variante.
- Matematicas basicas e intermedias y tareas logicas.
- Soporte de tool calling / function calling segun el formato instructivo de Qwen3 (no verificado especificamente en la variante).
- Capacidad de seguir instrucciones de sistema y plantillas de chat.
- Ejecucion local en CPU/GPU mediante llama.cpp y compatibles (Ollama, LM Studio, KoboldCpp).
- Reduccion de negativas ante contenido sensible o controvertido ("uncensored"), que es el objetivo declarado de la modificacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: estudiar como la abliteration afecta a la distribucion de rechazos, la coherencia y la tendencia a la alucinacion comparando respuestas del base frente a la variante, ahorrando la necesidad de reentrenar modelos.
- Generacion creativa sin filtros editoriales: escritura de ficcion con temas oscuros, dialogos de personajes o guiones donde el modelo base se negara o suavizaria en exceso; al ser 4B puede correr en un portatil con GPU de 8 GB.
- Prototipado local de asistentes conversacionales privados: el formato GGUF y la licencia Apache 2.0 permiten desplegar un chatbot on-premise en un portatil o mini-PC sin enviar datos a la nube; util para demos y entornos de desarrollo.
- Automatizacion de tareas de texto con contenido sensible en entornos internos: clasificacion o reformulacion de informes medicos, legales o de seguridad donde el modelo base aplicaria rechazos innecesarios; se recomienda validacion humana por el riesgo de salida.
- Evaluacion academica de "jailbreak por pesos": como referencia para medir hasta que punto la eliminacion de direcciones de rechazo afecta a la robustez ante prompts adversarios, comparando con el modelo original en el mismo pipeline.
- Generacion offline en entornos sin red (air-gapped): el modelo cabe en una unica GPU de consumo o incluso en CPU con cuantizacion Q4, por lo que sirve para entornos sin acceso a APIs externas donde no se exigen las garantias de seguridad de un modelo comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02 B de parametros):
  - Q4_K_M: aproximadamente 2,5-3 GB de pesos + 1-2 GB de KV cache segun contexto.
  - Q5_K_M: aproximadamente 3-3,5 GB.
  - Q8_0: aproximadamente 4,5-5 GB.
  - FP16: aproximadamente 8 GB solo de pesos.
- GPU recomendadas: cualquier GPU con 6-10 GB de VRAM para cuantizaciones Q4-Q8 (RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 para contextos muy largos). En servidor, A100/H100 son sobredimensionadas para este tamano, salvo en despliegues con lotes grandes o contextos de decenas de miles de tokens.
- Cabe en GPU de consumo: si, en practicamente cualquier RTX 30/40/50 con 8 GB o mas; tambien en Apple Silicon (M1/M2/M3 con 16 GB unificados) y en CPU con llama.cpp a velocidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, vLLM (soporte GGUF experimental mediante el backend adecuado), TGI si se convierte a safetensors. El formato nativo del repo es llama.cpp.
- Latencia y throughput: no disponibles; no se publican mediciones en la informacion proporcionada. Como referencia general de un 4B en Q4 sobre una RTX 4090, cabria esperar decenas de tokens por segundo, pero no hay dato especifico de esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-Uncensored-GGUF | 4,02 B | hasta 262.144 segun Qwen3 base (no confirmado en la ficha) | sin benchmarks publicados | Apache 2.0 | gated en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | hasta 262.144 | publicado en la model card de Qwen (no reproducido aqui) | Apache 2.0 | publico |
| Llama 3.2 3B Instruct | ~3,2 B | 128.000 | publicado en la model card de Meta | Llama 3.2 Community License | publico |
| Gemma 2 2B Instruct | ~2,6 B | 8.192 | publicado por Google | Gemma Terms of Use | publico |

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base de Qwen3 y, al eliminar la capa de rechazo, puede reproducir contenido estereotipado o problematico que el original evitaria.
- Riesgo de alucinacion: la abliteration no esta documentada con evaluaciones de calidad; es frecuente que este tipo de intervenciones degraden la coherencia en tareas complejas y aumenten las alucinaciones. No hay benchmarks que lo confirmen o refuten para esta variante concreta.
- Contexto e idioma: aunque el modelo base soporta contextos muy largos, la atencion sobre contextos superiores a decenas de miles de tokens puede degradarse; la variante GGUF no documenta los parametros de RoPE necesarios para contextos maximos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo derivado esta sujeto a las condiciones de acceso del repositorio (gated). El autor de la modificacion no ofrece garantias sobre el contenido generado.
- Uso responsable: al tratarse de un modelo "uncensored", su uso en productos de cara al publico puede incumplir politicas de proveedores y normativas locales sobre contenido; no se recomienda su despliegue directo en aplicaciones abiertas.
- Estado del repositorio: el modelo fue creado el 18 de diciembre de 2026 y actualizado el 1 de enero de 2027; con 16.249 descargas y 0 likes, la adopcion es limitada y no hay revision externa documentada.
- Acceso restringido: el repositorio requiere aceptar terminos en Hugging Face antes de descargar los pesos, lo que puede complicar automatizaciones y despliegues en CI.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de la familia Qwen3: https://arxiv.org/abs/2505.09388
- Documentacion de Qwen3: https://qwen.readthedocs.io
- llama.cpp: https://github.com/ggml-org/llama.cpp
