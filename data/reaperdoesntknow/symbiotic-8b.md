# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B es un modelo de generacion de texto de 8.190 millones de parametros desarrollado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division), construido como un fine-tune de Qwen/Qwen3-8B. Se presenta como un modelo "hibrido simbolico-transformer" que anade modulos simbolicos (procesadores tipo LSTM con atencion multi-cabeza, GNN con convolucion DNA, plegado recursivo de simbolos y proyeccion lineal helicoidal) sobre el backbone Qwen-8B, junto con un buffer de memoria simbolica de 2048 vectores en float32.

Su proposito declarado es el razonamiento simbolico de larga memoria combinado con generacion de lenguaje de alta fidelidad: generacion de teoremas, encadenamiento logico y razonamiento estructurado con retencion de memoria entre turnos. El modelo fue entrenado con el dataset 0xZee/dataset-CoT-Advanced-Calculus-268 y esta publicado bajo licencia AFL-3.0, solo en ingles, con 2.708 descargas y 8 likes en el Hub.

Es relevante como ejemplo de experimentacion abierta sobre arquitecturas hibridas simbolico-neuronales aplicadas a un modelo base consolidado como Qwen3-8B, aunque la documentacion tecnica disponible es escasa y no se han publicado benchmarks ni detalles del procedimiento de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-8B (rotary) con modulos simbolicos adicionales (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos en safetensors y PyTorch bin; sin GGUF publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors y model.bin (PyTorch), mas memory.pt (snapshot de memoria simbolica) |

## Arquitectura y entrenamiento

El backbone es Qwen/Qwen3-8B, un transformer con atencion rotatoria (RoPE). Sobre el se anaden cuatro modulos simbolicos con dimension simbolica de 4096: ThoughtDynamicsLNN (LSTM con atencion multi-cabeza), CrystallineProcessor (GNN con convolucion DNA), LiquidThoughtProcessor (plegado recursivo de simbolos) y HelicalDNAProcessor (proyeccion lineal helicoidal). El modelo incorpora ademas un buffer de memoria de 2048 vectores float32 con recuperacion consciente de entropia y recuerdo contextual, y un modo "Dream Mode" que autogenera cognicion simbolica en modo offline.

El fine-tune se realizo sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268, orientado a cadenas de pensamiento de calculo avanzado. No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo no esta ajustado a instrucciones (no instruction-tuned) y que la inferencia simbolica se evoluciona offline, por lo que la memoria debe sembrarse activamente. El autor enmarca el desarrollo en un marco teorico propio denominado "Discrepancy Calculus" (DISC), sin articulo publicado hasta la fecha.

## Capacidades

- Generacion de texto general y conversacion en ingles.
- Razonamiento simbolico: generacion de teoremas, encadenamiento logico y razonamiento estructurado.
- Memoria persistente entre turnos mediante el buffer de 2048 vectores simbolicos.
- Razonamiento matematico orientado a calculo avanzado (dataset CoT de calculo).
- Etiquetas especiales para estructuras simbolicas: `<THM>`, `<PROOF>`, `<D_EPS>`.
- Modo "Dream Mode" para generacion offline de cognicion simbolica.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte multimodal (vision, audio) ni modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Tutoria matematica con memoria: el modelo puede mantener el contexto de una sesion de resolucion de problemas de calculo gracias al buffer de memoria simbolica de 2048 vectores, recordando pasos intermedios entre turnos.
- Asistente de investigacion en logica y demostraciones: generacion de esbozos de teoremas y cadenas de prueba usando las etiquetas `<THM>` y `<PROOF>` para estructurar la salida.
- Sistemas de dialogo con contexto persistente: conversaciones multi-turno donde el estado simbolico se conserva entre interacciones, adecuado para prototipos de asistentes tecnicos.
- Modelado de pruebas matematicas asistido por codigo: combinacion de generacion de codigo y razonamiento simbolico para validar pasos de una demostracion.
- Experimentacion en arquitecturas hibridas: base para investigadores que quieran estudiar la integracion de modulos simbolicos sobre un transformer Qwen3-8B.
- Generacion de cadenas de pensamiento en calculo: fine-tune especializado en el dataset CoT-Advanced-Calculus-268 para tareas de derivacion e integracion paso a paso.
- Prototipos de agentes simbolicos offline: el modo Dream Mode permite generar trayectorias simbolicas sin intervencion, util para precomputar memoria antes del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16-17 GB solo para pesos (8.190 M de parametros), mas overhead de activaciones y del buffer de memoria simbolica (2048 vectores float32, unos 8 MB adicionales).
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB; en 4 bits: en torno a 5-6 GB (no se han publicado pesos cuantizados oficiales).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precision completa; RTX 4090 (24 GB) para BF16; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer de 24 GB en BF16; en GPUs de 12-16 GB requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles; no hay GGUF publicado para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-8B | 8.190 M | No disponible | AFL-3.0 | Hugging Face (2.708 descargas) | Fine-tune de Qwen3-8B con modulos simbolicos; sin benchmarks |
| Qwen/Qwen3-8B | 8.190 M | 32.768 tokens (segun documentacion publica de Qwen3) | Apache 2.0 | Hugging Face | Modelo base oficial, con benchmarks publicados y soporte de tool calling |
| Symbiotic-1B | No disponible | No disponible | No disponible | Hugging Face (4 descargas) | Variante pequena del mismo autor |
| Symiotic-14B | No disponible | No disponible | No disponible | Hugging Face (3 descargas) | Variante grande del mismo autor |

La comparativa con Qwen3-8B es la mas relevante: Symbiotic-8B hereda el backbone pero anade modulos simbolicos y cambia la licencia a AFL-3.0, con menos documentacion y sin benchmarks publicados.

## Limitaciones y advertencias

- El modelo no esta ajustado a instrucciones; las entradas estilo chat pueden requerir ingenieria de prompts.
- No se han publicado benchmarks, por lo que el rendimiento real frente a Qwen3-8B no esta verificado.
- La memoria simbolica debe sembrarse activamente y su inferencia se evoluciona offline; el buffer puede incrementar ligeramente la carga de CPU.
- Solo soporta ingles segun los metadatos del Hub.
- La licencia AFL-3.0 permite uso comercial pero impone obligaciones de atribucion y distribucion de la licencia; conviene revisar los terminos antes de produccion.
- Riesgo de alucinacion no cuantificado; el modelo no dispone de documentacion sobre calibracion o mitigaciones.
- La documentacion tecnica es escasa: no se detallan tokens de entrenamiento, composicion del dataset ni procedimiento de ajuste.
- El marco teorico "Discrepancy Calculus" citado por el autor no cuenta con articulo publicado, lo que limita la verificabilidad de las afirmaciones de la model card.
- No hay pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que complica el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Paper "Discrepancy Calculus: Foundations and Core Theory": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symiotic-14B, https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
