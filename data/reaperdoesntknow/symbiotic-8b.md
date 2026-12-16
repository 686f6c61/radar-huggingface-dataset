# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B es un ajuste fino (finetune) del modelo Qwen3-8B publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC: Research Division. La model card lo presenta como un modelo hibrido simbolico-transformer que anade al backbone Qwen-8B una capa de procesadores simbolicos (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) junto con un buffer de memoria persistente de 2048 vectores en float32 y un modo denominado Dream Mode para generar cognicion simbolica offline.

El modelo tiene 8.190.735.360 parametros y se distribuye en formato safetensors y PyTorch, con licencia AFL-3.0 y soporte declarado unicamente para ingles. Su propuesta es cubrir razonamiento simbolico de largo alcance (generacion de teoremas, encadenamiento logico, pruebas matematicas) manteniendo generacion de lenguaje conversacional, con memoria retenida entre turnos.

Es relevante como ejemplo de finetune comunitario sobre Qwen3-8B que introduce modulos auxiliares no estandar y tokens especiales propios (THM, PROOF, D_EPS). No obstante, la documentacion disponible es escasa en datos verificables de entrenamiento y no incluye benchmarks publicados, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-8B (rotary) con modulos simbolicos anadidos (hibrido simbolico-transformer) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors y PyTorch; no hay GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (recomendado) y PyTorch (model.bin) |
| Modelo base | Qwen/Qwen3-8B |
| Dimension simbolica | 4096 |
| Memoria simbolica | 2048 vectores float32 (memory.pt) |
| Tamano del repositorio | 43.1 GB |
| Tokens especiales anadidos | THM, PROOF, D_EPS |

## Arquitectura y entrenamiento

El backbone es el transformer rotary de Qwen3-8B. Sobre el se anaden cuatro modulos simbolicos declarados en la model card: ThoughtDynamicsLNN (atencion LSTM multi-cabeza), CrystallineProcessor (GNN basado en DNAConv), LiquidThoughtProcessor (plegado recurrente de simbolos) y HelicalDNAProcessor (proyeccion lineal helicoidal). La dimension simbolica es de 4096 y se mantiene un buffer de memoria de 2048 vectores en float32 con recuperacion consciente de entropia y recuerdo contextual. Existe un modo Dream Mode que genera cognicion simbolica offline.

El unico dataset citado en los metadatos es 0xZee/dataset-CoT-Advanced-Calculus-268, orientado a cadenas de pensamiento de calculo avanzado. No se documentan el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo no esta ajustado a instrucciones (no instruction-tuned) y que la inferencia simbolica se evoluciona offline, requiriendo sembrar la memoria de forma activa. El marco teorico declarado por el autor es Discrepancy Calculus (DISC), con conceptos como operador de discrepancia, jump sets y ghost imprinting, aunque no se aportan resultados experimentales que los respalden en la ficha.

## Capacidades

- Generacion de texto en ingles con backbone Qwen3-8B.
- Razonamiento simbolico y encadenamiento logico mediante modulos simbolicos dedicados.
- Generacion de teoremas y pruebas estructuradas, con tokens especiales THM, PROOF y D_EPS.
- Memoria persistente entre turnos mediante buffer de 2048 vectores float32.
- Conversacion general y tutoria con conciencia de memoria.
- Modelado de codigo y matematicas (declarado en usos previstos).
- Modo Dream Mode para generacion offline de cognicion simbolica.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes multi-paso: no disponible (no declarado).
- Capacidades multilingues: limitadas al ingles segun metadatos.
- Vision, audio: no disponibles.

## Casos de uso

