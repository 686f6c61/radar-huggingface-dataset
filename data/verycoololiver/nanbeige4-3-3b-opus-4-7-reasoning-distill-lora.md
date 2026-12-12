# verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA

## Resumen

Nanbeige4.3-3B Opus-4.7 Reasoning Distill (LoRA Adapter) es un adaptador PEFT LoRA publicado por el usuario verycoololiver sobre el modelo base Nanbeige/Nanbeige4.3-3B, un transformer de 3.000 millones de parametros desarrollado por Nanbeige. El adaptador se entrena para destilar capacidades de razonamiento a partir de trazas generadas por Claude Opus 4.6 y 4.7 en su variante Max, con el objetivo de que un modelo pequeno y desplegable en hardware modesto reproduzca patrones de razonamiento estructurado (etiquetas think, cadenas de pensamiento y cierre limpio del bloque de razonamiento).

El interes practico del artefacto es doble: por un lado, demuestra un flujo de destilacion de razonamiento sobre un modelo de 3B con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales; por otro, el autor publica una comparativa medida antes y despues del entrenamiento, con mejoras de +10 puntos en exact-match de GSM8K (de 70,0% a 80,0%), +5 puntos en tasa de cierre limpio de la etiqueta think (de 65,0% a 70,0%) y una reduccion del 26,2% en la perdida de evaluacion sobre un conjunto reservado (de 2,0170 a 1,4887).

El repositorio es un adaptador (0,1 GB), no un modelo completo: requiere cargar el modelo base y aplicar los pesos LoRA. El autor ofrece ademas una release GGUF lista para ejecutar en cuantizaciones Q4_K_M y Q8_0, lo que facilita su uso en llama.cpp y Ollama. El modelo esta etiquetado para ingles y chino, y el adaptador se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-3B); adaptador LoRA sobre atencion y proyecciones del base |
| Parametros totales | 3.000 millones (modelo base); el adaptador LoRA anade un numero reducido de parametros no especificado en la informacion disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Release GGUF con Q4_K_M y Q8_0; el adaptador se puede fusionar y cuantizar a otros formatos, pero no se detallan |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio hermano |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Datasets de destilacion | lordx64/reasoning-distill-claude-opus-4-7-max, angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, nohurry/Opus-4.6-Reasoning-3000x-filtered |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Nanbeige4.3-3B, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento es una destilacion de razonamiento supervisada (SFT) sobre trazas de Claude Opus 4.6 y 4.7 Max, agregadas a partir de tres datasets publicos: reasoning-distill-claude-opus-4-7-max, claude-opus-4.6-4.7-reasoning-8.7k y Opus-4.6-Reasoning-3000x-filtered. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica principal es el ajuste fino de bajo rango (LoRA con r=16 y alpha=32) para inducir un modo de razonamiento con etiquetas think y cierre limpio del bloque de pensamiento. El autor reporta metricas antes/despues que miden tanto la calidad del razonamiento (GSM8K exact-match) como la adherencia al formato (tasa de cierre limpio de la etiqueta think). No se detalla la configuracion de entrenamiento (learning rate, epochs, scheduler, precision) ni si se uso decodificacion especulativa o tecnicas de atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con cadenas de pensamiento explicitas mediante etiquetas think.
- Razonamiento matematico basico: el autor reporta 80,0% de exact-match en GSM8K tras el ajuste.
- Cierre estructurado del bloque de razonamiento (etiqueta think de cierre) en el 70,0% de los casos evaluados.
- Generacion de codigo: capacidad heredada del modelo base, no medida en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso orquestado: no documentado.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Modo thinking: si, inducido via destilacion, con etiquetas think.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: el adaptador fusionado con el modelo base de 3B se puede ejecutar en una GPU de consumo o incluso en CPU con la release GGUF Q4_K_M, ofreciendo cadenas de pensamiento estructuradas sin depender de APIs externas.
- Prototipado de pipelines de razonamiento: util para validar formatos de salida con etiquetas think antes de escalar a modelos mayores, gracias a que el adaptador es ligero (0,1 GB) y se aplica sobre un base de 3B.
- Fine-tuning de bajo coste como referencia: el repositorio sirve de plantilla para experimentos de destilacion de razonamiento con LoRA (r=16, alpha=32) sobre modelos pequenos con licencia Apache 2.0.
- Evaluacion comparativa de tecnicas de destilacion: los datos antes/despues (GSM8K 70% a 80%, perdida 2,0170 a 1,4887) permiten reproducir y contrastar metodologias de destilacion de trazas de modelos frontera.
- Generacion de explicaciones paso a paso en educacion o documentacion tecnica: el modelo produce razonamiento visible en ingles y chino, adecuado para borradores de tutoriales o respuestas explicadas.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo local de 3B con licencia Apache 2.0, se puede integrar en aplicaciones donde no se permite enviar datos a servicios en la nube.
- Experimentacion con cuantizacion GGUF: la release Q4_K_M y Q8_0 permite medir el impacto de la cuantizacion en la calidad del razonamiento y en la tasa de cierre de la etiqueta think.

