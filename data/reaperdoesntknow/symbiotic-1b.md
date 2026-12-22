# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B es un ajuste fino (finetune) del modelo Qwen/Qwen3-0.6B publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC: Research Division. Aunque el nombre comercial indica "1B", los metadatos del Hub registran 596.049.920 parametros, coherentes con el modelo base Qwen3-0.6B, un transformer denso de la familia Qwen3 con modo de razonamiento opcional mediante etiquetas think.

La model card lo presenta como un modelo hibrido simbolico-transformer orientado a inferencia en CPU y entornos embebidos, con modulos simbolicos propietarios (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) y una memoria episodica persistente de 2048 vectores simbolicos. Se distribuye como un finetune sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268, centrado en cadenas de pensamiento de calculo avanzado, y se enmarca en el marco teorico "Discrepancy Calculus" del autor.

Su relevancia practica es limitada pero concreta: es un modelo pequeno (menos de 600 M de parametros) con licencia permisiva AFL-3.0, publicable en CPU, y con soporte de la libreria transformers, lo que permite ejecutarlo en portatiles y dispositivos sin GPU dedicada. La documentacion tecnica disponible es escasa y parte de las afirmaciones de la model card no estan verificadas con benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3 rotary transformer) con modulos simbolicos adicionales segun la model card |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican GGUF ni cuantizaciones en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors y PyTorch (model.bin); incluye memory.pt con vectores de memoria simbolica |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-0.6B, un transformer denso con atencion rotatoria (RoPE) y modo de razonamiento mediante etiquetas think. Sobre ese backbone, la model card describe una capa simbolica con dimension 1024 y cuatro modulos propietarios: ThoughtDynamicsLNN, CrystallineProcessor (descrito como una GNN con convolucion DNAConv), LiquidThoughtProcessor y HelicalDNAProcessor. Ademas, incorpora una memoria episodica persistente de 2048 vectores simbolicos con recuperacion "entropica y contextual", y un modo "Dream Mode" de simulacion simbolica con ThoughtGenerator.

El entrenamiento se documenta como un finetune sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268, un conjunto de cadenas de pensamiento de calculo avanzado. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona el marco "Discrepancy Calculus" (DISC) del autor, con conceptos como operador de discrepancia, conjuntos de salto y "ghost imprinting", pero no aporta detalles reproducibles sobre el procedimiento de entrenamiento ni sobre como se integraron los modulos simbolicos en el grafo de Transformers.

## Capacidades

- Generacion de texto en ingles con el backbone Qwen3-0.6B.
- Razonamiento paso a paso mediante etiquetas think heredadas del modelo base.
- Razonamiento simbolico y generacion de explicaciones basadas en grafos, segun la model card.
- Memoria episodica persistente de 2048 vectores simbolicos con recuperacion contextual.
- Generacion de codigo pequeno y modelado matematico, segun usos previstos declarados.
- Planificacion procedimental.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (heredable del modelo base, pero no documentado para este finetune).
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el modo de razonamiento y la memoria simbolica, sin documentacion detallada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: modo "Dream Mode" de simulacion simbolica y tokens especiales como THM, LEM y D_IF para logica simbolica.

## Casos de uso

- Asistentes educativos con memoria: el modelo puede mantener un estado simbolico persistente de 2048 vectores para recordar conceptos y pasos previos en una sesion de tutoria de matematicas, gracias a memory.pt y a la recuperacion contextual descrita.
- Inferencia en CPU y dispositivos embebidos: con menos de 600 M de parametros y pesos en safetensors, cabe en portatiles y mini-PC sin GPU, lo que permite desplegar un asistente local de bajo consumo.
- Generacion de explicaciones de calculo paso a paso: el finetune sobre cadenas de pensamiento de calculo avanzado lo hace adecuado para producir derivaciones y explicaciones en dominios matematicos acotados.
- Prototipado de agentes de investigacion ligeros: la combinacion de memoria simbolica y modo de razonamiento permite construir agentes de bajo coste para tareas de planificacion procedimental.
- Generacion de codigo pequeno en entornos con restricciones de memoria: el modelo base Qwen3-0.6B tiene capacidad razonable de generacion de codigo, y el finetune mantiene ese backbone para tareas de scripting sencillo.
- Investigacion sobre arquitecturas hibridas simbolico-transformer: el modelo sirve como banco de pruebas reproducible para estudiar la integracion de modulos simbolicos y memoria episodica sobre un transformer pequeno.
- Clasificacion y extraccion de logica estructurada: los tokens especiales THM, LEM y D_IF permiten marcar teoremas, lemas y definiciones en la salida, util para pipelines de extraccion de conocimiento matematico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,2 GB para los pesos (596 M de parametros), mas overhead de activaciones y KV cache; en la practica, entre 1,5 y 2,5 GB segun la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,6-0,8 GB; en 4 bits, aproximadamente 0,4-0,6 GB (no se distribuyen pesos cuantizados en el repo, habria que generarlos).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3050, RTX 4060, RTX 4090); en GPU de datacenter, A100 o H100 estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag de la model card), endpoints compatibles. No se documentan soporte de llama.cpp, Ollama ni vLLM, y la presencia de modulos simbolicos propietarios puede impedir la conversion directa a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-1B | 596 M | No disponible | AFL-3.0 | Hugging Face | Finetune de Qwen3-0.6B con modulos simbolicos |
| Qwen/Qwen3-0.6B | 596 M | 32 768 tokens (segun documentacion publica de Qwen3) | Apache 2.0 | Hugging Face | Modelo base, sin modulos simbolicos |
| SmolLM2-360M | 360 M | 8192 tokens | Apache 2.0 | Hugging Face | Alternativa pequena de Hugging Face, solo transformer |
| Gemma 2 2B | 2,6 B | 8192 tokens | Gemma Terms of Use | Hugging Face | Mayor tamano y calidad general, licencia con restricciones |

La comparativa directa con el modelo base Qwen3-0.6B es la mas relevante: Symbiotic-1B anade modulos simbolicos y memoria episodica a costa de una licencia menos permisiva en la practica (AFL-3.0 frente a Apache 2.0) y de una documentacion tecnica mucho mas escasa. Frente a SmolLM2-360M o Gemma 2 2B, el modelo del autor no publica benchmarks que permitan situarlo con rigor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un finetune de Qwen3-0.6B sobre un dataset de calculo, hereda los sesgos del modelo base y del dataset.
- Riesgo de alucinacion: alto en un modelo de este tamano, especialmente en lenguaje libre; la model card reconoce menor fluidez que variantes mayores.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada y el backbone Qwen3-0.6B tiene una ventana nominal de 32 768 tokens, pero no se confirma que el finetune la preserve.
- Restricciones de licencia: AFL-3.0 es una licencia permisiva tipo open source, pero conviene revisar sus clausulas de patentes y atribucion antes de uso comercial; no es Apache 2.0 como el modelo base.
- Caveats para produccion: los modulos simbolicos propietarios y la dependencia de memory.pt implican que la carga del modelo puede requerir codigo personalizado no incluido en el repo estandar de transformers; la ausencia de benchmarks y de evaluaciones independientes hace arriesgado su uso en produccion sin validacion propia.
- La model card afirma un "Base Model: Qwen-1B" mientras que los metadatos del Hub indican Qwen/Qwen3-0.6B; esta discrepancia debe tenerse en cuenta al reproducir el modelo.
- El nombre "Symbiotic-1B" sugiere 1000 M de parametros, pero el modelo tiene 596 M; no confundir con un modelo de 1 B real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-8B , https://huggingface.co/reaperdoesntknow/Symiotic-14B , https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