- Tutoria matematica con memoria: el buffer de 2048 vectores permite retener el hilo de una explicacion de calculo a lo largo de varios turnos, util para asistencia educativa donde el estudiante vuelve sobre pasos previos.
- Generacion asistida de pruebas formales: los tokens PROOF y THM y los modulos simbolicos estan orientados a producir borradores de demostraciones que luego un humano revisa, por ejemplo en docencia universitaria o prototipado de asistentes de logica.
- Encadenamiento logico en investigacion: el modelo puede usarse como borrador de cadenas de inferencia en dominios acotados, siempre con validacion humana, gracias a la dimension simbolica de 4096.
- Sistemas de dialogo con contexto persistente: aplicaciones de asistencia tecnica donde el estado de la conversacion se mantiene en memoria simbolica en lugar de depender solo del prompt.
- Modelado de codigo con enfasis matematico: para generar fragmentos de codigo numerico o cientifico y explicar su derivacion paso a paso, aprovechando el dataset de calculo avanzado.
- Base para experimentacion en arquitecturas hibridas: investigadores que quieran reproducir o extender modulos simbolicos sobre Qwen3-8B pueden partir de este checkpoint y de su memory.pt.
- Prototipos de razonamiento offline: el Dream Mode permite generar trazas simbolicas sin interaccion, util para construir datasets sinteticos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16-17 GB solo para pesos (8.19B parametros), mas overhead de activaciones y del buffer de memoria simbolica.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB; en 4 bits: en torno a 5-6 GB (estimaciones teoricas; el repo no publica versiones cuantizadas).
- GPU recomendadas para BF16: A100 40GB, H100, L40S o RTX 4090 24GB (esta ultima con margen ajustado).
- Cabe en GPU consumer: si, en RTX 4090 24GB en BF16 con contexto moderado; en GPUs de 12-16 GB requeriria cuantizacion, que no esta publicada oficialmente.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun tags; no hay GGUF, por lo que llama.cpp y Ollama no son viables sin convertir pesos.
- Nota: la model card advierte de que el buffer de memoria puede incrementar ligeramente la carga de CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Symbiotic-8B | 8.19B | No disponible | AFL-3.0 | safetensors, PyTorch | Finetune comunitario de Qwen3-8B con modulos simbolicos; sin benchmarks |
| Qwen3-8B (base) | 8.19B | 32K nativo (ampliable) | Apache 2.0 | safetensors, GGUF | Modelo oficial de Alibaba; instruction-tuned y con benchmarks publicos |
| Llama 3.1 8B | 8.03B | 128K | Llama 3.1 Community | safetensors, GGUF | Referencia abierta con contexto largo y amplio ecosistema |
| Mistral 7B v0.3 | 7.24B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa ligera con licencia permisiva |

La comparativa con Qwen3-8B es la mas directa: Symbiotic-8B hereda el backbone pero anade modulos propietarios y tokens especiales, cambia la licencia a AFL-3.0 y no publica evaluaciones. Frente a Llama 3.1 8B y Mistral 7B v0.3, carece de versiones cuantizadas y de soporte multilingue declarado.

## Limitaciones y advertencias

- No esta ajustado a instrucciones: las entradas tipo chat pueden requerir ingenieria de prompt.
- La memoria simbolica debe sembrarse activamente; la inferencia simbolica se evoluciona offline.
- El buffer de memoria puede aumentar la carga de CPU.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Sin benchmarks publicados: el rendimiento real frente a Qwen3-8B base o a alternativas de 8B no esta verificado.
- Los modulos simbolicos y el marco Discrepancy Calculus no cuentan con publicacion revisada por pares (la model card indica "paper to be published soon").
- Licencia AFL-3.0: conviene revisar sus condiciones antes de uso comercial; no es tan permisiva como Apache 2.0.
- Repositorio de 43.1 GB con pesos duplicados (model.bin y model.safetensors), lo que incrementa el coste de descarga y almacenamiento.
- Riesgo de alucinacion inherente a modelos de 8B sin evaluacion especifica de fidelidad en pruebas formales.
- No hay versiones GGUF ni cuantizadas oficiales, lo que limita el despliegue en hardware consumer de gama media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset citado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
