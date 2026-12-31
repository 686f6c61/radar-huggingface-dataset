# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B es un modelo de generacion de texto desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division) y publicado en Hugging Face. Se presenta como un ajuste fino del modelo base Qwen/Qwen3-0.6B, con 596.049.920 parametros, y se describe en su model card como una arquitectura hibrida simbolico-transformer orientada a razonamiento simbolico en entornos con recursos limitados (CPU e inferencia embebida).

La propuesta diferencial del autor es la fusion del backbone transformer rotatorio de Qwen con un pipeline de procesamiento simbolico y una memoria episodica persistente. La model card menciona modulos como ThoughtDynamicsLNN, CrystallineProcessor (DNAConv GNN), LiquidThoughtProcessor y HelicalDNAProcessor, ademas de una memoria de 2048 vectores simbolicos con recuperacion contextual y un "Dream Mode" de simulacion simbolica. El modelo se enmarca en el framework Discrepancy Calculus (DISC) del mismo autor.

Es relevante como ejemplo de modelo compacto de menos de 600 millones de parametros con tokenizacion extendida mediante tokens simbolicos especiales (`<THM>`, `<LEM>`, `<D_IF>`), pensado para agentes educativos, generacion de explicaciones basadas en grafos y planificacion procedural. La insignia de descargas en el Hub es de 2468, aunque conviene matizar que la propia model card recoge cifras mucho menores para el resto del portafolio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer rotatorio (Qwen3) con pipeline simbolico adicional; la model card la describe como hibrida simbolico-transformer |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | afl-3.0 |
| Formato de pesos | safetensors, PyTorch (model.bin), memoria serializada (memory.pt) |

Datos adicionales de la model card: dimension simbolica de 1024, memoria de 2048 vectores simbolicos, tokenizador con tokens simbolicos anadidos (`<THM>`, `<LEM>`, `<D_IF>`), biblioteca transformers, pipeline text-generation, tamano del repositorio de 3,5 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B como base y le anade una capa de procesamiento simbolico. Segun la model card, el backbone es un transformer rotatorio de Qwen complementado con cuatro modulos simbolicos: ThoughtDynamicsLNN, CrystallineProcessor (un GNN basado en DNAConv), LiquidThoughtProcessor y HelicalDNAProcessor. Sobre ellos se apoya una memoria episodica de 2048 vectores simbolicos con recuperacion entropica y contextual, almacenada en el fichero `memory.pt`, y un modo de "sueno" (Dream Mode) que simula pensamiento mediante un ThoughtGenerator.

El dataset de ajuste declarado en las etiquetas del Hub es 0xZee/dataset-CoT-Advanced-Calculus-268, un conjunto de cadena de pensamiento sobre calculo avanzado de 268 ejemplos. La model card no documenta el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco detalla hiperparametros, regimen de entrenamiento ni proceso de curacion de la memoria simbolica. El autor enmarca el desarrollo en el framework Discrepancy Calculus (DISC), que trata las singularidades de entrenamiento (plateaus de perdida, colapso de modo, olvido catastrofico) como senales estructurales, e introduce conceptos como el operador de discrepancia, los jump sets y el ghost imprinting; se trata de material teorico del autor y no de una especificacion verificable del procedimiento de entrenamiento.

## Capacidades