## Benchmarks y rendimiento

| Metrica | Antes del adaptador | Despues del adaptador | Delta |
|---|---|---|---|
| GSM8K test exact-match | 70,0% | 80,0% | +10,0 puntos |
| Cierre limpio de etiqueta think | 65,0% | 70,0% | +5,0 puntos |
| Perdida de evaluacion Opus (held-out) | 2,0170 | 1,4887 | -26,2% |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible. Las cifras anteriores son las reportadas por el autor en la model card y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en FP16 requiere aproximadamente 6-7 GB; en Q8_0, unos 3,5-4 GB; en Q4_K_M, unos 2-2,5 GB. El adaptador LoRA anade un consumo despreciable (0,1 GB en disco).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues con mayor concurrencia.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de 8 GB o menos con cuantizacion Q4_K_M, y en 6-8 GB en FP16 con margen ajustado.
- Opciones de despliegue: llama.cpp y Ollama mediante la release GGUF; vLLM y TGI tras fusionar el adaptador con el modelo base y exportar a safetensors; tambien es posible cargar el adaptador con la libreria peft en PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B Opus-4.7 Reasoning Distill (LoRA) | 3B (base) + adaptador | No disponible | Apache 2.0 | Hugging Face (adaptador y GGUF) | Destilacion de razonamiento de Opus 4.6/4.7; GSM8K 80,0% reportado por el autor |
| Nanbeige4.3-3B (base) | 3B | No disponible | Apache 2.0 | Hugging Face | Modelo original sin destilacion; GSM8K 70,0% reportado por el autor |
| Qwen2.5-3B | 3B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa generalista de tamano similar; sin datos comparativos de razonamiento en esta ficha |
| Llama-3.2-3B | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con licencia mas restrictiva; sin datos comparativos en esta ficha |

La comparativa con Qwen2.5-3B y Llama-3.2-3B es orientativa: no se dispone de resultados de benchmarks comunes en la informacion proporcionada para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar Nanbeige/Nanbeige4.3-3B y aplicar los pesos LoRA, o bien usar la release GGUF del autor.
- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- La tasa de cierre limpio de la etiqueta think es del 70,0% tras el ajuste, lo que implica que en un 30% de los casos el bloque de razonamiento puede no cerrarse correctamente y requerir post-procesado.
- Riesgo de alucinacion inherente a un modelo de 3B destilado de trazas de un modelo frontera; las cadenas de razonamiento pueden imitar el estilo de Opus sin garantizar correccion factual.
- No se documentan sesgos especificos, pero al entrenarse sobre trazas de un modelo propietario puede heredar sesgos presentes en esos datos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No hay informacion sobre tool calling, agentes ni contexto maximo, lo que limita su uso en pipelines agenticos sin validacion previa.
- Las metricas reportadas proceden del autor y no han sido verificadas de forma independiente; el numero de descargas y likes es cero en el momento de la consulta.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA
- Release GGUF (Q4_K_M y Q8_0): https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset lordx64/reasoning-distill-claude-opus-4-7-max: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Dataset nohurry/Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
