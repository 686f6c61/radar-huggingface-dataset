# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B (tambien presentado en la model card como SymbioticLM-8B) es un ajuste fino del modelo Qwen/Qwen3-8B publicado por el usuario reaperdoesntknow, asociado a Convergent Intelligence LLC: Research Division. Se trata de un transformer de 8.190.735.360 parametros (8B densos, sin mezcla de expertos) orientado a generacion de texto en ingles, con enfasis declarado en razonamiento simbolico, encadenamiento logico y memoria persistente entre turnos.

El modelo anade a la arquitectura base Qwen3-8B una capa de "procesadores simbolicos" modulares (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor y HelicalDNAProcessor) y un buffer de memoria de 2048 vectores en float32 con recuperacion sensible a la entropia. El ajuste se realizo sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268, centrado en cadenas de razonamiento de calculo avanzado.

Su relevancia es limitada pero identificable: es un ejemplo de experimentacion abierta sobre modelos de 8B con memoria externa y modulos simbolicos, publicado bajo licencia AFL-3.0 y con 2810 descargas acumuladas. No obstante, la documentacion disponible es escasa y en gran parte autocontenida en el marco teorico propio del autor ("Discrepancy Calculus"), sin resultados de benchmarks verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido simbolico sobre backbone Qwen3-8B (rotary transformer) con modulos simbolicos adicionales |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye pesos en PyTorch y safetensors; no se listan versiones GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (recomendado) y model.bin (PyTorch, LFS) |

Datos adicionales del repositorio: tamano del repo de 43,1 GB, biblioteca transformers, pipeline text-generation, etiqueta endpoints_compatible y text-generation-inference. El modelo fue creado el 2025-05-06 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El backbone es el transformer con atencion rotatoria de Qwen3-8B. Sobre el se anaden, segun la model card, cuatro modulos simbolicos con dimension simbolica de 4096: ThoughtDynamicsLNN (atencion LSTM multi-cabeza), CrystallineProcessor (GNN de tipo DNAConv), LiquidThoughtProcessor (plegado recurrente de simbolos) y HelicalDNAProcessor (proyeccion lineal helicoidal). El modelo incorpora ademas un buffer de memoria de 2048 vectores float32 con recuperacion basada en entropia y un modo "Dream Mode" que genera cognicion simbolica de forma offline.

El ajuste fino se declara sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268, orientado a cadenas de razonamiento de calculo avanzado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay datos sobre decodificacion especulativa ni optimizaciones de atencion. Los archivos del repositorio incluyen added_tokens.json con tokens especiales como `<THM>`, `<PROOF>` y `<D_EPS>`, y una memoria simbolica preentrenada en memory.pt.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento simbolico y logico: la model card menciona generacion de teoremas, encadenamiento logico y razonamiento estructurado.
- Memoria persistente entre turnos mediante un buffer de 2048 vectores simbolicos con recuperacion sensible a la entropia.
- Modelado de codigo y demostraciones matematicas, segun los usos previstos declarados.
- Tokens especiales para estructuras de prueba y teorema (`<THM>`, `<PROOF>`, `<D_EPS>`).
- Modo "Dream Mode" de generacion simbolica offline.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de pensamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Tutoria con memoria entre turnos: el buffer de 2048 vectores permite recuperar contexto simbolico de interacciones previas, util en sesiones de tutoria matematica donde el estudiante retoma un problema tras varios turnos.
- Asistente de investigacion en calculo avanzado: el ajuste sobre el dataset CoT de calculo avanzado lo hace adecuado para generar cadenas de razonamiento paso a paso en derivacion, integracion y demostraciones formales.
- Modelado de demostraciones matematicas: los tokens `<THM>` y `<PROOF>` permiten estructurar salidas de teorema y prueba, aprovechables en pipelines de verificacion asistida.
- Dialogo conversacional en ingles con contexto simbolico: para prototipos de chatbot donde se requiere mantener trazas de razonamiento entre turnos.
- Experimentacion en investigacion sobre memoria externa en LLM: el modelo sirve como banco de pruebas para estudiar el efecto de buffers simbolicos sobre el rendimiento de un backbone Qwen3-8B.
- Generacion de codigo auxiliar en contextos matematicos: combinando el modelado de codigo y matematicas declarado, puede usarse para esbozar scripts de calculo simbolico, siempre con validacion posterior.
- Evaluacion comparativa de tecnicas de "hibridacion simbolica": util para investigadores que quieran contrastar este enfoque frente a un Qwen3-8B estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por el tamano del backbone (8B parametros densos), en BF16 se situaria en torno a 16-17 GB de VRAM, y en cuantizacion de 4 bits en torno a 5-6 GB, aunque el modelo no publica versiones cuantizadas y los modulos simbolicos y el buffer de memoria anaden carga adicional no cuantificada.
- GPU recomendadas: no disponible. Por tamano, cabria en A100 40GB, H100, L40S y, en cuantizacion, en RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU consumer: previsiblemente si en RTX 4090/3090 en cuantizacion de 4-8 bits, aunque no hay confirmacion oficial ni artefactos GGUF publicados.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible). No se documentan vLLM, llama.cpp ni Ollama, y la ausencia de GGUF dificulta el despliegue en llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-8B | 8,19B | No disponible | AFL-3.0 | Hugging Face, 2810 descargas | Ajuste de Qwen3-8B con modulos simbolicos y memoria |
| Qwen/Qwen3-8B (base) | ~8B | No disponible en esta ficha | Apache 2.0 (segun el modelo base de Qwen) | Hugging Face, ampliamente usado | Modelo base del que deriva; sin modulos simbolicos |
| Symbiotic-1B | No disponible | No disponible | No disponible | Hugging Face, 4 descargas | Mismo autor, misma serie, menor tamano |
| Symiotic-14B | No disponible | No disponible | No disponible | Hugging Face, 3 descargas | Mismo autor, misma serie, mayor tamano |

La comparativa con alternativas de terceros de la misma categoria (8B conversacionales) no esta respaldada por datos de rendimiento en la informacion disponible, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- No esta ajustado a instrucciones (instruction-tuned): la propia model card advierte que las entradas tipo chat pueden requerir ingenieria de prompt.
- El buffer de memoria puede incrementar la carga de CPU.
- La inferencia simbolica se evoluciona offline y la memoria debe sembrarse activamente; sin ese paso, las capacidades de memoria no se activan.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no hay benchmarks publicados que cuantifiquen su fiabilidad en tareas factuales o matematicas.
- Licencia AFL-3.0: es una licencia academica con condiciones de atribucion y restricciones; conviene revisar los terminos antes de uso comercial.
- La documentacion se apoya en un marco teorico propio del autor ("Discrepancy Calculus") con paper aun no publicado, lo que dificulta la reproducibilidad y la verificacion independiente.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con VRAM reducida.
- El tamano del repo (43,1 GB) es notablemente superior al de los pesos de un 8B, lo que sugiere artefactos adicionales no documentados en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Dataset de ajuste: 0xZee/dataset-CoT-Advanced-Calculus-268 (referenciado en la model card, sin URL directa en la informacion disponible)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