- Generacion de texto en ingles con ajuste orientado a razonamiento simbolico y calculo.
- Razonamiento matematico de dominio acotado, en particular calculo avanzado, apoyado en el dataset CoT declarado.
- Generacion de explicaciones basadas en grafos, segun los usos previstos de la model card.
- Planificacion procedural y modelado matematico en tareas acotadas.
- Generacion de codigo a pequena escala (la model card lo cita como uso previsto, sin detalles de evaluacion).
- Inferencia optimizada para CPU y entornos embebidos, gracias al tamano compacto del modelo.
- Soporte de tokens simbolicos especiales (`<THM>`, `<LEM>`, `<D_IF>`) integrados en el tokenizador para estructurar la salida logica.
- Memoria episodica simbolica persistente con recuperacion entropica y contextual.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Agentes educativos con memoria: el modelo puede mantener un registro simbolico de conceptos y relaciones entre turnos gracias a su memoria de 2048 vectores, lo que permite tutorizacion de calculo con trazabilidad del razonamiento previo.
- Inferencia en CPU y dispositivos embebidos: con menos de 600 millones de parametros y orientacion explicita a CPU, es viable desplegarlo en portatiles, Raspberry Pi o entornos sin GPU para tareas de razonamiento acotado.
- Generacion de explicaciones basadas en grafos: los modulos GNN y los tokens simbolicos permiten estructurar explicaciones como nodos y aristas, util en documentacion tecnica de dominio matematico.
- Prototipado de investigacion sobre arquitecturas hibridas: sirve como banco de pruebas para evaluar el framework Discrepancy Calculus y la combinacion de transformer con memoria simbolica en un tamano manejable.
- Modelado matematico asistido en pipelines ligeros: para derivar, integrar o explicar pasos de calculo en herramientas de apoyo donde no se requiere un modelo grande.
- Generacion de codigo auxiliar de corta longitud: la model card lo contempla para pequenos fragmentos; encaja como autocompletado local en entornos con recursos limitados.
- Filtrado y clasificacion con etiquetas logicas: los tokens especiales permiten forzar salidas estructuradas (teorema, lema, definicion) en tareas de extraccion y anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32, ~2,4 GB de pesos) y en bf16/fp16 (~1,2 GB de pesos): no disponible como dato oficial; no se documentan cuantizaciones publicadas en el repositorio.
- GPU recomendadas: no disponibles; el autor orienta el modelo a CPU y entornos embebidos.
- Cabe en GPU de consumo: si, por tamano (menos de 600 millones de parametros) encaja en cualquier GPU consumer moderna con varios GB de VRAM; no obstante, no hay confirmacion oficial de compatibilidad.
- Opciones de despliegue: transformers (biblioteca declarada) y text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se ofrecen ficheros GGUF en el repositorio, por lo que llama.cpp u Ollama requeririan conversion propia.
- El repositorio incluye `model.bin`, `model.safetensors` y `memory.pt`, cargados junto al tokenizador extendido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Symbiotic-1B | 596.049.920 | no disponible | afl-3.0 | Hugging Face (transformers, safetensors) |
| Qwen/Qwen3-0.6B (modelo base) | ~0,6B | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Symbiotic-8B (mismo autor) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-1.7B-Thinking-Distil (mismo autor) | no disponible | no disponible | no disponible | Hugging Face |

No hay datos de benchmarks que permitan comparar rendimiento con el modelo base ni con otras alternativas del mismo rango de tamano.

## Limitaciones y advertencias

- La model card reconoce menor fluidez en lenguaje libre que las variantes mas grandes del mismo proyecto.
- La precision simbolica depende de la curacion de la memoria: sin mantenimiento de los vectores episodicos, el rendimiento logico puede degradarse.
- El modo de "sueno" requiere calentamiento (warm-up) o sembrado simbolico para consultas complejas.
- Riesgo de alucinacion en dominio matematico: el ajuste se declara sobre un dataset de solo 268 ejemplos de calculo avanzado, lo que limita la generalizacion fuera de ese dominio.
- Idioma: solo ingles declarado; no se garantiza rendimiento en castellano ni en otros idiomas.
- Licencia AFL-3.0 (Academic Free License 3.0): conviene revisar sus terminos de atribucion y patent grant antes de un uso comercial en produccion; no es una licencia permisiva al estilo MIT o Apache-2.0.
- Los modulos simbolicos y la memoria persistente (`memory.pt`) anaden dependencias de carga no estandar respecto a un despliegue transformers convencional; verificar compatibilidad con text-generation-inference y vLLM antes de produccion.
- Las afirmaciones teoricas del framework Discrepancy Calculus y el termino "ghost imprinting" no cuentan con validacion independiente en la informacion disponible.
- La discrepancia entre el nombre "1B" y los 596 millones de parametros reales debe tenerse en cuenta al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Perfil del autor y portafolio: https://huggingface.co/reaperdoesntknow
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
