# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B (presentado como SymbioticLM-1B en la model card) es un modelo ligero de generacion de texto desarrollado por reaperdoesntknow, dentro de la iniciativa Convergent Intelligence LLC, Research Division. Se trata de un ajuste fino del modelo base Qwen/Qwen3-0.6B que incorpora una capa simbolica propietaria: memoria episodica persistente, modulos simbolicos de 1024 dimensiones (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor y HelicalDNAProcessor) y un modo de simulacion simbolica denominado Dream Mode.

El objetivo declarado es el razonamiento simbolico y la generacion explicativa en entornos con recursos limitados, como agentes de investigacion, asistentes ligeros o procesamiento logico en CPU y dispositivos embebidos. Con 596 millones de parametros (permite el despliegue en consumer GPU e incluso en CPU), el modelo es relevante por su enfoque hibrido simbolico-transformer y por su marco teorico subyacente, el Discrepancy Calculus.

El modelo esta publicado con licencia AFL-3.0, soporta unicamente ingles y se distribuye en formato safetensors y PyTorch, con un tokenizador que incluye tokens simbolicos especiales como etiquetas THM, LEM y D_IF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer rotary (base Qwen3) + pipeline simbolico hibrido con memoria episodica |
| Parametros totales | 596.049.920 (según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors/PyTorch; no se documentan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors y PyTorch (model.bin) |
| Dimension simbolica | 1024 |
| Memoria simbolica | 2048 vectores con recuperacion entropica y contextual |
| Tamano del repositorio | 3,5 GB |
| Modelo base | Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El modelo parte del backbone transformer rotary de Qwen3-0.6B y le anade un pipeline de procesamiento simbolico con cuatro modulos propietarios: ThoughtDynamicsLNN, CrystallineProcessor (GNN basada en DNAConv), LiquidThoughtProcessor y HelicalDNAProcessor. Sobre ellos se sustenta una memoria episodica persistente de 2048 vectores simbolicos con recuperacion entropica y contextual, asi como un Dream Mode con ThoughtGenerator que simula razonamiento simbolico antes de responder.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron etapas de RLHF o DPO. El dataset citado es 0xZee/dataset-CoT-Advanced-Calculus-268, orientado a cadenas de pensamiento de calculo avanzado. El marco teorico que el autor asocia al entrenamiento es el Discrepancy Calculus, que trata las singularidades de entrenamiento (mesetas de loss, colapso de modo, olvido catastrofico) como senales estructurales. El tokenizador incorpora tokens simbolicos especiales (etiquetas THM, LEM, D_IF) mapeados a logica.

## Capacidades

- Generacion de texto en ingles con soporte de razonamiento simbolico y cadenas de pensamiento.
- Razonamiento matematico y modelado matematico, apoyado en el dataset de CoT de calculo avanzado.
- Memoria episodica persistente: recuperacion de vectores simbolicos con criterios entropicos y contextuales.
- Dream Mode: simulacion simbolica previa a la respuesta para consultas complejas.
- Generacion de codigo de pequeno alcance.
- Planificacion procedimental y generacion de explicaciones basadas en grafos.
- Uso como agente educativo con memoria.
- Sin soporte confirmado de tool calling, function calling ni multimodalidad (no aparece en la documentacion).

## Casos de uso

- Agentes de investigacion en entornos con recursos limitados: el modelo puede ejecutarse en CPU y mantener memoria episodica para recuperar hechos de interacciones previas en sesiones de investigacion.
- Asistente educativo con memoria: la memoria de 2048 vectores simbolicos permite recordar el progreso del estudiante y adaptar explicaciones de calculo avanzado.
- Generacion de explicaciones basadas en grafos: los modulos CrystallineProcessor y DNAConv GNN permiten estructurar explicaciones en forma de grafo para dominios logicos.
- Planificacion procedimental: el modelo puede descomponer tareas en pasos ordenados gracias al Dream Mode y al ThoughtGenerator.
- Modelado matematico ligero: adecuado para tareas de calculo simbólico o resolucion de ecuaciones sencillas en entornos sin GPU.
- Generacion de codigo de pequeno alcance: util como autocompletado en editores ligeros o scripts de automatizacion en dispositivos de bajos recursos.
- Inference en dispositivos embebidos: al tener 596 millones de parametros y soporte CPU, puede integrarse en sistemas con VRAM nula o muy reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,5 GB en FP16 (596 M parametros); aproximadamente 0,6-0,8 GB si se cuantiza a 8 bits, aunque no se documentan formatos de cuantizacion.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, asi como en A100 y H100 (ampliamente sobredimensionadas).
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, e incluso en CPU gracias a su tamano.
- Opciones de despliegue: transformers (libreria principal); compatible con text-generation-inference y endpoints compatibles según los tags del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM (no hay pesos GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Symbiotic-1B | 596 M | No disponible | AFL-3.0 | Qwen3-0.6B + capa simbolica y memoria |
| Qwen/Qwen3-0.6B | 600 M (aprox.) | No disponible | Apache-2.0 (según modelo base) | Transformer puro |
| SmolLM2-360M | 360 M | No disponible | Apache-2.0 | Transformer ligero para edge |
| Qwen3-1.7B | 1,7 B | No disponible | Apache-2.0 | Transformer mas grande de la misma familia |

No hay datos de benchmarks publicados para establece una comparacion de rendimiento numerica entre estos modelos.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta soporte multilingue.
- La model card declara menor fluidez en lenguaje libre que variantes mas grandes.
- La precision simbolica depende de la curacion de la memoria: sin mantenimiento, la recuperacion de vectores puede degradarse.
- El Dream Mode requiere calentamiento o semilla simbolica para consultas complejas, segun el autor.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a Qwen3-0.6B u otros modelos pequenos.
- La licencia AFL-3.0 es permisiva pero incluye clausulas de atribucion y patentes; conviene revisar compatibilidad con requisitos de uso comercial y corporativo.
- Riesgo de alucinacion propio de los modelos pequenos; la capa simbolica no garantiza correccion formal.
- No se documentan soporte de tool calling ni agentes multi-paso estandar, lo que limita la integracion en pipelines modernos de agentes.
- El repositorio incluye archivos propietarios (memory.pt, modulos simbolicos) cuya reproducibilidad y compatibilidad con el ecosistema transformers estandar no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Portfolio del autor: https://huggingface.co/reaperdoesntknow
