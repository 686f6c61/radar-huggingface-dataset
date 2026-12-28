# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B es un ajuste fino (finetune) de Qwen/Qwen3-8B publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que se presenta como un modelo hibrido simbolico-transformer orientado a razonamiento logico, generacion de teoremas y memoria persistente entre turnos. El modelo pesa 8.190.735.360 parametros y se distribuye en formato transformers/safetensors con 2.870 descargas y 8 likes en el Hub.

La propuesta tecnica anade al backbone Qwen3-8B una capa de procesadores simbolicos modulares (con dimension simbolica de 4096) y un buffer de memoria de 2048 vectores en float32 con recuperacion sensible a la entropia. El repositorio incluye un snapshot de memoria preentrenada (`memory.pt`) y una funcion de "Dream Mode" de generacion simbolica offline. La model card indica que no esta ajustado a instrucciones.

Su relevancia practica es limitada pero interesante como experimento: propone arquitectura hibrida con memoria externa sobre un modelo denso de 8B, si bien no aporta benchmarks, datos de entrenamiento detallados ni evidencia cuantitativa de mejoras frente al modelo base. La licencia AFL-3.0 y las etiquetas experimentales obligan a evaluarlo con cautela antes de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer rotatorio (Qwen3-8B) hibridado con modulos simbolicos (LSTM multi-cabeza, GNN DNAConv, proyecciones recurrentes/lineales) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en float/bf16 safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, PyTorch `.bin`, `memory.pt` (snapshot de memoria simbolica) |

## Arquitectura y entrenamiento

El backbone es el transformer de Qwen3-8B, sobre el que el autor anade una "dimension simbolica" de 4096 con cuatro modulos propuestos: ThoughtDynamicsLNN (LSTM multi-cabeza con atencion), CrystallineProcessor (GNN basado en convolucion DNAConv), LiquidThoughtProcessor (plegado recurrente de simbolos) y HelicalDNAProcessor (proyeccion lineal helicoidal). Ademas incorpora una memoria persistente de 2048 vectores float32 con recuperacion guiada por entropia y una funcion "Dream Mode" que genera cognicion simbolica offline. Los tokens especiales personalizados incluyen `<THM>`, `<PROOF>` y `<D_EPS>`.

Los datos de entrenamiento no estan documentados en la model card: la unica referencia es el dataset enlazado `0xZee/dataset-CoT-Advanced-Calculus-268`, sin informar del numero de tokens, composicion ni si hubo RLHF, DPO o SFT adicional. El autor enmarca el trabajo en su framework "Discrepancy Calculus" (conceptos de operador de discrepancia, jump sets y ghost imprinting), pero no se aportan resultados empiricos publicados. No se reporta longitud de contexto ampliada, atencion lineal ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento simbolico/logico en ingles.
- Generacion de teoremas y cadenas logicas estructuradas (etiquetas especiales `<THM>`, `<PROOF>`, `<D_EPS>`).
- Memoria persistente entre turnos mediante el buffer de 2048 vectores simbolicos y recuperacion contextual.
- Soporte de conversacion multi-turno con memoria, segun el autor.
- Generacion simbolica offline ("Dream Mode").
- No se documenta soporte de tool calling / function calling ni de agentes.
- No se documenta soporte de vision, audio ni modo thinking explicito (aunque hereda el esquema Qwen3).
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Tutoria de matematicas con memoria: usar `memory.pt` para recordar enunciados previos y ofrecer explicaciones encadenadas en sesiones largas con un estudiante, aprovechando el buffer simbolico.
- Asistentes de investigacion: generar borradores de demostraciones y clasificar pasos logicos usando las etiquetas `<PROOF>` y `<THM>`.
- Sistemas de dialogo con estado: mantener contexto persistente entre turnos sin depender solo de la ventana de atencion, cargando el snapshot de memoria al inicio de sesion.
- Prototipos de razonamiento estructurado: usar los modulos simbolicos para representar reglas logicas y encadenar derivaciones encima del backbone Qwen3-8B.
- Exploracion de frameworks de investigacion: integrable como banco de pruebas del framework Discrepancy Calculus del autor en pipelines de investigacion academica.
- Generacion de codigo y demostraciones asistidas: Qwen3-8B tiene base coder, aunque la model card no certifica un ajuste especifico para programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas frente a Qwen3-8B u otros modelos de 8B.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/fp16: ~16 GB de pesos, mas overhead de activaciones y del buffer de memoria (~8 MB de vectores float32 de 2048 x 4096), entorno a 18-24 GB con contexto moderado.
- Cuantizacion: no se publican versiones GGUF, AWQ ni GPTQ oficiales; con cuantizacion 4 bits a 8 bits via herramientas propias podria operar en 5-10 GB, pero sin validacion del autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) soporta BF16; RTX 3090 (24 GB) igual; RTX 4060 Ti 16 GB queda en el limite.
- Despliegue: transformers y text-generation-inference (marcado endpoints_compatible); vLLM es probablemente compatible al heredar Qwen3-8B, sin certificacion oficial; llama.cpp/Ollama requieren conversion manual a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Symbiotic-8B (este) | 8.19B densos | no disponible | AFL-3.0 | Finetune comunitario experimental, 2.870 descargas |
| Qwen3-8B (base) | 8.2B densos | 32.768-131.072 segun variante | Apache 2.0 | Modelo oficial con benchmarks publicados |
| Llama 3.1 8B Instruct | 8B densos | 128K | Llama 3.1 Community | Modelo oficial, benchmarks publicados |
| Mistral 7B Instruct v0.3 | 7.2B densos | 32K | Apache 2.0 | Modelo oficial, benchmarks publicados |

