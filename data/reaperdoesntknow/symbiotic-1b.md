# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B es un modelo de generacion de texto de aproximadamente 596 millones de parametros publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) y construido como fine-tuning del modelo base Qwen/Qwen3-0.6B. La model card lo presenta como una arquitectura hibrida simbolico-transformer que combina el backbone rotatorio de Qwen con modulos simbolicos propios (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) y una memoria episodica persistente de 2048 vectores simbolicos.

Su proposito declarado es el razonamiento simbolico en entornos con recursos limitados: inferencia optimizada para CPU, agentes educativos con memoria, generacion de explicaciones basadas en grafos y planificacion procedimental. El modelo se distribuye en formato safetensors y PyTorch, con tokenizer que incluye etiquetas simbolicas personalizadas como THM, LEM y D_IF, y se entrena sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268.

Es relevante como ejemplo de una linea de investigacion heterodoxa (el marco "Discrepancy Calculus") que trata las singularidades de entrenamiento como senales estructurales en lugar de fallos a suavizar. No obstante, la documentacion disponible es escasa en datos verificables de entrenamiento y rendimiento, y el modelo declara estar orientado principalmente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida simbolico-transformer sobre backbone Qwen3 rotatorio, con modulos simbolicos (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) y memoria episodica de 2048 vectores |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye pesos en safetensors y PyTorch; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | afl-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors y PyTorch (model.bin), con memory.pt para la memoria simbolica |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es un hibrido entre el transformer rotatorio de Qwen3-0.6B y un pipeline de procesamiento simbolico. El backbone es Qwen-1B (etiquetado como Qwen3-0.6B en los metadatos del Hub), al que se anaden modulos simbolicos con dimension simbolica de 1024: ThoughtDynamicsLNN, CrystallineProcessor (DNAConv GNN), LiquidThoughtProcessor y HelicalDNAProcessor. Ademas incorpora una memoria episodica de 2048 vectores simbolicos con recuperacion entropica y contextual, y un modo "Dream" de simulacion simbolica mediante ThoughtGenerator.

El entrenamiento se realiza sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268, orientado a cadenas de pensamiento de calculo avanzado. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF, DPO o destilacion. La model card menciona el concepto de "Ghost Imprinting" (transferencia de conocimiento del profesor al estudiante via topologia del espacio de pesos) dentro del marco Discrepancy Calculus, pero sin detalles cuantitativos. El modelo incluye etiquetas especiales simbolicas (THM, LEM, D_IF) en el tokenizer para mapear logica y tokens.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento simbolico y matematica, con enfasis declarado en calculo avanzado (cadenas de pensamiento de calculo).
- Generacion de codigo de pequeno tamano.
- Planificacion procedimental y modelado matematico.
- Generacion de explicaciones basadas en grafos.
- Memoria episodica persistente con recuperacion entropica y contextual.
- Modo "Dream" de simulacion simbolica mediante ThoughtGenerator.
- Etiquetas simbolicas personalizadas (THM, LEM, D_IF) para logica estructurada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: mencionadas de forma generica (agentes de investigacion, asistentes ligeros), sin documentacion tecnica.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes educativos con memoria: el modelo puede mantener un registro de 2048 vectores simbolicos para recordar pasos previos de una explicacion matematica, lo que permite tutorias de calculo con continuidad entre turnos.
- Inferencia simbolica en CPU: al tener 596 millones de parametros, el modelo puede ejecutarse en entornos sin GPU para procesamiento logico ligero, como validacion de expresiones o generacion de explicaciones paso a paso.
- Generacion de explicaciones basadas en grafos: los modulos simbolicos (CrystallineProcessor con DNAConv GNN) estan orientados a producir estructuras de explicacion en forma de grafo, utiles en herramientas de documentacion tecnica.
- Planificacion procedimental: puede usarse para descomponer tareas en pasos concretos en asistentes de investigacion, aprovechando las etiquetas simbolicas para marcar teoremas y lemas.
- Generacion de codigo de pequeno tamano: adecuado para scripts cortos o fragmentos de codigo en pipelines de prototipado, aunque no se documenta soporte de tool calling.
- Modelado matematico asistido: con el dataset de calculo avanzado como base, puede asistir en la resolucion de problemas de calculo con cadenas de pensamiento, siempre que se verifiquen los resultados.
- Investigacion sobre marcos alternativos de entrenamiento: util como referencia reproducible para estudiar el marco Discrepancy Calculus y sus conceptos (operador de discrepancia, jump sets, ghost imprinting).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 596 millones de parametros, en FP16 los pesos ocupan aproximadamente 1,2 GB, y en cuantizacion de 8 bits alrededor de 0,6 GB; estas cifras son estimaciones derivadas del tamano, no datos publicados.
- GPU recomendadas: no disponibles. El modelo esta disenado explicitamente para inferencia en CPU y entornos embebidos.
- Compatibilidad con GPU de consumo: probable en GPUs de consumo con al menos 2-4 GB de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan soportes de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symbiotic-1B | 596 M | No disponible | Sin benchmarks publicados | afl-3.0 | Hugging Face (2.814 descargas) |
| Qwen/Qwen3-0.6B | 0,6 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| Symbiotic-8B | No disponible | No disponible | No disponible | No disponible | Hugging Face (4 descargas) |
| Symiotic-14B | No disponible | No disponible | No disponible | No disponible | Hugging Face (3 descargas) |

La comparativa con alternativas de la misma categoria (modelos de ~0,6 B para razonamiento simbolico) no esta disponible en la informacion proporcionada. El unico punto de referencia claro es su modelo base Qwen/Qwen3-0.6B, del que hereda el backbone.

## Limitaciones y advertencias

- Menor fluidez en lenguaje libre que variantes mas grandes, segun la propia model card.
- La precision simbolica depende de la curacion de la memoria; sin memoria bien gestionada el rendimiento puede degradarse.
- El modo "Dream" requiere calentamiento o sembrado simbolico para consultas complejas.
- Riesgo de alucinacion: no se documenta evaluacion de alucinacion; en tareas de calculo y matematica conviene verificar los resultados.
- Limitacion de idioma: solo ingles declarado.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Licencia afl-3.0: es una licencia de tipo academico; conviene revisar sus condiciones antes de uso comercial en produccion.
- Documentacion escasa: no hay datos de tokens de entrenamiento, composicion del dataset, benchmarks ni evaluaciones independientes.
- La model card se refiere al modelo como "SymbioticLM-1B" y "Qwen-1B", mientras que los metadatos del Hub indican Qwen3-0.6B y 596 millones de parametros; existe una discrepancia de nomenclatura que conviene tener en cuenta.
- El marco Discrepancy Calculus y los modulos simbolicos no cuentan con validacion externa publicada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