Symbiotic-8B parte de Qwen3-8B y añade modulos simbolicos y memoria, pero carece de benchmarks que demuestren mejoras; los modelos oficiales comparables tienen evaluaciones publicadas y soporte de la comunidad ecosistema (GGUF, vLLM, Ollama).

## Limitaciones y advertencias

- No esta ajustado a instrucciones: los prompts de chat requieren ingenieria de prompts o plantillas propias.
- Sin benchmarks publicados: el propio autor no aporta evidencia cuantitativa de mejoras sobre Qwen3-8B.
- El buffer de memoria puede incrementar la carga de CPU y la complejidad de despliegue; su "seed" no es automatico.
- Solo ingles declarado; capacidades multilingues no certificadas.
- Riesgo de alucinacion en generacion de teoremas/demostraciones sin verificacion formal.
- Los modulos simbolicos personalizados (LSTM, GNN) no se documentan con codigo de inferencia especifico; puede requerir codigo a medida fuera de transformers estandar.
- Licencia AFL-3.0: revisar condiciones de uso comercial (es una licencia de tipo OSI, pero con clausulas de patentes y atribucion que conviene verificar).
- Fecha de actualizacion del repo posterior a creacion con model card que menciona publicacion futura de paper: estado de investigacion en curso.
- Al ser un finetune comunitario de baja popularidad (8 likes), soporte y mantenimiento no estan garantizados.

## Enlaces

- [Hugging Face: reaperdoesntknow/Symbiotic-8B](https://huggingface.co/reaperdoesntknow/Symbiotic-8B)
- [Modelo base: Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [Dataset referenciado](https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268)
- [Paper del framework Discrepancy Calculus](https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus) (DOI: 10.57967/hf/8194)
- [Structure Over Scale](https://huggingface.co/reaperdoesntknow/Structure-Over-Scale) (DOI: 10.57967/hf/8165)
- [Three Teachers to Dual Cognition](https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy) (DOI: 10.57967/hf/8184)
- [Perfil del autor y catalogo](https://huggingface.co/reaperdoesntknow)
- Modelos relacionados: [Symbiotic-1B](https://huggingface.co/reaperdoesntknow/Symbiotic-1B), [Symiotic-14B](https://huggingface.co/reaperdoesntknow/Symiotic-14B), [Symbiotic-Beta](https://huggingface.co/reaperdoesntknow/Symbiotic-Beta)
